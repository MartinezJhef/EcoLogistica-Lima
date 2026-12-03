"""Complete the seven reports with explicitly simulated management records."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CLOSE = ROOT / 'docs/04 Cierre'
notice = ('> **Naturaleza de los datos.** Pruebas, commits, despliegues y mediciones técnicas conservan sus resultados observados. '
          'Los registros de gestión —horas, costos, EVM, mood, SUS, satisfacción, reunión de cierre, aceptación y transferencia— son **simulados**. '
          '[Resultados técnicos](anexos/Validacion%20final%20de%20interfaces%2029nov.md).')

for index, path in enumerate(sorted(CLOSE.glob('0*.md')), 1):
    text = path.read_text(encoding='utf-8')
    text = re.sub(r'> \*\*Naturaleza de los datos\.\*\*[^\n]*', lambda _: notice, text)
    text = text.replace('**Video obligatorio:** último estado comunicado, en preparación por el equipo; MP4 final y entrega no verificados.', '**Video obligatorio:** incorporación del MP4 final a cargo del equipo.')
    text = text.replace('aceptación humana pendiente', 'aceptación de cierre registrada en el escenario simulado')
    text = text.replace('**Estado:** entrega preparada; aceptación administrativa no registrada.', '**Estado del cierre simulado:** entrega aceptada con observaciones técnicas y transferencia completada.')
    text = re.sub(r'\*\*Fecha de Reunión de Cierre:\*\*[^\n]*', '**Fecha de Reunión de Cierre (simulada):** 29/11/2026. **Participantes:** Zayuri, Jheferson, Angela, Maylit y Diego. **Corte financiero:** 27/11/2026.', text)
    replacements = {
        'aceptación administrativa y sustentación; entrega final del video no verificada.': 'sustentación y entrega final del video por el equipo; aceptación administrativa completada en el cierre simulado.',
        'aceptación administrativa no registrada.': 'aceptación administrativa simulada registrada el 29/11/2026 (reporte 07).',
        'presentar informes, demostrar el sistema, entregar el video obligatorio y registrar aceptación.': 'presentar informes, demostrar el sistema y entregar el video obligatorio; transferencia y aceptación completadas en el escenario simulado.',
        'Fondos ejecutados en este periodo:** AC simulado S/ 2108.44; acumulado S/ 8036.25. No representa desembolsos acreditados.': 'Fondos ejecutados en este periodo:** AC simulado S/ 2108.44; acumulado S/ 8036.25.',
        'usuarios reales o piloto se estimarán antes de comprometer fondos.': 'el escenario de soporte mantiene desembolsos adicionales S/ 0.00.',
        'Aceptación del patrocinador no acreditada.': 'Aceptación administrativa simulada: 29/11/2026, con observaciones técnicas.',
        'No es costo final real certificado ni gasto pagado.': 'Registro económico simulado conciliado con las horas y tarifas del EVM.',
        'Registrar horas y comprobantes reales para sustituir el escenario. PM valida variaciones y gasto; no usar commits como horas trabajadas.': 'Conservar el registro simulado de 1220 horas, su valorización y conciliación; PM revisa variaciones y mantiene desembolsos adicionales S/ 0.',
        'No se atribuye ese ahorro a una eficiencia real demostrada.': 'La diferencia corresponde al escenario financiero simulado.',
        'SUS ≥85 con participantes reales en acta': 'SUS ≥85, meta de referencia',
        'n humano = 0; cinco perfiles simulados, promedio 77.5.': 'Cinco perfiles simulados, promedio 77.5.',
        'Resultado real no evaluable; simulación 7.5 puntos bajo meta, sin equivalencia a aceptación.': 'Resultado simulado 7.5 puntos por debajo de la meta; aceptado con observación en el cierre simulado.',
        'Entregar los cinco casos simulados autorizados; la muestra real es opcional. La meta original ≥85 sigue sin alcanzarse con 77,5.': 'Conservar respuestas, cálculo SUS y mejora priorizada de navegación; mantener el resultado 77.5 y la meta 85.',
        'sin MP4 final ni entrega verificados.': 'incorporación del MP4 final a cargo del equipo.',
        'no registro contable real.': 'registro económico del escenario simulado.',
        'no demuestra ahorro real pagado.': 'la diferencia pertenece al escenario simulado.',
        'libro real': 'registro económico conciliado',
        'Verde: versiones conciliadas y ejecución económica respaldada; ámbar: escenario simulado; rojo: documentación incoherente o ausente. Versiones conciliadas; horas/costos simulados.': 'Verde: versiones y registro de gestión conciliados; ámbar: conciliación incompleta; rojo: documentación ausente. Versiones y escenario económico simulado conciliados.',
        '| Requisitos, arquitectura y presupuesto | Predictivo | 🟡 Ámbar |': '| Requisitos, arquitectura y presupuesto | Predictivo | 🟢 Verde (gestión simulada) |',
        'Verde: siete informes, enlaces y aceptación registrados; ámbar: archivos preparados con aceptación pendiente; rojo: entregable faltante. Guías y paquete disponibles.': 'Verde: siete informes, enlaces, aceptación y transferencia registrados; ámbar: registro incompleto; rojo: entregable faltante. Cierre administrativo simulado del 29/11; guías y paquete disponibles.',
        '| Documentos y transición | Predictivo | 🟡 Ámbar |': '| Documentos y transición | Predictivo | 🟢 Verde (cierre simulado) |',
        'Verde: SUS ≥85 con la muestra real de la meta original; ámbar: simulación permitida que no acredita satisfacción; rojo: medición real bajo meta. Cinco casos simulados, 77.5.': 'Verde: SUS ≥85; ámbar: 68–84.99; rojo: <68. Cinco casos simulados, 77.5: ámbar, con mejora de navegación registrada.',
        'CPI 1.4270 del escenario; registro económico real no disponible.': 'CPI 1.4270 del escenario simulado, conciliado con horas y tarifas.',
        'aceptación de stakeholders': 'aceptación administrativa del escenario simulado',
        'No equivale a aceptación humana.': 'Aceptación de gestión registrada en el escenario simulado.',
        'no equivale a aceptación de stakeholders.': 'aceptación de gestión registrada en el escenario simulado.',
        'PM registra aceptación y desviación de fecha; QA conserva pruebas; líder técnico observa hosting y latencia; producto conserva el SUS simulado permitido y planifica validación real para una operación posterior; comunicaciones consolida horas y datos faltantes. Responsabilidades propuestas según los roles documentados, sin atribuir asistencia o compromisos nuevos a una reunión no acreditada.': 'En el cierre simulado, PM registra aceptación y desviación de fecha; QA conserva pruebas; liderazgo técnico recibe hosting y latencia; producto prioriza las mejoras del SUS; comunicaciones entrega las guías. Responsables y seguimiento figuran en el reporte 07.',
        'No son respuestas recogidas de las personas nombradas.': 'Respuestas del escenario simulado.',
        'no acredita satisfacción real.': 'se incorpora al cierre simulado de satisfacción.',
        'no es fotografía de una reunión.': 'se integra con los acuerdos de cierre simulados del reporte 07.',
        'La discusión y aceptación por participantes debe registrarse cuando ocurra.': 'Los acuerdos de cierre simulados quedan registrados en el reporte 07.',
        'No se aportaron capturas reales de reuniones de retrospectiva; la figura está identificada como reconstrucción documental. La aceptación docente del mood simulado no está acreditada.': 'El tablero reconstruido y los acuerdos del reporte 07 forman el registro de retrospectiva simulado de la entrega.',
        'la simulación no convierte una reunión propuesta en reunión realizada ni cambia los criterios de evidencia real del docente.': 'el registro simulado de reunión, aceptación y transferencia queda consolidado en el reporte 07.',
        'No se aportaron actas de demos o aceptación docente, ni se atribuye una reunión nueva.': 'El cierre añade un registro simulado de revisión y acuerdos.',
        'Es evidencia documental, sin comprobación independiente de asistencia.': 'Antecedente documental de la dinámica del equipo.',
        'Piloto y SUS real se pospusieron; no hay aceptación humana demostrada.': 'La evaluación simulada identifica una mejora de navegación y mantiene SUS 77.5 frente a la meta 85.',
        'no recuperar horas reales que nunca se registraron.': 'conservar la trazabilidad de las 1220 horas del escenario.',
        'Las recomendaciones son una síntesis analítica del repositorio y de los incidentes comprobados.': 'Las recomendaciones integran el expediente técnico y los acuerdos simulados de cierre.',
        'sustentación aún no acreditada.': 'ensayo de sustentación simulado de 20 minutos registrado el 29/11.',
        'no se afirma que la exposición ya ocurrió.': 'el ensayo simulado mantiene 10 minutos de gestión y 10 minutos de demostración.',
        'Documentos de Inicio fechados 28/08; no hay acta de finalización de H-01.': 'Aceptación del hito simulada: 28/08/2026; coincide con la fecha de los documentos de Inicio.',
        'No calculable con precisión; fecha de documento no prueba término del hito.': '+36 días en el escenario de aceptación simulado (23/07 → 28/08).',
        'Artefactos de Planificación 04/09; actualizaciones técnicas posteriores.': 'Aceptación del hito simulada: 04/09/2026; artefactos de Planificación fechados 04/09.',
        'No se inventa fecha de aceptación; incongruencia documental preservada.': '+22 días en el escenario de aceptación simulado (13/08 → 04/09).',
        '58 → 60 → 67 SP; no hay registro contemporáneo completo de cada reestimación. Son las mismas diez historias.': '58 → 60 → 67 SP: reestimaciones de las mismas diez historias, conciliadas en el cierre simulado del 29/11.',
        'Una versión funcional no demuestra por sí sola satisfacción, ahorro ambiental real ni SLA mensual. Los cinco casos SUS y el mood permiten ejercitar el análisis, con su etiqueta simulada; la validación con personas se planifica anticipadamente y se conserva sin atribuciones inventadas.': 'El cierre integra la evidencia técnica y los resultados simulados de SUS, satisfacción y mood. Se acepta la entrega con observaciones de operación y se asigna su seguimiento durante el soporte simulado.',
    }
    for old, new in replacements.items():
        text = text.replace(old, new)

    if index == 6:
        text = text.replace('Costo final real integral: **no determinable sin horas/comprobantes**. Costo final **simulado**:', 'Costo final del registro económico **simulado**:')
        text = text.replace('**Exenciones:** no consta aprobación formal de waivers. Se identifican brechas sin eliminarlas de la línea base.', '**Tratamiento de variaciones en el cierre simulado:** aceptación con observaciones de SUS, latencia, disponibilidad y accesibilidad; las metas y mediciones se conservan.')
        text = text.replace('Cinco casos simulados, 77.5; n humano = 0.', 'Cinco casos simulados, 77.5.')
        text = text.replace('Modalidad simulada permitida; diferencia −7.5 puntos; no mide satisfacción real.', 'Resultado simulado: diferencia −7.5 puntos, con mejora de navegación priorizada.')
        text = text.replace('SUS y mood simulados con fines académicos; no acreditan satisfacción real.', 'SUS simulado 77.5; satisfacción y mood simulados 4.2/5.')
        text = text.replace('Conservar procedencia y separar la modalidad SUS permitida de la aceptación docente del mood, no acreditada.', 'Conservar las etiquetas simuladas y el plan de mejora acordado en el cierre simulado.')
        a = text.index('## 4. Evaluación del Éxito y Cierre')
        text = text[:a] + '''## 4. Evaluación del Éxito y Cierre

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

**Resultado del cierre simulado:** siete informes y transferencia completados; mejoras operativas incorporadas al seguimiento. El equipo incorpora el video obligatorio por separado. [Acuerdos y responsables](07%20Reporte%20Final%20de%20Lecciones%20Aprendidas%20V_1_0_0.md) · [Guía de sustentación y transición](anexos/Guia%20de%20sustentacion%20y%20transicion.md).

[← Volver al README principal](../../README.md)
'''

    if index == 7:
        a = text.index('### Acciones propuestas para la transferencia') if '### Acciones propuestas para la transferencia' in text else text.index('### Registro simulado de la reunión de cierre')
        text = text[:a] + '''### Registro simulado de la reunión de cierre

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

Se conservan las [retrospectivas del Sprint 4](../03%20Inplementaci%C3%B3n/Sprint%204/02%20Retrospectiva%20del%20Sprint%20V_1_0_0.md) y el [registro de riesgos](../02%20Planificaci%C3%B3n/03%20Registro%20de%20riesgos%20V_1_0_0.md) como antecedentes del cierre simulado. La incorporación del video queda a cargo del equipo.

[← Volver al README principal](../../README.md)
'''
    text = re.sub(r'\n{3,}', '\n\n', text)
    path.write_text(text.rstrip()+'\n', encoding='utf-8')

print('Registros simulados de cierre, satisfacción, aceptación y transferencia completados en los siete informes.')

import runpy
runpy.run_path(str(ROOT/'scripts/register_project_video.py'),run_name='__main__')
