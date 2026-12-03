"""Link the verified video without rewriting the dated technical evidence."""
from pathlib import Path
import hashlib,json,re

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'docs/05 Video proyecto'
proof=DEST/'verificacion-video.json'
if proof.exists():
    data=json.loads(proof.read_text(encoding='utf-8'))
    video=DEST/'EcoLogistica_demostracion_funcional.mp4'
    assert data['result']=='PASS' and 299.5<data['duration_seconds']<300.5
    assert hashlib.sha256(video.read_bytes()).hexdigest()==data['sha256']
    link='../05%20Video%20proyecto/EcoLogistica_demostracion_funcional.mp4'
    for path in (ROOT/'docs/04 Cierre').glob('0*.md'):
        text=path.read_text(encoding='utf-8')
        text=re.sub(r'^\*\*Video(?: obligatorio)?:\*\*[^\n]*',f'**Video:** [Demostración funcional MP4]({link}) · 5:00 · Full HD · voz y subtítulos en español · 02/12/2026.',text,flags=re.M)
        text=text.replace('sustentación y entrega final del video por el equipo; aceptación administrativa completada en el cierre simulado.', 'sustentación; video incorporado el 02/12/2026 y aceptación administrativa completada en el cierre simulado.')
        text=text.replace('presentar informes, demostrar el sistema y entregar el video obligatorio;', 'presentar informes y demostrar el sistema; video incorporado el 02/12/2026;')
        text=text.replace('El equipo incorpora el video obligatorio por separado.', 'El video obligatorio está incorporado y enlazado en el encabezado.')
        text=text.replace('La incorporación del video queda a cargo del equipo.', 'El video obligatorio está incorporado y enlazado en el encabezado.')
        text=text.replace('último estado comunicado: en preparación, incorporación del MP4 final a cargo del equipo.', 'MP4 de cinco minutos incorporado el 02/12/2026, con voz y subtítulos en español.')
        text=text.replace('último estado comunicado: en preparación. No se verificó el MP4 final ni su entrega.', 'MP4 de cinco minutos incorporado el 02/12/2026, con formato y reproducción verificados.')
        text=re.sub(r'^\| Video del proyecto \|.*$', '| Video del proyecto | Predictivo | 🟢 Verde (formato verificado) | MP4 de 5:00 en `docs/05 Video proyecto`, Full HD, audio en español y subtítulos. Incluye 1 min de pitch y 4 min de demostración. Evaluación de contenido a cargo del docente. |',text,flags=re.M)
        path.write_text(text,encoding='utf-8')
    path=ROOT/'README.md';text=path.read_text(encoding='utf-8')
    summary='[Video de demostración: 5 minutos, voz y subtítulos en español](docs/05%20Video%20proyecto/EcoLogistica_demostracion_funcional.mp4).'
    text=text.replace('El video está excluido de este encargo y no se presenta como entregado.',summary)
    text=text.replace('El video está a cargo del equipo y queda excluido de esta entrega.',summary)
    path.write_text(text,encoding='utf-8')
    for name in ['Lista de entrega final.md','Revision de la rubrica final.md']:
        path=ROOT/'docs/04 Cierre/anexos'/name;text=path.read_text(encoding='utf-8')
        url='../../05%20Video%20proyecto/EcoLogistica_demostracion_funcional.mp4'
        if name=='Lista de entrega final.md':
            text=re.sub(r'^\| Video \|.*$',f'| Video | Preparado y formato verificado | [MP4 de 5:00, Full HD, voz y subtítulos en español]({url}); 1 min de pitch + 4 min de demostración. |',text,flags=re.M)
            text=text.replace('Después de añadir el video, el equipo debe colocarlo en la ruta exigida por la consigna, sin sustituir documentos o evidencias existentes.', 'El video ya está en la ruta exigida por la consigna; conservar su ubicación al extraer el paquete completo.')
        else:
            text=re.sub(r'^\| Video MP4 \|.*$',f'| Video MP4 | 4 / 12 puntos | [MP4 preparado y verificado]({url}): 5:00, 1920×1080, voz y subtítulos en español; pitch 1 min + demostración 4 min. | El archivo permite comprobar formato, duración y contenido; la valoración final corresponde al docente. |',text,flags=re.M)
            text=re.sub(r'^1\. \*\*Video:\*\*.*$',f'1. **Video:** [archivo incorporado y verificado]({url}) el 02/12/2026. Formato completo; su valoración corresponde al docente.',text,flags=re.M)
        path.write_text(text,encoding='utf-8')
    print('Video verificado y enlazado en el índice y documentos actuales.')
