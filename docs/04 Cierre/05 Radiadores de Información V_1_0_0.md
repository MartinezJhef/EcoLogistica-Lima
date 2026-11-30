[← Volver al README principal](../../README.md)

# Radiadores de Información (Information Radiators)

**Proyecto:** EcoLogística Lima · **Código:** PFA-ECOLIMA-2026 · **Versión:** 1.0.0
**Fecha de corte:** 27/11/2026 · **Última actualización técnica:** 29/11/2026 (versión `3cdcdf2`).
**Periodo reportado:** 31/10–27/11/2026 · **Corte anterior:** 30/10/2026.
**Video obligatorio:** último estado comunicado, en preparación por el equipo; MP4 final y entrega no verificados.

> **Naturaleza de los datos.** Pruebas, commits y despliegues son evidencia técnica real. Horas, costos, EVM, ánimo (mood) y cinco casos SUS son **resultados simulados**. La aceptación académica de encuestas simuladas fue comunicada el 28/11/2026; no consta autorización docente adicional para horas, costos o mood. No acreditan pagos, opiniones ni aprobación de interesados. [Resultados técnicos y límites](anexos/Validacion%20final%20de%20interfaces%2029nov.md).

**Marco ágil utilizado:** Scrum con gobierno predictivo.

## 1. Burndown Chart: Sprint 4 cerrado

![Burndown final de Jira](evidencias/jira-burndown-sprint-4-cerrado-27nov.jpg)

Alcance 15 SP; trabajo restante **0** al cierre del 27/11. La caída final registra cuándo se actualizaron las historias en Jira; no demuestra que todo el desarrollo ocurriera ese día. Se conserva la captura inicial con 15 pendientes para trazabilidad.

**Velocidad y tasa de finalización:** 10/13/29/15 SP por sprint, media descriptiva 16.75 SP; Sprint 3 concentró 29/67 = 43.28% del alcance. No es una velocidad predictiva comparable entre iteraciones de distinta duración. En Sprint 4 el trabajo restante permaneció en 15 SP del 11/11 al 27/11 y cayó a cero ese día: se actualizaron estados en lote, por lo que no se puede reconstruir una tasa diaria de desarrollo.

## 2. Burnup Chart: Sprint 4 cerrado

![Burnup final de Jira](evidencias/jira-burnup-sprint-4-cerrado-27nov.jpg)

Completados **15/15 SP**, sin aumento del alcance. Las tablas oficiales registran «Sprint completado» para los cuatro sprints: 10/10, 13/13, 29/29 y 15/15 SP. [Eventos originales transcritos de Jira](evidencias/jira-sprints-cerrados-27nov.json). Las fechas de cierre administrativo del 27/11 se conservan; no se retrocedieron a las fechas previstas.

**Cambio de alcance global:** 58 SP (V_1_0_0) → 60 SP (V_1_1_0) → 67 SP (V_1_2_0/Jira). Es una reestimación de las mismas diez historias, sin funcionalidad nueva por ese cambio; los 15 SP del Sprint 4 no aumentaron durante su burndown.

## 3. Kanban y flujo acumulado reales

![Kanban antes de la regularización](evidencias/jira-kanban-27nov.jpg)

**Cuello de botella documentado:** en el corte inicial del 27/11, US-008/ANA-13 y US-009/ANA-14 (épica EP-07, analítica/reportes) estaban En curso con 0/11 y 0/10 subtareas terminadas y sin responsable visible; In Review tenía cero historias. La acumulación de seguimiento y validación en analítica/reportes al final del último sprint impedía demostrar el avance. No prueba ausencia de código: la respuesta fue contrastar implementación, registrar evidencias y regularizar estados. La captura posterior en Listo documenta la resolución administrativa del atasco, no un flujo diario reconstruido.

![Tablero regularizado antes de terminar los sprints](evidencias/jira-kanban-regularizado-27nov.jpg)

La captura muestra las diez historias en Listo antes de terminar los sprints. Orden publicado con autorización expresa: Por hacer → En curso → In Review → Listo. Al quedar Listo al final, Jira pudo cerrar los sprints sin trasladar historias al backlog. Después del cierre, el tablero de sprints activos puede aparecer vacío: los elementos permanecen en los informes y el historial.

![Flujo acumulado final](evidencias/jira-flujo-acumulado-cierre-final-27nov.jpg)

Captura histórica de 123 actividades de distintos tipos: 119 Listo y cuatro Por hacer. El corte de calidad posterior tiene 122 Listo y ANA-26 En curso. No se presentan como 123 historias. Las 99 subtareas funcionales y siete épicas están terminadas.

## 4. Mood Chart del equipo: resultados simulados

![Mood simulado](evidencias/mood-simulado.png)

| Integrante / rol de referencia | Sprint 1 | Sprint 2 | Sprint 3 | Sprint 4 |
|---|---|---|---|---|
| Zayuri / dirección | 4 | 3 | 3 | 4 |
| Jheferson / técnico | 4 | 3 | 2 | 4 |
| Angela / producto e interfaz | 4 | 4 | 3 | 5 |
| Maylit / calidad | 3 | 3 | 2 | 4 |
| Diego / comunicaciones | 4 | 3 | 3 | 4 |

Escala 1–5. Media final simulada 4.2; media simulada de Sprint 3 2.6. No son respuestas recogidas de las personas nombradas. La simulación permite analizar presión de integración y recuperación al estabilizar pruebas; no acredita satisfacción real.

## 5. Retrospectiva: síntesis del expediente

![Tablero de retrospectiva reconstruido](evidencias/retrospectiva-reconstruida.png)

La figura reconstruye la [retrospectiva versionada del Sprint 4](../03%20Inplementaci%C3%B3n/Sprint%204/02%20Retrospectiva%20del%20Sprint%20V_1_0_0.md); no es fotografía de una reunión. Mantener: lógica compartida, permisos y pruebas en base real. Mejorar: coordinación de aceptación, carga y evidencia de gestión. Acciones técnicas ya verificadas: fecha Lima, CI/CD y regresiones. La discusión y aceptación por participantes debe registrarse cuando ocurra.

**Fuente vigente de Sprint 4:** se enlaza `docs/03 Inplementación/Sprint 4`, la ruta de entrega indicada en el README. La copia en `03 Implementación` se conserva como antecedente y difiere en contenido; no se mezclan sus conclusiones. No se aportaron capturas reales de reuniones de retrospectiva; la figura está identificada como reconstrucción documental. La aceptación docente del mood simulado no está acreditada.

## 6. Trazabilidad y material complementario

[Corte real con pendientes exactos](anexos/Conciliacion%20real%20de%20Jira%2027nov.md) y [datos observados](evidencias/jira-corte-real-27nov.json). Las antiguas curvas de 60 SP se conservan como **escenario simulado** en [CSV](evidencias/radiadores-simulados.csv), no como exportación de Jira. El corte inicial sumaba 67 SP; el corte final conserva esos puntos y cierra sus cuatro sprints.

Se completa así la evidencia gráfica real disponible. Mood, horas y costos mantienen su condición simulada; la simulación no convierte una reunión propuesta en reunión realizada ni cambia los criterios de evidencia real del docente.

[← Volver al README principal](../../README.md)
