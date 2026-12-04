exec(open('work/next50_fetch.py',encoding='utf8').read().split('with concurrent')[0])
urls={
'mofyear':'https://dataservices.mof.go.th/api/data/income/get_data_overview?sort=desc&from=2025-01-01&to=2025-12-01&freq=year',
'moftax':'https://mfoc.mof.go.th/api/income/gov/net_income_department?freq=budget_year_acc&from=2025-09-01&lang=en',
'mofdetail':'https://mfoc.mof.go.th/api/income/gov/net_income_department_detail?type=rd&freq=budget_year_acc&from=2025-09-01&lang=en',
'FD.AST.PRVT.GD.ZS':'https://api.worldbank.org/v2/country/MEX;THA/indicator/FD.AST.PRVT.GD.ZS?format=json&date=2022:2025',
'bsi':'https://www.bot.or.th/en/thai-economy/econ-publication/bsi-business-sentiment-index.html',
'cashflow':'https://www.banxico.org.mx/publicaciones-y-prensa/balanza-de-pagos/%7BDEF24F11-5EDE-C55B-1235-4496451D1259%7D.pdf',
}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as e:list(e.map(get,urls.items()))
