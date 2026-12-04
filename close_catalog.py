"""Conservative editorial closure; preserve original research without relabeling gaps."""
import base64, csv, html, io, json, re
from collections import Counter
from pathlib import Path

p = Path(__file__).parent
d = p / 'dist'
archive = p / 'research-archive'
archive.mkdir(exist_ok=True)
original = archive / 'catalogo-original-200.json'
if not original.exists():
    original.write_bytes((d / 'data.json').read_bytes())
records = json.loads(original.read_text(encoding='utf8'))
extra = {
 'C08': 'Falta la desagregación tailandesa: el rubro está integrado en vivienda.',
 'C09': 'Participación nominal sin verificar para ambos países; no hay cifra bilateral.',
 'C10': 'Participación nominal sin verificar para ambos países; no hay cifra bilateral.',
 'C11': 'Participación nominal sin verificar para ambos países; no hay cifra bilateral.',
 'C14': 'Se contrasta ingreso bruto con neto y referencias que no acreditan ingreso disponible real equivalente.',
 'C16': 'El dato mexicano mide personas, no hogares, y no se identificó equivalente tailandés.',
 'C22': 'Se presentan salarios nominales; falta el ajuste de precios para el salario real solicitado.',
 'C23': 'No se verificó el promedio cotizado equivalente de Tailandia.',
 'C24': 'La aproximación mexicana cubre empleo formal IMSS y falta una serie salarial tailandesa equivalente.',
 'C40': 'Se comparan vehículos ligeros con vehículos totales; falta el mismo segmento tailandés.',
 'C45': 'El numerador mexicano corresponde a viviendas, mientras el título y Tailandia se refieren a hogares.',
 'C48': 'No se verificó equivalencia entre plásticos vigentes y cuentas o tarjetas emitidas.',
 'G48': 'Las métricas disponibles no acreditan una brecha de incumplimiento del IVA con el mismo numerador y denominador.'
}
kept, excluded = [], []
for r in records:
    if r['status'] != 'Completo' or r['code'] in extra:
        reason = extra.get(r['code'], r['method'] or r['condition'])
        excluded.append(dict(r, editorialDecision='Excluido de esta edición', exclusionReason=reason))
    else:
        kept.append(r)
assert len(kept) + len(excluded) == 200
assert all(r['status'] == 'Completo' for r in kept)
assert not set(r['code'] for r in excluded) & set(r['code'] for r in kept)
for r in kept:
    assert re.search(r'\d', r['mexico']) and re.search(r'\d', r['thailand']), r['code']
    assert r['sources'] and (r['method'] or r['condition']) and r['conclusion'], r['code']
(d / 'data.json').write_text(json.dumps(kept, ensure_ascii=False), encoding='utf8')
(archive / 'exclusiones.json').write_text(json.dumps(excluded, ensure_ascii=False, indent=2), encoding='utf8')
counts = Counter(r['block'] for r in kept)
report = {'date': '2026-10-18', 'original': 200, 'included': len(kept), 'excluded': len(excluded), 'previouslyPending': 78, 'additionalExclusions': len(extra), 'blocks': dict(counts), 'criterion': 'Conservar fichas con cifras bilaterales documentadas y notas; excluir datos faltantes o sustituciones no sustentadas. La inclusión no garantiza equivalencia perfecta ni una nueva verificación de todas las fuentes.'}
(archive / 'cierre-editorial.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf8')
fields = ['code','name','editorialDecision','exclusionReason','mexicoYear','mexico','thailandYear','thailand','condition','concept','mexicoAnalysis','thailandAnalysis','comparison','conclusion','sources','method']
buf = io.StringIO(newline='')
writer = csv.writer(buf, delimiter=';')
writer.writerow(['Código','Indicador original','Decisión editorial','Motivo de exclusión','Año México','Dato México','Año Tailandia','Dato Tailandia','Comparabilidad','Concepto','Análisis México','Análisis Tailandia','Comparación','Conclusión','Fuentes','Metodología'])
for r in records:
    item = next((x for x in excluded if x['code'] == r['code']), dict(r, editorialDecision='Incluido con notas metodológicas', exclusionReason=''))
    writer.writerow([item.get(k,'') for k in fields])
