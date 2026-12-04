import pathlib,re,html,json
p=pathlib.Path('work/next50');s=p.joinpath('bmapress.txt').read_text(encoding='utf8') if p.joinpath('bmapress.txt').exists() else ''
for row in re.findall(r'<tr[^>]*>(.*?)</tr>',s,re.S):
 if '07/01/26' in row or '7/1/26' in row:
  print(re.findall(r'href="([^"]+)"',row))
s=pathlib.Path('work/invest/botbop.txt').read_text(encoding='utf8')
for row in re.findall(r'<tr[^>]*>(.*?)</tr>',s,re.S):
 t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',row)))
 if re.match(r'\s*104\s',t):print(t)
