exec(open('work/next50_fetch.py',encoding='utf8').read().split('with concurrent')[0])
urls={'bma2025':'https://www.thaibma.or.th/doc/press/y2026/Doc012026.pdf','bmaPress2025':'https://www.thaibma.or.th/doc/press/y2026/Press012026.pdf'}
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as e:list(e.map(get,urls.items()))
