import pathlib,json,urllib.request,concurrent.futures
p=pathlib.Path(__file__).parent/'gdp-research';p.mkdir(exist_ok=True)
codes=['NY.GDP.DISC.CN','NY.GDP.MKTP.CN','NE.CON.TOTL.CD','NE.CON.PRVT.CN','NE.CON.GOVT.CN','NE.GDI.TOTL.CN','NE.EXP.GNFS.CN','NE.IMP.GNFS.CN']
def get(c):
 u='https://api.worldbank.org/v2/country/MEX;THA/indicator/'+c+'?format=json&date=2023:2025&per_page=100'
 try:
  b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read();(p/(c+'.json')).write_bytes(b);j=json.loads(b);print(c,[(x['countryiso3code'],x['date'],x['value'])for x in j[1]if x['date']=='2025'],flush=True)
 except Exception as e:print(c,e,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=5)as pool:list(pool.map(get,codes))
