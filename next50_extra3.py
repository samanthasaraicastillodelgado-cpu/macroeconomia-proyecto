exec(open('work/next50_fetch.py',encoding='utf8').read().split('with concurrent')[0])
urls={'rdAnnual':'https://interapp.rd.go.th/ebook/report2025-ebook/Annual_Report_2025.pdf','nrct':'https://en.nrct.go.th/RaD/detail/442','bmapress':'https://www.thaibma.or.th/EN/Investors/Individual/Press/PressRelease.aspx','sme':'https://www.sme.go.th/uploads/file/20240919-124025_SME_Annual_lowres_final.pdf'}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as e:list(e.map(get,urls.items()))
