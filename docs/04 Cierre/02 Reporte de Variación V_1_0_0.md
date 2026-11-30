[← Volver al README principal](../../README.md)

# Reporte de Variación (Variance Report)

**Proyecto:** EcoLogística Lima · **Código:** PFA-ECOLIMA-2026 · **Versión:** 1.0.0
**Fecha de corte:** 27/11/2026 · **Última actualización técnica:** 29/11/2026 (versión `3cdcdf2`).
**Periodo reportado:** 31/10–27/11/2026 · **Corte anterior:** 30/10/2026.
**Video obligatorio:** último estado comunicado, en preparación por el equipo; MP4 final y entrega no verificados.

> **Naturaleza de los datos.** Pruebas, commits y despliegues son evidencia técnica real. Horas, costos, EVM, ánimo (mood) y cinco casos SUS son **resultados simulados**. La aceptación académica de encuestas simuladas fue comunicada el 28/11/2026; no consta autorización docente adicional para horas, costos o mood. No acreditan pagos, opiniones ni aprobación de interesados. [Resultados técnicos y límites](anexos/Validacion%20final%20de%20interfaces%2029nov.md).

## 1. Variación de Cronograma

| Métrica / Aspecto | Detalle |
|---|---|
| Resultados Planificados | H-05 final: 05/11/2026; horizonte de 16 semanas y ocho sprints iniciales. |
| Resultados Reales | Estabilización inicial: 26/11; paquete documental: 27/11; actualizaciones técnicas: 29/11; cuatro incrementos registrados. Aceptación del patrocinador no acreditada. |
| Variación Obtenida | +21 días calendario técnicos y +22 días hasta corte documental. La duración de sprints no se infiere del número de commits. |
| Causa Raíz | Se integraron tarde flujos entre roles, servicios publicados y evidencias; también hubo correcciones de sesión, permisos y fechas operativas. |
| Respuesta Planificada | PM mantiene la línea base original; QA exige recorrido completo por incremento; líder técnico conserva regresión UTC/Lima y automatización de despliegue. |

La cadena de dependencia que realmente bloqueó la entrega fue configuración de datos y acceso → integración → despliegue → aceptación y evidencias. Es una secuencia crítica observada; no se presenta como una ruta CPM calculada sin red ni duraciones aprobadas. SPI monetario final = 1 porque PV y EV llegan al BAC; **no elimina los 21/22 días de demora**.

## 2. Variación de Costo

| Métrica / Aspecto | Detalle |
|---|---|
| Resultados Planificados | BAC académico S/ 11467.50; tope del acta S/ 12850.00. RR.HH. S/ 7875.00; herramientas S/ 375.00; cloud S/ 2175.00; contingencia S/ 1042.50. |
| Resultados Reales | AC del escenario simulado S/ 8036.25. No es costo final real certificado ni gasto pagado. Servicios desplegados autorizados solamente en planes gratuitos. |
| Variación Obtenida | CV = EV − AC = S/ 3431.25; RR.HH. modelados +S/ 161.25 (+2.05%); horas +20 (+1.67%). |
| Causa Raíz | Más esfuerzo modelado de integración y QA; ausencia de compras modeladas de cloud/licencias y contingencia. |
| Respuesta Planificada | Registrar horas y comprobantes reales para sustituir el escenario. PM valida variaciones y gasto; no usar commits como horas trabajadas. |

Conciliación del escenario: ahorro de herramientas/cloud S/ 2550.00 + reserva sin consumo S/ 1042.50 − mayor valorización de RR.HH. S/ 161.25 = **S/ 3431.25**. No se atribuye ese ahorro a una eficiencia real demostrada.

## 3. Variación de Calidad

