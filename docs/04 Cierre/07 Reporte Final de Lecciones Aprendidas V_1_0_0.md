[← Volver al README principal](../../README.md)

# Reporte Final de Lecciones Aprendidas (Final Lessons Learned Report)

**Proyecto:** EcoLogística Lima · **Código:** PFA-ECOLIMA-2026 · **Versión:** 1.0.0
**Fecha de corte:** 27/11/2026 · **Última actualización técnica:** 29/11/2026 (versión `3cdcdf2`).
**Periodo reportado:** 31/10–27/11/2026 · **Corte anterior:** 30/10/2026.
**Video obligatorio:** último estado comunicado, en preparación por el equipo; MP4 final y entrega no verificados.

> **Naturaleza de los datos.** Pruebas, commits y despliegues son evidencia técnica real. Horas, costos, EVM, ánimo (mood) y cinco casos SUS son **resultados simulados**. La aceptación académica de encuestas simuladas fue comunicada el 28/11/2026; no consta autorización docente adicional para horas, costos o mood. No acreditan pagos, opiniones ni aprobación de interesados. [Resultados técnicos y límites](anexos/Validacion%20final%20de%20interfaces%2029nov.md).

**Fecha de Reunión de Cierre:** no registrada en el expediente; no hay fecha programada ni asistentes confirmados. **Fecha de consolidación:** 27/11/2026. Las recomendaciones son síntesis documental, no acuerdos de una reunión acreditada.

## 1. Matriz Consolidada de Aprendizajes

| Categoría de gestión | Prácticas efectivas: qué mantener | Oportunidades: qué evitar/ajustar | Recomendación para futuros equipos |
|---|---|---|---|
| Desempeño del equipo | Reparto de áreas y pruebas compartidas; la retrospectiva de Sprint 1 registra diarias de 15 minutos y coordinación PO–equipo técnico. Es evidencia documental, sin comprobación independiente de asistencia. | La concentración de integración aumenta presión; el mood disponible es simulado. | Revisar capacidad por sprint y acordar suplencia por módulo; PM verifica WIP semanal. |
| Evolución y control del alcance | Diez historias trazables a requisitos. | 58 → 60 → 67 SP; no hay registro contemporáneo completo de cada reestimación. Son las mismas diez historias. | Versionar estimaciones, distinguir cambio de esfuerzo de cambio funcional y adjuntar exportación de backlog por corte. |
| Cronograma híbrido | Combinar hitos predictivos con entregas funcionales. | El plan de ocho sprints no representa los cuatro incrementos documentados. | Mantener ambos calendarios, justificar variaciones y ligar cada hito a evidencia de aceptación; no reiniciar línea base para ocultar demora. |
| Presupuesto y costos | Priorizar software abierto y servicios gratuitos con gasto autorizado cero. | Presupuesto académico no equivale a desembolso; faltan horas reales. | Registrar horas por rol y gastos respaldados; separar BAC, techo, contingencia, costo económico y caja. |
| Técnicas de estimación | Descomposición por historias y criterios concretos. | Duración subestimada: +21 días hasta estabilización inicial; +20 h de integración/QA en el escenario simulado. Los 10/13/29/15 SP no son velocidad comparable por duración desigual. | Estimar duración y costos por rangos y capacidad observada; reservar margen de integración en el último sprint y reestimar su costo. No convertir SP/commits en horas ni tratar las +20 h simuladas como registro real. |
| Aseguramiento de calidad | Regresiones en base real y tres navegadores; CI/CD antes del despliegue. | Pruebas positivas no cubrían límites de listado, último administrador y estados terminales. | Añadir casos de frontera y permisos a la DoD; ensayar desde las 19:00 Lima, cuando UTC ya está en el día siguiente (Lima = UTC−5), para detectar errores de fecha operativa. |
| Involucramiento de interesados | La retrospectiva de Sprint 1 registra coordinación entre PO y equipo técnico y relación con operaciones; se conserva como antecedente documental. No se aportaron actas de demos o aceptación docente, ni se atribuye una reunión nueva. | Piloto y SUS real se pospusieron; no hay aceptación humana demostrada. | Programar cinco participantes desde planificación y obtener consentimiento y respuestas antes del cierre; no reemplazar satisfacción con E2E. |
| Riesgos, incidentes e impedimentos | Registro explícito y respuestas de seguridad, datos e infraestructura. | Dependencia de servicios gratuitos y evidencias históricas sin corte. | Asignar propietario, disparador, acción y prueba de eficacia; revisar riesgos en cada review y al transferir operación. |

