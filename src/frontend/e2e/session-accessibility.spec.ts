import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import { setupAudit } from './audit-fixtures';

test('mapas: nombres accesibles, texto de API sin ejecutar y ayuda descartable',async({page})=>{
  await setupAudit(page,'ADMIN');
  const business='Empresa <img src=x onerror="window.badMarker=true">';
  await page.route('**/api/v1/clientes**',route=>route.fulfill({json:[{cliente_id:'map-client',tipo_documento:'RUC',numero_documento:'20000000001',razon_social:business,telefono:'999999999',direccion:'Dirección de prueba',distrito:'Lima',latitud:-12.05,longitud:-77.05,tipo_comercio:'BODEGA',ventana_entrega_inicio:'08:00',ventana_entrega_fin:'18:00',restriccion_acceso:'LIBRE_ACCESO',estado:'ACTIVO'}]}));
  await page.goto('/clientes');
  await page.getByRole('button',{name:/Mapa de Puntos de Entrega/}).click();
  const marker=page.getByRole('button',{name:`Cliente ${business}`,exact:true});await expect(marker).toBeVisible();
  await marker.focus();await page.keyboard.press('Enter');
  await expect(marker.locator('div').first()).toHaveAttribute('style',/scale\(1\.2\)/);
  await expect(marker).toBeFocused();
  await expect(page.locator('.leaflet-popup-content')).toHaveCount(1);
  await expect(page.locator('.leaflet-popup-content')).toContainText(business);
  await expect(page.locator('.leaflet-popup-content img,.custom-client-marker img')).toHaveCount(0);
  expect(await page.evaluate(()=>Boolean((window as any).badMarker))).toBe(false);
  await page.route('**/api/v1/rutas/zonas-riesgo',route=>route.fulfill({json:[{zona_id:'map-zone',nombre:'Zona de prueba',motivo:'Aviso <img src=x onerror="window.badMarker=true">',nivel_peligro:'ALTO',poligono_coordenadas:[[-77.051,-12.049],[-77.049,-12.049],[-77.049,-12.051],[-77.051,-12.051]],activa:true}]}));
  await page.goto('/rutas');
  const description=page.getByText('Zonas de riesgo e incidencias: descripción textual',{exact:true});await description.focus();await page.keyboard.press('Enter');
  await expect(page.getByText('Zona de prueba',{exact:true})).toBeVisible();
  const zone=page.locator('.leaflet-overlay-pane path.leaflet-interactive').first();await zone.scrollIntoViewIfNeeded();
  const bounds=await zone.boundingBox();expect(bounds).not.toBeNull();
  await page.mouse.click(bounds!.x+3,bounds!.y+3);
  const information=page.locator('.leaflet-popup-content');await expect(information).toBeVisible();await expect(information.locator('img')).toHaveCount(0);
  await expect(page.getByRole('button',{name:'Cerrar información del mapa',exact:true})).toBeVisible();
  await page.keyboard.press('Escape');await expect(information).toHaveCount(0);
  expect(await page.evaluate(()=>Boolean((window as any).badMarker))).toBe(false);
});

test('sesión vigente: permite extender con una acción simple y conserva el borrador',async({page})=>{
  await setupAudit(page,'CLIENTE');await page.clock.install();
  const expires=Math.floor(Date.now()/1000)+120;
  await page.addInitScript(({expires})=>localStorage.setItem('ecologistica_access_token',btoa(JSON.stringify({exp:expires}))+'.controlled'),{expires});
  let renewals=0,writes=0;
  page.on('request',request=>{if(request.method()!=='GET' && request.url().includes('/mobile/'))writes++;});
  await page.route('**/api/v1/auth/renovar',route=>{
    renewals++;
    return route.fulfill({json:{access_token:btoa(JSON.stringify({exp:expires+28800}))+'.controlled',usuario:{usuario_id:'audit-user',email:'audit@example.test',nombre_completo:'Auditoría de interfaz',rol:'CLIENTE',estado:'ACTIVO',permisos:[]}}});
  });
  await page.goto('/pedidos');await page.getByRole('button',{name:/Editar preferencias/}).click();
  const draft=page.getByLabel('Referencia de entrega',{exact:true});await draft.fill('Borrador conservado al extender');
  await page.clock.runFor(31000);
  const warning=page.getByRole('dialog',{name:'Continuar la sesión'});await expect(warning).toBeVisible();
  await warning.getByRole('button',{name:'Extender sesión',exact:true}).focus();await page.keyboard.press('Enter');
  await expect(warning).toHaveCount(0);await expect(draft).toHaveValue('Borrador conservado al extender');
  await expect(draft).toBeFocused();expect(renewals).toBe(1);expect(writes).toBe(0);
  const claim=await page.evaluate(()=>JSON.parse(atob(localStorage.getItem('ecologistica_access_token')!.split('.')[0])).exp);
  expect(claim).toBe(expires+28800);
});

