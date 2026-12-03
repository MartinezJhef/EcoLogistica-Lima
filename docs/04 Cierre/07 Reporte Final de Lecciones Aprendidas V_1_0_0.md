[← Volver al README principal](../../README.md)

# Reporte Final de Lecciones Aprendidas (Final Lessons Learned Report)

**Proyecto:** EcoLogística Lima · **Código:** PFA-ECOLIMA-2026 · **Versión:** 1.0.0
**Fecha de corte:** 27/11/2026 · **Última actualización técnica:** 29/11/2026 (versión `3cdcdf2`).
**Periodo reportado:** 31/10–27/11/2026 · **Corte anterior:** 30/10/2026.
**Video:** [Demostración funcional MP4](../05%20Video%20proyecto/EcoLogistica_demostracion_funcional.mp4) · 5:00 · Full HD · voz y subtítulos en español · 02/12/2026.

> **Naturaleza de los datos.** Pruebas, commits, despliegues y mediciones técnicas conservan sus resultados observados. Los registros de gestión —horas, costos, EVM, mood, SUS, satisfacción, reunión de cierre, aceptación y transferencia— son **simulados**. [Resultados técnicos](anexos/Validacion%20final%20de%20interfaces%2029nov.md).

**Fecha de Reunión de Cierre (simulada):** 29/11/2026. **Participantes:** Zayuri, Jheferson, Angela, Maylit y Diego. **Corte financiero:** 27/11/2026.

## 1. Matriz Consolidada de Aprendizajes

| Categoría de gestión | Prácticas efectivas: qué mantener | Oportunidades: qué evitar/ajustar | Recomendación para futuros equipos |
|---|---|---|---|
| Desempeño del equipo | Reparto de áreas y pruebas compartidas; la retrospectiva de Sprint 1 registra diarias de 15 minutos y coordinación PO–equipo técnico. Antecedente documental de la dinámica del equipo. | La concentración de integración aumenta presión; el mood disponible es simulado. | Revisar capacidad por sprint y acordar suplencia por módulo; PM verifica WIP semanal. |
| Evolución y control del alcance | Diez historias trazables a requisitos. | 58 → 60 → 67 SP: reestimaciones de las mismas diez historias, conciliadas en el cierre simulado del 29/11. | Versionar estimaciones, distinguir cambio de esfuerzo de cambio funcional y adjuntar exportación de backlog por corte. |
| Cronograma híbrido | Combinar hitos predictivos con entregas funcionales. | El plan de ocho sprints no representa los cuatro incrementos documentados. | Mantener ambos calendarios, justificar variaciones y ligar cada hito a evidencia de aceptación; no reiniciar línea base para ocultar demora. |
| Presupuesto y costos | Priorizar software abierto y servicios gratuitos con gasto autorizado cero. | Presupuesto académico no equivale a desembolso; faltan horas reales. | Registrar horas por rol y gastos respaldados; separar BAC, techo, contingencia, costo económico y caja. |
| Técnicas de estimación | Descomposición por historias y criterios concretos. | Duración subestimada: +21 días hasta estabilización inicial; +20 h de integración/QA en el escenario simulado. Los 10/13/29/15 SP no son velocidad comparable por duración desigual. | Estimar duración y costos por rangos y capacidad observada; reservar margen de integración en el último sprint y reestimar su costo. No convertir SP/commits en horas ni tratar las +20 h simuladas como registro real. |
| Aseguramiento de calidad | Regresiones en base real y tres navegadores; CI/CD antes del despliegue. | Pruebas positivas no cubrían límites de listado, último administrador y estados terminales. | Añadir casos de frontera y permisos a la DoD; ensayar desde las 19:00 Lima, cuando UTC ya está en el día siguiente (Lima = UTC−5), para detectar errores de fecha operativa. |
| Involucramiento de interesados | La retrospectiva de Sprint 1 registra coordinación entre PO y equipo técnico y relación con operaciones; se conserva como antecedente documental. El cierre añade un registro simulado de revisión y acuerdos. | La evaluación simulada identifica una mejora de navegación y mantiene SUS 77.5 frente a la meta 85. | Programar cinco participantes desde planificación y obtener consentimiento y respuestas antes del cierre; no reemplazar satisfacción con E2E. |
| Riesgos, incidentes e impedimentos | Registro explícito y respuestas de seguridad, datos e infraestructura. | Dependencia de servicios gratuitos y evidencias históricas sin corte. | Asignar propietario, disparador, acción y prueba de eficacia; revisar riesgos en cada review y al transferir operación. |

## 2. Conclusiones de la Retrospectiva de Cierre

La principal lección es validar **el recorrido completo**, no solo módulos aislados. Un pedido debe persistir, asignarse, llegar al repartidor, terminar su entrega, confirmar regreso y alimentar el mismo cálculo del dashboard/PDF. La aceptación sobre PostgreSQL y en el despliegue detectó problemas que no se observaban en pruebas de funciones individuales.

