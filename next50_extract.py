exec(open('work/master_schema.py',encoding='utf8').read().split('rows=[]')[0])
rows=[]
for row in E.fromstring(z.read('xl/worksheets/sheet2.xml')).findall('m:sheetData/m:row',n):
 d={''.join(filter(str.isalpha,c.get('r'))):value(c) for c in row}; vals=[d.get(chr(65+i),'') for i in range(26)]
 if row.get('r')=='3':headers=vals
 if vals[0].isdigit() and 76<=int(vals[0])<=125:rows.append(vals)
pathlib.Path('work/next50_schema.json').write_text(json.dumps({'headers':headers,'rows':rows},ensure_ascii=False),encoding='utf8')
for v in rows:print(v[3],v[4])
