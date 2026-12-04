import pathlib,re,html,json
s=pathlib.Path('work/invest/botbop.txt').read_text(encoding='utf8')
for row in re.findall(r'<tr[^>]*>(.*?)</tr>',s,re.S):
 t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',row)));m=re.match(r'\s*(\d+)\s',t)
 if m and 105<=int(m[1])<=118:print(t[:260])
print('MX capital imports',sum([4580.3,4373.6,4645.5,4731.1,4591.7,4437.6,5101.3,4695.4,4615.4,5036.7,4364.0,5072.0]))
