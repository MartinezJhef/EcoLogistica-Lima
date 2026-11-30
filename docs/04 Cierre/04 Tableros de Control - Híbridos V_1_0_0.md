[← Volver al README principal](../../README.md)

# Tableros de Control Híbridos (Hybrid Dashboards)

**Proyecto:** EcoLogística Lima · **Código:** PFA-ECOLIMA-2026 · **Versión:** 1.0.0
**Fecha de corte:** 27/11/2026 · **Última actualización técnica:** 29/11/2026 (versión `3cdcdf2`).
**Periodo reportado:** 31/10–27/11/2026 · **Corte anterior:** 30/10/2026.
**Video obligatorio:** último estado comunicado, en preparación por el equipo; MP4 final y entrega no verificados.

> **Naturaleza de los datos.** Pruebas, commits y despliegues son evidencia técnica real. Horas, costos, EVM, ánimo (mood) y cinco casos SUS son **resultados simulados**. La aceptación académica de encuestas simuladas fue comunicada el 28/11/2026; no consta autorización docente adicional para horas, costos o mood. No acreditan pagos, opiniones ni aprobación de interesados. [Resultados técnicos y límites](anexos/Validacion%20final%20de%20interfaces%2029nov.md).

**Frecuencia de actualización:** técnica por integración/despliegue; gestión al cierre de cada sprint. No es un tablero en tiempo real.

## 1. Justificación de Métricas (Principio Less is More)

PM y docente necesitan saber qué se entrega, cuánto se desvía y qué falta para aceptar. Desarrollo y QA necesitan defectos, flujo de revisión y resultados reproducibles. Se muestran cuatro familias: alcance/entrega, calendario/costo, calidad operativa y aceptación. No se incorporan métricas de vanidad ni se deduce productividad de commits.

Colores con redundancia textual: VERDE = evidencia técnica aprobada; ÁMBAR = condición/estimación; ROJO = evidencia real requerida ausente. Las tablas conservan valores, unidades y fuentes aunque la imagen se vea en escala de grises. Las figuras son PNG legibles y SVG vectoriales, sin depender de hover ni conexión.

## 2. Tabla Semáforo (RAG Chart) por Componente

Umbrales de lectura del tablero: verde = criterio acreditado; ámbar = condición o evidencia parcial; rojo = desviación observada o entrega obligatoria sin evidencia. No sustituyen aprobación del docente.

| Componente / Entregable | Enfoque | Estado | Observación / Umbral |
|---|---|---|---|
| Requisitos, arquitectura y presupuesto | Predictivo | 🟡 Ámbar | Verde: versiones conciliadas y ejecución económica respaldada; ámbar: escenario simulado; rojo: documentación incoherente o ausente. Versiones conciliadas; horas/costos simulados. |
| US-001–US-010 e integración | Adaptativo | 🟢 Verde técnico | Verde: diez historias trazadas y flujos automatizados aprobados; ámbar: evidencia parcial; rojo: fallo crítico. No equivale a aceptación humana. |
| Web, API, móvil y despliegue | Adaptativo | 🟢 Verde | Verde: CI y despliegue del mismo commit aprobados; ámbar: comprobación parcial; rojo: fallo. `3cdcdf2`, 29/11: 256 pruebas web, 113 backend locales, 81 de navegador y Android aprobados. |
| Cronograma macro | Predictivo | 🔴 Rojo | Verde: H-05 ≤05/11; ámbar: riesgo de demora aún sin incumplir; rojo: fecha superada. +21 días técnicos iniciales y +22 documentales. |
| Costo / EVM | Predictivo | 🟡 Ámbar | Verde: CPI 0.95–1.05 y costos respaldados; ámbar: escenario sin libro real; rojo: sobrecosto acreditado fuera de tolerancia. CPI simulado 1.4270, fuera de banda por costo menor modelado. |
| SUS | Híbrido | 🟡 Ámbar | Verde: SUS ≥85 con la muestra real de la meta original; ámbar: simulación permitida que no acredita satisfacción; rojo: medición real bajo meta. Cinco casos simulados, 77.5. |
| Disponibilidad | Híbrido | 🟡 Ámbar | Verde: ≥99.5% mensual acreditado; ámbar: muestreo insuficiente; rojo: incumplimiento mensual demostrado. Corte inicial 239/240 (99.58%); corte posterior API 123/128 (96.09%); no SLA mensual. |
| Latencia | Híbrido | 🔴 Rojo | Verde: todas las operaciones evaluadas <500 ms; ámbar: cobertura parcial sin excedencias; rojo: excedencia observada. Resumen máximo 500.91 ms y login sobre meta; salud API p95 1251.58 ms en el agregado posterior. |
| Documentos y transición | Predictivo | 🟡 Ámbar | Verde: siete informes, enlaces y aceptación registrados; ámbar: archivos preparados con aceptación pendiente; rojo: entregable faltante. Guías y paquete disponibles. |
| Video del proyecto | Predictivo | 🔴 Rojo (entrega no verificada) | Verde: MP4 de ~5 min en `docs/05 Video proyecto`, con ambos segmentos; ámbar: archivo existente en revisión; rojo: archivo final no verificado. Último estado comunicado: en preparación por el equipo. |

