import fs from 'node:fs/promises';
import path from 'node:path';
import {Workbook,SpreadsheetFile,FileBlob} from '@oai/artifact-tool';
const base=process.cwd();
const schema=JSON.parse(await fs.readFile('work/master_schema.json','utf8'));
const original=await SpreadsheetFile.importXlsx(await FileBlob.load('outputs/C26-C50/Investigacion_C26_C50.xlsx'));
const source=original.worksheets.getItem('C26-C50');
original.recalculate();
const old=source.getRange('A2:O26').values;
const concepts=[
 'La PEA reúne personas ocupadas y desocupadas. Su vínculo con C opera por el empleo y el ingreso laboral que financian consumo; no es un gasto que se sume directamente al PIB.',
 'La inflación al consumidor mide la variación de precios de una canasta. Reduce el consumo real que permite un ingreso nominal fijo y ayuda a distinguir el crecimiento nominal del real de C.',
 'La inflación subyacente busca identificar presiones de precios menos volátiles. Afecta poder de compra y decisiones monetarias que influyen en el consumo financiado.',
 'La inflación de alimentos mide el cambio en el costo de este componente del consumo. Su efecto sobre C depende de la participación alimentaria en el presupuesto de los hogares.',
 'El poder adquisitivo interno es el volumen de la canasta que compra una unidad monetaria. El índice calculado invierte el crecimiento del IPC con base septiembre 2025 = 100.',
 'El crédito al consumo es un stock de financiamiento para compras de personas. Puede anticipar C, pero el préstamo y su saldo no se contabilizan como consumo final en el PIB.',
 'La tasa de crédito es el costo anual del financiamiento. Influye en compras a crédito y pagos de los hogares; una tasa promedio exige ponderación y productos definidos.',
 'La morosidad relaciona cartera en incumplimiento con cartera total. Informa sobre capacidad de pago y posibles restricciones de crédito que afectan C.',
 'El ahorro neto es ingreso disponible no consumido, descontando el consumo de capital fijo y considerando los ajustes contables pertinentes. No equivale al ahorro bruto ni a una simple diferencia de encuesta.',
 'El endeudamiento de hogares divide un stock de deuda entre un flujo anual de ingreso disponible. Los pagos de deuda pueden limitar consumo; PIB e ingreso disponible son denominadores distintos.',
 'Las remesas son ingresos recibidos desde el exterior. Pueden financiar C, aunque su recepción es una transferencia y no producción nacional que se sume directamente al PIB.',
 'Remesas/PIB mide el peso de ingresos externos frente a la producción de la economía. Informa sobre exposición del consumo a transferencias internacionales.',
 'La confianza recoge percepciones y expectativas de consumidores. Puede anticipar disposición a consumir, especialmente bienes duraderos, pero no mide gasto observado.',
 'Las ventas minoristas reales aproximan actividad comercial asociada con demanda doméstica. Su crecimiento informa sobre C, aunque no representa todos los servicios consumidos por hogares.',
 'Las ventas de vehículos miden unidades nuevas comercializadas. Son una señal de demanda de bienes duraderos, pero incluyen vehículos de empresas y categorías que pueden pertenecer a I.',
 'La recaudación de impuestos personales sobre ingreso puede reducir ingreso disponible y financiar gasto público. Su proporción del PIB no es la tasa efectiva pagada por cada hogar.',
 'Las aportaciones de trabajadores financian protección social y reducen ingreso disponible inmediato. Deben separarse de contribuciones patronales y estatales.',
 'El gasto de residentes en viajes al exterior forma parte de servicios importados. Puede relacionarse con consumo de hogares, pero también incluye viajes de negocios y no todo gasto en divisas.',
 'El acceso doméstico a internet facilita compras, educación y servicios financieros digitales. Es un indicador de capacidad de acceso, no una medición directa de C.',
 'La vivienda propia aporta patrimonio y servicios de alojamiento, incluidos alquileres imputados en C. Comprar una vivienda nueva puede pertenecer a inversión residencial, no a consumo final.',
 'La disponibilidad de automóvil es una medida de equipamiento y movilidad. Su operación genera consumo corriente; disponibilidad y propiedad jurídica no son conceptos idénticos.',
 'El consumo eléctrico residencial por habitante mide energía utilizada por hogares. Es parte del consumo doméstico, con diferencias por clima, tarifas, equipamiento y eficiencia.',
 'El número de tarjetas mide instrumentos de crédito y pago. Puede facilitar C, pero no equivale al número de personas con crédito ni al volumen de consumo.',
 'El gasto digital por hogar requiere una canasta y un periodo explícitos. Comprar por internet es un canal de C y no un gasto adicional que se sume nuevamente al consumo total.',
 'Los subsidios directos recibidos amplían recursos disponibles para los hogares. La transferencia no es producción; el gasto posterior puede incorporarse a C.'
];
const mx=[
 'La PEA fue de 62.6 millones en agosto de 2026. Representa la oferta de trabajo que puede generar ingreso y sostener demanda de consumo.',
 'La inflación anual fue de 3.45% en septiembre de 2026. Un ingreso nominal sin cambio compra menos que un año antes.',
 'La inflación subyacente fue de 3.75% anual en septiembre. Su nivel refleja presión en mercancías y servicios dentro de la definición mexicana.',
 'Alimentos y bebidas no alcohólicas aumentaron 2.55% anual en septiembre. La medición incluye una canasta distinta a mercancías alimenticias subyacentes.',
 'El índice calculado fue 96.67, con septiembre 2025 = 100. Una unidad nominal perdió cerca de 3.33% de capacidad de compra sobre su propia canasta.',
 'La banca múltiple y sofomes vinculadas registraron 1,974,000 millones MXN de financiamiento al consumo en marzo 2026. Es un saldo, no gasto anual.',
 'No se verificó la tasa promedio de todo el crédito al consumo. La referencia de tarjetas TEPP fue 22.82% anual en enero–febrero 2026, con promociones y totaleros.',
 'El IMOR de tarjetas fue 3.3% en junio de 2025, según Banxico con datos CNBV. Esa proporción expresa deterioro de la cartera, no de todas las tarjetas.',
 'No se verificó la tasa de ahorro neto. La referencia CSI 2024 permite calcular ahorro bruto/ingreso bruto de 14.5165%; no responde a la medida neta.',
 'No se verificó deuda/ingreso disponible. Banxico reportó financiamiento a hogares equivalente a 17.7% del PIB en marzo 2026, una medida relacionada.',
 'Banxico CA11 registra 62,471.699 millones USD en remesas familiares de 2025, sujetos a revisión. WDI registra 65,086.797 millones en su definición más amplia.',
 'Las remesas personales recibidas equivalieron a 3.55% del PIB en 2025 en la versión WDI consultada. Su peso en el agregado no implica cobertura de todos los hogares.',
 'El ICC desestacionalizado se situó en 45.1 puntos en septiembre 2026. Descendió 1.2 puntos mensuales, señal de menor confianza de consumo.',
 'Los ingresos minoristas reales crecieron 2.0% anual en julio 2026 en la serie desestacionalizada. En el mes cayeron 0.1%, mostrando distinto comportamiento según horizonte.',
 'Se vendieron 1,524,638 vehículos ligeros en el mercado interno en 2025. La serie no separa por completo compras de hogares y empresas.',
 'La recaudación de impuestos personales sobre ingreso fue 3.7% del PIB en 2023. La nota OCDE 2026 informa 3.9% para 2024; se usa 2023 para el año común.',
 'No se verificó el monto consolidado pagado exclusivamente por trabajadores. Las cuotas obrero-patronales y SSC totales mezclan pagadores y no sustituyen esta cifra.',
 'Los residentes gastaron 13,654.697 millones USD en viajes internacionales durante 2025. La serie incluye turistas y excursionistas y registra egresos de divisas.',
 'El 78.3% de hogares tenía internet en 2025. La disponibilidad facilita acceso al consumo y servicios digitales, aunque no determina el gasto realizado.',
 'La suma de viviendas propias pagadas y aún en pago fue 69.8% en 2024. Es una aproximación por vivienda a la proporción solicitada por hogar.',
 'El 49.9% de viviendas disponía de automóvil o camioneta en 2025. La encuesta mide disponibilidad y no certifica propiedad jurídica ni sólo automóviles.',
 'Se estimaron 629.58 kWh residenciales por habitante en 2024. El cálculo utiliza la participación residencial de 27.1%, publicada con redondeo.',
 'Banxico reportó 35,310,033 tarjetas en operación para personas físicas en junio 2025. La cartera comparable contiene menos tarjetas y no debe usarse como el total.',
 'No se verificó un gasto digital mensual agregado por hogar. ENDUTIH documenta acceso y uso; se requiere definir canasta y tabular gastos sin duplicación.',
 'Los beneficios gubernamentales representaron aproximadamente 3.21% del ingreso corriente total en 2024 (833/25,955). Es el promedio sobre todos los hogares.'
];
const th=[
 'Ocupados y desocupados sumaron aproximadamente 41.91 millones en 2T 2026. El total amplio NSO de 42.16 millones incluye inactivos estacionales excluidos de este cálculo.',
 'La inflación anual fue de 2.82% en septiembre 2026. Los precios subieron, con menor ritmo general que el de México en ese mes.',
 'La inflación core fue de 1.50% anual en septiembre. La medida excluye alimentos frescos y energía y no coincide exactamente con la canasta subyacente mexicana.',
 'Alimentos y bebidas no alcohólicas aumentaron 3.07% anual en septiembre. La presión alimentaria superó la mexicana en el mismo corte.',
 'El índice calculado fue 97.26, con septiembre 2025 = 100. La pérdida de compra interna de una unidad nominal fue cercana a 2.74% en doce meses.',
 'El saldo bancario calculado de consumo sin vivienda ni terreno fue 2,480,215 millones THB en agosto 2026. La cobertura no es idéntica a la mexicana.',
 'No se verificó un promedio agregado homogéneo. La referencia UOB establece un límite de 25% para préstamos personales, que no es una tasa promedio nacional.',
 'No se verificó un IMOR homologado. En junio 2025 el atraso superior a tres meses/saldo total fue 2.2452% en bancos y no bancos. La tabla nueva publica n.a. de atrasos.',
 'No se verificó ahorro neto/ingreso disponible. SES 2025 reporta ingreso mensual de 28,308 THB y gasto de 22,420 THB; su diferencia no equivale al ahorro neto contable.',
 'No se verificó deuda/ingreso disponible. BOT reportó deuda de hogares equivalente a 85.2% del PIB en 2T 2026, con alcance diferente al cociente solicitado.',
 'WDI registra 11,898.909 millones USD de remesas personales recibidas en 2025. Incluye transferencias personales y remuneración de empleados, un alcance más amplio.',
 'Las remesas personales recibidas representaron 2.06% del PIB en 2025. Se usa la misma versión WDI y el mismo indicador que para México.',
 'El índice UTCC fue 52.1 puntos en septiembre 2026, frente a 53.2 en agosto. Su umbral de neutralidad 100 impide comparar niveles con el ICC mexicano.',
 'El índice minorista real fue 129.92 en julio 2026, base 2019 = 100. Falta verificar julio 2025 para calcular la tasa anual solicitada.',
 'Las ventas automotoras totales fueron 621,166 en 2025. La serie incluye comerciales y no se verificó un subtotal ligero homologable al de México.',
 'La recaudación de impuesto personal sobre ingreso fue 2.0% del PIB en 2023. La base gravable, formalidad y cumplimiento influyen en este resultado.',
 'No se verificó el monto aportado sólo por trabajadores. La referencia de SSC totales (0.9% del PIB, 2023) incluye pagadores y no responde al monto solicitado.',
 'BOT registró pagos por viajes de 485,521.91 millones THB en 2025. Su conversión con cambio anual promedio da aproximadamente 14,765.220 millones USD.',
 'En 1T 2026 se calculó cobertura de 93.20%: 23,131.3 mil hogares conectados entre 24,818.3 mil hogares. Incluye conexión fija y móvil.',
 'La suma de vivienda y terreno propios y vivienda en terreno arrendado fue 73.6% de hogares en 2024. Las categorías difieren de las mexicanas.',
 'SES 2025 identifica automóvil y pickup/van por separado. Falta verificar el agregado nacional de hogares propietarios sin contar dos veces a quienes poseen ambos.',
 'Se calcularon 867.71 kWh residenciales por habitante en 2024 con 62,187 GWh y población de 71,668,011. La cifra depende del consumo residencial total.',
 'BOT reportó 26,657,156 cuentas/tarjetas emitidas en agosto 2026, en bancos y no bancos. El criterio de emisión difiere del de operación mexicano.',
 'SES registra categorías de gasto, pero no se verificó una canasta común de economía digital por hogar. Se requiere definición operativa y cálculo de encuesta.',
 'SES contiene categorías de ayuda y programas públicos. Falta verificar un agregado que aísle subsidios directos públicos y su proporción del ingreso total.'
];
const pct=new Set(['C27','C28','C29','C33','C37','C39','C41','C44','C45','C46','C50']);
function datum(v,unit,code){
 if(v==='ND'||v===null)return 'ND';
 const f=pct.has(code)?(Number(v)*100).toFixed(2)+' %':Number(v).toLocaleString('es-MX',{maximumFractionDigits:['C40','C48'].includes(code)?0:2,minimumFractionDigits:['C40','C48'].includes(code)?0:2});
 return f+' — '+unit;
}
function condition(code){
 if(['C32','C34','C35','C42','C49'].includes(code))return 'No comparable: dato exacto no verificado';
 if(['C33','C39','C46','C50'].includes(code))return 'Comparación incompleta: falta dato exacto de Tailandia';
 if(['C27','C29','C30','C37','C41','C47'].includes(code))return 'Comparable con las notas metodológicas indicadas';
 return 'Comparación parcial: revisar cobertura, definición o periodo';
}
const aligned=old.map((r,i)=>{
 const m=schema.rows[i];
 if(m[3]!==r[0]||m[4]!==r[1])throw Error('Indicator mismatch '+r[0]);
 const pending=r[2]==='ND'||r[5]==='ND';
 return [Number(m[0]),m[1],m[2],m[3],m[4],m[5],pending?'En investigación':'Completo',r[2]==='ND'?'ND':r[3],datum(r[2],r[4],r[0]),r[5]==='ND'?'ND':r[6],datum(r[5],r[7],r[0]),condition(r[0]),concepts[i],mx[i],th[i],r[9],r[10],r[11]+'\n'+r[12],r[8],r[13],r[14],m[21],m[22],m[23],m[24],(pending?'Cifra exacta pendiente. ':'')+'Fuentes consultadas el 12/10/2026. Revisión final pendiente. Las aproximaciones se indican en dato y metodología.'];
});
const wb=Workbook.create();
const sh=wb.worksheets.add('C26-C50');
sh.getRange('A1:Z26').values=[schema.headers,...aligned];
sh.showGridLines=false;
sh.tabColor='#244F70';
sh.getRange('A1:Z26').format.font={name:'Arial',size:11,color:'#25313A'};
sh.getRange('A1:Z26').format.wrapText=true;
sh.getRange('A1:Z26').format.verticalAlignment='top';
const widths=[7,24,27,9,55,28,20,20,38,20,38,45,65,65,65,60,65,85,85,55,55,18,18,18,18,55];
widths.forEach((w,i)=>sh.getRangeByIndexes(0,i,26,1).format.columnWidth=w);
const t=sh.tables.add('A1:Z26',true,'BloqueC26C50');t.style='TableStyleLight9';t.showFilterButton=true;
sh.getRange('A1:Z1').format.fill='#244F70';
sh.getRange('A1:Z1').format.font={name:'Arial',size:11,bold:true,color:'#FFFFFF'};
sh.getRange('A1:Z1').format.rowHeight=62;
sh.getRange('A1:Z1').format.horizontalAlignment='center';
sh.getRange('A1:Z1').format.verticalAlignment='center';
sh.getRange('D2:D26').format.font={name:'Arial',size:11,bold:true,color:'#244F70'};
for(let i=0;i<25;i++){
 const lines=Math.max(...aligned[i].map((v,j)=>String(v).split('\n').reduce((a,s)=>a+Math.ceil(Math.max(s.length,1)/(widths[j]*.85)),0)));
 sh.getRange(`A${i+2}:Z${i+2}`).format.rowHeight=Math.max(100,lines*15+12);
 if(aligned[i][6]==='En investigación')sh.getRange(`G${i+2}`).format.fill='#FFF2CC';
}
sh.freezePanes.freezeRows(1);sh.freezePanes.freezeColumns(5);
wb.recalculate();
const matrix=sh.getRange('A1:Z26').values;
if(JSON.stringify(matrix[0])!==JSON.stringify(schema.headers))throw Error('Headers differ');
if(matrix.length!==26||matrix.some(r=>r.length!==26))throw Error('Incorrect dimensions');
for(let i=0;i<25;i++)if(matrix[i+1][3]!==schema.rows[i][3]||matrix[i+1][4]!==schema.rows[i][4])throw Error('Row mismatch');
console.log('Verified: 26 master headers in exact order; 25 aligned records. No external or internal formula references.');
for(const [name,range] of [['alineado_inicio','A1:L5'],['alineado_analisis','M1:Q4'],['alineado_final','R1:Z4']]){
 const png=await wb.render({sheetName:'C26-C50',range,scale:1,format:'png'});
 await fs.writeFile('work/'+name+'.png',new Uint8Array(await png.arrayBuffer()));
}
const out=path.join(base,'outputs','C26-C50','C26_C50_Columnas_Matriz_Maestra.xlsx');
await (await SpreadsheetFile.exportXlsx(wb)).save(out);
await fs.writeFile('work/aligned_values.json',JSON.stringify(matrix));
console.log(out);
