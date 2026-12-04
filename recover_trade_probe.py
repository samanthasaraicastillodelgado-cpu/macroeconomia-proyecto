import json,pathlib,zipfile,sys,urllib.request
sys.path.insert(0,str(pathlib.Path('work/vendor').resolve()))
import pandas as pd
p=pathlib.Path('work/last25')
refs={int(x['PartnerCode']):x for x in json.loads((p/'partnersref.txt').read_text())['results'] if str(x['PartnerCode']).isdigit()}
a=json.loads((p/'partnersM.txt').read_text())['data']
z=zipfile.ZipFile(p/'cepii.raw');d=pd.read_excel(z.open(z.namelist()[0]))
for co,iso in [(484,'MEX'),(764,'THA')]:
 sub=d[d.iso_o==iso].set_index('iso_d'); missing=[]
 for x in a:
  if x['reporterCode']!=co or x['partnerCode']==0:continue
  dest=refs[x['partnerCode']]['PartnerCodeIsoAlpha3']
  if dest not in sub.index or str(sub.loc[dest,'distw'])=='.': missing.append((x['partnerCode'],dest,refs[x['partnerCode']]['PartnerDesc'],x['primaryValue']))
 print(iso, sorted(missing,key=lambda x:-x[-1])[:20])
url='https://www.wto.org/english/res_e/reser_e/ersd202502_e.pdf'
try:
 b=urllib.request.urlopen(url,timeout=25).read();pathlib.Path('work/trade_preferences.pdf').write_bytes(b)
 import pymupdf
 doc=pymupdf.open(stream=b,filetype='pdf');t='\n'.join(p.get_text() for p in doc);pathlib.Path('work/trade_preferences.txt').write_text(t,encoding='utf8');print('PDF fetched',len(t))
except Exception as e:print(type(e).__name__,str(e))
