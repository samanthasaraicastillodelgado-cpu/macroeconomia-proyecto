import pathlib,json,re,html
p=pathlib.Path('work/next50')
a=json.loads(p.joinpath('mof2025month.txt').read_text())
print('Mof keys',a.keys());items=a.get('items',[]);print('months',len(items));print(json.dumps(items[0] if items else a,ensure_ascii=True))
if items:
 sums={k:sum(float(x.get(k) or 0) for x in items) for k in items[0] if isinstance(items[0][k],(int,float)) or (isinstance(items[0][k],str) and re.fullmatch(r'-?\d+(\.\d+)?',items[0][k]))};print(sums);p.joinpath('mof2025sums.json').write_text(json.dumps(sums))
s=p.joinpath('cashAnnual.txt').read_text(encoding='utf8')
for row in re.findall(r'<tr[^>]*>(.*?)</tr>',s,re.S):
 t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',row)))
 if re.match(r' \d+ ',t):print(t[:350])

