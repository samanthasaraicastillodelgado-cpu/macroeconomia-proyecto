from pathlib import Path
import re,html
r=Path('work')
for k in ['credit','cards','tpso']:
 s=r.joinpath(k+'.txt').read_text(encoding='utf8')
 clean=lambda x: re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',x)))
 r.joinpath(k+'_clean.txt').write_text(clean(s),encoding='utf8')
 if k=='tpso':print('TPSO LINKS',re.findall(r'(?:href|src)=[\"\x27]([^\"\x27]+)',s))
 if k in ['credit','cards']:
  for tb in re.findall(r'<table\b.*?</table>',s,re.S):
   t=clean(tb)
   if ('consumo' in t.lower() or 'Number' in t or 'FEB' in t) and len(t)>100:print(k,t[:17000])
print('WDI',r.joinpath('wdiusd.txt').read_text())
print('ENCO',r.joinpath('enco.txt').read_text())
