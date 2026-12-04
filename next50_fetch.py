import urllib.request,ssl,pathlib,concurrent.futures,io,json
from pypdf import PdfReader
ROOT=pathlib.Path('work/next50');ROOT.mkdir(exist_ok=True)
urls={
'fiscal1':'https://www.finanzaspublicas.hacienda.gob.mx/work/models/Finanzas_Publicas/docs/congreso/infotrim/2025/ivt/02aefp/itapfp01_202504.pdf',
'fiscal2':'https://www.finanzaspublicas.hacienda.gob.mx/work/models/Finanzas_Publicas/docs/congreso/infotrim/2025/ivt/02aefp/itapfp02_202504.pdf',
'fiscal3':'https://www.finanzaspublicas.hacienda.gob.mx/work/models/Finanzas_Publicas/docs/congreso/infotrim/2025/ivt/02aefp/itapfp03_202504.pdf',
'fiscal4':'https://www.finanzaspublicas.hacienda.gob.mx/work/models/Finanzas_Publicas/docs/congreso/infotrim/2025/ivt/02aefp/itapfp04_202504.pdf',
'fiscal6':'https://www.finanzaspublicas.hacienda.gob.mx/work/models/Finanzas_Publicas/docs/congreso/infotrim/2025/ivt/02aefp/itapfp06_202504.pdf',
'sme':'https://www.sme.go.th/uploads/file/20240919-124025_SME_Annual_lowres_final.pdf',
'thaiFiscal':'https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=822&language=ENG',
'trademap':'https://www.trademap.org/',
}
codes=['NV.AGR.TOTL.ZS','NV.IND.TOTL.ZS','NV.SRV.TOTL.ZS','FS.AST.PRVT.GD.ZS','CM.MKT.LCAP.GD.ZS','CM.MKT.LDOM.NO','IP.PAT.RESD','GB.XPD.RSDV.GD.ZS','SL.SRV.EMPL.ZS','SL.TLF.TOTL.IN','SL.UEM.TOTL.ZS','GC.XPN.TOTL.GD.ZS','NE.CON.GOVT.ZS','SE.XPD.TOTL.GD.ZS','SH.XPD.GHED.GD.ZS','NY.GDP.MKTP.CN','BN.KLT.PRVT.CD','NE.GDI.STKB.CN']
for c in codes:urls[c]='https://api.worldbank.org/v2/country/MEX;THA/indicator/'+c+'?format=json&date=2022:2025'
def get(x):
 k,u=x
 for attempt in range(2):
  try:
   b=urllib.request.urlopen(u,timeout=25,context=ssl._create_unverified_context()).read();ROOT.joinpath(k+'.raw').write_bytes(b)
   t='\n'.join('PAGE '+str(i+1)+'\n'+(p.extract_text() or '') for i,p in enumerate(PdfReader(io.BytesIO(b)).pages)) if b.startswith(b'%PDF') else b.decode('utf8',errors='replace')
   ROOT.joinpath(k+'.txt').write_text(t,encoding='utf8');print(k,'OK',len(t));return
  except Exception as e:
   if attempt:print(k,'ERROR',str(e))
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as e:list(e.map(get,urls.items()))
