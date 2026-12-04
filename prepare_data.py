import json,pathlib,zipfile,xml.etree.ElementTree as E
root=pathlib.Path(__file__).resolve().parents[2];work=root/'work';out=pathlib.Path(__file__).parent/'dist';n={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
z=zipfile.ZipFile(r'C:\Users\saman\Downloads\Matriz_Maestra_Macro_200_Indicadores.xlsx');ss=[''.join(x.itertext())for x in E.fromstring(z.read('xl/sharedStrings.xml')).findall('s:si',n)]
def value(c):
 if c.get('t')=='s':return ss[int(c.find('s:v',n).text)]
 if c.get('t')=='inlineStr':return ''.join(c.find('s:is',n).itertext())
 v=c.find('s:v',n);return v.text if v is not None else ''
rows={}
for r in E.fromstring(z.read('xl/worksheets/sheet2.xml')).findall('s:sheetData/s:row',n):
 d={''.join(filter(str.isalpha,c.get('r'))):value(c)for c in r};a=[d.get(chr(65+i),'')for i in range(26)]
 if a[0].isdigit() and a[3]:rows[a[3]]=a
formats={}
for name in ['aligned_values.json','invest_values.json','next50_values.json','final50_values.json','last25_values.json']:
 j=json.loads((work/name).read_text(encoding='utf8'));groups=[j]if isinstance(j,list)else[j['main'],j['updates']]
 if isinstance(j,dict):formats.update(j.get('formats',{}))
 for group in groups:
  for a in group:
   if len(a)==26 and str(a[0]).isdigit():rows[a[3]]=a
def display(v,code,col):
 if isinstance(v,(int,float)):
  pct='%'in formats.get(code,{}).get(str(col),'');return (f'{v*100:,.2f} %'if pct else f'{v:,.2f}').replace(',','~').replace('.',',').replace('~','.')
 return str(v or 'No disponible')
data=[]
for r in sorted(rows.values(),key=lambda r:int(r[0])):
 data.append(dict(number=int(r[0]),block=r[3].rstrip('0123456789'),code=r[3],name=r[4],topic=r[2],status=r[6],mexicoYear=str(r[7]or'ND'),mexico=display(r[8],r[3],8),thailandYear=str(r[9]or'ND'),thailand=display(r[10],r[3],10),condition=r[11],concept=r[12],mexicoAnalysis=r[13],thailandAnalysis=r[14],comparison=r[15],conclusion=r[16],sources=r[17],method=r[18],observation=r[25]))
assert len(data)==200 and len({r['code']for r in data})==200
(out/'data.json').write_text(json.dumps(data,ensure_ascii=False),encoding='utf8');print('200 indicadores; completos:',sum(x['status']=='Completo'for x in data))
