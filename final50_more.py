import urllib.request,ssl,pathlib,concurrent.futures,io,json
from pypdf import PdfReader
ROOT=pathlib.Path('work/final50')
import re,html,urllib.parse
urls={'mxadmin':'https://www.finanzaspublicas.hacienda.gob.mx/work/models/Finanzas_Publicas/docs/congreso/infotrim/2025/ivt/02aefp/itapfp05_202504.pdf','mxfunds':'https://www.finanzaspublicas.hacienda.gob.mx/work/models/Finanzas_Publicas/docs/congreso/infotrim/2025/ivt/04afp/itanfp01_202504.pdf','pdmoHome':'https://www.pdmo.go.th/en/home','mxagro':'https://nube.agricultura.gob.mx/BalanzaComercial/diciembre2025.php','mxpef':'https://www.pef.hacienda.gob.mx/work/models/PEF2025/docs/tomo_1/tomo_1.pdf','bb':'https://www.bb.go.th/download.php?id=31007','mxexports':'https://www.inegi.org.mx/app/tabulados/default.html?nc=550&opc=t','mximports':'https://www.inegi.org.mx/app/tabulados/default.html?nc=559','satgap':'https://www.sat.gob.mx/minisitio/DatosAbiertos/documentos.html'}
s=ROOT.joinpath('pdmoreport.txt').read_text(encoding='utf8')
for link,title in re.findall(r'<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>',s,re.S):
 if 'December' in title: urls['pdmoDec']=urllib.parse.quote(html.unescape(link),safe=':/?=&%');print('pdmoDec',ascii(link))
urls={'pdmoDec':urls['pdmoDec'],'asf':'https://www.asf.gob.mx/uploads/3230_Informacion_Presupuestaria/Edos_Presup_Program_31_Dic_2025.pdf','pef1':'https://www.pef.hacienda.gob.mx/work/models/PEF2025/docs/tomo_1/anexo_1.pdf'}
exec(open('work/next50_fetch.py',encoding='utf8').read().split('def get(x):')[1].split('with concurrent')[0].join(['def get(x):','']))
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as e:list(e.map(get,urls.items()))
pathlib.Path('work/final50_moreurls.json').write_text(json.dumps(urls),encoding='utf8')