## 2. Conclusiones de la Retrospectiva de Cierre

La principal lección es validar **el recorrido completo**, no solo módulos aislados. Un pedido debe persistir, asignarse, llegar al repartidor, terminar su entrega, confirmar regreso y alimentar el mismo cálculo del dashboard/PDF. La aceptación sobre PostgreSQL y en el despliegue detectó problemas que no se observaban en pruebas de funciones individuales.

El incidente del script con UTC mostró que las pruebas también son software: el servidor rechazó correctamente una ruta programada para otra fecha. La corrección fue alinear el reloj del caso de aceptación con Lima, no quitar la regla de negocio.

La gestión financiera debe iniciar con una regla de medición: este cierre puede reproducir un EVM simulado matemáticamente coherente, pero no recuperar horas reales que nunca se registraron. El próximo equipo debe guardar parte de trabajo y fuente del costo desde el primer sprint.

Una versión funcional no demuestra por sí sola satisfacción, ahorro ambiental real ni SLA mensual. Los cinco casos SUS y el mood permiten ejercitar el análisis, con su etiqueta simulada; la validación con personas se planifica anticipadamente y se conserva sin atribuciones inventadas.

### Antecedentes de las retrospectivas de Sprints 1–3

- **Sprint 1:** la [retrospectiva V_1_0_0](../03%20Implementaci%C3%B3n/Sprint%201/04%20Retrospectiva%20del%20Sprint%20V_1_0_0.md) destaca PostGIS/Pydantic y entornos Docker; propone contratos API tempranos y distribuir conocimiento de infraestructura. Sus descripciones de ceremonias se citan como registro documental.
- **Sprint 2:** la [retrospectiva provisional V_1_2_0](../03%20Implementaci%C3%B3n/Sprint%202/04%20Retrospectiva%20del%20Sprint%20V_1_2_0.md) identifica historias Listo con 18 subtareas pendientes y discrepancias de SP; recomienda vincular evidencia y estados. No acredita una reunión ni acuerdos aprobados.
- **Sprint 3:** la [retrospectiva V_1_0_0](../03%20Implementaci%C3%B3n/Sprint%203/02%20Retrospectiva%20del%20Sprint%20V_1_0_0.md) recoge restricciones del optimizador, mapas y reoptimización; propone pruebas de integración después de cada cambio y coordinación backend/frontend.

Estas fuentes se integran con la retrospectiva de Sprint 4 sin convertir propuestas o documentos retrospectivos en constancias de reuniones realizadas.

### Acciones propuestas para la transferencia

| Acción | Responsable propuesto | Criterio observable |
|---|---|---|
| Registrar aceptación y brechas conocidas antes de declarar cierre administrativo. | Zayuri / PM | Acta real con participantes, fecha, decisiones y responsables. |
| Conservar copia del código, instrucciones y configuración sin secretos. | Jheferson / técnico | Repositorio navegable y recuperación ensayada en ambiente desechable. |
| Organizar prueba con usuarios y factores reales cuando se pase del demo a operación. | Angela / producto | Respuestas reales separadas del dataset simulado; fuentes ambientales identificadas. |
| Verificar enlaces, pruebas y monitorización antes de sustentar. | Maylit / QA | Validador documental y CI aprobados; ventana de monitoreo y sus límites visibles. |
| Comunicar acceso, soporte y pendientes a quienes recibirán el sistema. | Diego / comunicaciones | Guía compartida; credenciales por canal privado; soporte aceptado expresamente. |

No se atribuye la aprobación de estas acciones a una reunión no documentada. Se conservan las [retrospectivas del Sprint 4](../03%20Inplementaci%C3%B3n/Sprint%204/02%20Retrospectiva%20del%20Sprint%20V_1_0_0.md) y el [registro de riesgos](../02%20Planificaci%C3%B3n/03%20Registro%20de%20riesgos%20V_1_0_0.md) como antecedentes para la discusión.

---

[← Volver al README principal](../../README.md)
