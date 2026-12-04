import json,pathlib,re,html
p=pathlib.Path('work/next50')
for f in p.glob('*.txt'):
 if f.name[0:3] not in ['NV.','FS.','CM.','IP.','GB.','SL.','GC.','NE.','SE.','SH.','NY.']:continue
 try:
  a=json.loads(f.read_text(encoding='utf8'))[1]
  print(f.stem,[(x['country']['value'],x['date'],x['value']) for x in a if x['value'] is not None][:8])
 except:pass
for name in ['mof','thaiFiscal']:
 f=p.joinpath(name+'.txt')
 if not f.exists():continue
 t=f.read_text(encoding='utf8')
 if name=='mof':
  for x in re.findall(r'<script[^>]*src=[\"\']([^\"\']+)',t):print('SCRIPT',x)
  for line in t.splitlines():
   if any(x in line for x in ['ajax','url:','api/','menu3','data_date','from_date']):print(line[:400])
 else:
  for row in re.findall(r'<tr[^>]*>(.*?)</tr>',t,re.S):
   line=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',row)))
   if any(x in line for x in ['Compensation','Goods','Taxes','Revenue','nonfinancial','Expense','Social']):print(line[:260])
