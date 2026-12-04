import json,pathlib
p=pathlib.Path('work');r={}
for file in ['aligned_values.json','invest_values.json','next50_values.json']:
 a=json.loads((p/file).read_text(encoding='utf8'))
 if isinstance(a,dict): print('dict',file);continue
 for x in a:
  if len(x)==26 and str(x[0]).isdigit():r[x[3]]=x
a=json.loads((p/'final50_values.json').read_text(encoding='utf8'))
for x in a['main'][1:]+a['updates'][1:]:r[x[3]]=x
pending=[x for x in r.values() if x[6]!='Completo'];print('Prior records',len(r),'Pending',len(pending))
for x in pending: print(x[3],ascii(x[4]),'|',ascii(str(x[10])[:140]))
(p/'pending_inventory.json').write_text(json.dumps({'all':list(r.values()),'pending':pending},ensure_ascii=False),encoding='utf8')
