import pathlib,re,html,json,urllib.request,urllib.parse,concurrent.futures,xml.etree.ElementTree as E
p=pathlib.Path('work/last25');clean=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',s))).strip()
for name,words in [('bopThai',['Secondary','Other capital','Direct investment','Equity','Reinvest']),('piiThai',['Net IIP','Net international'])]:
 raw=(p/(name+'.txt')).read_text(encoding='utf8')
 for row in re.findall(r'<tr[^>]*>.*?</tr>',raw,re.S):
  t=' | '.join(clean(c) for c in re.findall(r'<t[dh]\b[^>]*>(.*?)</t[dh]>',row,re.S|re.I))
  if any(w.lower() in t.lower() for w in words):print(name,t)
for name in ['NE.GDI.FPRV.ZS','NE.GDI.FTOT.ZS','NY.GDP.MKTP.CD']:
 j=json.loads((p/(name+'.txt')).read_text());print(name,[(x['countryiso3code'],x['date'],x['value'])for x in j[1]if x['date']=='2025'])
root=E.parse(p/'tivaDSD.txt').getroot()
for x in root.iter():
 if x.tag.endswith('Structure') or x.tag.endswith('Ref'):
  if 'id' in x.attrib: print(x.tag.split('}')[-1],x.attrib)
urls={'tivaFull':'https://sdmx.oecd.org/sti-public/rest/dataflow/OECD.STI.PIE/DSD_TIVA_MAINSH@DF_MAINSH/1.1?references=all','privateMeta':'https://databank.worldbank.org/metadataglossary/world-development-indicators/series/NE.GDI.FPRV.ZS','tariffMeta':'https://databank.worldbank.org/metadataglossary/world-development-indicators/series/TM.TAX.MRCH.WM.AR.ZS','reservesMeta':'https://databank.worldbank.org/metadataglossary/world-development-indicators/series/FI.RES.TOTL.MO'}
def get(x):
 k,u=x
 try:b=urllib.request.urlopen(u,timeout=35).read();(p/(k+'.txt')).write_bytes(b);print('FETCH',k,len(b))
 except Exception as e:print(k,e)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:list(ex.map(get,urls.items()))
