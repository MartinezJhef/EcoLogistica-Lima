[← Volver al README principal](../../README.md)

# 04. Tableros de Control Híbridos (Hybrid Dashboards)

---

## Información del documento

| Campo | Detalle |
| :--- | :--- |
| **Nombre del Proyecto** | EcoLogistica-Lima: Plataforma Web y Móvil para la Gestión y Optimización de Logística Verde Urbana |
| **Código del Proyecto** | PFA-ECOLIMA-2026 |
| **Frecuencia de actualización** | técnica por integración/despliegue; gestión al cierre de cada sprint |
| **Versión** | 1.0.0 |

---

## 1. Justificación de Métricas (Principio Less is More)

- **Necesidades de los interesados:** El Project Manager (PM) y el docente necesitan visualizar los entregables realizados, las desviaciones del cronograma y los aspectos pendientes para la aceptación del proyecto. Por otro lado, el equipo de desarrollo y QA requieren información sobre defectos, revisiones, integración y resultados de las pruebas para verificar la calidad técnica del producto.

- **Criterios de selección de KPIs:** Se seleccionaron indicadores relevantes agrupados en cuatro categorías: alcance y entrega, calendario y costo, calidad operativa y aceptación. Se priorizan métricas verificables, con valores, unidades y fuentes identificables, que permitan evaluar el avance y detectar desviaciones. Se excluyen métricas de vanidad y no se considera la cantidad de commits como una medida de productividad. Asimismo, se utiliza un sistema de semáforo: VERDE para evidencia técnica aprobada, ÁMBAR para condiciones o estimaciones y ROJO para evidencia real pendiente o ausente.

## 2. Tabla Semáforo (RAG Chart) por Componente

Umbrales de lectura del tablero: verde = criterio acreditado; ámbar = condición o evidencia parcial; rojo = desviación observada o entrega obligatoria sin evidencia. No sustituyen aprobación del docente.

| Componente / Entregable | Enfoque | Estado | Observación / Umbral |
|---|---|---|---|
| Requisitos, arquitectura y presupuesto | Predictivo | 🟢 Verde (gestión simulada) | Verde: versiones y registro de gestión conciliados; ámbar: conciliación incompleta; rojo: documentación ausente. Versiones y escenario económico simulado conciliados. |
| US-001–US-010 e integración | Adaptativo | 🟢 Verde técnico | Verde: diez historias trazadas y flujos automatizados aprobados; ámbar: evidencia parcial; rojo: fallo crítico. Aceptación de gestión registrada en el escenario simulado. |
| Web, API, móvil y despliegue | Adaptativo | 🟢 Verde | Verde: CI y despliegue del mismo commit aprobados; ámbar: comprobación parcial; rojo: fallo. `3cdcdf2`, 29/11: 256 pruebas web, 113 backend locales, 81 de navegador y Android aprobados. |
| Cronograma macro | Predictivo | 🔴 Rojo | Verde: H-05 ≤05/11; ámbar: riesgo de demora aún sin incumplir; rojo: fecha superada. +21 días técnicos iniciales y +22 documentales. |
| Costo / EVM | Predictivo | 🟡 Ámbar | Verde: CPI 0.95–1.05 y costos respaldados; ámbar: escenario sin registro económico conciliado; rojo: sobrecosto acreditado fuera de tolerancia. CPI simulado 1.4270, fuera de banda por costo menor modelado. |
| SUS | Híbrido | 🟡 Ámbar | Verde: SUS ≥85; ámbar: 68–84.99; rojo: <68. Cinco casos simulados, 77.5: ámbar, con mejora de navegación registrada. |
| Disponibilidad | Híbrido | 🟡 Ámbar | Verde: ≥99.5% mensual acreditado; ámbar: muestreo insuficiente; rojo: incumplimiento mensual demostrado. Corte inicial 239/240 (99.58%); corte posterior API 123/128 (96.09%); no SLA mensual. |
| Latencia | Híbrido | 🔴 Rojo | Verde: todas las operaciones evaluadas <500 ms; ámbar: cobertura parcial sin excedencias; rojo: excedencia observada. Resumen máximo 500.91 ms y login sobre meta; salud API p95 1251.58 ms en el agregado posterior. |
| Documentos y transición | Predictivo | 🟢 Verde (cierre simulado) | Verde: siete informes, enlaces, aceptación y transferencia registrados; ámbar: registro incompleto; rojo: entregable faltante. Cierre administrativo simulado del 29/11; guías y paquete disponibles. |
| Video del proyecto | Predictivo | 🟢 Verde (formato verificado) | MP4 de 4:59 en `docs/05 Video proyecto`, con elevator pitch y demostración funcional. Evaluación de contenido a cargo del docente. |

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


---

[← Volver al README principal](../../README.md)
