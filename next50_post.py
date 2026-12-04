import urllib.request,urllib.parse,http.cookiejar,ssl,re,pathlib,html,json
R=pathlib.Path('work/next50')
jar=http.cookiejar.CookieJar(); op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar),urllib.request.HTTPSHandler(context=ssl._create_unverified_context()))
def fields(s):
 d={}
 for tag in re.findall(r'<input[^>]*>',s):
  a=dict(re.findall(r'(\w+)="([^"]*)"',tag))
  if a.get('type')=='hidden' and 'name' in a:d[a['name']]=html.unescape(a.get('value',''))
 for name,body in re.findall(r'<select[^>]*name="([^"]+)"[^>]*>(.*?)</select>',s,re.S):
  opts=re.findall(r'<option([^>]*)>(.*?)</option>',body,re.S)
  for a,b in opts:
   if 'selected' in a:
    m=re.search(r'value="([^"]*)"',a)
    if m:d[name]=html.unescape(m[1])
 return d
for name,report in [('cashAnnual',822),('importsAnnual',977)]:
 try:
  url=f'https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID={report}&language=ENG'
  s=op.open(url,timeout=25).read().decode('utf8');d=fields(s);d.update({'drpPeriod':'YR','__EVENTTARGET':'drpPeriod','__EVENTARGUMENT':''})
  s=op.open(url,urllib.parse.urlencode(d).encode(),timeout=25).read().decode('utf8');d=fields(s);d.update({'drpPeriod':'YR','drpFromYear':'2024xxxx','drpToYear':'2025xxxx','btnSubmit':'Submit','__EVENTTARGET':'','__EVENTARGUMENT':''})
  s=op.open(url,urllib.parse.urlencode(d).encode(),timeout=25).read().decode('utf8');R.joinpath(name+'.txt').write_text(s,encoding='utf8')
  for row in re.findall(r'<tr[^>]*>(.*?)</tr>',s,re.S):
   t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',row)))
   if any(k in t for k in ['2025','Capital goods','Compensation','Revenue','Taxes','Goods and services','Social','expense']):print(name,t[:260])
 except Exception as e:print(name,str(e))
