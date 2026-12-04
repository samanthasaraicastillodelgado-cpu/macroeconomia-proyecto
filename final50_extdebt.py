import urllib.request,ssl,re,html,pathlib
u='https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=659&language=ENG';s=urllib.request.urlopen(u,timeout=25,context=ssl._create_unverified_context()).read().decode();pathlib.Path('work/final50/extdebt.txt').write_text(s,encoding='utf8')
rows=[re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',r))) for r in re.findall(r'<tr[^>]*>(.*?)</tr>',s,re.S)];pathlib.Path('work/final50/extdebt_clean.txt').write_text('\n'.join(rows),encoding='utf8');print(ascii('\n'.join(rows)[-8000:]))
