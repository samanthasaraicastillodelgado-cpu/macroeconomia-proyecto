exec(open('work/next50_fetch.py',encoding='utf8').read().split('with concurrent')[0])
urls={'bsiSep':'https://www.bot.or.th/content/dam/bot/documents/en/thai-economy/econ-publication/business-sentiment-index/bsi-reports/BSI-2026-09.pdf','bmv':'https://www.bmv.com.mx/docs-dig/informeAnual/el-negocio.html','mof2025month':'https://dataservices.mof.go.th/api/data/income/get_data_overview?sort=desc&from=2025-01-01&to=2025-12-01&freq=month'}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as e:list(e.map(get,urls.items()))
