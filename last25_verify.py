import json,pathlib,zipfile,xml.etree.ElementTree as E,math
exec(open('work/next50_verify.py',encoding='utf8').read().split('s=json.loads')[0])
out='outputs/XM26-XM50/XM26_XM50_y_Seguimiento_Pendientes.xlsx'
a,b=read(out,'sheet1'),read(out,'sheet2');master=read(r'C:\Users\saman\Downloads\Matriz_Maestra_Macro_200_Indicadores.xlsx','sheet2');data=json.loads(pathlib.Path('work/last25_values.json').read_text(encoding='utf8'))
assert len(a)==26 and len(b)==80
assert a[1]==b[1]==master[3]
loc={r[3]:i for i,r in master.items()}
for ix,r in a.items():
 if ix==1:continue
 assert r[:6]==master[loc[r[3]]][:6],r[3]
for ix,r in b.items():
 if ix==1:continue
 assert r[:6]==master[loc[r[3]]][:6],r[3]
assert master[179][3]=='XM26' and master[203][3]=='XM50'
for tab,source in [(a,data['main']),(b,data['updates'])]:
 for i,row in enumerate(source,1):
  for j,v in enumerate(row):
   if isinstance(v,(int,float)):assert math.isclose(float(tab[i][j]),v,rel_tol=1e-12,abs_tol=1e-12),(i,j)
   else:assert tab[i][j]==v,(i,j)
z=zipfile.ZipFile(out)
for s in ['sheet1','sheet2']:
 root=E.fromstring(z.read('xl/worksheets/'+s+'.xml'));print(s,'panes',[x.attrib for x in root.findall('.//m:pane',n)],'cells',len(root.findall('.//m:c',n)))
assert len({r[3] for r in data['updates'][1:]})==79
print('Verified exact master columns, names and A:F metadata; 25 new rows and 79 prior pending records, no duplicate codes; 21+5 closed and 78 unresolved across this workbook.')
print('Copy new A2:Z26 -> master A179:Z203. Update rows by code, not as a contiguous block.')
print('Closed previous:',[(r[3],loc[r[3]])for r in data['updates'][1:]if r[6]=='Completo'])
