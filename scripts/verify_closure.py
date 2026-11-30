"""Validate the closure deliverables, arithmetic, provenance labels and links.

Standard library only. Run from any directory: python scripts/verify_closure.py
"""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
from urllib.parse import unquote, urlsplit
import csv
import json
import re
import subprocess

ROOT=Path(__file__).resolve().parents[1]
CLOSE=ROOT/'docs/04 Cierre'
NAMES=['01 Reporte de Estado V_1_0_0.md','02 Reporte de Variación V_1_0_0.md',
       '03 Reporte de Análisis de Valor Ganado - EVM V_1_0_0.md',
       '04 Tableros de Control - Híbridos V_1_0_0.md','05 Radiadores de Información V_1_0_0.md',
       '06 Reporte Final del Proyecto V_1_0_0.md','07 Reporte Final de Lecciones Aprendidas V_1_0_0.md']
D=Decimal
def cents(x):return x.quantize(D('.01'),rounding=ROUND_HALF_UP)
errors=[]
def check(condition,message):
    if not condition:errors.append(message)

readme=(ROOT/'README.md').read_text(encoding='utf-8')
check(sorted(p.name for p in CLOSE.glob('0*.md'))==sorted(NAMES),'Los siete nombres exactos no coinciden')
readme_links=0
for target in re.findall(r'!?\[[^\]]*\]\(([^\n)]+)\)',readme):
    if target.startswith(('#','http://','https://','mailto:')):continue
    resolved=(ROOT/unquote(urlsplit(target.strip('<>')).path)).resolve()
    check(resolved.is_relative_to(ROOT) and resolved.exists(),f'Enlace roto en README: {target}')
    readme_links+=1
links=0
files=[CLOSE/name for name in NAMES]+list((CLOSE/'anexos').glob('*.md'))
files+=list((ROOT/'docs/01 Inicio').glob('*V_1_1_0.md'))+list((ROOT/'docs/02 Planificación').glob('*V_1_1_0.md'))
files+=list((ROOT/'docs/02 Planificación').glob('*V_1_2_0.md'))
for file in files:
    check(file.is_file(),f'Falta {file.name}')
    if not file.is_file():continue
    content=file.read_text(encoding='utf-8')
    check(not re.search(r'\[\s*\?\s*\]|\bTODO\b|\bTBD\b',content),f'Marcadores sin resolver: {file.name}')
    check('README.md)' in content,f'Falta retorno al README: {file.name}')
    if file.parent==CLOSE:
        check('simulad' in content.lower(),f'Falta procedencia simulada: {file.name}')
        expected='docs/04 Cierre/'+file.name
        check(expected in unquote(readme),f'No hay enlace directo en README: {file.name}')
    for target in re.findall(r'!?\[[^\]]*\]\(([^\n)]+)\)',content):
        target=target.strip().strip('<>')
        if target.startswith(('#','http://','https://','mailto:')):continue
        decoded=unquote(urlsplit(target).path)
        resolved=(file.parent/decoded).resolve()
        check(resolved.is_relative_to(ROOT) and resolved.exists(),f'Enlace roto: {file.relative_to(ROOT)} -> {target}')
        links+=1

model=json.loads((CLOSE/'evidencias/escenario-cierre-simulado.json').read_text(encoding='utf-8'))
check(model['tipo']=='SIMULADO','La simulación no está declarada')
bac=D(model['BAC']);check(bac==D('11467.50'),'BAC inconsistente con planificación')
check(bac==D('3058')*D('3.75'),'Conversión presupuestaria incorrecta')
check(sum(p['horas_simuladas'] for p in model['personas'])==1220,'Horas incorrectas')
check(sum(D(p['costo_simulado']) for p in model['personas'])==D('8036.25'),'Costo de personas inconsistente')
check(sum(D(x) for x in model['periodos_AC'])==D('8036.25'),'Costos de periodos no concilian')
evm=(CLOSE/NAMES[2]).read_text(encoding='utf-8')
for i,row in enumerate(model['cortes']):
    pv,ev,ac=(D(row[k]) for k in ['PV','EV','AC'])
    check(D(row['SV'])==ev-pv and D(row['CV'])==ev-ac,f'Variación errónea corte {i}')
    check(abs(D(row['SPI'])-ev/pv)<D('1e-20'),f'SPI erróneo corte {i}')
    check(abs(D(row['CPI'])-ev/ac)<D('1e-20'),f'CPI erróneo corte {i}')
    cost=sum(D(p['tarifa_PEN_h'])*sum(p['horas_periodo'][:i+1]) for p in model['personas'])
    check(ac==cents(cost),f'AC no coincide con horas corte {i}')
    previous=D(model['cortes'][i-1]['AC']) if i else D('0')
    check(D(model['periodos_AC'][i])==ac-previous,f'Redondeo del periodo {i} inconsistente')
    if i in [2,3]:
        cpi,spi=ev/ac,ev/pv
        for forecast in [bac/cpi,bac/(cpi*spi),ac+(bac-ev)/(cpi*spi)]:
            check(f'S/ {forecast:.2f}' in evm,f'Falta EAC {forecast:.2f} del corte {i}')
