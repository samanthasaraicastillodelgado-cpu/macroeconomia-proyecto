import urllib.request,pathlib,re,html,io,urllib.parse
from pypdf import PdfReader
p=pathlib.Path('work/last25')
for k,u in [('emec','https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/emec/emec2026_09.pdf'),('retailmeta','https://app.bot.or.th/BTWS_STAT/statistics/DownloadFile.aspx?file=EC_EI_032_ENG.PDF')]:
 try:
  b=urllib.request.urlopen(u,timeout=20).read();s='\n'.join(x.extract_text() or '' for x in PdfReader(io.BytesIO(b)).pages);(p/(k+'.txt')).write_text(s,encoding='utf8');print(k,len(s),flush=True)
 except Exception as e:print(k,e)
exec(pathlib.Path('work/next50_post.py').read_text().split('for name,report')[0].replace("R=pathlib.Path('work/next50')","R=pathlib.Path('work/last25')"))
u='https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=991&language=ENG'
try:
 s=op.open(u,timeout=20).read().decode('utf8');d=fields(s);print('selected',[(k,v)for k,v in d.items()if not k.startswith('__')]);print('months',re.findall(r'<select[^>]*name="drpFromMonth".*?</select>',s,re.S));d.update({'drpFromYear':'2025xxxx','drpToYear':'2026xxxx','drpFromMonth':'xxxx07xx','drpToMonth':'xxxx07xx','btnSubmit':'Submit','__EVENTTARGET':'','__EVENTARGUMENT':''})
 print('form',[(k,v)for k,v in d.items()if not k.startswith('__')])
 s=op.open(u,urllib.parse.urlencode(d).encode(),timeout=20).read().decode('utf8');(p/'retailboth.txt').write_text(s,encoding='utf8')
except Exception as e:print(e)

