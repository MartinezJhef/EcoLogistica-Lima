[← Volver al README principal](../../../README.md)

# Verificación final de interfaces y uso de las mejoras

**Corte:** 29/11/2026, Lima. Las ejecuciones son reales; los datos de renderizado son fixtures sintéticos. Las cinco encuestas SUS permanecen identificadas como resultados simulados permitidos según la confirmación del usuario. El video queda a cargo del equipo.

## Resultado y evidencia

| Comprobación | Resultado | Alcance |
|---|---|---|
| Pruebas unitarias web | 256 aprobadas, 16 archivos | Cobertura de sentencias 80,93%; líneas 83,22%. |
| Pruebas backend locales | 113 aprobadas, cuatro omitidas | SQLite local; las integraciones PostGIS se ejecutan en CI sobre una base desechable. Cobertura redondeada: 86%. |
| Interfaz y accesibilidad | 69/69 aprobadas | Chromium, Firefox y WebKit; quince interfaces/diálogos y ocho recorridos adicionales por navegador. |
| Texto al 200% | 45/45 aprobadas | Quince escenarios × tres navegadores, ancho de 320 CSS px, con diálogos abiertos. |
| Espaciado de texto | 45/45 aprobadas | Interlineado 1,5; letras 0,12 em; palabras 0,16 em; párrafos 2 em. |
| CI con autenticación y permisos | 81/81 aprobadas | Incluye las 69 anteriores y doce recorridos con API/PostGIS real de prueba. |

[Resultados locales, reglas incompletas y árboles nativos](../evidencias/auditoria-final-interfaces-29nov.json) · [CI de la versión funcional](../evidencias/validacion-auditoria-final-29nov.json) · [Conteo de pruebas de CI](../evidencias/playwright-ci-81-29nov.json) · [Comprobación de los recursos públicos y salud de la base](../evidencias/verificacion-publica-auditoria-29nov.json).

El primer recorrido de texto ampliado aprobó 44 casos y agotó el tiempo de espera de red en Firefox/Reoptimizar. Se encontró que los subdominios a/b/c de los mapas públicos escapaban del aislamiento del fixture. Se corrigió el interceptor de pruebas y se repitieron los 45 casos, conservando todas las aserciones. No se presenta el primer intento como aprobado.