test('reporte histórico: alternativa estructurada, privada y navegable con teclado',async({page},info)=>{
  await setupAudit(page,'ADMIN');
  await page.route('**/api/v1/reportes',route=>route.fulfill({json:[{id:'stored-report',estado:'LISTO',tipo:'REPORTE',desde:'2026-06-01',hasta:'2026-06-01'}]}));
  await page.route('**/api/v1/reportes/stored-report/contenido',route=>route.fulfill({json:{id:'stored-report',tipo:'REPORTE',datos:{desde:'2026-06-01',hasta:'2026-06-01',totales:{rutas:1,co2_kg:45,costo_pen:200},detalle:[{ruta_id:'ruta-historica',parametros:{config:{fuente:'Fuente histórica conservada'}}}]}}}));
  await page.goto('/sostenibilidad');
  const trigger=page.getByRole('button',{name:'Leer reporte accesible del 2026-06-01 al 2026-06-01',exact:true});
  await trigger.focus();await page.keyboard.press('Enter');
  const dialog=page.getByRole('dialog',{name:'Reporte accesible'});
  await expect(dialog).toContainText('Fuente histórica conservada');await expect(dialog).toContainText('200');
  await expect(dialog.locator('dl').first()).toBeVisible();
  // Audit the settled overlay and dialog, rather than a partially transparent
  // animation frame (WebKit/Linux can otherwise report transient 1:1 contrast).
  await dialog.locator('..').evaluate(async node=>{
    await Promise.all(node.getAnimations({subtree:true}).map(animation=>animation.finished.catch(()=>{})));
  });
  const result=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa']).analyze();expect(result.violations).toEqual([]);
  await page.setViewportSize({width:320,height:800});
  await dialog.evaluate(node=>{
    const sizes=Array.from(node.querySelectorAll<HTMLElement>('*')).map(element=>({element,size:parseFloat(getComputedStyle(element).fontSize)}));
    sizes.forEach(({element,size})=>{element.style.fontSize=String(size*2)+'px';});
  });
  expect(await dialog.getByRole('button').evaluate(node=>{const rect=node.getBoundingClientRect();return rect.left>=0 && rect.right<=innerWidth+1;})).toBe(true);
  await info.attach('reporte-accesible',{body:await page.screenshot({fullPage:true}),contentType:'image/png'});
  await page.keyboard.press('Escape');await expect(dialog).toHaveCount(0);await expect(trigger).toBeFocused();
  await expect(page.getByRole('button',{name:'Descargar PDF',exact:true})).toBeVisible();
});

test('sostenibilidad: pausa los cambios automáticos, permite consulta manual y reanuda con teclado',async({page},info)=>{
  await setupAudit(page,'ADMIN');await page.clock.install();let reads=0;
  await page.route('**/api/v1/analitica/resumen**',route=>{
    reads++;
    return route.fulfill({json:{desde:'2026-11-29',hasta:'2026-11-29',totales:{rutas:1,distancia_km:100,co2_kg:45,costo_pen:200,consumo_gal:10,energia_kwh:0,parametros_incompletos:0},variacion_porcentaje:{co2_kg:0},estados:{COMPLETADA:1},ahorro_co2_kg:0,ahorro_monetario_pen:25,metodologia:'Datos de prueba'}});
  });
  await page.goto('/sostenibilidad');await expect(page.getByText('100 km',{exact:true})).toBeVisible();
  await page.getByRole('button',{name:'Pausar actualización automática',exact:true}).focus();await page.keyboard.press('Enter');
  await expect(page.getByRole('status')).toHaveText('Actualización automática pausada');
  const beforePause=reads;await page.clock.runFor(45000);expect(reads).toBe(beforePause);
  await page.getByRole('button',{name:'Actualizar indicadores',exact:true}).click();
  await expect.poll(()=>reads).toBe(beforePause+1);
  await expect(page.getByRole('button',{name:'Actualizar indicadores',exact:true})).toBeEnabled();
  const axe=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa']).analyze();expect(axe.violations).toEqual([]);
  await page.setViewportSize({width:320,height:800});
  const resume=page.getByRole('button',{name:'Reanudar actualización automática',exact:true});
  await resume.focus();
  expect(await resume.evaluate(node=>{const r=node.getBoundingClientRect();return r.left>=0 && r.right<=innerWidth+1;})).toBe(true);
  await info.attach('sostenibilidad-pausada',{body:await page.screenshot({fullPage:true}),contentType:'image/png'});
  await page.keyboard.press('Enter');await page.clock.runFor(16000);
  await expect.poll(()=>reads).toBe(beforePause+2);
  await expect(page.getByRole('status')).toHaveText('Actualización cada 15 s');
});

