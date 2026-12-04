import json
from pathlib import Path
from decimal import Decimal

p = Path(__file__).parent
d = p / 'dist'
def value(code, country):
    records = json.loads((p / 'gdp-research' / (code + '.json')).read_text(), parse_float=Decimal)[1]
    return Decimal(next(r['value'] for r in records if r['countryiso3code'] == country and r['date'] == '2025'))
def fmt(n):
    return f'{n:,.2f}'.replace(',', '_').replace('.', ',').replace('_', ' ')

components = [('C', 'Consumo de hogares e instituciones sin fines de lucro', 'NE.CON.PRVT.CN', 1), ('I', 'Formación bruta de capital', 'NE.GDI.TOTL.CN', 1), ('G', 'Consumo final del gobierno', 'NE.CON.GOVT.CN', 1), ('X', 'Exportaciones de bienes y servicios', 'NE.EXP.GNFS.CN', 1), ('−M', 'Importaciones de bienes y servicios', 'NE.IMP.GNFS.CN', -1), ('D', 'Discrepancia estadística publicada', 'NY.GDP.DISC.CN', 1)]
accounts = {}
for country in ['MEX', 'THA']:
    gdp = value('NY.GDP.MKTP.CD', country)
    lcu = value('NY.GDP.MKTP.CN', country)
    assert sum(value(code, country) * sign for _, _, code, sign in components) == lcu
    accounts[country] = {'gdp': gdp, 'factor': lcu / gdp, 'values': [value(code, country) * sign / (lcu / gdp) / 1000000 for _, _, code, sign in components]}