last,prev=model['cortes'][-1],model['cortes'][-2]
pv,ev,ac=(D(last[k])-D(prev[k]) for k in ['PV','EV','AC'])
for val in [pv,ev,ac,ev-pv,ev-ac]:check(f'{val:.2f}' in evm,f'Falta valor de periodo {val}')
check(f'{ev/pv:.4f}' in evm and f'{ev/ac:.4f}' in evm,'Índices del periodo no son cocientes del periodo')

with (CLOSE/'evidencias/radiadores-simulados.csv').open(encoding='utf-8') as f:
    radiator=list(csv.DictReader(f))
    for row in radiator:
        values=[int(row[k]) for k in ['terminado','en_curso','en_revision','por_hacer']]
        check(min(values)>=0 and sum(values)==int(row['alcance']),'Flujo acumulado inconsistente')
    check(int(radiator[0]['alcance'])==58 and int(radiator[-1]['terminado'])==60,'Conciliación 58/60 SP incorrecta')

evidence=json.loads((CLOSE/'evidencias/validacion-tecnica.json').read_text(encoding='utf-8'))
check(evidence['main']=='be3e3ac99db6714978326dbc3a52126861419dfd','Referencia técnica no corresponde al corte')
check(all(r['conclusion']=='success' for r in evidence['runs']),'Se declaró verde un workflow sin éxito')
jira=json.loads((CLOSE/'evidencias/jira-corte-real-27nov.json').read_text(encoding='utf-8'))
stories=jira['historias']; pending=jira['pendientes']
check(len(stories)==10 and sum(s['SP'] for s in stories)==67,'Jira: historias o SP inconsistentes')
check(sum(s['SP'] for s in stories if s['status']=='Listo')==52,'Jira: puntos Listo inconsistentes')
check(sum(s['subtasks_total'] for s in stories)==99 and sum(s['subtasks_done'] for s in stories)==59,'Jira: subtareas inconsistentes')
check(len(pending)==len({s['key'] for s in pending})==40,'Jira: pendientes duplicados o faltantes')
check(sum(s['parent'] in ['ANA-13','ANA-14','ANA-15'] for s in pending)==31,'Jira: pendientes Sprint 4 inconsistentes')
check(sum(jira['proyecto_estados'].values())==jira['proyecto_total_actividades']==123,'Jira: total global inconsistente')
for asset in ['jira-burnup-oficial-sprint-4-27nov.jpg','jira-burndown-oficial-sprint-4-27nov.jpg','jira-flujo-acumulado-real-27nov.jpg','jira-kanban-27nov.jpg']:
    check((CLOSE/'evidencias'/asset).stat().st_size>10000,f'Captura Jira ausente o vacía: {asset}')
if (CLOSE/'evidencias/jira-cierre-final-27nov.json').exists():
    final=json.loads((CLOSE/'evidencias/jira-cierre-final-27nov.json').read_text(encoding='utf-8'))
    check(final['sprints_cerrados']==[1,2,3,4],'Falta cierre de un sprint')
    check(final['subtareas_Listo']==99 and final['subtareas_pendientes']==0,'Cierre de subtareas inconsistente')
    check(sum(s['SP'] for s in final['historias'] if s['status']=='Listo')==67,'SP finales inconsistentes')
    check(final['actividades_Listo']+len(final['pendientes_generales'])==final['actividades_totales']==123,'Total final inconsistente')
    events=json.loads((CLOSE/'evidencias/jira-sprints-cerrados-27nov.json').read_text(encoding='utf-8'))
    check(len(events['sprints'])==4 and all(any('Sprint completado' in row for row in s['rows']) for s in events['sprints']),'Falta evento oficial de cierre')
    current=json.loads((CLOSE/'evidencias/validacion-tecnica-cierre-27nov.json').read_text(encoding='utf-8-sig'))
    check(current['main'].startswith('6ef087e') and all(r['conclusion']=='success' for r in current['runs']),'CI del cierre funcional no aprobado')
