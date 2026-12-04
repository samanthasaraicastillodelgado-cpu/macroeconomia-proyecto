import json,pathlib
p=pathlib.Path('work/next50')
for c in ['SL.TLF.TOTL.IN','SL.UEM.TOTL.ZS','SL.SRV.EMPL.ZS']:
 a=json.loads(p.joinpath(c+'.txt').read_text())[1]
 vals={x['countryiso3code']:x['value'] for x in a if x['date']=='2025'}
 if c=='SL.TLF.TOTL.IN':lf=vals
 elif c=='SL.UEM.TOTL.ZS':un=vals
 else:sv=vals
print('Employment services',{k:lf[k]*(1-un[k]/100)*sv[k]/100/1e6 for k in lf})
print('Gov shares',9594270.5/35255452.916*100,3626922/18973709*100)
print('Current shares',(6907332.5-769961.8-504276.1)/35255452.916*100,3046164/18973709*100)
print('Prog share',6907332.5/9594270.5*100)
print('Nonprog',9594270.5-6907332.5)
