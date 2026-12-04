import pathlib,re,html
s=pathlib.Path('work/next50/thaiFiscal.txt').read_text(encoding='utf8')
for name,body in re.findall(r'<select[^>]*name="([^"]+)"[^>]*>(.*?)</select>',s,re.S):
 print(name, re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',body))[:450]);print(re.findall(r'<option[^>]*value="([^"]*)"[^>]*>(.*?)</option>',body,re.S)[:6])
for t in re.findall(r'<input[^>]+>',s):
 if 'submit' in t:print(t[:250])
