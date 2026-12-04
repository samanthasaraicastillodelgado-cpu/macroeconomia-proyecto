import fs from 'node:fs/promises';
import path from 'node:path';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const data=JSON.parse(await fs.readFile('work/last25_values.json','utf8'));
const original=JSON.parse(await fs.readFile('work/last25_schema.json','utf8'));
const wb=Workbook.create();
const widths=[7,24,27,9,55,28,20,23,40,23,40,48,61,61,61,61,61,85,88,52,52,18,18,18,18,58];
for(const [name,values,table] of [['XM26-XM50',data.main,'UltimosIndicadores'],['Seguimiento pendientes',data.updates,'PendientesAnteriores']]){
 const sh=wb.worksheets.add(name),end=values.length;
 sh.getRange(`A1:Z${end}`).values=values;sh.showGridLines=false;sh.tabColor='#244F70';
 sh.getRange(`A1:Z${end}`).format.font={name:'Arial',size:11,color:'#25313A'};
 sh.getRange(`A1:Z${end}`).format.wrapText=true;sh.getRange(`A1:Z${end}`).format.verticalAlignment='top';
 widths.forEach((w,i)=>sh.getRangeByIndexes(0,i,end,1).format.columnWidth=w);
 const t=sh.tables.add(`A1:Z${end}`,true,table);t.style='TableStyleLight9';t.showFilterButton=true;
 sh.getRange('A1:Z1').format.fill='#244F70';sh.getRange('A1:Z1').format.font={name:'Arial',size:11,bold:true,color:'#FFFFFF'};
 sh.getRange('A1:Z1').format.rowHeight=64;sh.getRange('A1:Z1').format.horizontalAlignment='center';sh.getRange('A1:Z1').format.verticalAlignment='center';
 sh.getRange(`D2:D${end}`).format.font={name:'Arial',size:11,bold:true,color:'#244F70'};
 for(let i=1;i<end;i++){
  const row=values[i],code=row[3];const lines=Math.max(...row.map((v,j)=>String(v).split('\n').reduce((a,s)=>a+Math.ceil(Math.max(s.length,1)/(widths[j]*.80)),0)));
  sh.getRange(`A${i+1}:Z${i+1}`).format.rowHeight=Math.min(409,Math.max(104,lines*16+16));
  sh.getRange(`G${i+1}`).format.fill=row[6]==='Completo'?'#E2F0D9':'#FFF2CC';
  for(const col of [8,10])if(typeof row[col]==='number')sh.getCell(i,col).setNumberFormat(data.formats[code][col]??'#,##0.00');
  for(const col of [7,9])if(typeof row[col]==='number')sh.getCell(i,col).setNumberFormat('0');
 }
 sh.freezePanes.freezeRows(1);sh.freezePanes.freezeColumns(5);
}
wb.recalculate();
const main=wb.worksheets.getItemAt(0).getRange('A1:Z26').values;
if(main.length!==26||main.some(r=>r.length!==26))throw Error('Dimensions');
for(let i=0;i<25;i++)if(JSON.stringify(main[i+1].slice(0,6))!==JSON.stringify(original[i].slice(0,6)))throw Error('Professor names mismatch');
if(JSON.stringify(main[0])!==JSON.stringify(data.updates[0]))throw Error('Header mismatch');
console.log((await wb.inspect({kind:'table',range:"'XM26-XM50'!D2:L5",include:'values,formulas',tableMaxRows:4,tableMaxCols:9,maxChars:2000})).ndjson);
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:20},summary:'Final formula error check',maxChars:500})).ndjson);
for(const [file,sheetName,range] of [['last25_inicio','XM26-XM50','D1:L4'],['last25_notas','XM26-XM50','M1:S3'],['last25_seguimiento','Seguimiento pendientes','D1:L5'],['last25_cierres','Seguimiento pendientes','D3:L6']]){
 const b=await wb.render({sheetName,range,scale:1,format:'png'});await fs.writeFile(`work/${file}.png`,new Uint8Array(await b.arrayBuffer()));
}
const dir=path.resolve('outputs/XM26-XM50');await fs.mkdir(dir,{recursive:true});const out=path.join(dir,'XM26_XM50_y_Seguimiento_Pendientes.xlsx');
await(await SpreadsheetFile.exportXlsx(wb)).save(out);console.log(out);
