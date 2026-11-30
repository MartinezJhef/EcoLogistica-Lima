"""Apply the verified 29 November release; preserve earlier dated evidence."""
from pathlib import Path
import json
import re

ROOT=Path(__file__).resolve().parents[1]
CLOSE=ROOT/'docs/04 Cierre'; EV=CLOSE/'evidencias'
release=json.loads((EV/'validacion-conexion-publicada-29nov.json').read_text(encoding='utf-8'))
browser=json.loads((EV/'playwright-ci-72-29nov.json').read_text(encoding='utf-8'))
public=json.loads((EV/'verificacion-publica-conexion-29nov.json').read_text(encoding='utf-8'))
assert release['required_successful'] and browser['passed']==72 and public['result']=='PASS'
sha=release['main'];assert sha==browser['commit']
for name in release['required_workflow_names']:
    assert any(r['name']==name and r['conclusion']=='success' for r in release['runs'])

def write(path,text):
    text='\n'.join(line.rstrip() for line in text.strip().splitlines())
    path.write_text(re.sub(r'\n{3,}','\n\n',text)+'\n',encoding='utf-8')

notice=('> **Actualización técnica, 29/11/2026.** Versión `'+sha[:7]+'` con CI, integración, Android, Green IT y despliegue aprobados; '
        '**248 pruebas unitarias web y 72 pruebas de navegador aprobadas**. Se corrigió la espera indefinida al acceder y se añadió pausa de las actualizaciones de Sostenibilidad. '
        'Los Sprints 1–4 siguen cerrados; ANA-26 conserva su revisión integral pendiente. El cron ya produjo ejecuciones reales, pero no acredita el SLA mensual ni respuestas siempre inferiores a 500 ms. '
        'Encuestas simuladas permitidas según el usuario; video fuera del encargo. [Resultados y límites](anexos/Validacion%20de%20conexion%2029nov.md).')
for path in CLOSE.glob('0*.md'):
    text=path.read_text(encoding='utf-8')
    text=re.sub(r'> \*\*(?:Actualización de cierre, 28/11/2026|Actualización técnica, 29/11/2026)\.\*\*.*?(?=\n\n)',lambda _:notice,text,flags=re.S)
    text=text.replace('236 pruebas web','248 pruebas web').replace('236 pruebas unitarias web','248 pruebas unitarias web').replace('236 web,','248 web,')
    text=text.replace('236 aprobadas;','248 aprobadas;').replace('54 casos de accesibilidad/sesión','60 casos de accesibilidad/sesión')
    text=text.replace('66 recorridos de navegador','72 recorridos de navegador')
    text=re.sub(r'Última versión funcional verificada: `[^`]+`, (?:27|28|29)/11/2026',f'Última versión funcional verificada: `{sha}`, 29/11/2026',text)
    text=text.replace('evidencias/validacion-cierre-28nov.json','evidencias/validacion-conexion-publicada-29nov.json')
    write(path,text)

path=ROOT/'README.md';text=path.read_text(encoding='utf-8');marker='### Evidencias actuales del cierre, '
text=text[:text.index(marker)]+'''### Evidencias actuales del cierre, 29/11/2026

[Lista de preparación de la entrega](docs/04%20Cierre/anexos/Lista%20de%20entrega%20final.md) · [Correcciones y verificación del 29 de noviembre](docs/04%20Cierre/anexos/Validacion%20de%20conexion%2029nov.md) · [Revisión de la rúbrica](docs/04%20Cierre/anexos/Revision%20de%20la%20rubrica%20final.md) · [Estado de Jira](docs/04%20Cierre/anexos/Estado%20final%20del%20cierre%20Jira.md).

**248 pruebas unitarias web y 72 pruebas de navegador aprobadas.** CI, integración web/API/PostGIS/Android, Green IT y despliegue verificados. Se conserva el formulario ante fallos de conexión y se permite pausar la actualización automática de Sostenibilidad. El monitor ya registra ejecuciones programadas reales y conserva sus fallos.

Los Sprints 1–4 están cerrados: diez historias, 67 SP y 99 subtareas terminadas. Jira conserva ANA-26 En curso hasta acreditar la revisión integral WCAG. El muestreo no acredita disponibilidad mensual ni respuesta universal inferior a 500 ms. Cinco encuestas SUS simuladas permitidas según confirmación del usuario, media 77,5; horas, costos y mood conservan su identificación simulada. El video lo prepara el equipo por separado. No se declaran aceptación humana ni cumplimiento global del 100 %.
'''
write(path,text)

for name in ['Estado final del cierre Jira.md','Registro de entrega y transicion.md','Matriz de entregables y evidencias.md','Revision de la rubrica final.md','Lista de entrega final.md']:
    path=CLOSE/'anexos'/name;text=path.read_text(encoding='utf-8')
    text=re.sub(r'\n> \*\*Actualización técnica del 29/11/2026\.\*\*[^\n]*\n','\n',text)
    note='\n> **Actualización técnica del 29/11/2026.** [248 pruebas unitarias, 72 casos de navegador, correcciones de acceso y pausa del panel; despliegue y monitor comprobados](Validacion%20de%20conexion%2029nov.md). Se conservan los cortes anteriores y sus límites.\n'
    lines=text.splitlines();index=next(i for i,line in enumerate(lines) if line.startswith('# '));lines.insert(index+1,note);text='\n'.join(lines)
    if name in ['Revision de la rubrica final.md','Lista de entrega final.md','Registro de entrega y transicion.md']:
        text=text.replace('236 pruebas unitarias web','248 pruebas unitarias web').replace('54 casos de accesibilidad/sesión','60 casos de accesibilidad/sesión')
        text=text.replace('66 pruebas de navegador','72 pruebas de navegador').replace('playwright-ci-66-28nov.json','playwright-ci-72-29nov.json')
        text=text.replace('CI del commit funcional d2e1683 aprobado',f'CI del commit funcional {sha[:7]} aprobado')
        text=text.replace('evidencias/validacion-cierre-28nov.json','evidencias/validacion-conexion-publicada-29nov.json')
    write(path,text)
print('Cierre técnico actualizado con la publicación verificada del 29/11; límites conservados.')
if (EV/'validacion-auditoria-final-29nov.json').exists():
    import runpy
    runpy.run_path(str(ROOT/'scripts/finalize_audit_29nov.py'), run_name='__main__')