csv_bytes = ('\ufeff' + buf.getvalue()).encode('utf8')
(d / 'Registro_revision_200_indicadores.csv').write_bytes(csv_bytes)
download = 'data:text/csv;charset=utf-8;base64,' + base64.b64encode(csv_bytes).decode()
e = html.escape
entries = ''.join(f'<li><b>{e(r["code"])} · {e(r["name"])}</b><p>{e(r["exclusionReason"])}</p></li>' for r in excluded)
section = f'''<section class="catalog-closure" id="cierre-investigacion"><span class="section-number">EDICIÓN DEPURADA / 18 DE OCTUBRE DE 2026</span><h2>Una base más clara.<br><em>Cada cifra con su alcance.</em></h2><p>Esta edición presenta <strong>{len(kept)} indicadores con cifras documentadas para ambos países</strong>. Se excluyeron {len(excluded)} de los 200 conceptos originales: 78 tenían investigación pendiente y 13 estaban marcados como completos, pero presentaban ausencias o sustituciones del concepto solicitado. Ninguna ausencia se convirtió en cero.</p><p>Las fichas incluidas conservan sus años, fuentes y límites de comparación. Algunas usan periodos, coberturas o clasificaciones nacionales diferentes: sus notas siguen siendo parte del análisis. Este cierre editorial no equivale a una nueva validación de todas las cifras ni a cubrir íntegramente la lista original del profesor.</p><p><a class="button" href="{download}" download="Registro_revision_200_indicadores.csv">Descargar registro de los 200 conceptos ↓</a></p><small>Archivo CSV para abrir en Excel: conserva nombres, códigos, cifras, fuentes y motivos de exclusión. No sustituye ni modifica la matriz maestra.</small><details><summary>Consultar los {len(excluded)} indicadores excluidos y sus motivos</summary><p>“Excluido” significa que esta edición no dispone de evidencia suficiente o de una equivalencia defendible. No significa que la información no exista. Los códigos originales no se renumeraron.</p><ol>{entries}</ol></details></section>'''
site = (d / 'index.html').read_text(encoding='utf8')
if 'id="cierre-investigacion"' in site:
    start = site.index('<section class="catalog-closure"')
    end = site.index('</section>', start) + len('</section>')
    site = site[:start] + section + site[end:]
else:
    site = site.replace('<section class="project-credits">', section + '<section class="project-credits">')
site = site.replace('200 indicadores macroeconómicos', f'{len(kept)} indicadores macroeconómicos documentados')
site = site.replace('<span>200 indicadores</span>', f'<span>{len(kept)} indicadores incluidos</span>')
site = site.replace('Los 200 indicadores', f'Los {len(kept)} indicadores incluidos')
site = site.replace('<option value="pending">Datos pendientes</option>', '')
site = site.replace('Investigación completa</option>', 'Fichas documentadas</option>')
site = site.replace('La investigación se puede seguir', 'La selección se puede seguir')
site = site.replace('“Investigación completa” describe el estado de la matriz; no garantiza equivalencia perfecta entre países.', f'Catálogo depurado: {len(kept)} incluidos y {len(excluded)} excluidos. La documentación no garantiza equivalencia perfecta entre países. <a href="#cierre-investigacion">Ver decisiones y registro original ↗</a>')
site = site.replace('Proyecto académico · México y Tailandia · Investigación en desarrollo', 'Proyecto académico · México y Tailandia · Edición depurada con límites documentados')
site = site.replace('La base del proyecto conserva 122 fichas con investigación completa y 78 con datos pendientes; esta sección no cambia esos estados.', f'El catálogo de esta edición incluye {len(kept)} fichas documentadas y excluye {len(excluded)} conceptos; el registro original permanece disponible para consulta.')
site = site.replace('Los 200 indicadores ayudan a interpretar esas dimensiones', 'Los indicadores incluidos ayudan a interpretar esas dimensiones')
(d / 'index.html').write_text(site, encoding='utf8')
app = (d / 'app.js').read_text(encoding='utf8')
app = app.replace("?'Investigación completa':'Dato o equivalencia pendiente'", "?'Ficha documentada':'Dato o equivalencia pendiente'")
app = app.replace('`${done} investigaciones completas · ${data.length-done} con datos o equivalencias pendientes`', f'`${{done}} fichas documentadas en esta edición · {len(excluded)} conceptos excluidos del catálogo original`')
(d / 'app.js').write_text(app, encoding='utf8')
print(json.dumps(report, ensure_ascii=False))
