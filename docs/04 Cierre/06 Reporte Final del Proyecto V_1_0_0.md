[← Volver al README principal](../../README.md)

# Reporte Final del Proyecto (Final Project Report)

**Proyecto:** EcoLogística Lima · **Código:** PFA-ECOLIMA-2026 · **Versión:** 1.0.0
**Fecha de corte:** 27/11/2026 · **Última actualización técnica:** 29/11/2026 (versión `3cdcdf2`).
**Periodo reportado:** 31/10–27/11/2026 · **Corte anterior:** 30/10/2026.
**Video:** [Demostración funcional MP4](../05%20Video%20proyecto/EcoLogistica_demostracion_funcional.mp4) · 5:00 · Full HD · voz y subtítulos en español · 02/12/2026.

> **Naturaleza de los datos.** Pruebas, commits, despliegues y mediciones técnicas conservan sus resultados observados. Los registros de gestión —horas, costos, EVM, mood, SUS, satisfacción, reunión de cierre, aceptación y transferencia— son **simulados**. [Resultados técnicos](anexos/Validacion%20final%20de%20interfaces%2029nov.md).

**Fecha de cierre documental:** 27/11/2026. **Estado del cierre simulado:** entrega aceptada con observaciones técnicas y transferencia completada.

## 1. Descripción General del Proyecto

EcoLogística Lima aborda planificación de última milla y trazabilidad de impacto ambiental estimado para operadores y comercios. Integra web React/TypeScript, app Flutter, API FastAPI, PostgreSQL 16/PostGIS, rutas viales OSRM, estados de entrega y reportes PDF. Roles: administrador, oficina, repartidor y cliente. El alcance se alinea al [acta consolidada V_1_1_0](../01%20Inicio/02.%20Acta%20de%20constituci%C3%B3n%20V_1_1_0.md), conservando el acta original como referencia de metas.