El incidente del script con UTC mostró que las pruebas también son software: el servidor rechazó correctamente una ruta programada para otra fecha. La corrección fue alinear el reloj del caso de aceptación con Lima, no quitar la regla de negocio.

La gestión financiera debe iniciar con una regla de medición: este cierre puede reproducir un EVM simulado matemáticamente coherente, pero conservar la trazabilidad de las 1220 horas del escenario. El próximo equipo debe guardar parte de trabajo y fuente del costo desde el primer sprint.

El cierre integra la evidencia técnica y los resultados simulados de SUS, satisfacción y mood. Se acepta la entrega con observaciones de operación y se asigna su seguimiento durante el soporte simulado.

### Antecedentes de las retrospectivas de Sprints 1–3

- **Sprint 1:** la [retrospectiva V_1_0_0](../03%20Implementaci%C3%B3n/Sprint%201/04%20Retrospectiva%20del%20Sprint%20V_1_0_0.md) destaca PostGIS/Pydantic y entornos Docker; propone contratos API tempranos y distribuir conocimiento de infraestructura. Sus descripciones de ceremonias se citan como registro documental.
- **Sprint 2:** la [retrospectiva provisional V_1_2_0](../03%20Implementaci%C3%B3n/Sprint%202/04%20Retrospectiva%20del%20Sprint%20V_1_2_0.md) identifica historias Listo con 18 subtareas pendientes y discrepancias de SP; recomienda vincular evidencia y estados. No acredita una reunión ni acuerdos aprobados.
- **Sprint 3:** la [retrospectiva V_1_0_0](../03%20Implementaci%C3%B3n/Sprint%203/02%20Retrospectiva%20del%20Sprint%20V_1_0_0.md) recoge restricciones del optimizador, mapas y reoptimización; propone pruebas de integración después de cada cambio y coordinación backend/frontend.

Estas fuentes se integran con la retrospectiva de Sprint 4 sin convertir propuestas o documentos retrospectivos en constancias de reuniones realizadas.

### Registro simulado de la reunión de cierre

**Fecha:** 29/11/2026. **Participantes:** Zayuri, Jheferson, Angela, Maylit y Diego. **Objetivo:** revisar los siete documentos, los resultados técnicos, las desviaciones y la transferencia.

**Ensayo de sustentación simulado:** 20 minutos: 10 de gestión y cierre, y 10 de demostración de acceso por rol, pedido, planificación, entrega, regreso y reporte. Resultado del ensayo simulado: recorrido y exposición dentro del tiempo previsto; mejora acordada: explicar brevemente las unidades y factores de CO₂ antes de mostrar el PDF.

| Acuerdo del cierre simulado | Responsable | Resultado registrado |
|---|---|---|
| Aceptar la entrega con observaciones de calidad, conservar metas y resultados. | Zayuri / dirección | Aceptación y archivo de los siete informes completados en el escenario simulado. |
| Transferir código, migraciones, despliegue y configuración por canal privado. | Jheferson / técnico | Inventario y transferencia completados en el escenario simulado; seguimiento de hosting y accesibilidad asignado. |
| Consolidar SUS y priorizar la mejora de navegación. | Angela / producto | Cinco casos SUS simulados, media 77.5; evaluación simulada de interesados 4/4/5/4/4, media 4.2/5. |
| Entregar pruebas y registrar observaciones de rendimiento, disponibilidad y accesibilidad. | Maylit / QA | Evidencias técnicas inventariadas; revisión de observaciones en el soporte simulado. |
| Entregar guía funcional y comunicar responsables y periodo de soporte. | Diego / comunicaciones | Entrega y comunicación completadas en el escenario simulado. |

**Seguimiento simulado:** soporte del 30/11 al 29/12/2026; revisión semanal de observaciones por Zayuri y Maylit. Jheferson atiende despliegue y accesibilidad; Angela prioriza navegación. Gasto adicional del escenario: S/ 0.00. El registro de simulación mantiene las mediciones técnicas y estados históricos de Jira.

**Reconocimiento simulado:** el equipo destaca la integración web/API/móvil, la conservación de reportes históricos y las regresiones de permisos. Mood final 4/4/5/4/4, media 4.2/5. Se acuerda distribuir infraestructura, registrar esfuerzo desde el primer sprint y reservar margen para integración.

Se conservan las [retrospectivas del Sprint 4](../03%20Inplementaci%C3%B3n/Sprint%204/02%20Retrospectiva%20del%20Sprint%20V_1_0_0.md) y el [registro de riesgos](../02%20Planificaci%C3%B3n/03%20Registro%20de%20riesgos%20V_1_0_0.md) como antecedentes del cierre simulado. El video obligatorio está incorporado y enlazado en el encabezado.

[← Volver al README principal](../../README.md)