test('inicio de sesión: caída del servidor, aviso accesible y recuperación sin perder datos',async({page},info)=>{
  await setupAudit(page,'');let healthChecks=0,logins=0,serverAvailable=false;
  await page.route('**/api/v1/health',route=>{healthChecks++;return route.fulfill({status:serverAvailable?200:503,json:{status:serverAvailable?'ONLINE':'UNAVAILABLE'}});});
  await page.route('**/api/v1/auth/login',route=>{logins++;return route.fulfill({status:503,json:{detail:'Unavailable'}});});
  await page.goto('/login');
  await expect(page.getByRole('status')).toHaveText('Servidor sin conexión');
  const email=page.getByLabel('Correo Electrónico',{exact:true});
  const password=page.getByLabel('Contraseña',{exact:true});
  await email.fill('audit@example.test');await password.fill('clave-de-prueba');
  await page.getByRole('button',{name:'Iniciar Sesión',exact:true}).click();
  await expect(page.getByRole('alert')).toHaveText('El servidor no está disponible en este momento. Vuelve a intentarlo.');
  await expect(page.getByRole('button',{name:'Iniciar Sesión',exact:true})).toBeEnabled();
  expect(logins).toBe(1);
  const result=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa']).analyze();
  expect(result.violations).toEqual([]);
  await info.attach('login-conexion-error',{body:await page.screenshot({fullPage:true}),contentType:'image/png'});
  const previousChecks=healthChecks;serverAvailable=true;
  await page.getByRole('button',{name:'Volver a comprobar conexión',exact:true}).focus();
  await page.keyboard.press('Enter');
  await expect(page.getByRole('status')).toHaveText(/Servidor conectado/);
  await expect(page.getByRole('button',{name:'Volver a comprobar conexión',exact:true})).toBeFocused();
  await expect(email).toHaveValue('audit@example.test');await expect(password).toHaveValue('clave-de-prueba');
  expect(logins).toBe(1);expect(healthChecks).toBe(previousChecks+1);
});

