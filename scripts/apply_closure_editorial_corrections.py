"""Apply the seven-report editorial review; keep evidence and unknown facts intact."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CLOSE = ROOT / 'docs/04 Cierre'
paths = sorted(CLOSE.glob('0*.md'))
assert len(paths) == 7

def section(text, start, end, replacement):
    a = text.index(start)
    b = text.index(end, a)
    return text[:a] + replacement.strip() + '\n\n' + text[b:]

notice = ('> **Naturaleza de los datos.** Pruebas, commits y despliegues son evidencia técnica real. '
          'Horas, costos, EVM, ánimo (mood) y cinco casos SUS son **resultados simulados**. '
          'La aceptación académica de encuestas simuladas fue comunicada el 28/11/2026; no consta autorización docente adicional para horas, costos o mood. '
          'No acreditan pagos, opiniones ni aprobación de interesados. '
          '[Resultados técnicos y límites](anexos/Validacion%20final%20de%20interfaces%2029nov.md).')

for index, path in enumerate(paths, 1):
    text = path.read_text(encoding='utf-8')
    title = next(line for line in text.splitlines() if line.startswith('# '))
    body = text[text.index('## 1.'):]
    extra = {
        3: '**BAC:** S/ 11467.50 · **Estado general:** cierre financiero simulado; retraso calendario y aceptación humana pendiente. El EV de 100% solo corresponde al escenario presupuestado.\n\n',
        4: '**Frecuencia de actualización:** técnica por integración/despliegue; gestión al cierre de cada sprint. No es un tablero en tiempo real.\n\n',
        5: '**Marco ágil utilizado:** Scrum con gobierno predictivo.\n\n',
        6: '**Fecha de cierre documental:** 27/11/2026. **Estado:** entrega preparada; aceptación administrativa no registrada.\n\n',
        7: '**Fecha de Reunión de Cierre:** no registrada en el expediente; no hay fecha programada ni asistentes confirmados. **Fecha de consolidación:** 27/11/2026. Las recomendaciones son síntesis documental, no acuerdos de una reunión acreditada.\n\n',
    }.get(index, '')
    header = ('[← Volver al README principal](../../README.md)\n\n' + title + '\n\n'
              '**Proyecto:** EcoLogística Lima · **Código:** PFA-ECOLIMA-2026 · **Versión:** 1.0.0\n'
              '**Fecha de corte:** 27/11/2026 · **Última actualización técnica:** 29/11/2026 (versión `3cdcdf2`).\n'
              '**Periodo reportado:** 31/10–27/11/2026 · **Corte anterior:** 30/10/2026.\n'
              '**Video obligatorio:** último estado comunicado, en preparación por el equipo; MP4 final y entrega no verificados.\n\n'
              + notice + '\n\n' + extra)

    if index == 1:
        body = '''## 1. Información de Alcance

- **Logros completados:** diez historias, 67 SP y 99 subtareas terminadas; Sprints 1–4 cerrados. CI: 256 pruebas web y 81 de navegador; 113 backend locales aprobadas, Android e integración PostGIS verificados.
- **Cambios al alcance (adiciones, eliminaciones o modificaciones):** 58 SP (backlog V_1_0_0) → 60 SP (V_1_1_0, US-004: 3→5) → 67 SP (Jira/V_1_2_0: 10/13/29/15). Reestimación de las mismas diez historias; Flutter sustituye React Native.
- **Información de calidad (defectos o incidentes detectados):** corregidos listado limitado a 12 registros, bloqueo del último administrador, edición de pedidos cerrados y fecha UTC/Lima. ANA-26 conserva revisión integral pendiente.

## 2. Información de Cronograma

- **Actividades/Hitos planificados pero no completados:** aceptación administrativa y sustentación; entrega final del video no verificada.
- **Causa raíz de las desviaciones:** integración tardía de roles, hosting y evidencias; estabilización inicial 26/11, documentos 27/11 y mejoras técnicas 29/11.
- **Impacto en próximos hitos o en la ruta crítica:** H-05 (05/11) se desplazó a 26/11 (+21 días técnicos) y 27/11 (+22 documentales). La sustentación continúa como último hito, sin holgura aprobada documentada.
- **Acciones correctivas o preventivas planificadas:** conservar la línea base; QA exige CI y recorrido completo; PM coordina aceptación y ensayo de 10 min de gestión + 10 min de demostración.

## 3. Información de Costos

- **Fondos ejecutados en este periodo:** AC simulado S/ 2108.44; acumulado S/ 8036.25. No representa desembolsos acreditados.
- **Causa raíz de la variación (mano de obra, materiales o estimaciones):** 1220 h modeladas frente a 1200 (+20 h); herramientas/cloud gratuitos en el escenario.
- **Impacto en el presupuesto general o reserva de contingencia:** BAC S/ 11467.50; CV favorable simulado S/ 3431.25; reserva sin consumo simulado.
- **Acciones correctivas o preventivas planificadas:** separar horas valorizadas de caja; registrar comprobantes; mantener gasto autorizado S/ 0.

## 4. Proyección (Look Ahead)

- **Logros/Entregables planificados para el próximo periodo:** presentar informes, demostrar el sistema, entregar el video obligatorio y registrar aceptación.
- **Costos planificados para el próximo periodo:** ETC del escenario = S/ 0.00; usuarios reales o piloto se estimarán antes de comprometer fondos.

## 5. Riesgos, Incidentes y Comentarios

- **Nuevos riesgos identificados:** hosting gratuito, factores ambientales simulados y revisión integral WCAG (ANA-26).
- **Nuevos incidentes (Issues) surgidos:** corte original: 1/240 muestras no disponible y login >500 ms; cuatro defectos corregidos. El monitoreo posterior conserva cinco fallos de API, sin acreditar SLA mensual.
- **Comentarios relevantes:** SUS simulado 77.5 frente a meta ≥85; aceptación administrativa no registrada. [Métricas, fuentes y límites](06%20Reporte%20Final%20del%20Proyecto%20V_1_0_0.md); [backlog conciliado V_1_2_0](../02%20Planificaci%C3%B3n/01%20Transformando%20a%20%C3%A1gil%20V_1_2_0.md).

[← Volver al README principal](../../README.md)
'''

    if index == 2:
        body = body.replace('Última corrección técnica: 26/11; paquete documental: 27/11;', 'Estabilización inicial: 26/11; paquete documental: 27/11; actualizaciones técnicas: 29/11;')
        marker = '## 3. Variación de Calidad\n\n'
        if '### Desglose por criterio' not in body:
            a = body.index(marker) + len(marker)
            body = body[:a] + '''| Métrica / Aspecto | Detalle |
|---|---|
| Resultados Planificados (Métricas/Criterios) | Cobertura ≥80%, SUS ≥85, respuestas <500 ms, disponibilidad mensual ≥99.5% y reducción ambiental -22% / hasta 25%. |
| Resultados Reales (Defectos/Pruebas) | CI `3cdcdf2`: 256 pruebas web y 81 de navegador aprobadas; backend 113 aprobadas y cuatro omitidas. Cobertura web: 81.14% de sentencias y 83.22% de líneas; backend: 86% reportado (2269/2648 sentencias, 85.69% sin redondeo entero). SUS simulado 77.5; cortes HTTP y estimaciones ambientales indicados abajo. |
| Variación Obtenida | SUS −7.5 puntos. Corte de resumen: 1/10 mediciones >500 ms y login sobre meta. Disponibilidad inicial: +0.08 puntos porcentuales muestrales; corte posterior API: 96.09% de muestras, −3.41 pp respecto de 99.5%, sin equivalencia a SLA mensual. Reducción física de CO₂ no medible. Cero fallos en la última batería aprobada; ANA-26 mantiene alcance pendiente. |
| Causa Raíz | Pruebas de frontera e integración incorporadas tarde; muestras operativas limitadas y ausencia de piloto físico. No se atribuye cada demora al hosting sin logs del proveedor. |
| Respuesta Planificada | Mantener regresiones y cobertura; medir por endpoint y conservar fallos; verificar criterios manuales WCAG y validar factores antes del piloto. |

Cobertura extraída del [CI aprobado de la versión `3cdcdf2`](https://github.com/MartinezJhef/EcoLogistica-Lima/actions/runs/46343659363), pasos Pytest y npm/coverage. Los porcentajes de CI se distinguen de la medición local (80.93% de sentencias web).

### Desglose por criterio

''' + body[a:]
        body = body.replace('Workflows ejecutan umbral ≥80%; resultados aprobados. No se confunde tasa de éxito de pruebas con cobertura.', 'Web: 81.14% sentencias / 83.22% líneas; backend: 86% reportado por CI. No se confunde tasa de aprobación con cobertura.')
        body = body.replace('Cumplimiento de umbral del workflow; no se inventa porcentaje exacto distinto.', 'Sentencias web: +1.14 pp sobre el umbral; backend: +5.69 pp antes del redondeo entero.')
        body = body.replace('Se conservan las versiones originales y se crean acta, presupuesto, backlog y stack V_1_1_0, con fuentes, cambios y limitaciones. El retiro del video aplica al trabajo solicitado, no cambia la rúbrica del curso.', 'Se conservan las versiones originales, acta/presupuesto/stack V_1_1_0 y backlog V_1_2_0 (58 → 60 → 67 SP), con fuentes e historial. El video es obligatorio; último estado comunicado: en preparación, sin MP4 final ni entrega verificados.')

    if index == 3:
        marker = '### Base reproducible y criterio de reconocimiento'
        if '**Interpretación del periodo actual:**' not in body:
            body = body.replace(marker, '**Interpretación del periodo actual:** SPI 2.5000: el periodo ganó S/ 2866.87 frente a S/ 1146.75 planificados al recuperar el atraso anterior (EV 75% frente a PV 90%); no significa que el equipo trabajara 2.5 veces más rápido. CPI 1.3597: ese valor ganado costó S/ 2108.44 simulados.\n\n' + marker)
        body = section(body, '## 3. Análisis de Desviaciones', '## 4. Estimaciones a la Conclusión (EAC)', '''## 3. Análisis de Desviaciones

- **Causa raíz de la variación del cronograma:** integración y evidencias tardías; el corte anterior tenía EV 75% frente a PV 90%, SPI 0.8333 y SV S/ -1720.12.
- **Impacto en el cronograma:** al cierre SPI = 1 al completarse el valor presupuestado, pero persisten +21 días hasta estabilización inicial y +22 hasta el corte documental respecto al 05/11. No se modifica la línea base.
- **Causa raíz de la variación del costo:** el escenario usa más horas de integración/QA y conserva herramientas/cloud gratuitos y reserva sin consumo; no demuestra ahorro real pagado.
- **Impacto en el presupuesto:** CV favorable simulado S/ 3431.25; CPI 1.4270, **por encima** de la banda 0.95–1.05 (costo menor al previsto). La variación se explica por su composición, sin declararla dentro de tolerancia.
''')
        body = body.replace('## 4. Estimaciones a la Conclusión (EAC)\n\n', '## 4. Estimaciones a la Conclusión (EAC)\n\nLos EAC se calculan sobre los valores acumulados, no sobre los importes del periodo.\n\n', 1) if 'Los EAC se calculan sobre los valores acumulados' not in body else body

    if index == 4:
        body = section(body, '## 2. Tabla Semáforo', '## 3. Gráficos', '''## 2. Tabla Semáforo (RAG Chart) por Componente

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
''')
        note = 'El espacio de Jira se denomina **«Proyecto Ecologistica Huancayo»**; las capturas corresponden al proyecto ANA y sus historias ANA-* contrastadas con EcoLogística Lima. El motivo de esa denominación no está documentado; no se renombra ni se inventa una explicación.'
        if note not in body:
            body = body.replace('### 3.3 Relación Costo-Cronograma', note + '\n\n### 3.3 Relación Costo-Cronograma')
        old = 'El punto final (1.0000; 1.4270) conserva una advertencia: el SPI monetario no representa cumplimiento de la fecha original. Todos los puntos son simulados.'
        body = body.replace(old, 'Trayectoria comprobada en el CSV: P1 (SPI 0.6000; CPI 0.9740), atraso y sobrecosto leve → P2 (0.6667; 1.1361), mejora del costo desde P2 → P3 (0.8333; 1.4509) → cierre (1.0000; 1.4270; CSI 1.4270). El SPI monetario final no refleja el retraso original de +21/+22 días. Todos los puntos son simulados.')
        body = body.replace('producto coordina SUS real;', 'producto conserva el SUS simulado permitido y planifica validación real para una operación posterior;')

    if index == 5:
        marker = '## 2. Burnup Chart'
        if '**Velocidad y tasa de finalización:**' not in body:
            body = body.replace(marker, '**Velocidad y tasa de finalización:** 10/13/29/15 SP por sprint, media descriptiva 16.75 SP; Sprint 3 concentró 29/67 = 43.28% del alcance. No es una velocidad predictiva comparable entre iteraciones de distinta duración. En Sprint 4 el trabajo restante permaneció en 15 SP del 11/11 al 27/11 y cayó a cero ese día: se actualizaron estados en lote, por lo que no se puede reconstruir una tasa diaria de desarrollo.\n\n' + marker)
        if '**Cambio de alcance global:**' not in body:
            body = body.replace('## 3. Kanban', '**Cambio de alcance global:** 58 SP (V_1_0_0) → 60 SP (V_1_1_0) → 67 SP (V_1_2_0/Jira). Es una reestimación de las mismas diez historias, sin funcionalidad nueva por ese cambio; los 15 SP del Sprint 4 no aumentaron durante su burndown.\n\n## 3. Kanban')
        if '**Cuello de botella documentado:**' not in body:
            body = body.replace('![Tablero regularizado', '''![Kanban antes de la regularización](evidencias/jira-kanban-27nov.jpg)

**Cuello de botella documentado:** en el corte inicial del 27/11, US-008/ANA-13 y US-009/ANA-14 (épica EP-07, analítica/reportes) estaban En curso con 0/11 y 0/10 subtareas terminadas y sin responsable visible; In Review tenía cero historias. La acumulación de seguimiento y validación en analítica/reportes al final del último sprint impedía demostrar el avance. No prueba ausencia de código: la respuesta fue contrastar implementación, registrar evidencias y regularizar estados. La captura posterior en Listo documenta la resolución administrativa del atasco, no un flujo diario reconstruido.

![Tablero regularizado''')
        body = body.replace('Mood Chart del equipo: resultados simulados autorizados', 'Mood Chart del equipo: resultados simulados')
        body = body.replace('../03%20Implementaci%C3%B3n/Sprint%204/02%20Retrospectiva', '../03%20Inplementaci%C3%B3n/Sprint%204/02%20Retrospectiva')
        if '**Fuente vigente de Sprint 4:**' not in body:
            body = body.replace('## 6. Trazabilidad', '**Fuente vigente de Sprint 4:** se enlaza `docs/03 Inplementación/Sprint 4`, la ruta de entrega indicada en el README. La copia en `03 Implementación` se conserva como antecedente y difiere en contenido; no se mezclan sus conclusiones. No se aportaron capturas reales de reuniones de retrospectiva; la figura está identificada como reconstrucción documental. La aceptación docente del mood simulado no está acreditada.\n\n## 6. Trazabilidad')
        body = body.replace('Mood, horas y costos mantienen su condición simulada autorizada;', 'Mood, horas y costos mantienen su condición simulada;')

    if index == 6:
        start = body.index('| Criterio / evidencia |')
        end = body.index('**Exenciones:**', start) if '**Exenciones:**' in body[start:] else body.index('**Tratamiento de variaciones en el cierre simulado:**', start)
        body = body[:start] + '''| Criterio / evidencia | Criterio planificado | Resultado al corte | Conclusión |
|---|---|---|---|
| Pruebas web | Cobertura ≥80%; flujos definidos sin fallos | CI: 256 aprobadas; cobertura 81.14% sentencias / 83.22% líneas. 69 casos de accesibilidad/sesión, 16 árboles nativos y 90 comprobaciones de texto. | Verificación aprobada en el alcance probado; no certifica conformidad integral WCAG. |
| Backend/PostGIS | Cobertura ≥80%; planificación y replanificación con integridad | CI reporta 86% (2269/2648 = 85.69%); 113 locales aprobadas y cuatro omitidas. Capacidad e integración PostGIS verificadas aparte. | Se distinguen omisiones locales de las pruebas ejecutadas sobre PostGIS. |
| Aceptación automatizada | Cuatro roles, tres navegadores, permisos respetados | 81/81 casos de navegador aprobados, incluidos doce de roles con API/PostGIS. | No es aceptación humana. |
| Android | Análisis, pruebas y compilación correctos | Workflow aprobado, APK compilado. | No acredita piloto de campo. |
| Sitio publicado | Operación integrada y descargas protegidas | Veinte comprobaciones autenticadas del 26/11; recursos públicos y salud HTTP 200 verificados el 29/11. | Evidencia puntual, sin atribuir continuidad mensual. |
| SUS | ≥85; muestra real en meta original | Cinco casos simulados, 77.5; n humano = 0. | Modalidad simulada permitida; diferencia −7.5 puntos; no mide satisfacción real. |
| Rendimiento | Todas las respuestas <500 ms; meta adicional de 350 ms donde aplique | Resumen: mediana 458.45 ms, máximo 500.91; login sobre 500 ms. Salud API posterior: p95 1251.58 ms con todos los intentos. | Meta universal no acreditada; los endpoints y ventanas se distinguen. |
| Disponibilidad | ≥99.5% mensual | Inicial: 239/240, 99.58%; agregado posterior API: 123/128, 96.09%, cobertura horaria 1.57%. | Ninguna ventana equivale a SLA mensual. |
| Impacto ambiental | −22% CO₂; hasta 25% según objetivo de planificación | CO₂/costos estimados con factores simulados e instantáneas históricas. | No hay piloto causal ni reducción física medida. |

''' + body[end:]
        body = body.replace('El video se excluye por instrucción del usuario en este encargo y permanece como requisito de evaluación externo.', 'El video es requisito obligatorio de evaluación; último estado comunicado: en preparación. No se verificó el MP4 final ni su entrega.')
        body = body.replace('Evidencia tardía de integración; no se usa como fecha individual de cada historia.', '+62 días hasta la evidencia de integración (17/09 → 18/11); el desarrollo pudo ser anterior y no se infiere la fecha individual de cada historia.')
        body = body.replace('PR #12/#13 integrados', '[PR #12](https://github.com/MartinezJhef/EcoLogistica-Lima/pull/12) / [PR #13](https://github.com/MartinezJhef/EcoLogistica-Lima/pull/13) integrados')
        body = body.replace('Presupuesto modelado de planificación: S/ 11467.50, techo del acta S/ 12850.00.', 'BAC de planificación: S/ 11467.50; techo del acta: S/ 12850.00; **tolerancia CPI: 0.95–1.05**.')
        body = body.replace('CPI 1.4270; 1220 h', 'CPI 1.4270, por encima de la banda de tolerancia (costo simulado menor al previsto); 1220 h')
        body = body.replace('| RSK-04 / encuestas y ánimo | Encuestas simuladas permitidas | Cinco casos SUS simulados entregados; mood sin medición humana. | Encuestas aceptadas según confirmación del usuario; conservar la etiqueta simulada. La aceptación del mood mantiene su condición propia. |', '| RSK-04 / encuestas y ánimo | Riesgo de validez de la evidencia | SUS y mood simulados con fines académicos; no acreditan satisfacción real. | Conservar procedencia y separar la modalidad SUS permitida de la aceptación docente del mood, no acreditada. |')
        if '| IMP-001 /' not in body:
            # Quote the historical wording exactly; do not turn a proposed record
            # from Sprint 2 into a confirmed incident or completed meeting.
            p1 = ROOT/'docs/03 Implementación/Sprint 1/02 Registro de Impedimentos V_1_0_0.md'
            p2 = ROOT/'docs/03 Implementación/Sprint 2/02 Registro de Impedimentos V_1_3_0.md'
            def row(path, key):
                line = next(line for line in path.read_text(encoding='utf-8').splitlines() if line.startswith('|') and key in line)
                return [part.strip() for part in line.strip('|').split('|')]
            one, two = row(p1, 'IMP-001'), row(p2, 'IMP-011')
            rows = ('| IMP-001 / '+one[2]+' | Impedimento, Sprint 1 | Bloqueo consignado en el registro histórico; no se atribuye una nueva incidencia al cierre. | '+one[-1]+' [Registro fuente](../03%20Implementaci%C3%B3n/Sprint%201/02%20Registro%20de%20Impedimentos%20V_1_0_0.md). |\n'
                    '| IMP-011 / '+two[2]+' | Impedimento propuesto, Sprint 2 | El documento fuente lo presenta como propuesta; no acredita que ocurriera ni su resolución efectiva. | '+two[-1]+' [Registro fuente V_1_3_0](../03%20Implementaci%C3%B3n/Sprint%202/02%20Registro%20de%20Impedimentos%20V_1_3_0.md). |\n')
            pos = body.index('## 4. Evaluación del Éxito y Cierre')
            body = body[:pos].rstrip() + '\n' + rows + '\nLos dos registros anteriores conservan su redacción fuente. En particular, el estado «Cerrado» del registro propuesto de Sprint 2 no se convierte en prueba de ocurrencia o resolución.\n\n' + body[pos:]
        body = body.replace('El equipo debe registrar una sesión real y las observaciones recibidas.', 'No se aportaron mediciones reales adicionales (n, fecha o resultado); se conserva únicamente el resultado simulado y su limitación.')
        if '[Cobertura de CI y desglose de variaciones]' not in body:
            body = body.replace('### 2.3 Cronograma', '[Cobertura de CI y desglose de variaciones](02%20Reporte%20de%20Variaci%C3%B3n%20V_1_0_0.md) · [Agregado posterior del monitoreo, con fallos](evidencias/resumen-disponibilidad-real-29nov.json).\n\n### 2.3 Cronograma')

    if index == 7:
        body = body.replace('Reparto de áreas y pruebas compartidas.', 'Reparto de áreas y pruebas compartidas; la retrospectiva de Sprint 1 registra diarias de 15 minutos y coordinación PO–equipo técnico. Es evidencia documental, sin comprobación independiente de asistencia.')
        body = body.replace('SP y agrupaciones difieren entre Jira y documentos; 58/60 SP.', '58 → 60 → 67 SP; no hay registro contemporáneo completo de cada reestimación. Son las mismas diez historias.')
        body = body.replace('No hay velocidad comparable con iteraciones desiguales ni historial suficiente.', 'Duración subestimada: +21 días hasta estabilización inicial; +20 h de integración/QA en el escenario simulado. Los 10/13/29/15 SP no son velocidad comparable por duración desigual.')
        body = body.replace('Usar rangos y capacidad observada; no convertir SP/commits en horas. Reestimar tras integrar datos, roles y despliegue.', 'Estimar duración y costos por rangos y capacidad observada; reservar margen de integración en el último sprint y reestimar su costo. No convertir SP/commits en horas ni tratar las +20 h simuladas como registro real.')
        body = body.replace('ensayar después de 19:00 Lima para detectar UTC al día siguiente.', 'ensayar desde las 19:00 Lima, cuando UTC ya está en el día siguiente (Lima = UTC−5), para detectar errores de fecha operativa.')
        body = body.replace('Documentar límites y distinguir mediciones de simulaciones.', 'La retrospectiva de Sprint 1 registra coordinación entre PO y equipo técnico y relación con operaciones; se conserva como antecedente documental. No se aportaron actas de demos o aceptación docente, ni se atribuye una reunión nueva.')
        if '### Antecedentes de las retrospectivas de Sprints 1–3' not in body:
            body = body.replace('### Acciones propuestas para la transferencia', '''### Antecedentes de las retrospectivas de Sprints 1–3

- **Sprint 1:** la [retrospectiva V_1_0_0](../03%20Implementaci%C3%B3n/Sprint%201/04%20Retrospectiva%20del%20Sprint%20V_1_0_0.md) destaca PostGIS/Pydantic y entornos Docker; propone contratos API tempranos y distribuir conocimiento de infraestructura. Sus descripciones de ceremonias se citan como registro documental.
- **Sprint 2:** la [retrospectiva provisional V_1_2_0](../03%20Implementaci%C3%B3n/Sprint%202/04%20Retrospectiva%20del%20Sprint%20V_1_2_0.md) identifica historias Listo con 18 subtareas pendientes y discrepancias de SP; recomienda vincular evidencia y estados. No acredita una reunión ni acuerdos aprobados.
- **Sprint 3:** la [retrospectiva V_1_0_0](../03%20Implementaci%C3%B3n/Sprint%203/02%20Retrospectiva%20del%20Sprint%20V_1_0_0.md) recoge restricciones del optimizador, mapas y reoptimización; propone pruebas de integración después de cada cambio y coordinación backend/frontend.

Estas fuentes se integran con la retrospectiva de Sprint 4 sin convertir propuestas o documentos retrospectivos en constancias de reuniones realizadas.

### Acciones propuestas para la transferencia''')
        body = body.replace('../03%20Implementaci%C3%B3n/Sprint%204/02%20Retrospectiva', '../03%20Inplementaci%C3%B3n/Sprint%204/02%20Retrospectiva')

    result = header + body
    result = re.sub(r'\n{3,}', '\n\n', result)
    path.write_text(result.rstrip()+'\n', encoding='utf-8')

print('Corregidos siete informes: plantillas, avisos, puntos, umbrales, evidencia y datos no registrados.')
import runpy
runpy.run_path(str(ROOT/'scripts/complete_closure_simulated_records.py'), run_name='__main__')
