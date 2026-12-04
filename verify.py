import json,math,zipfile,xml.etree.ElementTree as E
c=json.load(open('work/computed.json'))
expected={'F2':41.51+.4,'C6':100/1.0345,'F6':100/1.0282,'F7':5217001-2710872-25914,'F19':(123446.87+115735.82+124892.97+121446.25)/32.882809252867,'F20':23131.3/24818.3,'C21':.594+.104,'F21':.711+.025,'C23':304011*.271*1000000/130861007,'F23':62187*1000000/71668011,'C26':833/25955}
assert all(math.isclose(c[k],v,rel_tol=1e-12) for k,v in expected.items())
z=zipfile.ZipFile('outputs/C26-C50/Investigacion_C26_C50.xlsx')
n={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
w=E.fromstring(z.read('xl/workbook.xml'))
assert len(w.findall('m:sheets/m:sheet',n))==1
sh=E.fromstring(z.read('xl/worksheets/sheet1.xml'))
ss=[''.join(a.itertext()) for a in E.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si',n)] if 'xl/sharedStrings.xml' in z.namelist() else []
def val(x):
 if x.get('t')=='s':return ss[int(x.find('m:v',n).text)]
 if x.get('t')=='inlineStr':return ''.join(x.find('m:is',n).itertext())
 return x.find('m:v',n).text if x.find('m:v',n) is not None else ''
cells={x.get('r'):val(x) for x in sh.findall('.//m:c',n)}
a=json.load(open('work/names.json',encoding='utf8'))
assert all(cells['A'+str(i+2)]==v[0] and cells['B'+str(i+2)]==v[1] for i,v in enumerate(a))
assert not any(x.get('t')=='e' for x in sh.findall('.//m:c',n))
assert sh.find('m:sheetViews/m:sheetView/m:pane',n).get('state')=='frozen'
assert len(sh.findall('m:tableParts/m:tablePart',n))==1
missing={cells['A'+str(i)] for i in range(2,27) if cells.get('C'+str(i))=='ND' or cells.get('F'+str(i))=='ND'}
print('Verified: 25 exact identifiers and names, 11 independent calculation checks, one worksheet, table and frozen panes, no Excel error cells.')
print('Indicators with at least one exact value pending:',len(missing),', '.join(sorted(missing)))
