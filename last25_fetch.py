import urllib.request,urllib.parse,ssl,pathlib,concurrent.futures,io,json
from pypdf import PdfReader
ROOT=pathlib.Path('work/last25');ROOT.mkdir(exist_ok=True)
codes=['PA.NUS.FCRF','PX.REX.REER','BN.CAB.XOKA.CD','BN.CAB.XOKA.GD.ZS','FI.RES.TOTL.CD','FI.RES.TOTL.MO','LP.LPI.OVRL.XQ','TM.TAX.MRCH.WM.AR.ZS','TM.TAX.MRCH.WM.FN.ZS','BX.TRF.CURR.CD.DT','BM.GSR.NFSV.CD','BX.GSR.TOTL.CD','BM.GSR.TOTL.CD','NE.GDI.FPUB.ZS']
urls={c:'https://api.worldbank.org/v2/country/MEX;THA/indicator/'+c+'?format=json&date=2020:2025' for c in codes}
urls['partnersref']='https://comtradeapi.un.org/files/v1/app/reference/partnerAreas.json'
for fl in ['X','M']:
 urls['partners'+fl]='https://comtradeapi.un.org/public/v1/preview/C/A/HS?'+urllib.parse.urlencode({'period':2025,'reporterCode':'484,764','cmdCode':'TOTAL','flowCode':fl,'partner2Code':0,'customsCode':'C00','motCode':0,'maxRecords':500})
urls['tivapage']='https://www.oecd.org/en/data/datasets/inter-country-input-output-tables.html'
exec(open('work/next50_fetch.py',encoding='utf8').read().split('def get(x):')[1].split('with concurrent')[0].join(['def get(x):','']))
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as e:list(e.map(get,urls.items()))
pathlib.Path('work/last25_urls.json').write_text(json.dumps(urls),encoding='utf8')
