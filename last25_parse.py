import pathlib,json
p=pathlib.Path('work/last25')
for f in p.glob('*.txt'):
 if '.' not in f.stem:continue
 try:
  j=json.loads(f.read_text());a=j[1];vals={c:{x['date']:x['value'] for x in a if x['countryiso3code']==c and x['value'] is not None} for c in ['MEX','THA']};print(f.stem,vals)
 except:pass
for fl in ['X','M']:
 try:
  j=json.loads(p.joinpath('partners'+fl+'.txt').read_text());a=j['data'];print(fl,'count',len(a))
  for c in [484,764]:
   b=[x for x in a if x['reporterCode']==c];print(c,'records',len(b),'top',[(x['partnerCode'],x['primaryValue']/1e6)for x in sorted(b,key=lambda x:x['primaryValue'],reverse=True)[:6]])
 except Exception as e:print(str(e))
j=json.loads(p.joinpath('partnersref.txt').read_text());print('ref sample',str(j)[:500])
