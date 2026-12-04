import urllib.request,urllib.parse,ssl,pathlib,concurrent.futures,io,json
from pypdf import PdfReader
ROOT=pathlib.Path('work/final50')
urls={'oecdAsia':'https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/07/revenue-statistics-in-asia-and-the-pacific-2025_41473d6a/6c04402f-en.pdf','vrrxls':'https://stat.link/dzuycm','imfThai':'https://www.imf.org/-/media/files/publications/cr/2026/english/1thaea2026001-print-pdf.pdf','treasury':'https://thailand.prd.go.th/en/content/category/detail/id/48/iid/393137'}
exec(open('work/next50_fetch.py',encoding='utf8').read().split('def get(x):')[1].split('with concurrent')[0].join(['def get(x):','']))
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as e:list(e.map(get,urls.items()))
pathlib.Path('work/final50_lasturls.json').write_text(json.dumps(urls),encoding='utf8')
