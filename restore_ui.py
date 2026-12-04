from pathlib import Path
p=Path(__file__).parent/'dist'/'app.js'
s=p.read_text(encoding='utf8')
s=s.replace("(status==='all'||(r.status==='Completo')===(status==='complete'))", "(status==='all'||r.resolution===status)")
s=s.replace("${r.status==='Completo'?'Ficha documentada':'Dato o equivalencia pendiente'}", "${esc(r.evidenceLabel||'Consultar evidencia')}")
s=s.replace("${section('Nota metodológica',r.method)}", "${section('Nota metodológica',r.method)}${section('Revisión y alcance de la evidencia',r.recoveryNote)}")
s=s.replace('`${done} fichas documentadas en esta edición · 91 conceptos excluidos del catálogo original`', '`${data.length} conceptos incluidos · ${done} documentados con notas · ${data.length-done} con evidencia parcial o limitaciones`')
p.write_text(s,encoding='utf8')
