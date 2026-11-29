[← Volver al README principal](../../../README.md)

# Validación del acceso y recuperación de conexión — 29/11/2026

## Corrección funcional

El acceso tenía peticiones de salud y autenticación sin límite de espera. Además, durante la primera comprobación mostraba «Servidor sin conexión» aunque todavía no hubiese obtenido una respuesta, y los fallos del servidor podían confundirse con credenciales incorrectas.

La comprobación inicial ahora anuncia «Comprobando conexión con el servidor…». Ante un fallo, ofrece «Volver a comprobar conexión» conservando correo y contraseña en el formulario. La comprobación se cancela al abandonar la pantalla y tiene un límite de 30 segundos. El botón de reintento permanece después de la recuperación para conservar el foco de teclado; mientras hay una comprobación pendiente anuncia su estado deshabilitado y no envía otra.

La autenticación también tiene un límite de 30 segundos, incluida la lectura del cuerpo de respuesta. Distingue credenciales rechazadas (401/403), demasiados intentos (429), servidor no disponible, desconexión y timeout. No repite automáticamente el POST de autenticación. Una respuesta HTTP 200 con sesión incompleta no guarda usuario ni token.

El límite de espera evita que la interfaz quede bloqueada indefinidamente. **No convierte una respuesta lenta en una respuesta inferior a 500 ms ni acredita disponibilidad mensual.** Las respuestas originales, incluidos los timeouts, se conservan.

## Verificación realizada

- **246 pruebas unitarias web aprobadas.** Cobertura: 80,87 % de sentencias y 83,00 % de líneas; se mantienen los umbrales de CI.
- TypeScript, compilación Vite y precompresión aprobados durante la validación local.
- **3/3 recorridos nuevos aprobados**, uno en Chromium, Firefox y WebKit: servidor caído, envío único de credenciales, alerta con mensaje correcto, recuperación mediante teclado, conservación de datos y foco, y cero violaciones axe en el estado de error de login probado.
- Se revisó visualmente la captura de Chromium. Los datos son de prueba; las ejecuciones de navegador son reales y no escriben en producción.

[Resultados originales resumidos](../evidencias/validacion-conexion-local-29nov.json) · [Prueba de navegador](../../../src/frontend/e2e/session-accessibility.spec.ts) · [Cancelación y timeout](../../../src/frontend/src/services/connection.ts) · [Pruebas de autenticación](../../../src/frontend/src/services/auth.test.ts).

![Error de conexión y reintento sin perder el formulario](../evidencias/login-conexion-error-29nov.png)

La prueba inicial de recuperación asumía una única comprobación al montar la vista; React Strict Mode ejecuta el efecto y su limpieza de nuevo en desarrollo. El servidor de prueba se corrigió para permanecer caído hasta la acción explícita de reintento. La comprobación de foco se hace mediante teclado, porque Safari no garantiza enfocar un botón al hacer clic con ratón. No se desactivaron comprobaciones del producto para aprobar la prueba.

## Alcance de la publicación

### Hallazgo de revisión manual: actualización automática de Sostenibilidad

El panel actualizaba indicadores e historial cada quince segundos sin un control para pausar. Se añadió pausa y reanudación con teclado, un estado textual anunciado y la consulta manual independiente. Al pausar, se detiene el intervalo y se descartan los resultados de una consulta automática que ya estuviera en curso. Cambiar de periodo o pulsar «Actualizar indicadores» sigue siendo una acción explícita del usuario y no reanuda el intervalo.

Esta corrección se relaciona con el control del contenido que se actualiza automáticamente en el [criterio 2.2.2 de WCAG 2.1 del W3C](https://www.w3.org/TR/WCAG21/#pause-stop-hide). Es una corrección de ese comportamiento, no una certificación de conformidad integral.

La versión con ambas correcciones aprobó **248 pruebas unitarias**, con **81,01 % de sentencias y 83,12 % de líneas**. Además pasaron **3/3 recorridos** específicos de pausa en Chromium, Firefox y WebKit: 45 segundos sin consultas periódicas tras pausar, actualización manual disponible, reanudación con teclado, control visible a 320 px y auditoría axe del estado pausado sin violaciones detectadas. Las pruebas unitarias comprueban también que una respuesta tardía no altere el panel pausado. TypeScript, Vite y precompresión aprobaron.

[Resultados de pausa](../evidencias/validacion-pausa-sostenibilidad-29nov.json) · [Pruebas unitarias de Sostenibilidad](../../../src/frontend/src/pages/SostenibilidadView.test.tsx).

![Sostenibilidad con actualización pausada a 320 px](../evidencias/sostenibilidad-pausada-29nov.png)

Los cambios se publican con los controles existentes de construcción, cobertura, seguridad, navegadores, integración, Android, rendimiento y despliegue. Este resultado local no se presenta por sí solo como despliegue terminado. La evidencia de CI y la comprobación del sitio público se incorporan después de observar sus resultados.

Las encuestas siguen siendo cinco casos simulados permitidos, según la confirmación del usuario. ANA-26 y las limitaciones de observación mensual mantienen su estado hasta acreditarlas; esta mejora del acceso no se presenta como certificación integral WCAG.

[← Volver al README principal](../../../README.md)
