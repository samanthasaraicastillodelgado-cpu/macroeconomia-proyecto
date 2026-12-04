import urllib.request,json,pathlib,concurrent.futures,re
from pypdf import PdfReader
import io
ROOT=pathlib.Path(__file__).parent
urls_old={
'tpso':'https://www.tpso.go.th/document/2610-0000000006',
'yearbook':'https://www.nso.go.th/public/e-book/Statistical-Yearbook/SYB-2026_webPage/Page_SYB_EN.html',
'ses':'https://www.nso.go.th/nsoweb/storage/survey_detail/2026/20260505141117_96690.pdf',
'endutih':'https://www.inegi.org.mx/contenidos/programas/endutih/2025/doc/presentacion_endutih2025.pdf',
'enigh':'https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2025/enigh/ENIGH2024_RR.pdf',
'emec':'https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/emec/emec2026_09.pdf',
'enco':'https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/enco/ENCO2026_10.pdf',
'cards':'https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?language=ENG&reportID=757',
'credit':'https://www.banxico.org.mx/SieInternet/consultarDirectorioInternetAction.do?accion=consultarCuadro&idCuadro=CF303&locale=es',
'wdiusd':'https://api.worldbank.org/v2/country/MEX;THA/indicator/BX.TRF.PWKR.CD.DT?format=json&date=2024:2025',
'wdicpi':'https://api.worldbank.org/v2/country/MEX;THA/indicator/FP.CPI.TOTL?format=json&date=2024:2025',
}
urls={
'wdi_population':'https://api.worldbank.org/v2/country/MEX;THA/indicator/SP.POP.TOTL?format=json&date=2024:2025',
'wdi_fx':'https://api.worldbank.org/v2/country/THA/indicator/PA.NUS.FCRF?format=json&date=2025',
'wdi_rem_share':'https://api.worldbank.org/v2/country/MEX;THA/indicator/BX.TRF.PWKR.DT.GD.ZS?format=json&date=2024:2025',
'ref':'https://www.banxico.org.mx/publicaciones-y-prensa/reportes-sobre-el-sistema-financiero/%7B86FBB07E-F883-0A38-2110-3C736DB0760E%7D.pdf',
'thai_bop':'https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=645&language=ENG',
'thai_loans':'https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=1015&language=ENG',
'sener':'https://sidof.segob.gob.mx/notas/docFuente/5770297',
'mex_cards':'https://www.banxico.org.mx/publicaciones-y-prensa/rib-tarjetas-de-credito/%7BEDFAC909-76C7-749D-778B-859D724250E2%7D.pdf',
}
def get(item):
 k,u=item
 try:
  b=urllib.request.urlopen(u,timeout=45).read()
  if b.startswith(b'%PDF'):
   ROOT.joinpath(k+'.pdf').write_bytes(b)
   t='\n'.join('PAGE '+str(i+1)+'\n'+(p.extract_text() or '') for i,p in enumerate(PdfReader(io.BytesIO(b)).pages))
  else:t=b.decode('utf-8',errors='replace')
  ROOT.joinpath(k+'.txt').write_text(t,encoding='utf-8')
  print(k,'OK',len(t))
 except Exception as e:print(k,'ERROR',str(e))
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:list(ex.map(get,urls.items()))
