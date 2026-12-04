import urllib.request,urllib.parse,ssl,pathlib,concurrent.futures,io,json
from pypdf import PdfReader
ROOT=pathlib.Path('work/final50')
urls={
'doffinal':'https://www.diputados.gob.mx/LeyesBiblio/abro/pef_2025/PEF_2025_orig_24dic24.pdf',
'banxicoagro':'https://www.banxico.org.mx/SieInternet/consultarDirectorioInternetAction.do?accion=consultarCuadroAnalitico&idCuadro=CA187&locale=es&sector=1',
'munthai':'https://www.sng-wofi.org/country_profiles/Thailand.pdf',
'munmex':'https://www.sng-wofi.org/country_profiles/Mexico.pdf',
'satstudy':'https://omawww.sat.gob.mx/cifras_sat/Documents/Analisis_de_la_evolucion_de_la_contribucion_efectiva_de_IVA.pdf',
}
for country in [484,764]:
 urls['comtrade'+str(country)]='https://comtradeapi.un.org/public/v1/preview/C/A/HS?period=2025&reporterCode='+str(country)+'&cmdCode=84%2C85%2C87%2C27&flowCode=X&partnerCode=0&partner2Code=0&customsCode=C00&motCode=0&maxRecords=500'
exec(open('work/next50_fetch.py',encoding='utf8').read().split('def get(x):')[1].split('with concurrent')[0].join(['def get(x):','']))
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as e:list(e.map(get,urls.items()))
pathlib.Path('work/final50_extraurls.json').write_text(json.dumps(urls),encoding='utf8')
