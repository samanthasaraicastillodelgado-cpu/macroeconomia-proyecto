import zipfile,xml.etree.ElementTree as E,json
from pathlib import Path
n={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def read(file,sheet):
 z=zipfile.ZipFile(file);ss=[''.join(x.itertext()) for x in E.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si',n)] if 'xl/sharedStrings.xml' in z.namelist() else []
 def v(c):
  if c.get('t')=='s':return ss[int(c.find('m:v',n).text)]
  if c.get('t')=='inlineStr':return ''.join(c.find('m:is',n).itertext())
  x=c.find('m:v',n);return x.text if x is not None else ''
 tree=E.fromstring(z.read('xl/worksheets/'+sheet+'.xml')); rows={}
 for r in tree.findall('m:sheetData/m:row',n):
  d={''.join(filter(str.isalpha,c.get('r'))):v(c) for c in r};rows[int(r.get('r'))]=[d.get(chr(65+i),'') for i in range(26)]
 assert not tree.findall('.//m:c[@t="e"]',n)
 return rows
s=json.loads(Path('work/next50_schema.json').read_text(encoding='utf-8'))
o=read('outputs/I26-G25/I26_I50_G01_G25_Columnas_Matriz_Maestra.xlsx','sheet1')
assert len(o)==51 and o[1]==s['headers']
for i,r in enumerate(s['rows']):assert o[i+2][:6]==r[:6]
m=read(r'C:\Users\saman\Downloads\Matriz_Maestra_Macro_200_Indicadores.xlsx','sheet2')
assert m[79][3]=='I26' and m[128][3]=='G25'
assert [m[i][:6] for i in range(79,129)]==[o[i][:6] for i in range(2,52)]
print('Export verified: 50 rows, exact headers/names/order; copy A2:Z51 to master A79:Z128. 13 complete, 37 require further data or harmonization.')
