exec(open('work/next50_fetch.py',encoding='utf8').read().split('with concurrent')[0])
urls={'bopmx':'https://www.banxico.org.mx/publicaciones-y-prensa/balanza-de-pagos/%7B2B090B4F-93AD-8D31-D990-503EB891E1D7%7D.pdf','importsMx':'https://www.inegi.org.mx/app/tabulados/default.html?nc=559','rdindex':'https://www.rd.go.th/22590.html'}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as e:list(e.map(get,urls.items()))
