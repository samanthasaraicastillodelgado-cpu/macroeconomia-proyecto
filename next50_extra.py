exec(open('work/next50_fetch.py',encoding='utf8').read().split('with concurrent')[0])
urls={
'mof':'https://dataservices.mof.go.th/menu3?id=2&lang=en',
'cpactivities':'https://www.cuentapublica.hacienda.gob.mx/work/models/CP/2025/tomo/II/MAT_Print.I50.02.CON_EA_GF.pdf',
'set':'https://media.set.or.th/set/Documents/2026/May/SET_56-1_OneReport_2025_EN.pdf',
'mining':'https://www.camimex.org.mx/application/files/1717/5443/5375/02_Situacion_2025.pdf',
'bizmx':'https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/ice/ICE2026_10.pdf',
'bcmx':'https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/bcm/bcm2026_01.pdf',
'rates':'https://www.bot.or.th/en/our-roles/monetary-policy/mpc-publication/Monetary-Policy-Decision.html',
}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as e:list(e.map(get,urls.items()))
