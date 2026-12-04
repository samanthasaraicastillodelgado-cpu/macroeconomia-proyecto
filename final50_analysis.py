import pathlib,json,re,html
p=pathlib.Path('work/final50')
a=json.loads(p.joinpath('ctall.json').read_text())['data'];print('COMTRADE totals')
for c in [484,764]:
 for flow in ['X','M']:
  b={x['cmdCode']:x['primaryValue']/1e6 for x in a if x['reporterCode']==c and x['flowCode']==flow};p.joinpath(f'ct_{c}_{flow}.json').write_text(json.dumps(b))
  print(c,flow,{k:b.get(k) for k in ['TOTAL','27','84','85','87','10']},'HS01-24',sum(b.get(f'{i:02}',0) for i in range(1,25)),'HS01-15',sum(b.get(f'{i:02}',0) for i in range(1,16)),'HS25+26',b.get('25',0)+b.get('26',0))
for name,path in [('cash','work/next50/cashAnnual.txt'),('pdmoissue','work/final50/pdmoissue.txt'),('agro','work/final50/banxicoagro.txt')]:
 s=pathlib.Path(path).read_text(encoding='utf8');lines=[re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',row))) for row in re.findall(r'<tr[^>]*>(.*?)</tr>',s,re.S)];p.joinpath(name+'_clean.txt').write_text('\n'.join(lines),encoding='utf8')
 print(name,ascii('\n'.join(lines)[:1000]))