ratio = accounts['MEX']['gdp'] / accounts['THA']['gdp']
rows = ''.join(f'<tr><th scope="row"><b>{symbol}</b> · {name}</th><td>{fmt(accounts["MEX"]["values"][i])}</td><td>{fmt(accounts["THA"]["values"][i])}</td></tr>' for i, (symbol, name, _, _) in enumerate(components))
equations = ''.join(f'<article class="gdp-equation"><h3>{name}</h3><p>{" + ".join(fmt(v) if v >= 0 else "(" + fmt(v) + ")" for v in accounts[country]["values"])}</p><strong>= {fmt(accounts[country]["gdp"] / 1000000)}</strong><small>millones de dólares corrientes · 2025</small></article>' for country, name in [('MEX', 'México'), ('THA', 'Tailandia')])
sources = ''.join(f'<li><a href="https://api.worldbank.org/v2/country/MEX;THA/indicator/{code}?format=json&amp;date=2025" target="_blank" rel="noopener noreferrer">{symbol} · {name} ({code})</a></li>' for symbol, name, code, _ in components)
section = f'''<section class="final-conclusion" id="conclusion" aria-labelledby="conclusion-title">
<span class="section-number">05 / CONCLUSIÓN FINAL · LA FÓRMULA RESUELTA</span>
<h2 id="conclusion-title">México tiene una economía<br><em>de mayor tamaño.</em></h2>
<p class="conclusion-lead">Con el PIB nominal como criterio, México supera a Tailandia en 2025: su producción anual equivale a <strong>{fmt(ratio)} veces</strong> la de Tailandia. Esta es la ventaja que demuestra la comparación en una misma moneda y un mismo año.</p>
<div class="gdp-verdict"><div><span>PIB DE MÉXICO / PIB DE TAILANDIA</span><strong>{fmt(ratio)}×</strong><p>{fmt(accounts['MEX']['gdp']/1000000)} ÷ {fmt(accounts['THA']['gdp']/1000000)}</p><small>Millones de US$ corrientes · 2025</small></div><div class="gdp-bars" role="img" aria-label="PIB nominal 2025: México 1,833 billones de dólares y Tailandia 0,577 billones de dólares. México tiene 3,18 veces el PIB de Tailandia."><p><b>México</b><span>{fmt(accounts['MEX']['gdp']/1000000)}</span></p><i style="width:100%"></i><p><b>Tailandia</b><span>{fmt(accounts['THA']['gdp']/1000000)}</span></p><i class="thai-gdp" style="width:{100/float(ratio):.4f}%"></i><small>Las barras parten de cero y usan la misma escala.</small></div></div>
<div class="gdp-formula"><span>IDENTIDAD DEL PIB POR EL GASTO</span><h3>Y = C + I + G + (X − M)</h3><p>Las cuentas publicadas se concilian con su discrepancia estadística: <b>Y = C + I + G + (X − M) + D</b>.</p></div>
<p>C reúne el consumo privado; I incluye la formación de capital pública y privada y las variaciones de existencias; G corresponde al consumo final del gobierno. X y M incluyen bienes y servicios. D es la discrepancia estadística que publica la fuente para conciliar las estimaciones.</p>
<div class="gdp-table-wrap"><table class="gdp-table"><caption>Resolución por componentes · 2025 · millones de US$ corrientes</caption><thead><tr><th scope="col">Componente</th><th scope="col">México</th><th scope="col">Tailandia</th></tr></thead><tbody>{rows}</tbody><tfoot><tr><th scope="row">Y · Producto interno bruto</th><td>{fmt(accounts['MEX']['gdp']/1000000)}</td><td>{fmt(accounts['THA']['gdp']/1000000)}</td></tr></tfoot></table></div>
<div class="gdp-equations">{equations}</div>
<p class="plot-note">Los importes negativos ya se muestran con su signo: las importaciones se restan. Cifras redondeadas a dos decimales; el cálculo se verifica con los valores completos en moneda nacional. Los componentes se convierten a dólares con el mismo factor implícito del PIB de cada país (PIB en moneda nacional ÷ PIB en US$).</p>
<article class="conclusion-reading"><h3>¿Qué podemos concluir?</h3><p>México presenta una mayor escala de producción y un mayor gasto de consumo privado. Con este criterio de tamaño económico, el resultado favorece a México. La fórmula es una identidad contable: permite medir y comparar el PIB; no asigna por sí sola una calificación integral a cada país.</p><p>Por eso, la conclusión precisa es <strong>«México tiene una economía más grande en términos de PIB nominal en 2025»</strong>. Para afirmar una superioridad en bienestar, productividad o estabilidad se necesitan sus indicadores específicos. Los 200 indicadores ayudan a interpretar esas dimensiones y no se suman para obtener el PIB.</p><p class="plot-note">Alcance: esta conclusión se apoya en las series verificadas de cuentas nacionales. La base del proyecto conserva 122 fichas con investigación completa y 78 con datos pendientes; esta sección no cambia esos estados. Datos sujetos a revisión.</p></article>
<details class="gdp-sources"><summary>Fuentes, fecha y comprobación de la fórmula</summary><p>Banco Mundial · World Development Indicators · año común 2025. Actualización de la API: 8 de octubre de 2026. Consulta: 18 de octubre de 2026.</p><ul><li><a href="https://api.worldbank.org/v2/country/MEX;THA/indicator/NY.GDP.MKTP.CD?format=json&amp;date=2025" target="_blank" rel="noopener noreferrer">PIB en dólares corrientes · NY.GDP.MKTP.CD</a></li><li><a href="https://api.worldbank.org/v2/country/MEX;THA/indicator/NY.GDP.MKTP.CN?format=json&amp;date=2025" target="_blank" rel="noopener noreferrer">PIB en moneda nacional · NY.GDP.MKTP.CN</a></li>{sources}<li><a href="https://databank.worldbank.org/metadataglossary/world-development-indicators/series/NY.GDP.DISC.CN" target="_blank" rel="noopener noreferrer">Definición de la discrepancia estadística</a></li></ul><p>La suma C + I + G + X − M + D reproduce exactamente el PIB publicado en pesos mexicanos y baht tailandeses. La discrepancia procede de la serie oficial y no de un ajuste inventado. Las cifras en dólares permiten comparar el tamaño nominal; no están ajustadas por diferencias de precios entre países.</p></details>
</section>'''
html = (d / 'index.html').read_text(encoding='utf8')
if 'id="conclusion"' in html:
    start = html.index('<section class="final-conclusion"')
    end = html.index('</section>', start) + len('</section>')
    html = html[:start] + section + html[end:]
else:
    html = html.replace('<section class="project-credits">', section + '<section class="project-credits">')
    html = html.replace('<a href="#metodologia">Metodología</a>', '<a href="#metodologia">Metodología</a><a href="#conclusion">Conclusión</a>')
    html = html.replace('<div class="author-credit">', '<a class="conclusion-shortcut" href="#conclusion">Ver la conclusión y la fórmula resuelta →</a><div class="author-credit">', 1)
(d / 'index.html').write_text(html, encoding='utf8')
print('Verified exact national-currency identities for both countries; GDP ratio:', ratio)