if (CLOSE/'evidencias/jira-calidad-final-27nov.json').exists():
    quality=json.loads((CLOSE/'evidencias/jira-calidad-final-27nov.json').read_text(encoding='utf-8'))
    check(quality['Listo']+quality['En_curso']+quality['Por_hacer']==quality['total_actividades']==123,'Total del corte de calidad inconsistente')
    check(quality['pendientes']==[{'key':'ANA-26','estado':'En curso','motivo':'Auditoría automática completada; revisión manual integral WCAG 2.1 AA no acreditada'}],'Pendiente de calidad inconsistente')
    capacity=json.loads((CLOSE/'evidencias/medicion-capacidad-postgis-27nov.json').read_text(encoding='utf-8'))
    check(capacity['150_orders_15_vehicles']['assigned']==150 and capacity['150_orders_15_vehicles']['optimization_seconds']<=45,'Medición de 150 pedidos fuera del objetivo interno')
    check(capacity['1000_orders_50_vehicles']['assigned']==1000,'Capacidad sin 1000 asignaciones')
    audit=json.loads((CLOSE/'evidencias/auditoria-accesibilidad-27nov.json').read_text(encoding='utf-8'))
    check(audit['tests']['expected']==len(audit['results'])==30 and not audit['tests']['unexpected'],'Auditoría de accesibilidad incompleta')
    check(all(r['violations']==0 for r in audit['results']),'Violaciones de accesibilidad pendientes en el alcance automático')
    recovery=json.loads((CLOSE/'evidencias/recuperacion-postgis-local-27nov.json').read_text(encoding='utf-8'))
    check(recovery['result']=='PASS' and recovery['worker_resumed_and_pdf_valid'],'Falta recuperación local medida')
if (CLOSE/'evidencias/validacion-accesibilidad-ampliada-27nov.json').exists():
    release=json.loads((CLOSE/'evidencias/validacion-accesibilidad-ampliada-27nov.json').read_text(encoding='utf-8'))
    for name in release['required_workflow_names']:
        check(any(r['name']==name and r['status']=='completed' and r['conclusion']=='success' for r in release['runs']),f'Falta aprobación de la versión ampliada: {name}')
    public=json.loads((CLOSE/'evidencias/verificacion-publica-accesibilidad-27nov.json').read_text(encoding='utf-8'))
    check(public['result']=='PASS' and all(public['checks'].values()),'Cambios no verificados en la URL pública')
if (CLOSE/'evidencias/validacion-cierre-28nov.json').exists():
    release=json.loads((CLOSE/'evidencias/validacion-cierre-28nov.json').read_text(encoding='utf-8'))
    report=(CLOSE/'06 Reporte Final del Proyecto V_1_0_0.md').read_text(encoding='utf-8')
    latest=CLOSE/'evidencias/validacion-conexion-publicada-29nov.json'
    if (CLOSE/'evidencias/validacion-auditoria-final-29nov.json').exists():
        latest=CLOSE/'evidencias/validacion-auditoria-final-29nov.json'
    current=json.loads(latest.read_text(encoding='utf-8')) if latest.exists() else release
    check(f"Última versión funcional verificada: `{current['main']}`" in report,'El reporte final y la evidencia CI refieren versiones distintas')
    for name in release['required_workflow_names']:
        check(any(r['name']==name and r['status']=='completed' and r['conclusion']=='success' for r in release['runs']),f'Falta aprobación de cierre 28nov: {name}')
    audit=json.loads((CLOSE/'evidencias/auditoria-accesibilidad-sesion-28nov.json').read_text(encoding='utf-8'))
    check(audit['browser_run_stats']['expected']==len(audit['tests'])==54 and audit['browser_run_stats']['unexpected']==0,'Auditoría de sesión incompleta')
    mobile=json.loads((CLOSE/'evidencias/sesion-movil-texto-ampliado-28nov.json').read_text(encoding='utf-8'))
    check(mobile['stats']['expected']==3 and mobile['stats']['unexpected']==0,'Recuperación móvil no aprobada')
    template=json.loads((CLOSE/'anexos/respuestas-sus-por-completar.json').read_text(encoding='utf-8'))
    check(all(not row['respuestas'] for row in template),'La plantilla SUS contiene respuestas que no son de participantes')
    if (CLOSE/'evidencias/verificacion-publica-cierre-28nov.json').exists():
        public=json.loads((CLOSE/'evidencias/verificacion-publica-cierre-28nov.json').read_text(encoding='utf-8'))
        check(public['result']=='PASS' and all(public['checks'].values()),'La publicación del cierre no está verificada')
    if (CLOSE/'evidencias/ejecucion-monitor-resumen-28nov.json').exists():
        monitor=json.loads((CLOSE/'evidencias/ejecucion-monitor-resumen-28nov.json').read_text(encoding='utf-8'))
        check(monitor['conclusion']=='success' and len(monitor['sample']['samples'])==2,'Monitor sin ejecución real comprobada')
        check(monitor['summary']['monthly_sla_accredited'] is False,'El resumen declara un SLA sin cobertura mensual')
