import pathlib,urllib.request,concurrent.futures,json,time
p=pathlib.Path('work/last25')
urls={
'bis':'https://stats.bis.org/api/v1/data/WS_EER/M.R.B.MX+TH?startPeriod=2025-01&endPeriod=2025-12&format=csv',
'tivaDSD':'https://sdmx.oecd.org/public/rest/v1/dataflow/OECD.STI.PIE/DSD_TIVA_MAINSH@DF_MAINSH/1.1?references=all',
'bopThai':'https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=1022&language=ENG',
'piiThai':'https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=814&language=ENG',
'NE.GDI.FPRV.ZS':'https://api.worldbank.org/v2/country/MEX;THA/indicator/NE.GDI.FPRV.ZS?format=json&date=2020:2025',
'NE.GDI.FTOT.ZS':'https://api.worldbank.org/v2/country/MEX;THA/indicator/NE.GDI.FTOT.ZS?format=json&date=2020:2025',
'NY.GDP.MKTP.CD':'https://api.worldbank.org/v2/country/MEX;THA/indicator/NY.GDP.MKTP.CD?format=json&date=2020:2025'}
def get(x):
 k,u=x
 try:
  b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=45).read();(p/(k+'.txt')).write_bytes(b);print(k,len(b),flush=True)
 except Exception as e:print(k,str(e),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:list(ex.map(get,urls.items()))
(p/'extraurls.json').write_text(json.dumps(urls))
