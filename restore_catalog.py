"""Restore professor's mandatory list; merge only reviewed research updates."""
import base64, csv, io, json, re
from collections import Counter
from pathlib import Path

p = Path(__file__).parent
d = p / 'dist'
a = p / 'research-archive'
original = json.loads((a / 'catalogo-original-200.json').read_text(encoding='utf8'))
exclusions = {r['code']: r for r in json.loads((a / 'exclusiones.json').read_text(encoding='utf8'))}
legal = {'G02','G03','G04','G05','G16','G17','G22','G45','XM19'}
labels = {'documented':'Documentado con notas','partial':'Referencia parcial','unverified':'Cifra por verificar','not_equivalent':'Sin equivalencia directa verificada'}
updates_file = a / 'recovery-reviewed.json'
updates = json.loads(updates_file.read_text(encoding='utf8')) if updates_file.exists() else {}
records=[]
for source in original:
    r = dict(source)
    r['resolution'] = 'documented'
    if r['code'] in exclusions:
        r['resolution'] = 'not_equivalent' if r['code'] in legal else ('partial' if any(re.search(r'\d',r[k]) for k in ['mexico','thailand']) else 'unverified')
        r['recoveryNote'] = exclusions[r['code']]['exclusionReason']
        r['status'] = 'En investigación'
    if r['code'] in updates:
        patch = updates[r['code']]
        assert 'name' not in patch or patch['name'] == source['name'], r['code']
        r.update(patch)
        r['code'],r['name'],r['number'],r['block'] = [source[k] for k in ['code','name','number','block']]
    assert r['resolution'] in labels
    r['status'] = 'Completo' if r['resolution']=='documented' else 'En investigación'
    r['evidenceLabel'] = labels[r['resolution']]
    records.append(r)
assert len(records)==200 and len({r['code'] for r in records})==200
assert Counter(r['block'] for r in records)=={'C':50,'I':50,'G':50,'XM':50}
(d/'data.json').write_text(json.dumps(records,ensure_ascii=False),encoding='utf8')
counts=Counter(r['resolution'] for r in records)
(a/'recovery-status.json').write_text(json.dumps({'original':200,'included':200,'excluded':0,'evidence':dict(counts),'updatedCodes':list(updates)},ensure_ascii=False,indent=2),encoding='utf8')
buf=io.StringIO(newline='');w=csv.writer(buf,delimiter=';')
fields=['code','name','evidenceLabel','mexicoYear','mexico','thailandYear','thailand','condition','concept','mexicoAnalysis','thailandAnalysis','comparison','conclusion','sources','method','recoveryNote']
w.writerow(['Código','Nombre exacto del profesor','Evidencia disponible','Año México','México','Año Tailandia','Tailandia','Comparabilidad','Concepto','Análisis México','Análisis Tailandia','Comparación','Conclusión','Fuentes','Método','Revisión y limitaciones'])
for r in records:w.writerow([r.get(k,'') for k in fields])
csv_bytes=('\ufeff'+buf.getvalue()).encode('utf8')
(d/'Registro_revision_200_indicadores.csv').write_bytes(csv_bytes)
uri='data:text/csv;charset=utf-8;base64,'+base64.b64encode(csv_bytes).decode()
summary=f'{counts["documented"]} documentados con notas · {counts["partial"]} con referencias parciales · {counts["unverified"]} con cifras por verificar · {counts["not_equivalent"]} sin equivalencia directa verificada'
section=f'''<section class="catalog-closure" id="cierre-investigacion"><span class="section-number">ALCANCE ACADÉMICO / LOS 200 CONCEPTOS DEL PROFESOR</span><h2>La lista completa.<br><em>La evidencia a la vista.</em></h2><p>El catálogo incluye los <strong>200 indicadores originales</strong>, con 50 en cada bloque. Todos conservan su código y su nombre. Las fichas distinguen cifras documentadas, referencias parciales, cifras por verificar y conceptos cuya clasificación nacional no tiene una equivalencia directa verificada.</p><p><strong>{summary}.</strong></p><p>Las aproximaciones y los cálculos explican su cobertura. Una referencia parcial no sustituye automáticamente el dato exacto solicitado. Cuando no se ha verificado una cifra, se presenta la limitación y la información disponible; nunca se interpreta como cero.</p><p><a class="button" href="{uri}" download="Registro_revision_200_indicadores.csv">Descargar las 200 fichas y sus fuentes ↓</a></p><small>CSV para Excel. Registro de consulta con estados de evidencia; la matriz maestra original conserva sus columnas y no se ha modificado.</small><p>Esta versión recupera el alcance completo de la lista. Incluir las 200 fichas no significa que todas las comparaciones estén resueltas. La fecha y la metodología de cada dato forman parte de su interpretación.</p></section>'''
site=(d/'index.html').read_text(encoding='utf8')
start=site.index('<section class="catalog-closure"');end=site.index('</section>',start)+len('</section>')
site=site[:start]+section+site[end:]
site=site.replace('109 indicadores macroeconómicos documentados','200 indicadores macroeconómicos')
site=site.replace('<span>109 indicadores incluidos</span>','<span>200 indicadores originales</span>')
site=site.replace('Los 109 indicadores incluidos','Los 200 indicadores')
site=re.sub(r'<select id="status">.*?</select>','<select id="status"><option value="all">Todos los conceptos</option>'+''.join(f'<option value="{key}">{label}</option>' for key,label in labels.items())+'</select>',site)
site=site.replace('Catálogo depurado: 109 incluidos y 91 excluidos. La documentación no garantiza equivalencia perfecta entre países.', '200 conceptos incluidos. Consulta el estado de evidencia y la metodología de cada ficha.')
site=site.replace('Ver decisiones y registro original ↗','Ver alcance y descargar las 200 fichas ↗')
site=site.replace('Proyecto académico · México y Tailandia · Edición depurada con límites documentados','Proyecto académico · México y Tailandia · 200 conceptos con evidencia y límites documentados')
site=site.replace('El catálogo de esta edición incluye 109 fichas documentadas y excluye 91 conceptos; el registro original permanece disponible para consulta.','El catálogo conserva los 200 conceptos del profesor, con estados de evidencia diferenciados. La conclusión sobre el PIB se sustenta en sus cuentas nacionales y no depende de sumar las fichas.')
(d/'index.html').write_text(site,encoding='utf8')
print(summary)