La [primera ejecución de CI de esta ampliación](https://github.com/MartinezJhef/EcoLogistica-Lima/actions/runs/46342821041) aprobó 80/81 casos: WebKit/Linux midió contraste mientras la animación de apertura del reporte aún era parcialmente transparente. Se sincronizó la auditoría con la finalización de las animaciones del panel y su fondo; las comprobaciones de contraste se conservaron. La repetición dirigida pasó 3/3 navegadores; el resultado de la repetición completa se registra en la evidencia CI enlazada arriba. El fallo inicial permanece en el historial.

## Defectos corregidos y cómo usarlo

| Problema encontrado | Cambio final y comprobación |
|---|---|
| Botones, pestañas y pie de modal desbordaban al ampliar texto. WebKit creaba una columna implícita en Usuarios. | Grupos de acciones adaptables, botones multilínea y corrección de `grid-column-start`. Las 90 comprobaciones ampliadas incluyen estos estados. Las tablas y mapas bidimensionales tienen tratamiento específico; no se finge que caben todas sus columnas en 320 px. |
| Contraste insuficiente en textos secundarios y distintivos de Sostenibilidad. | Colores oscurecidos; auditoría axe en los tres navegadores. Las entradas de contraste que axe no puede resolver se conservan como incompletas. |
| El itinerario desplazable no tenía acceso explícito con teclado. | Región con nombre y foco; permite consultar las paradas sin manipular el mapa. |
| Marcadores sin nombre y selección de cliente no activada con Enter. | Nombre accesible, Enter/Espacio y conservación del foco al actualizar el mapa. Controles de zoom y cierre con nombres en español. |
| Información de zonas dependía de una ayuda flotante. | En Rutas se puede abrir **«Zonas de riesgo e incidencias: descripción textual»**. El clic en una zona muestra información que puede cerrarse con Escape o el botón de cierre. La marcación de incidencias conserva su función. |
| Texto procedente de API podía convertirse en HTML del mapa. | Se escapan nombres y descripciones antes de construir la ventana de Leaflet. La prueba usa texto con una etiqueta `img` y comprueba que no se cree ni ejecute. |
| El reporte PDF histórico no ofrecía estructura semántica equivalente en pantalla. | En Sostenibilidad → Reportes PDF → **«Leer reporte accesible»**. Presenta la instantánea original en listas y términos/descripciones; no recalcula valores históricos. Se abre y cierra con teclado y devuelve el foco. El PDF sigue disponible. |
| Era necesario volver a escribir la contraseña para prolongar una sesión aún vigente. | El aviso previo permite **«Extender sesión»** con una acción; no requiere contraseña. Se verifica diez veces seguidas en backend. El token debe ser válido y la cuenta activa; cada renovación expira a las ocho horas. No hay renovación automática. Una sesión ya vencida exige identificarse. |
| Un refresco automático podía borrar un error de una acción del usuario. | Los errores de la acción permanecen separados de los errores de actualización. Se conserva la pausa de actualizaciones del panel. |
| Respuestas explícitamente privadas podían recibir caché pública; salud podía conservar una respuesta anterior. | Se respeta `no-store`, no se emite ETag/304 para respuestas autenticadas y se conserva `Vary`. Salud consulta la base y responde con `Cache-Control: no-store`. |

El contenido accesible del reporte conserva los mismos permisos que el PDF: Oficina accede a sus propios reportes, Administración puede consultar todos; Cliente y Repartidor no obtienen acceso a los reportes globales. Se comprueban sesión ausente, propiedad ajena, rol no permitido e instantánea invariable después de cambiar la configuración.

![Reporte histórico con texto ampliado; panel desplazable y cierre con foco](../evidencias/reporte-accesible-texto-ampliado-29nov.png)

![Rutas en 320 px: itinerario textual disponible después del mapa](../evidencias/rutas-teclado-movil-29nov.png)

## Reproducción

Desde `src/frontend`, instalar las dependencias de desarrollo y navegadores de Playwright. Construir con `npm run build` y servir con `PORT=5173 node server.mjs` —en PowerShell, asignar `$env:PORT='5173'` antes del comando—. En otra terminal ejecutar:

```text
npx playwright test e2e/accessibility.spec.ts e2e/session-accessibility.spec.ts
```

Desde la raíz del repositorio, con el servidor local activo:

```text
python scripts/check_accessible_text.py --mode resize --all-scenarios --dialogs-open --all-controls --project all --output outputs/texto-resize.json
python scripts/check_accessible_text.py --mode spacing --all-scenarios --dialogs-open --all-controls --project all --output outputs/texto-spacing.json
```

El adaptador crea únicamente su spec temporal y lo retira al finalizar. Las pruebas de roles necesitan además API, worker, cuentas y PostGIS desechables; el [workflow](../../../.github/workflows/tests.yml) documenta la preparación completa. Nunca deben ejecutarse las semillas de prueba contra producción.

Código de referencia: [escenarios de accesibilidad](../../../src/frontend/e2e/accessibility.spec.ts), [sesión, mapa y reporte](../../../src/frontend/e2e/session-accessibility.spec.ts), [visor estructurado](../../../src/frontend/src/components/StoredReportDetails.tsx), [renovación autenticada](../../../src/backend/app/api/v1/endpoints/auth.py) y [permisos del reporte](../../../src/backend/app/api/v1/endpoints/sustainability.py).

## Límites que permanecen en la entrega

Estas verificaciones corrigen los defectos encontrados y amplían sustancialmente la evidencia; **no son una certificación integral WCAG 2.1 AA**. El JSON conserva las entradas `incomplete` de axe, principalmente contraste por superposición o símbolos del mapa. No se convierten en aprobaciones. La inspección del árbol nativo de Chromium verifica nombres, roles y estructura; no se ha ejecutado ni se atribuye una prueba de anuncio de voz con NVDA, JAWS o VoiceOver. ANA-26 conserva la revisión integral pendiente. Los PDF siguen sin etiquetar: se ofrece una alternativa web estructurada de la misma instantánea, sin declarar PDF/UA.

Tampoco se acredita disponibilidad mensual con unas horas de muestras ni respuesta inferior a 500 ms en todas las operaciones. Se conservan los fallos observados y las mediciones anteriores. La extensión de sesión no añade permisos ni admite tokens vencidos, alterados o cuentas bloqueadas.

La consulta técnica usa los criterios [WCAG 2.1 del W3C](https://www.w3.org/TR/WCAG21/) y su explicación de [tiempos ajustables](https://www.w3.org/WAI/WCAG21/Understanding/timing-adjustable.html). La ejecución no inventa participantes, aprobaciones, pagos ni reuniones.

[← Volver al README principal](../../../README.md)
