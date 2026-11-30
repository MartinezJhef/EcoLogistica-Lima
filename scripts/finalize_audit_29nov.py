"""Apply the final verified accessibility release without replacing earlier cuts."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
CLOSE = ROOT / 'docs/04 Cierre'
EV = CLOSE / 'evidencias'
release = json.loads((EV / 'validacion-auditoria-final-29nov.json').read_text(encoding='utf-8'))
public = json.loads((EV / 'verificacion-publica-auditoria-29nov.json').read_text(encoding='utf-8'))
browser = json.loads((EV / 'playwright-ci-81-29nov.json').read_text(encoding='utf-8'))
audit = json.loads((EV / 'auditoria-final-interfaces-29nov.json').read_text(encoding='utf-8'))
sha = release['main']
assert audit['release_commit'] == sha
assert release['required_successful'] and public['result'] == 'PASS'
assert browser['commit'] == sha and browser['passed'] == 81 and browser['failed'] == 0
assert audit['unit_frontend']['passed'] == 256 and audit['unit_backend']['passed'] == 113
assert all(audit['text_layout'][mode]['stats']['unexpected'] == 0 for mode in ['resize', 'spacing'])

def write(path, text):
    text = '\n'.join(line.rstrip() for line in text.strip().splitlines())
    path.write_text(re.sub(r'\n{3,}', '\n\n', text) + '\n', encoding='utf-8')

notice = ('> **Actualización técnica final, 29/11/2026.** Versión `' + sha[:7] + '` publicada y verificada; '
          '**256 pruebas web, 113 pruebas backend locales y 81 pruebas de navegador aprobadas**. '
          'Además, 90 comprobaciones de texto ampliado/espaciado en tres navegadores. '
          'Se incorporaron lectura accesible del reporte histórico, extensión explícita de sesión y mapas operables con teclado. '
          'Se conservan los límites de conformidad integral WCAG, SLA mensual y respuesta universal inferior a 500 ms. '
          'Encuestas simuladas permitidas según el usuario; video excluido. '
          '[Resultados y uso](anexos/Validacion%20final%20de%20interfaces%2029nov.md).')
for path in CLOSE.glob('0*.md'):
    text = path.read_text(encoding='utf-8')
    text = re.sub(r'> \*\*Actualización técnica(?: final)?, 29/11/2026\.\*\*.*?(?=\n\n)', lambda _: notice, text, flags=re.S)
    text = text.replace('248 pruebas web', '256 pruebas web').replace('248 pruebas unitarias web', '256 pruebas unitarias web')
    text = text.replace('248 web,', '256 web,').replace('248 aprobadas;', '256 aprobadas;')
    text = text.replace('60 casos de accesibilidad/sesión', '69 casos de accesibilidad/sesión')
    text = text.replace('72 recorridos de navegador', '81 recorridos de navegador')
    text = text.replace('105 pruebas locales aprobadas', '113 pruebas locales aprobadas')
    text = text.replace('105 pruebas backend locales', '113 pruebas backend locales')
    text = text.replace('12 comprobaciones previas de texto en Chromium', '90 comprobaciones integrales de texto en tres navegadores')
    text = re.sub(r'Última versión funcional verificada: `[^`]+`, 29/11/2026', f'Última versión funcional verificada: `{sha}`, 29/11/2026', text)
    text = text.replace('evidencias/validacion-conexion-publicada-29nov.json', 'evidencias/validacion-auditoria-final-29nov.json')
    write(path, text)

readme = ROOT / 'README.md'
text = readme.read_text(encoding='utf-8')
marker = '### Evidencias actuales del cierre, '
text = text[:text.index(marker)] + f'''### Evidencias actuales del cierre, 29/11/2026

[Lista de entrega](docs/04%20Cierre/anexos/Lista%20de%20entrega%20final.md) · [Verificación final de interfaces y guía de uso](docs/04%20Cierre/anexos/Validacion%20final%20de%20interfaces%2029nov.md) · [Revisión de la rúbrica](docs/04%20Cierre/anexos/Revision%20de%20la%20rubrica%20final.md).

Versión funcional `{sha}`: **256 pruebas unitarias web, 113 backend locales y 81 recorridos de navegador aprobados**. Se añaden 90 comprobaciones de texto ampliado/espaciado. Lectura del reporte histórico mediante HTML estructurado, extensión de sesión vigente con una acción, selección de clientes con teclado y descripción textual de zonas del mapa. CI, PostGIS, Android y despliegue verificados.

Los Sprints 1–4 están cerrados: diez historias, 67 SP y 99 subtareas terminadas. ANA-26 conserva la revisión integral de conformidad pendiente; los resultados de pruebas se entregan con su alcance. No se acredita SLA mensual ni respuesta siempre inferior a 500 ms. Cinco encuestas SUS simuladas permitidas según el usuario, media 77,5. Horas, costos y mood identificados como simulados. El video está a cargo del equipo y queda excluido de esta entrega.
'''
write(readme, text)

for name in ['Estado final del cierre Jira.md', 'Registro de entrega y transicion.md', 'Matriz de entregables y evidencias.md', 'Revision de la rubrica final.md', 'Lista de entrega final.md']:
    path = CLOSE / 'anexos' / name
    text = path.read_text(encoding='utf-8')
    text = re.sub(r'\n> \*\*Actualización final de interfaces, 29/11/2026\.\*\*[^\n]*\n', '\n', text)
    # Current delivery indexes carry one current notice. Dated audit annexes and
    # their original evidence files remain untouched as the historical record.
    text = re.sub(r'\n> \*\*(?:Actualización técnica del 29/11/2026|Evidencia adicional del 28/11/2026)\.\*\*[^\n]*\n', '\n', text)
    note = '\n> **Actualización final de interfaces, 29/11/2026.** [256 pruebas web, 113 backend, 81 casos de navegador y 90 comprobaciones de texto; publicación verificada](Validacion%20final%20de%20interfaces%2029nov.md). Se conservan los resultados históricos y los límites de acreditación.\n'
    lines = text.splitlines()
    lines.insert(next(i for i, line in enumerate(lines) if line.startswith('# ')) + 1, note)
    text = '\n'.join(lines)
    if name in ['Revision de la rubrica final.md', 'Lista de entrega final.md', 'Registro de entrega y transicion.md']:
        text = text.replace('248 pruebas unitarias web', '256 pruebas unitarias web').replace('60 casos de accesibilidad/sesión', '69 casos de accesibilidad/sesión')
        text = text.replace('105 pruebas backend locales aprobadas', '113 pruebas backend locales aprobadas')
        text = text.replace('72 pruebas de navegador', '81 pruebas de navegador').replace('playwright-ci-72-29nov.json', 'playwright-ci-81-29nov.json')
        text = text.replace('evidencias/validacion-conexion-publicada-29nov.json', 'evidencias/validacion-auditoria-final-29nov.json')
    write(path, text)

for folder in ['03 Implementación', '03 Inplementación']:
    for name in ['03 Analisis PlayWrigth V_1_0_0.md', '04 Usabilidad V_1_0_0.md', '07 Validación final de producción V_1_0_0.md']:
        path = ROOT / 'docs' / folder / 'Sprint 4' / name
        if not path.exists():
            continue
        text = path.read_text(encoding='utf-8')
        text = re.sub(r'\n> \*\*Verificación final de interfaces, 29/11/2026\.\*\*[^\n]*\n', '\n', text)
        lines = text.splitlines()
        lines.insert(next(i for i, line in enumerate(lines) if line.startswith('# ')) + 1,
            '\n> **Verificación final de interfaces, 29/11/2026.** [Resultados actuales: 81 pruebas de navegador, 90 comprobaciones de texto, reportes accesibles, teclado y extensión de sesión](../../04%20Cierre/anexos/Validacion%20final%20de%20interfaces%2029nov.md). Los resultados SUS conservan su procedencia simulada y promedio original.\n')
        write(path, '\n'.join(lines))

print('Actualización final aplicada con evidencias de la versión publicada; límites conservados.')
import runpy
runpy.run_path(str(ROOT/'scripts/apply_closure_editorial_corrections.py'), run_name='__main__')