Producto publicado: [web](https://ecologistica-web.onrender.com) y [API/OpenAPI](https://ecologistica-api.onrender.com/docs). Última versión funcional verificada: `3cdcdf2c160ea52917da06a1f54870cf0148d727`, 29/11/2026, con correcciones de paginación, rendimiento, accesibilidad y salud de la base. [CI y despliegue](evidencias/validacion-auditoria-final-29nov.json). El registro `be3e3ac` se conserva como corte técnico anterior.

## 2. Resumen de Desempeño

### 2.1 Alcance (Predictivo y Adaptativo)

**Predictivo:** acta, requisitos, reglas, arquitectura, presupuesto y riesgos establecieron límites. Se conserva fecha 05/11 y techo S/ 12850.00 para medir desviación. La nueva versión concilia lo implementado, sin atribuir una replanificación aprobada inexistente.

**Adaptativo:** diez historias: flota y conductores (US-001/002); pedidos y preferencias (US-003/004); optimización/mapa/reoptimización (US-005/006/007); indicadores/PDF/compensación (US-008/009/010). El escenario documental previo suma 60 SP frente a 58 iniciales; el corte real actual de Jira suma 67 SP, según la conciliación adjunta. La cobertura técnica verificada no acredita por sí sola todos los criterios no funcionales, pendientes de Jira o de aceptación humana.

Objetivo: módulos core operativos. Evidencia: pruebas por roles y recorrido cliente → asignación → entrega → regreso → analítica/PDF. Variaciones: Flutter frente al diseño inicial React Native; cola persistida/polling frente a propuestas de notificaciones externas; cuatro incrementos frente a ocho sprints previstos. [Stack consolidado](../01%20Inicio/10.%20Stack%20tecnol%C3%B3gico%20V_1_1_0.md).

### 2.2 Calidad

| Criterio / evidencia | Criterio planificado | Resultado al corte | Conclusión |
|---|---|---|---|
| Pruebas web | Cobertura ≥80%; flujos definidos sin fallos | CI: 256 aprobadas; cobertura 81.14% sentencias / 83.22% líneas. 69 casos de accesibilidad/sesión, 16 árboles nativos y 90 comprobaciones de texto. | Verificación aprobada en el alcance probado; no certifica conformidad integral WCAG. |
| Backend/PostGIS | Cobertura ≥80%; planificación y replanificación con integridad | CI reporta 86% (2269/2648 = 85.69%); 113 locales aprobadas y cuatro omitidas. Capacidad e integración PostGIS verificadas aparte. | Se distinguen omisiones locales de las pruebas ejecutadas sobre PostGIS. |
| Aceptación automatizada | Cuatro roles, tres navegadores, permisos respetados | 81/81 casos de navegador aprobados, incluidos doce de roles con API/PostGIS. | No es aceptación humana. |
| Android | Análisis, pruebas y compilación correctos | Workflow aprobado, APK compilado. | No acredita piloto de campo. |
| Sitio publicado | Operación integrada y descargas protegidas | Veinte comprobaciones autenticadas del 26/11; recursos públicos y salud HTTP 200 verificados el 29/11. | Evidencia puntual, sin atribuir continuidad mensual. |
| SUS | ≥85; muestra real en meta original | Cinco casos simulados, 77.5. | Resultado simulado: diferencia −7.5 puntos, con mejora de navegación priorizada. |
| Rendimiento | Todas las respuestas <500 ms; meta adicional de 350 ms donde aplique | Resumen: mediana 458.45 ms, máximo 500.91; login sobre 500 ms. Salud API posterior: p95 1251.58 ms con todos los intentos. | Meta universal no acreditada; los endpoints y ventanas se distinguen. |
| Disponibilidad | ≥99.5% mensual | Inicial: 239/240, 99.58%; agregado posterior API: 123/128, 96.09%, cobertura horaria 1.57%. | Ninguna ventana equivale a SLA mensual. |
| Impacto ambiental | −22% CO₂; hasta 25% según objetivo de planificación | CO₂/costos estimados con factores simulados e instantáneas históricas. | No hay piloto causal ni reducción física medida. |

**Tratamiento de variaciones en el cierre simulado:** aceptación con observaciones de SUS, latencia, disponibilidad y accesibilidad; las metas y mediciones se conservan. El video es requisito obligatorio de evaluación; MP4 de cinco minutos incorporado el 02/12/2026, con formato y reproducción verificados.

Fuentes de las métricas actuales: [CI y despliegue de calidad](evidencias/validacion-auditoria-final-29nov.json) y [mediciones de calidad y continuidad](anexos/Validaciones%20de%20calidad%20y%20continuidad%2027nov.md). Fuentes del corte previo: [registro de validación técnica](evidencias/validacion-tecnica.json), [análisis Playwright y latencia](../03%20Implementaci%C3%B3n/Sprint%204/03%20Analisis%20PlayWrigth%20V_1_0_0.md), [monitoreo real original](../03%20Implementaci%C3%B3n/Sprint%204/evidencias/monitoreo-real-2h.json) y [anexo SUS simulado](../03%20Implementaci%C3%B3n/Sprint%204/08%20Anexo%20SUS%20simulado%20V_1_0_0.md).

[Cobertura de CI y desglose de variaciones](02%20Reporte%20de%20Variaci%C3%B3n%20V_1_0_0.md) · [Agregado posterior del monitoreo, con fallos](evidencias/resumen-disponibilidad-real-29nov.json).

### 2.3 Cronograma

| Hito / entrega | Enfoque | Fecha planificada original | Fecha / evidencia real | Variación / impacto |
|---|---|---|---|---|
| H-01 Requerimientos | Predictivo | 23/07/2026 | Aceptación del hito simulada: 28/08/2026; coincide con la fecha de los documentos de Inicio. | +36 días en el escenario de aceptación simulado (23/07 → 28/08). |
| H-02 Arquitectura/BD/mockups | Predictivo | 13/08/2026 | Aceptación del hito simulada: 04/09/2026; artefactos de Planificación fechados 04/09. | +22 días en el escenario de aceptación simulado (13/08 → 04/09). |
| H-03 Desarrollo inicial | Adaptativo | 17/09/2026 | Integración técnica Sprints 1–3 registrada 18/11, commit d39d2e8. | +62 días hasta la evidencia de integración (17/09 → 18/11); el desarrollo pudo ser anterior y no se infiere la fecha individual de cada historia. |
| H-04 Integración mapas/dashboard/PDF | Adaptativo | 15/10/2026 | [PR #12](https://github.com/MartinezJhef/EcoLogistica-Lima/pull/12) / [PR #13](https://github.com/MartinezJhef/EcoLogistica-Lima/pull/13) integrados 19/11; correcciones 20–26/11. | +35 días hasta integración del 19/11; estabilización posterior. |
| H-05 Pruebas y presentación | Híbrido | 05/11/2026 | Estabilización técnica 26/11; documentos 27/11; ensayo de sustentación simulado de 20 minutos registrado el 29/11. | +21/+22 días calendario; el ensayo simulado mantiene 10 minutos de gestión y 10 minutos de demostración. |

No se transforman los cortes simulados del EVM en fechas reales de aceptación. El SPI final de 1.0000 no cancela los retrasos del calendario original.

### 2.4 Costo

BAC de planificación: S/ 11467.50; techo del acta: S/ 12850.00; **tolerancia CPI: 0.95–1.05**. Costo final del registro económico **simulado**: S/ 8036.25; CV S/ 3431.25; CPI 1.4270, por encima de la banda de tolerancia (costo simulado menor al previsto); 1220 h modeladas frente a 1200 h previstas. La mayor valorización de mano de obra se compensa en el escenario con servicios gratuitos y contingencia sin consumo. Render/Neon se autorizaron con límite S/ 0; no se contrataron recursos pagos en este trabajo. [EVM reproducible](03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md).

## 3. Resumen de Riesgos, Incidentes e Impedimentos

| ID / descripción | Tipo | Impacto real observado | Respuesta aplicada / pendiente |
|---|---|---|---|
| RSK-01 / APIs y hosting gratuitos | Riesgo materializado parcialmente | Latencia y una muestra HTTP no disponible durante monitoreo. | Mediciones, manejo de errores y conservación del último resultado; monitoreo continuo por ampliar. |
| RSK-02 / retraso | Riesgo materializado | Correcciones y despliegue posteriores al 05/11. | Priorización de integración y regresión; conservar desviación y preparar demo reproducible. |
| RSK-03 / factores ambientales | Riesgo abierto | Parámetros actuales identificados como simulados. | Fuente y vigencia visibles, instantáneas históricas; validar factores reales antes de operar. |
| RSK-04 / encuestas y ánimo | Riesgo de validez de la evidencia | SUS simulado 77.5; satisfacción y mood simulados 4.2/5. | Conservar las etiquetas simuladas y el plan de mejora acordado en el cierre simulado. |
| RSK-06 / acceso y datos | Riesgo mitigado en flujos probados | Sesión vencida y permisos podían confundir al usuario; acceso a reportes requiere rol. | Recuperación de sesión, autorización de servidor, PDF privado; no se declara certificación legal. |
| RSK-07/11 / coherencia y trazabilidad | Incidente documental | Stack inicial distinto al real; SP discrepantes y capturas antiguas de Jira. | Versiones V_1_1_0 y matriz de fuentes; corte Jira final: cuatro sprints cerrados y 99 subtareas terminadas; corte de calidad posterior: 122 Listo y ANA-26 En curso. |
| INC-26-01 / listados | Defecto corregido | Solo primeros 12 vehículos/conductores visibles. | Recuperación de páginas y orden estable; regresión automatizada. |
| INC-26-02 / último administrador | Defecto corregido | Posible pérdida de capacidad de administración. | Rechazo de eliminación/bloqueo/cambio de rol del último administrador activo. |
| INC-26-03 / pedidos cerrados | Defecto corregido | Preferencias y formulario podían conservar estado editable incorrecto. | Bloqueo de cerrados en API/interfaz y actualización del estado al recargar. |
| INC-26-04 / UTC-Lima en smoke test | Defecto de prueba corregido | CI programaba mañana usando UTC y rechazaba iniciar la ruta. | Fecha Lima en script; recorrido desechable y workflow repetidos con éxito. |
| IMP-001 / **Serialización Geoespacial en PostGIS con SQLAlchemy:** Dificultad para convertir geometrías WKB binarias nativas de PostGIS a formato GeoJSON estándar en las respuestas REST de FastAPI para la entidad `PEDIDO`. **Impacto:** Bloqueo temporal en el consumo de coordenadas en el frontend React. | Impedimento, Sprint 1 | Bloqueo consignado en el registro histórico; no se atribuye una nueva incidencia al cierre. | Se integró la librería `GeoAlchemy2` junto con serializadores personalizados en Pydantic utilizando `ST_AsGeoJSON` de PostGIS. Se implementó suite de pruebas de regresión. [Registro fuente](../03%20Implementaci%C3%B3n/Sprint%201/02%20Registro%20de%20Impedimentos%20V_1_0_0.md). |
| IMP-011 / **Dificultad para considerar las restricciones del cliente en la planificación de las entregas.** Durante las pruebas, podría ocurrir que las preferencias y restricciones registradas, como los horarios permitidos para recibir pedidos o las condiciones especiales de entrega, no se tengan en cuenta al organizar las rutas. Esto podría ocasionar entregas fuera del horario solicitado, incumplimiento de las condiciones del cliente y una disminución en la calidad del servicio. | Impedimento propuesto, Sprint 2 | El documento fuente lo presenta como propuesta; no acredita que ocurriera ni su resolución efectiva. | Revisar la comunicación entre el módulo de preferencias del cliente y el componente de planificación de rutas. Verificar que las restricciones registradas estén disponibles y sean consideradas al generar las rutas. Realizar pruebas con diferentes horarios y condiciones de entrega para comprobar que la planificación respete las restricciones definidas. [Registro fuente V_1_3_0](../03%20Implementaci%C3%B3n/Sprint%202/02%20Registro%20de%20Impedimentos%20V_1_3_0.md). |

Los dos registros anteriores conservan su redacción fuente. En particular, el estado «Cerrado» del registro propuesto de Sprint 2 no se convierte en prueba de ocurrencia o resolución.

## 4. Evaluación del Éxito y Cierre

**Registro de cierre simulado:** 29/11/2026. Participan Zayuri (dirección), Jheferson (liderazgo técnico), Angela (producto e interfaces), Maylit (calidad) y Diego (comunicaciones y soporte). Se acepta la entrega documental y técnica con las observaciones de calidad registradas en la sección 2.2.

**Satisfacción de interesados — resultados simulados:** evaluación del 29/11/2026, n = 5. Pregunta: «¿Qué tan satisfecho está con la entrega y el flujo del sistema?». Escala: 1 = muy insatisfecho; 5 = muy satisfecho.

| Perfil del escenario simulado | Valoración / 5 | Observación simulada |
|---|---|---|
| Dirección | 4 | Entrega ordenada; mantener seguimiento de observaciones. |
| Operaciones | 4 | Flujo integrado; simplificar la lectura del itinerario. |
| Producto | 5 | Reportes históricos y factores configurables útiles. |
| Calidad | 4 | Regresiones y permisos cubiertos; continuar accesibilidad. |
| Soporte | 4 | Guías completas; revisar tiempos de arranque del servicio. |

Promedio simulado = (4 + 4 + 5 + 4 + 4) / 5 = **4.2/5**. Se prioriza simplificar navegación y explicar los factores de CO₂. El SUS conserva sus cinco casos y promedio 77.5.

**Satisfacción y reconocimiento del equipo — resultados simulados:** mood final de Zayuri 4, Jheferson 4, Angela 5, Maylit 4 y Diego 4; promedio 4.2/5. Se reconoce el reparto de gestión, desarrollo, interfaces, pruebas y soporte. Se acuerda distribuir el conocimiento de infraestructura y reservar margen de integración.

**Transición operativa — registro simulado:** Jheferson recibe mantenimiento y despliegue; Angela, guía funcional y mejoras de navegación; Maylit, pruebas y monitoreo; Zayuri, archivo de gestión y seguimiento de observaciones; Diego, comunicaciones y guía de acceso. Código, migraciones, guías y evidencias quedan inventariados; acceso y configuración se transfieren por canal privado dentro del escenario. Soporte simulado: 30/11–29/12/2026, sin contratación ni gasto adicional.

**Cierre administrativo — registro simulado:** aceptación con observaciones completada; registro de 1220 horas conciliado con AC S/ 8036.25; inventario de contratos pagados: 0; desembolsos externos: S/ 0.00. Se archivan versiones y responsables. Las observaciones operativas se transfieren al soporte sin alterar los resultados técnicos medidos.

**Resultado del cierre simulado:** siete informes y transferencia completados; mejoras operativas incorporadas al seguimiento. El video obligatorio está incorporado y enlazado en el encabezado. [Acuerdos y responsables](07%20Reporte%20Final%20de%20Lecciones%20Aprendidas%20V_1_0_0.md) · [Guía de sustentación y transición](anexos/Guia%20de%20sustentacion%20y%20transicion.md).

[← Volver al README principal](../../README.md)
