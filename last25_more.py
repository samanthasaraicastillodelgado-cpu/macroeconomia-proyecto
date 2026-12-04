import urllib.request,urllib.parse,ssl,pathlib,concurrent.futures,io,json
from pypdf import PdfReader
ROOT=pathlib.Path('work/last25')
urls={
'partnersM':json.loads(pathlib.Path('work/last25_urls.json').read_text())['partnersM'],
'tivaMexico':'https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/06/trade-in-value-added-country-notes_b71e7fb9/mexico_95803fe2/a8e1043f-en.pdf',
'wtoTP':'https://www.wto.org/english/res_e/booksp_e/world_tariff_profiles25_e.pdf',
'wtoThaiReview':'https://www.wto.org/english/news_e/news_docs/s480_e.pdf',
'mxPII':'https://www.banxico.org.mx/publicaciones-y-prensa/posicion-de-inversion-internacional/%7B615D9E45-FDEE-247E-FFD3-4F71120BB4F5%7D.pdf',
'NPLthai':'https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=794&language=ENG',
'rtaThai':'https://rtais.wto.org/UI/PublicSearchByMemberResult.aspx?MemberCode=764&lang=1&redirect=1',
'rtaMexico':'https://rtais.wto.org/UI/PublicSearchByMemberResult.aspx?MemberCode=484&lang=1&redirect=1',
'cepii':'https://www.cepii.fr/distance/dist_cepii.zip',
'creditsQ42025':'https://www.bot.or.th/content/dam/bot/documents/en/news-and-media/news/2026/news-20260217.pdf',
}
exec(open('work/next50_fetch.py',encoding='utf8').read().split('def get(x):')[1].split('with concurrent')[0].join(['def get(x):','']))
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as e:list(e.map(get,urls.items()))
pathlib.Path('work/last25_moreurls.json').write_text(json.dumps(urls),encoding='utf8')
