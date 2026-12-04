import json,pathlib,zipfile,io,xml.etree.ElementTree as E,sys
sys.path.insert(0,str(pathlib.Path('work/vendor').resolve()))
import pandas as pd
import re,html
p=pathlib.Path('work/last25')
refs=json.loads((p/'partnersref.txt').read_text())['results'];ref={int(x['PartnerCode']):x for x in refs if str(x['PartnerCode']).isdigit()}
trade={}
for fl in ['X','M']:
 a=json.loads((p/f'partners{fl}.txt').read_text())['data']
 for co in [484,764]:
  b=[x for x in a if x['reporterCode']==co];world=next(x['primaryValue'] for x in b if x['partnerCode']==0)
  partners=[x for x in b if x['partnerCode']!=0 and not ref.get(x['partnerCode'],{}).get('isGroup',False)]
  positive=[x for x in partners if x['primaryValue']>0];top=max(positive,key=lambda x:x['primaryValue'])
  print(fl,co,'world',world,'sum',sum(x['primaryValue'] for x in partners),'top',ref[top['partnerCode']]['PartnerDesc'],top['primaryValue'],'share',top['primaryValue']/world,'count',len(positive),'ISO3countries',sum(len(ref[x['partnerCode']]['PartnerCodeIsoAlpha3'])==3 for x in positive),'HHI',sum((x['primaryValue']/world)**2 for x in partners)*10000)
  trade[str(co)+fl]={'world':world,'partners':partners,'top':top,'hhi':sum((x['primaryValue']/world)**2 for x in partners)*10000,'count':len(positive)}
z=zipfile.ZipFile(p/'cepii.raw');print('cepii',z.namelist());d=pd.read_excel(z.open(z.namelist()[0]));print('dist cols',d.columns.tolist())
for co,iso in [(484,'MEX'),(764,'THA')]:
 partners=trade[str(co)+'M']['partners'];sub=d[d.iso_o==iso].set_index('iso_d');s=0;w=0
 for x in partners:
  dest=ref[x['partnerCode']]['PartnerCodeIsoAlpha3']
  if dest in sub.index and str(sub.loc[dest,'distw'])!='.':
   weight=x['primaryValue'];s+=weight*float(sub.loc[dest,'distw']);w+=weight
 print('distance',iso,s/w,'coverage',w/trade[str(co)+'M']['world']);trade[str(co)+'M']['distance']=s/w;trade[str(co)+'M']['distancecoverage']=w/trade[str(co)+'M']['world']
(p/'trade_summary.json').write_text(json.dumps(trade))
for f,term in [('NPLthai','Credit Card'),('bopThai','Secondary'),('piiThai','Net IIP'),('rtaThai','Thailand'),('rtaMexico','Mexico')]:
 raw=(p/(f+'.txt')).read_text(encoding='utf8');clean=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',s))).strip();lines=clean(raw)
 (p/(f+'_clean.txt')).write_text(lines,encoding='utf8')
 for tr in re.findall(r'<tr\b[^>]*>.*?</tr>',raw,re.S|re.I):
  t=' | '.join(clean(c) for c in re.findall(r'<t[dh]\b[^>]*>(.*?)</t[dh]>',tr,re.S|re.I))
  if term.lower() in t.lower() or any(s in t for s in ['Q4/2025','Q1/2026','2025 p']):print(f,t[:1800])
print('bis',(p/'bis.txt').read_text()[:2200])
root=E.parse(p/'tivaDSD.txt').getroot()
for x in root.iter():
 if x.tag.endswith('Dimension'):print('dim',x.attrib,[(a.tag.split('}')[-1],a.attrib)for a in x.iter() if a.tag.endswith('Ref')])
for x in root.iter():
 if x.tag.endswith('Code'):
  names=[a.text for a in x if a.tag.endswith('Name')]
  if any(any(w in (n or '').lower() for w in ['foreign','domestic','total','gross exports']) for n in names):print('tivaCode',x.attrib,names)
old=json.loads(pathlib.Path('work/pending_inventory.json').read_text(encoding='utf8'))
for r in old['pending']:
 if r[3] in ['I01','I20','I22','I48','C33','G39','G01','G06','G10','G11','G12','G13','G14','G21','XM17','XM19','XM23','XM24','XM25']:print('PENDING',r[3],json.dumps(r[4:21],ensure_ascii=False))
