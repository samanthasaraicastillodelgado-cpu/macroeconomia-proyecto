import fs from 'node:fs/promises';
import path from 'node:path';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const schema=JSON.parse(await fs.readFile('work/next50_schema.json','utf8'));
const values=JSON.parse(await fs.readFile('work/next50_values.json','utf8'));
const aligned=values.slice(1),name='I26-I50 y G01-G25';
await fs.mkdir('outputs/I26-G25',{recursive:true});
const wb=Workbook.create();const sh=wb.worksheets.add(name);
sh.getRange('A1:Z51').values=values;sh.showGridLines=false;sh.tabColor='#244F70';
sh.getRange('A1:Z51').format.font={name:'Arial',size:11,color:'#25313A'};
sh.getRange('A1:Z51').format.wrapText=true;sh.getRange('A1:Z51').format.verticalAlignment='top';
const widths=[7,24,27,9,55,28,20,20,38,20,38,45,65,65,65,60,65,85,85,55,55,18,18,18,18,55];
widths.forEach((w,i)=>sh.getRangeByIndexes(0,i,51,1).format.columnWidth=w);
const t=sh.tables.add('A1:Z51',true,'IndicadoresSiguientes50');t.style='TableStyleLight9';t.showFilterButton=true;
sh.getRange('A1:Z1').format.fill='#244F70';sh.getRange('A1:Z1').format.font={name:'Arial',size:11,bold:true,color:'#FFFFFF'};
sh.getRange('A1:Z1').format.rowHeight=62;sh.getRange('A1:Z1').format.horizontalAlignment='center';sh.getRange('A1:Z1').format.verticalAlignment='center';
sh.getRange('D2:D51').format.font={name:'Arial',size:11,bold:true,color:'#244F70'};
for(let i=0;i<50;i++){
 const lines=Math.max(...aligned[i].map((v,j)=>String(v).split('\n').reduce((a,s)=>a+Math.ceil(Math.max(s.length,1)/(widths[j]*.85)),0)));
 sh.getRange(`A${i+2}:Z${i+2}`).format.rowHeight=Math.min(409,Math.max(115,lines*15+12));
 sh.getRange(`G${i+2}`).format.fill=aligned[i][6]==='Completo'?'#E2F0D9':'#FFF2CC';
}
sh.freezePanes.freezeRows(1);sh.freezePanes.freezeColumns(5);wb.recalculate();
const matrix=sh.getRange('A1:Z51').values;
if(JSON.stringify(matrix[0])!==JSON.stringify(schema.headers))throw Error('Headers differ');
if(matrix.length!==51||matrix.some(r=>r.length!==26))throw Error('Incorrect dimensions');
for(let i=0;i<50;i++)if(JSON.stringify(matrix[i+1].slice(0,6))!==JSON.stringify(schema.rows[i].slice(0,6)))throw Error('Metadata mismatch');
if(matrix.some(r=>r.some(v=>/^#(REF!|DIV\/0!|VALUE!|NAME\?|NUM!|N\/A)$/.test(String(v)))))throw Error('Spreadsheet errors');
for(const [n,range] of [['next50_inicio','A1:L4'],['next50_analisis','M1:Q3'],['next50_fuentes','R1:Z3'],['next50_fiscal','A26:L28']]){
 const png=await wb.render({sheetName:name,range,scale:1,format:'png'});await fs.writeFile(`work/${n}.png`,new Uint8Array(await png.arrayBuffer()));
}
const out=path.resolve('outputs/I26-G25/I26_I50_G01_G25_Columnas_Matriz_Maestra.xlsx');
await(await SpreadsheetFile.exportXlsx(wb)).save(out);
await fs.writeFile('work/next50_checked.json',JSON.stringify(matrix));
console.log('Verified exact 26 headers and 50 professor records; no spreadsheet errors.');console.log(out);
