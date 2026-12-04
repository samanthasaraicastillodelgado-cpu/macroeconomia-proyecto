exec(open('work/next50_fetch.py',encoding='utf8').read().split('urls={')[0])
ROOT=pathlib.Path('work/final50');ROOT.mkdir(exist_ok=True)
urls={
'mxdebt':'https://www.finanzaspublicas.hacienda.gob.mx/work/models/Finanzas_Publicas/docs/congreso/infotrim/2025/ivt/03aedp/itapdpdc_202504.pdf',
'mxfiscal':'https://www.finanzaspublicas.hacienda.gob.mx/work/models/Finanzas_Publicas/docs/congreso/infotrim/2025/ivt/01inf/itindc_202504.pdf',
'mxmonthly':'https://www.finanzaspublicas.hacienda.gob.mx/work/models/Finanzas_Publicas/docs/congreso/fp/2025/FP_202512.pdf',
'mxcomex':'https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/comext_o/balcom_o2026_01.pdf',
'pdmo':'https://www2.pdmo.go.th/en/public-debt/debt-outstanding',
'pdmoreport':'https://www.pdmo.go.th/en/monthly-public-debt-report',
'pdmoissue':'https://www.pdmo.go.th/en/new-government-loans-and-debt-restructuring',
'trademap':'https://www.trademap.org/',
}
codes=['NE.EXP.GNFS.CD','NE.IMP.GNFS.CD','NE.RSB.GNFS.ZS','NE.TRD.GNFS.ZS','NE.EXP.GNFS.KD.ZG','NE.IMP.GNFS.KD.ZG','TT.PRI.MRCH.XD.WD','TX.VAL.MANF.CD.WT','TX.VAL.MANF.ZS.UN','TX.VAL.TECH.MF.ZS','BX.GSR.NFSV.CD','BX.GSR.TRVL.CD','BX.GSR.CCIS.CD','BX.GSR.FINS.CD','TX.VAL.MRCH.CD.WT','TM.VAL.MRCH.CD.WT','MS.MIL.XPND.GD.ZS','GC.BAL.CASH.GD.ZS','GC.DOD.TOTL.GD.ZS','GC.XPN.INTP.GD.ZS','NY.GDP.MKTP.CD']
urls.update({c:'https://api.worldbank.org/v2/country/MEX;THA/indicator/'+c+'?format=json&date=2022:2025' for c in codes})
exec(open('work/next50_fetch.py',encoding='utf8').read().split('def get(x):')[1].split('with concurrent')[0].join(['def get(x):','']))
with concurrent.futures.ThreadPoolExecutor(max_workers=7) as e:list(e.map(get,urls.items()))
pathlib.Path('work/final50_urls.json').write_text(json.dumps(urls),encoding='utf8')