test('sesión vencida: conserva borrador, anuncia error y reanuda la misma cuenta',async({page},info)=>{
  await setupAudit(page,'CLIENTE');
  await page.goto('/pedidos');await page.waitForLoadState('networkidle');
  await page.getByRole('button',{name:/Editar preferencias/}).click();
  const draft=page.getByLabel('Referencia de entrega',{exact:true});
  await draft.fill('Borrador conservado sin enviar');
  let reject=true,writes=0,logins=0;
  await page.route('**/api/v1/mobile/pedidos**',async route=>{
    if(route.request().method()!=='GET')writes++;
    if(reject && route.request().method()==='GET') {reject=false;await route.fulfill({status:401,json:{detail:'Sesión de prueba vencida'}});}
    else await route.fallback();
  });
  await page.route('**/api/v1/auth/login',async route=>{
    logins++;
    if(logins===1)await route.fulfill({status:401,json:{detail:'Credenciales de prueba rechazadas'}});
    else await route.fulfill({json:{access_token:btoa(JSON.stringify({exp:Math.floor(Date.now()/1000)+28800}))+'.isolated-fixture',
      usuario:{usuario_id:'audit-user',email:'audit@example.test',nombre_completo:'Auditoría de interfaz',rol:'CLIENTE',estado:'ACTIVO',permisos:[]}}});
  });
  await page.getByRole('button',{name:'Actualizar pedidos',exact:true}).click();
  const dialog=page.getByRole('dialog',{name:'Continuar la sesión'});
  await expect(dialog).toBeVisible();await expect(draft).toHaveValue('Borrador conservado sin enviar');
  await expect(page).toHaveURL(/\/pedidos$/);
  expect(await page.locator('main').evaluate(node=>Boolean(node.closest('[inert]')))).toBe(true);
  await dialog.getByLabel('Contraseña para continuar').fill('isolated-fixture-only');
  await dialog.getByRole('button',{name:'Identificarme y continuar'}).click();
  await expect(dialog.getByRole('alert')).toContainText('Tus cambios siguen');
  expect(await page.evaluate(()=>localStorage.getItem('ecologistica_access_token'))).toBeNull();
  await page.keyboard.press('Escape');await expect(dialog).toBeVisible();
  const audit=await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa']).analyze();
  expect(audit.violations).toEqual([]);
  if(info.project.name==='chromium') {
    const cdp=await page.context().newCDPSession(page);
    const {nodes}=await cdp.send('Accessibility.getFullAXTree');
    const visible=nodes.filter(node=>!node.ignored);
    expect(visible.some(node=>node.role?.value==='dialog' && node.name?.value==='Continuar la sesión')).toBe(true);
    expect(visible.some(node=>node.role?.value==='alert')).toBe(true);
    expect(visible.some(node=>node.role?.value==='navigation' && node.name?.value==='Navegación principal')).toBe(false);
    expect(visible.some(node=>node.name?.value==='Contraseña para continuar')).toBe(true);
    await info.attach('native-accessibility-tree',{body:JSON.stringify({method:'Chromium platform accessibility tree; names and roles only, no input values',
      nodes:visible.map(node=>({role:node.role?.value,name:node.name?.value,live:node.properties?.find(p=>p.name==='live')?.value?.value}))},null,2),contentType:'application/json'});
    await cdp.detach();
  }
  await page.setViewportSize({width:320,height:800});
  await dialog.evaluate(node=>{
    const values=Array.from(node.querySelectorAll<HTMLElement>('*')).map(element=>({element,size:parseFloat(getComputedStyle(element).fontSize)}));
    values.forEach(({element,size})=>{element.style.fontSize=String(size*2)+'px';});
  });
  await expect.poll(()=>dialog.locator('input,button').evaluateAll(nodes=>nodes.filter(node=>{
    const r=node.getBoundingClientRect();return r.width>0 && (r.left < -1 || r.right>innerWidth+1);
  }).map(node=>node.tagName))).toEqual([]);
  await info.attach('reidentificacion-error',{body:await page.screenshot({fullPage:true}),contentType:'image/png'});
  await dialog.getByRole('button',{name:'Identificarme y continuar'}).click();
  await expect(dialog).toHaveCount(0);await expect(draft).toHaveValue('Borrador conservado sin enviar');
  expect(writes).toBe(0);expect(logins).toBe(2);
});

test('avisa antes del vencimiento y permite aplazar sin ampliar el token',async({page})=>{
  await setupAudit(page,'CLIENTE');
  const now=Date.now();await page.clock.install({time:now});
  await page.addInitScript(exp=>localStorage.setItem('ecologistica_access_token',btoa(JSON.stringify({exp}))+'.isolated-fixture'),Math.floor(now/1000)+120);
  await page.goto('/pedidos');await page.waitForLoadState('networkidle');
  await page.clock.fastForward(31000);
  const dialog=page.getByRole('dialog',{name:'Continuar la sesión'});
  await expect(dialog).toContainText('Tu sesión está por terminar');
  await dialog.getByRole('button',{name:'Continuar por ahora'}).click();await expect(dialog).toHaveCount(0);
  await page.clock.fastForward(90000);
  await expect(dialog).toContainText('Tu sesión terminó');
  await expect(dialog.getByRole('button',{name:'Continuar por ahora'})).toHaveCount(0);
  expect(await page.evaluate(()=>localStorage.getItem('ecologistica_access_token'))).toBeNull();
});

test('busca módulos por nombre con teclado y respeta los permisos del rol',async({page})=>{
  await setupAudit(page,'CLIENTE');await page.goto('/pedidos');await page.waitForLoadState('networkidle');
  await page.getByText('Buscar un módulo',{exact:true}).focus();await page.keyboard.press('Enter');
  await page.getByLabel('Nombre del módulo',{exact:true}).fill('administracion');
  await expect(page.getByText('0 módulos encontrados',{exact:true})).toBeVisible();
  await expect(page.getByRole('link',{name:'Administración de usuarios',exact:true})).toHaveCount(0);
  await page.getByLabel('Nombre del módulo',{exact:true}).fill('pedidos');
  const link=page.getByRole('link',{name:'Pedidos',exact:true});
  await expect(link).toBeVisible();await link.focus();await page.keyboard.press('Enter');
  await expect(page).toHaveURL(/\/pedidos$/);await expect(page).toHaveTitle('Mis pedidos · EcoLogística');
});