if (CLOSE/'evidencias/validacion-conexion-publicada-29nov.json').exists():
    latest=json.loads((CLOSE/'evidencias/validacion-conexion-publicada-29nov.json').read_text(encoding='utf-8'))
    for name in latest['required_workflow_names']:
        check(any(r['name']==name and r['conclusion']=='success' for r in latest['runs']),f'Publicación 29nov sin aprobación: {name}')
    browser=json.loads((CLOSE/'evidencias/playwright-ci-72-29nov.json').read_text(encoding='utf-8'))
    check(browser['commit']==latest['main'] and browser['passed']==72 and browser['failed']==0,'Pruebas de la publicación del 29nov inconsistentes')
    public=json.loads((CLOSE/'evidencias/verificacion-publica-conexion-29nov.json').read_text(encoding='utf-8'))
    check(public['result']=='PASS' and all(public['checks'].values()),'Publicación 29nov no comprobada en la web')
if (CLOSE/'evidencias/validacion-auditoria-final-29nov.json').exists():
    release=json.loads((CLOSE/'evidencias/validacion-auditoria-final-29nov.json').read_text(encoding='utf-8'))
    for name in release['required_workflow_names']:
        check(any(r['name']==name and r['conclusion']=='success' for r in release['runs']),f'Auditoría final sin aprobación de CI: {name}')
    browser=json.loads((CLOSE/'evidencias/playwright-ci-81-29nov.json').read_text(encoding='utf-8'))
    check(browser['commit']==release['main'] and browser['passed']==81 and browser['failed']==0,'Pruebas CI finales inconsistentes')
    public=json.loads((CLOSE/'evidencias/verificacion-publica-auditoria-29nov.json').read_text(encoding='utf-8'))
    check(public['result']=='PASS' and all(public['checks'].values()),'Auditoría final no comprobada en producción')
    audit=json.loads((CLOSE/'evidencias/auditoria-final-interfaces-29nov.json').read_text(encoding='utf-8'))
    check(audit['unit_frontend']['passed']==256 and audit['unit_backend']['passed']==113,'Conteo unitario final inconsistente')
    check(audit['browser']['stats']['expected']==69 and audit['browser']['stats']['unexpected']==0,'Regresión local final incompleta')
    for mode in ['resize','spacing']:
        stats=audit['text_layout'][mode]['stats']
        check(stats['expected']==45 and stats['unexpected']==stats['skipped']==stats['flaky']==0,f'Texto final incompleto: {mode}')
    check(audit['integral_wcag_conformance_accredited'] is False,'Se declaró conformidad integral sin acreditación')
tracked=subprocess.check_output(['git','ls-files'],cwd=ROOT,text=True).splitlines()
for file in tracked:
    check(not re.search(r'(^|/)(node_modules|\.venv|venv|__pycache__|\.dart_tool)/|\.pyc$',file),f'Residuo rastreado: {file}')
for private in ['src/backend/.env','src/frontend/node_modules/example.js','src/mobile/.dart_tool/example',
                'test.local.json','token.pem','Credenciales-privadas.docx']:
    result=subprocess.run(['git','check-ignore','--quiet',private],cwd=ROOT)
    check(result.returncode==0,f'.gitignore no excluye {private}')

summary=dict(status='PASS' if not errors else 'FAIL',documents=7,links_checked=links,
             readme_links_checked=readme_links,model='SIMULADO',BAC=str(bac),AC_simulado=last['AC'],errors=errors)
print(json.dumps(summary,ensure_ascii=True,indent=2))
raise SystemExit(bool(errors))
