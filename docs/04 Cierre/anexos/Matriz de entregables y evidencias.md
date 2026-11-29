[← Volver al README principal](../../../README.md)

# Matriz de cumplimiento y procedencia

> **Actualización técnica del 29/11/2026.** [248 pruebas unitarias, 72 casos de navegador, correcciones de acceso y pausa del panel; despliegue y monitor comprobados](Validacion%20de%20conexion%2029nov.md). Se conservan los cortes anteriores y sus límites.

> **Evidencia adicional del 28/11/2026.** [Resultados actuales de sesión, navegación, interfaz nativa de accesibilidad y disponibilidad](Cierre%20de%20validaciones%2028nov.md). 236 pruebas unitarias web, 54 casos de accesibilidad/sesión, 16 árboles nativos y tres verificaciones móviles adicionales aprobados. Jira ANA-26 sigue En curso; no se acredita conformidad integral WCAG ni SLA mensual. [CI y despliegue verificados](../evidencias/validacion-cierre-28nov.json).

| Requisito del encargo | Entrega / control | Condición de evidencia |
|---|---|---|
| Siete nombres exactos en docs/04 Cierre | Reportes 01–07 y validador documental | Archivos entregados; validación de existencia, marcadores y enlaces. |
| Reporte de estado y variación | Alcance, cronograma, costos, proyección, riesgos y causas | Narrativa técnica con limitaciones; ejecución financiera simulada. |
| EVM con tres columnas y tres EAC | Modelo JSON, CSV, horas y fórmulas verificables | Simulado; no libro contable ni horas reales. |
| Dashboards híbridos | RAG, líneas EVM, flujo acumulado, burbujas CSI y barras | Figuras rotuladas; tablas como alternativa textual accesible. |
| Radiadores | Burndown, burnup, mood, tablero Jira histórico y síntesis de retro | Burnup, burndown, Kanban y flujo acumulado reales del 27/11; mood simulado; retro reconstruida. |
| Reporte final y lecciones | Separación predictivo/adaptativo, riesgos y transición | Aprobación administrativa y reunión real no acreditadas. |
| Nomenclatura y versiones previas | Acta, presupuesto y stack V_1_1_0; backlog V_1_2_0 con Jira real | Versiones originales conservadas; sin aprobación histórica inventada. |
| Arquitectura, limpieza y .gitignore | Web/API/móvil separados; inspección de archivos rastreados y exclusiones | Fuente en repositorio; secretos y dependencias fuera de la entrega. |
| Demostración funcional y tiempo | Guía de 10 min de gestión y 10 min de demo; CI y pruebas | Guía preparada, no exposición ya efectuada. |
| Video MP4 | Excluido expresamente por el usuario | No entregado; no se declara cumplimiento de ese criterio del curso. |

## Fuentes

Consigna final HTML y material docente proporcionados por el usuario, revisados localmente el 27/11/2026. No se publican copias de los PDF docentes. Datos técnicos de referencia: workflows del commit be3e3ac, pruebas documentadas, monitoreo original y retrospectivas versionadas. No se convierten las simulaciones en registros reales.

## Regeneración y revisión

`python scripts/build_closure_figures.py` requiere matplotlib solo para autoría; `python scripts/build_closure_documents.py` y `python scripts/build_closure_addenda.py` usan biblioteca estándar. `python scripts/verify_closure.py` verifica integridad sin instalar dependencias. Los gráficos tienen PNG para Markdown y SVG para exportación.

[← Volver al README principal](../../../README.md)

[Conciliación real de Jira](Conciliacion%20real%20de%20Jira%2027nov.md) · [Registro de entrega y transición](Registro%20de%20entrega%20y%20transicion.md).

Para regenerar el paquete completo, ejecutar en orden: `build_closure_figures.py`, `build_closure_documents.py`, `build_closure_addenda.py` y finalmente `complete_closure_evidence.py`, todos en `scripts/`. El último paso incorpora el corte real de Jira conservado y evita sustituirlo por el escenario simulado. Después ejecutar `python scripts/verify_closure.py`.

El cierre final observado se incorpora automáticamente con `scripts/finalize_closure_documents.py` al terminar `complete_closure_evidence.py`. [Estado final de Jira](Estado%20final%20del%20cierre%20Jira.md): cuatro sprints cerrados; corte de calidad posterior: 122 Listo y ANA-26 En curso; SLA mensual no acreditado.