## 3. Gráficos de Desempeño Predictivo y Ágil

### 3.1 Tendencias de Variación y Valor Ganado (Líneas)

![Tendencia EVM](evidencias/evm-tendencia.png)

Interpretación: el EV simulado queda bajo PV hasta P3 y converge al cierre. La distancia EV–AC representa CV favorable del escenario; el retraso calendario se conserva aparte. Datos: [EVM CSV](evidencias/evm-simulado.csv).

### 3.2 Flujo Acumulado / Áreas Apiladas: evidencia final real

![Flujo acumulado de cierre](evidencias/jira-flujo-acumulado-cierre-final-27nov.jpg)

Filtro visible: 01/09/2026–27/11/2026. Unidad: recuento de actividades, no Story Points. El aumento final de Listo corresponde a la regularización de estados realizada el 27/11 y no permite reconstruir fechas históricas de desarrollo. Esta captura corresponde al corte previo: 119 Listo y cuatro Por hacer. El corte de calidad posterior tiene 122 Listo y ANA-26 En curso. Las diez historias suman 67 SP; sus 99 subtareas están terminadas. Se conservan el corte inicial y las curvas simuladas como antecedentes identificados.

El espacio de Jira se denomina **«Proyecto Ecologistica Huancayo»**; las capturas corresponden al proyecto ANA y sus historias ANA-* contrastadas con EcoLogística Lima. El motivo de esa denominación no está documentado; no se renombra ni se inventa una explicación.

### 3.3 Relación Costo-Cronograma (SPI vs. CPI con tamaño CSI)

![Burbujas SPI y CPI](evidencias/evm-burbujas.png)

CSI se define aquí como **Cost-Schedule Index = CPI × SPI**, no índice de satisfacción. El área de cada burbuja es proporcional a CSI. Trayectoria comprobada en el CSV: P1 (SPI 0.6000; CPI 0.9740), atraso y sobrecosto leve → P2 (0.6667; 1.1361), mejora del costo desde P2 → P3 (0.8333; 1.4509) → cierre (1.0000; 1.4270; CSI 1.4270). El SPI monetario final no refleja el retraso original de +21/+22 días. Todos los puntos son simulados.

### 3.4 Medidores de Estado / Gráficos de Barras

![Barras de avance](evidencias/avance-bac.png)

Interpretación: 100% de PV/EV del escenario y 70.08% del BAC valorizado como AC. Se prefieren barras a medidores circulares porque permiten comparar directamente los tres valores. Un 100% modelado no convierte la evaluación humana en completada.

## 4. Acciones activadas por el tablero

PM registra aceptación y desviación de fecha; QA conserva pruebas; líder técnico observa hosting y latencia; producto conserva el SUS simulado permitido y planifica validación real para una operación posterior; comunicaciones consolida horas y datos faltantes. Responsabilidades propuestas según los roles documentados, sin atribuir asistencia o compromisos nuevos a una reunión no acreditada.

---

[← Volver al README principal](../../README.md)
