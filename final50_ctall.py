import urllib.request,urllib.parse,ssl,json,pathlib
u='https://comtradeapi.un.org/public/v1/preview/C/A/HS?'+urllib.parse.urlencode({'period':'2025','reporterCode':'484,764','cmdCode':'AG2,TOTAL','flowCode':'X,M','partnerCode':0,'partner2Code':0,'customsCode':'C00','motCode':0,'maxRecords':500})
try:
 b=urllib.request.urlopen(u,timeout=40,context=ssl._create_unverified_context()).read();pathlib.Path('work/final50/ctall.json').write_bytes(b);j=json.loads(b);print('count',j.get('count'),j.get('error'));pathlib.Path('work/final50/ctall_url.txt').write_text(u)
except Exception as e:print(ascii(str(e)))
