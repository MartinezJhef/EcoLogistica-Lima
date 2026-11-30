"""Reproduce controlled text-layout checks with the existing isolated fixtures.

Requires frontend npm dependencies and Playwright Chromium; run the local frontend
on port 5173 first. It never authenticates to or writes to production.
"""
import argparse
import json
from pathlib import Path
import shutil
import subprocess

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--mode',choices=['resize','spacing'],required=True)
p.add_argument('--output',required=True)
p.add_argument('--all-scenarios',action='store_true',help='Check all fifteen interface and dialog scenarios')
p.add_argument('--dialogs-open',action='store_true',help='Apply text adjustments before the dialog closes')
p.add_argument('--all-controls',action='store_true',help='Also check visible buttons outside two-dimensional map controls')
p.add_argument('--project',choices=['chromium','firefox','webkit','all'],default='chromium')
p.add_argument('--scenario',help='Limit a diagnostic rerun to one named scenario')
args=p.parse_args()
root=Path(__file__).resolve().parents[1]
frontend=root/'src/frontend'
source=(frontend/'e2e/accessibility.spec.ts').read_text(encoding='utf-8')
loop='of scenarios)'
viewport='    await page.setViewportSize({width:320,height:800});'
assert source.count(loop)==1 and source.count(viewport)==1,'Fixture changed; review the text-check adapter'
if args.scenario:
    source=source.replace(loop,'of scenarios.filter(([name])=>name==='+json.dumps(args.scenario)+'))')
elif not args.all_scenarios:
    source=source.replace(loop,"of scenarios.filter(([name])=>['login','cliente','usuarios','vehiculo-editar','cliente-editar','ruta-reoptimizar'].includes(name)))")
resize="""    await page.evaluate(()=>{
      const sizes=Array.from(document.querySelectorAll<HTMLElement>('*')).map(node=>({node,size:parseFloat(getComputedStyle(node).fontSize)}));
      sizes.forEach(({node,size})=>{node.style.fontSize=String(size*2)+'px';});
    });"""
spacing="    await page.addStyleTag({content:'* {line-height:1.5 !important;letter-spacing:.12em !important;word-spacing:.16em !important} p {margin-bottom:2em !important}'});"
adjustment=viewport+'\n'+(resize if args.mode=='resize' else spacing)
if args.all_controls:
    adjustment+='''
    await info.attach('layout-controls',{body:JSON.stringify(await page.locator('input:not([type=hidden]),select,textarea,button').evaluateAll(nodes=>nodes.filter(node=>{
      const rect=node.getBoundingClientRect();return rect.width>0 && (rect.left < -1 || rect.right>innerWidth+1);
    }).map(node=>({tag:node.tagName,id:node.id,classes:node.className,rect:node.getBoundingClientRect().toJSON(),parents:[node.parentElement,node.parentElement?.parentElement,node.parentElement?.parentElement?.parentElement].filter(Boolean).map(parent=>({tag:parent!.tagName,classes:parent!.className,style:parent!.getAttribute('style'),width:parent!.getBoundingClientRect().width,display:getComputedStyle(parent!).display,columns:getComputedStyle(parent!).gridTemplateColumns}))}))),null,2),contentType:'application/json'});
    await expect.poll(()=>page.locator('input:not([type=hidden]),select,textarea,button').evaluateAll(nodes=>nodes.filter(node=>{
      if(node.closest('[inert],.leaflet-control,.leaflet-marker-pane,table'))return false;
      const rect=node.getBoundingClientRect();return rect.width>0 && (rect.left < -1 || rect.right>innerWidth+1);
    }).map(node=>({tag:node.tagName,label:node.getAttribute('aria-label') || node.textContent?.trim().slice(0,80),id:node.id}))),{message:'Visible controls exceed the 320px layout'}).toEqual([]);
'''
if args.dialogs_open:
    marker="    if(info.project.name==='chromium') {"
    assert source.count(marker)==1,'Native tree marker changed; review adapter'
    source=source.replace(marker,adjustment+'\n'+marker)
else:
    source=source.replace(viewport,adjustment)
source=source.replace("    await info.attach('mobile-320'", "    expect(await page.evaluate(()=>document.documentElement.scrollWidth)).toBeLessThanOrEqual(321);\n    await info.attach('mobile-320'")
temporary=frontend/'e2e/text-accessibility.generated.local.spec.ts'
if temporary.exists():raise SystemExit('Temporary test already exists; refusing to overwrite it')
output=Path(args.output).resolve();output.parent.mkdir(parents=True,exist_ok=True)
node=shutil.which('node')
if not node:raise SystemExit('Node.js must be available on PATH')
try:
    temporary.write_text(source,encoding='utf-8')
    with output.open('w',encoding='utf-8') as stream:
        command=[node,str(frontend/'node_modules/@playwright/test/cli.js'),'test','e2e/'+temporary.name,'--timeout=25000','--reporter=json']
        if args.project!='all':command.append('--project='+args.project)
        result=subprocess.run(command,cwd=frontend,stdout=stream)
finally:
    temporary.unlink(missing_ok=True)
raise SystemExit(result.returncode)
