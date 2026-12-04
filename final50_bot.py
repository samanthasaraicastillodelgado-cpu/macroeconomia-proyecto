exec(open('work/next50_post.py',encoding='utf8').read().split('for name,report')[0])
R=pathlib.Path('work/final50')
for name,report in [('gfsAnnual',975)]:
 try:
  url=f'https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID={report}&language=ENG'
  s=op.open(url,timeout=25).read().decode('utf8');d=fields(s);d.update({'drpPeriod':'YR','__EVENTTARGET':'drpPeriod','__EVENTARGUMENT':''})
  s=op.open(url,urllib.parse.urlencode(d).encode(),timeout=25).read().decode('utf8');d=fields(s);d.update({'drpPeriod':'YR','drpFromYear':'2024xxxx','drpToYear':'2025xxxx','btnSubmit':'Submit','__EVENTTARGET':'','__EVENTARGUMENT':''})
  s=op.open(url,urllib.parse.urlencode(d).encode(),timeout=25).read().decode('utf8');R.joinpath(name+'.txt').write_text(s,encoding='utf8')
  lines=[re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',row))) for row in re.findall(r'<tr[^>]*>(.*?)</tr>',s,re.S)]
  R.joinpath(name+'_clean.txt').write_text('\n'.join(lines),encoding='utf8');print(name,len(lines))
 except Exception as e:print(name,str(e))
