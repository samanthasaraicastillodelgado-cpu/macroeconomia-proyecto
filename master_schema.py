import zipfile,xml.etree.ElementTree as E,json,pathlib
z=zipfile.ZipFile(r'C:\Users\saman\Downloads\Matriz_Maestra_Macro_200_Indicadores.xlsx')
n={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
ss=[''.join(x.itertext()) for x in E.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si',n)] if 'xl/sharedStrings.xml' in z.namelist() else []
def value(c):
 if c.get('t')=='s':return ss[int(c.find('m:v',n).text)]
 if c.get('t')=='inlineStr':return ''.join(c.find('m:is',n).itertext())
 v=c.find('m:v',n)
 return v.text if v is not None else ''
rows=[]
for row in E.fromstring(z.read('xl/worksheets/sheet2.xml')).findall('m:sheetData/m:row',n):
 d={''.join(filter(str.isalpha,c.get('r'))):value(c) for c in row}
 vals=[d.get(chr(65+i),'') for i in range(26)]
 if row.get('r')=='3':headers=vals
 if vals[3] in ['C%02d'%i for i in range(26,51)]:rows.append(vals)
pathlib.Path('work/master_schema.json').write_text(json.dumps({'headers':headers,'rows':rows},ensure_ascii=False),encoding='utf8')
print(json.dumps({'headers':headers,'sample':rows[0],'last':rows[-1]},ensure_ascii=True))