| Métrica / Aspecto | Detalle |
|---|---|
| Resultados Planificados (Métricas/Criterios) | Cobertura ≥80%, SUS ≥85, respuestas <500 ms, disponibilidad mensual ≥99.5% y reducción ambiental -22% / hasta 25%. |
| Resultados Reales (Defectos/Pruebas) | CI `3cdcdf2`: 256 pruebas web y 81 de navegador aprobadas; backend 113 aprobadas y cuatro omitidas. Cobertura web: 81.14% de sentencias y 83.22% de líneas; backend: 86% reportado (2269/2648 sentencias, 85.69% sin redondeo entero). SUS simulado 77.5; cortes HTTP y estimaciones ambientales indicados abajo. |
| Variación Obtenida | SUS −7.5 puntos. Corte de resumen: 1/10 mediciones >500 ms y login sobre meta. Disponibilidad inicial: +0.08 puntos porcentuales muestrales; corte posterior API: 96.09% de muestras, −3.41 pp respecto de 99.5%, sin equivalencia a SLA mensual. Reducción física de CO₂ no medible. Cero fallos en la última batería aprobada; ANA-26 mantiene alcance pendiente. |
| Causa Raíz | Pruebas de frontera e integración incorporadas tarde; muestras operativas limitadas y ausencia de piloto físico. No se atribuye cada demora al hosting sin logs del proveedor. |
| Respuesta Planificada | Mantener regresiones y cobertura; medir por endpoint y conservar fallos; verificar criterios manuales WCAG y validar factores antes del piloto. |

Cobertura extraída del [CI aprobado de la versión `3cdcdf2`](https://github.com/MartinezJhef/EcoLogistica-Lima/actions/runs/46343659363), pasos Pytest y npm/coverage. Los porcentajes de CI se distinguen de la medición local (80.93% de sentencias web).

### Desglose por criterio

| Resultados planificados | Resultados comprobados | Variación / causa raíz | Respuesta y responsable |
|---|---|---|---|
| Flujos integrados sin fallos en la aceptación definida | 256 pruebas unitarias web y 81 recorridos de navegador aprobados; 113 pruebas backend locales, capacidad/PostGIS e integración en CI; Android compilado. | Defectos de límite de listado, cierre de pedido, administración y calendario detectados y corregidos. | QA conserva pruebas de regresión; líder técnico exige CI verde antes de desplegar. |
| Cobertura ≥80% | Web: 81.14% sentencias / 83.22% líneas; backend: 86% reportado por CI. No se confunde tasa de aprobación con cobertura. | Sentencias web: +1.14 pp sobre el umbral; backend: +5.69 pp antes del redondeo entero. | Mantener gate de cobertura. |
| SUS ≥85 con participantes reales en acta | n humano = 0; cinco perfiles simulados, promedio 77.5. | Resultado real no evaluable; simulación 7.5 puntos bajo meta, sin equivalencia a aceptación. | Entregar los cinco casos simulados autorizados; la muestra real es opcional. La meta original ≥85 sigue sin alcanzarse con 77,5. |
| Todas las respuestas <500 ms | Mediana de resumen 458.45 ms; 9/10 <500, máximo 500.91 ms; login supera meta. | Meta universal no acreditada; red, autenticación y plan gratuito influyen. | Perfilar y medir por endpoint en frío/caliente antes de contratar capacidad. |
| Disponibilidad ≥99.5% | 239/240 muestras en dos horas: 99.58%. | Cumplimiento muestral, no certificación mensual ni operación continua. | Soporte amplía monitoreo y registra interrupciones. |
| Reducción ambiental -22% / hasta 25% | Hay cálculo de CO₂ estimado y pruebas con parámetros simulados. | No existe piloto causal ni línea base de emisiones físicas verificadas. | PO valida factores y diseña comparación de rutas reales. |

### Control de cambios

La consolidación no rebaja metas ni declara exenciones aceptadas. Se conservan las versiones originales, acta/presupuesto/stack V_1_1_0 y backlog V_1_2_0 (58 → 60 → 67 SP), con fuentes e historial. El video es obligatorio; último estado comunicado: en preparación, sin MP4 final ni entrega verificados.

---

[← Volver al README principal](../../README.md)
