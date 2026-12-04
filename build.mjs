import fs from 'node:fs/promises';
import path from 'node:path';
import { Workbook, SpreadsheetFile } from '@oai/artifact-tool';

const base=process.cwd();
const out=path.join(base,'outputs','C26-C50');
await fs.mkdir(out,{recursive:true});
const names=JSON.parse(await fs.readFile(path.join(base,'work','names.json'),'utf8'));
const src={
 enoe:'INEGI, ENOE agosto 2026, p. 3. https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/iooe/IOE2026_09.pdf',
 lfs:'NSO, Labour Force Survey 2T 2026, resumen p. viii y metodología. https://www.nso.go.th/nsoweb/storage/survey_detail/2026/20260819112824_68969.pdf',
 inpc:'INEGI, INPC septiembre 2026, pp. 1–2 y 5. https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/inpc/inpc_2q2026_10.pdf',
 tpso:'TPSO, CPI September 2026, pp. 1–2. https://uploads.tpso.go.th/editor/pdf/1791274651_9f4c26fdcffab98e3243.pdf',
 ref:'Banxico, Reporte de Estabilidad Financiera junio 2026, cuadro 2, p. 37. https://www.banxico.org.mx/publicaciones-y-prensa/reportes-sobre-el-sistema-financiero/%7B86FBB07E-F883-0A38-2110-3C736DB0760E%7D.pdf',
 loans:'BOT, FI_CB_021_S5, agosto 2026, filas 22–24. https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=1015&language=ENG',
 rate:'Banxico, SIE CF840, enero–febrero 2026. https://www.banxico.org.mx/SieInternet/consultarDirectorioInternetAction.do?accion=consultarCuadro&idCuadro=CF840&locale=es&sector=18',
 uob:'UOB, tasas y comisiones de préstamos personales, 15/09/2025 (referencia de producto). https://www.uob.co.th/assets/web-resources/pdf/personal/announcement/9bankfee-Fee/2025/fees-15sep2025_en.pdf',
 mexcard:'Banxico, Indicadores básicos de tarjetas de crédito, junio 2025, pp. 6, 8 y 31. https://www.banxico.org.mx/publicaciones-y-prensa/rib-tarjetas-de-credito/%7BEDFAC909-76C7-749D-778B-859D724250E2%7D.pdf',
 thcardold:'BOT, FI_CB_080_S3, junio 2025, fila Total. https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=757&language=ENG',
 thcard:'BOT, FI_CB_080_S4, agosto 2026, fila Total. https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=1009&language=ENG',
 csi:'INEGI, CSI 2024, ahorro e ingreso disponible bruto de hogares. https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2025/si/CSI2024_CP.pdf',
 ses:'NSO, Household Socio-Economic Survey 2025, prefacio y cuestionario. https://www.nso.go.th/nsoweb/storage/survey_detail/2026/20260505141117_96690.pdf',
 debt:'BOT, EC_MB_040_S3, 2T 2026, deuda/PIB. https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=1005&language=ENG',
 rem:'Banxico, SIE CA11, total anual 2025, cifras revisables. https://www.banxico.org.mx/SieInternet/consultarDirectorioInternetAction.do?accion=consultarCuadroAnalitico&idCuadro=CA11&locale=es&sector=1',
 wbrem:'Banco Mundial, WDI BX.TRF.PWKR.CD.DT, 2025, actualización 08/10/2026. https://api.worldbank.org/v2/country/MEX;THA/indicator/BX.TRF.PWKR.CD.DT?format=json&date=2025',
 wbshare:'Banco Mundial, WDI BX.TRF.PWKR.DT.GD.ZS, 2025, actualización 08/10/2026. https://api.worldbank.org/v2/country/MEX;THA/indicator/BX.TRF.PWKR.DT.GD.ZS?format=json&date=2025',
 enco:'INEGI/Banxico, ENCO septiembre 2026, p. 1. https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/enco/icc2026_10.pdf',
 utcc:'UTCC, encuesta de confianza septiembre 2026, publicado 07/10/2026. https://www.utcc.ac.th/utcc-consumer-confidence-index-sep-2026/',
 emec:'INEGI, EMEC julio 2026, pp. 1–3. https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/emec/emec2026_09.pdf',
 retail:'BOT, EC_EI_032_S3, julio 2026, índice general; metodología (deflactado por CPI). https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=991&language=ENG',
 cars:'INEGI, RAIAVL cierre 2025, p. 3. https://en.www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/rm_raiavl/rm_raiavl2026_01.pdf',
 thcars:'Toyota Motor Thailand, estadística anual 2025 reproducida por Motor Expo, 04/02/2026. https://www.motorexpo.co.th/en/news/5348&mode=previewcarcarbikecarcarcarbikebikebike',
 mextax:'OCDE, Revenue Statistics LAC 2026, nota México, categoría 1100. https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/04/revenue-statistics-in-latin-america-and-the-caribbean-2026-country-notes_968b866c/mexico_1f493097/c87d4ed8-en.pdf',
 thtax:'OCDE, Financing Social Protection in Thailand (2025), cap. 3, PIT y SSC 2023. https://www.oecd.org/en/publications/financing-social-protection-through-general-tax-revenues-social-security-contributions-and-formalisation-in-thailand_b5cc1a43-en/full-report/improving-the-design-of-social-security-contributions-and-personal-income-tax-in-thailand_f7324654.html',
 imss:'IMSS, situación presupuestaria 4T 2025, cuotas obrero-patronales. https://www.imss.gob.mx/sites/all/statics/pdf/informes/2025/2025_4to_Trimestre_SituacionPresupuestaria.pdf',
 travel:'Banxico/INEGI, SIE CA199, egresos 2025 en miles de USD. https://www.banxico.org.mx/SieInternet/consultarDirectorioInternetAction.do?accion=consultarCuadroAnalitico&idCuadro=CA199&locale=es&sector=-1',
 bop:'BOT, EC_XT_048, 2025, pagos por viajes fila 29. https://app.bot.or.th/BTWS_STAT/statistics/BOTWEBSTAT.aspx?reportID=645&language=ENG',
 fx:'Banco Mundial, PA.NUS.FCRF, promedio 2025. https://api.worldbank.org/v2/country/THA/indicator/PA.NUS.FCRF?format=json&date=2025',
 internet:'INEGI, ENDUTIH 2025, p. 1. https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/endutih/ENDUTIH_25.pdf',
 thinternet:'NSO, ICT 1T 2026, tablas 15 y 18, pp. 96 y 99. https://www.nso.go.th/nsoweb/storage/survey_detail/2026/20260529171819_35743.pdf',
 house:'INEGI, Día Mundial del Hábitat, 29/09/2026, ENIGH 2024. https://en.www.inegi.org.mx/app/saladeprensa/noticia/11247',
 thhouse:'NSO, Statistical Yearbook 2025, tabla 1.22, p. 44, dato 2024. https://www.nso.go.th/public/e-book/Statistical-Yearbook/SYB-2025/106/',
 carown:'INEGI, Banco de indicadores 6207019062, EIC 2025, disponibilidad de automóvil/camioneta. https://inegi.org.mx/app/indicadores/?ind=6207019062',
 energy:'SENER, Plan de Desarrollo del Sector Eléctrico, sección 2.1.1, 2024. https://sidof.segob.gob.mx/notas/docFuente/5770297',
 thenergy:'EPPO, Annual Report 2024, electricidad residencial 62,187 GWh, p. 31. https://www.eppo.go.th/images/Infromation_service/EppoAnnualReport/EppoAnnualReport2024.pdf',
 pop:'Banco Mundial, SP.POP.TOTL, 2024. https://api.worldbank.org/v2/country/MEX;THA/indicator/SP.POP.TOTL?format=json&date=2024',
 enigh:'INEGI, ENIGH 2024, ingreso corriente y beneficios gubernamentales, cuadro 1, p. 2. https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2025/enigh/ENIGH2024.pdf',
 digital:'INEGI, ENDUTIH 2025, programa y variables. https://www.inegi.org.mx/programas/endutih/2025/'
};
const ND='ND';
// Each record: Mexico value, period, unit; Thailand value, period, unit;
// methodology, analysis, conclusion, Mexico source, Thailand source, chart, image.
const detail=[
 [62.6,'Agosto 2026','Millones de personas (15+)',null,'2T 2026','Millones de personas (15+)',
 'Comparación parcial: meses distintos. Tailandia: ocupados + desocupados = 41.91 millones. Se excluyen 0.25 millones estacionalmente inactivos; total amplio NSO = 42.16 millones. Las definiciones nacionales de desocupación difieren.',
 'La PEA representa la oferta de trabajo que puede generar ingreso y consumo. México tiene una fuerza laboral mayor en términos absolutos.',
 'México dispone de un mercado laboral más grande. El tamaño de la PEA no demuestra mayor bienestar ni mayor participación relativa.',src.enoe,src.lfs,
 'Barras de PEA en millones, con fecha y definición en cada barra.','Personas trabajando en comercio y servicios, en ambos países, con luz natural.'],
 [0.0345,'Septiembre 2026','Variación interanual del IPC',0.0282,'Septiembre 2026','Variación interanual del CPI',
 'Comparable con cautela: mismo mes y variación contra septiembre 2025. Canastas y ponderaciones nacionales distintas. No confundir con promedio anual ni variación mensual.',
 'Los precios crecieron más rápido en México. La diferencia de inflación general fue de 0.63 puntos porcentuales.',
 'Tailandia presentó menor inflación general en este mes. La inflación positiva reduce el poder de compra de ingresos nominales fijos.',src.inpc,src.tpso,
 'Barras comparativas de inflación anual, con eje en porcentaje.','Etiquetas de precios y compra cotidiana en supermercados de México y Tailandia.'],
 [0.0375,'Septiembre 2026','Variación interanual subyacente',0.0150,'Septiembre 2026','Variación interanual core CPI',
 'Comparación parcial: México excluye agropecuarios, energéticos y tarifas autorizadas; Tailandia excluye alimentos frescos y energía. La selección subyacente no es idéntica.',
 'El componente menos volátil aumentó 3.75% en México y 1.50% en Tailandia. La presión persistente fue mayor en el indicador mexicano.',
 'La diferencia favorece a Tailandia como señal de estabilidad de precios, sujeta a las exclusiones de cada canasta.',src.inpc,src.tpso,
 'Dos barras subyacentes con nota de exclusiones; evitar sumar a inflación general.','Precios de servicios y bienes procesados en establecimientos luminosos.'],
 [0.0255,'Septiembre 2026','Alimentos y bebidas no alcohólicas, interanual',0.0307,'Septiembre 2026','Food and non-alcoholic beverages, interanual',
 'Equivalente operativo: división alimentos y bebidas no alcohólicas. México utiliza cuadro CCIF, p. 5 (2.55%); el 4.57% de mercancías alimenticias del cuadro subyacente excluye agropecuarios e incluye tabaco y no debe sustituirlo.',
 'La división alimentaria aumentó 0.52 puntos porcentuales más en Tailandia. Afecta especialmente a hogares que destinan más ingreso a alimentos.',
 'México tuvo menor inflación de esta división en septiembre. No implica que los alimentos sean más baratos en niveles absolutos.',src.inpc,src.tpso,
 'Barras de variación anual de alimentos y bebidas no alcohólicas.','Mercados de frutas, verduras y alimentos con composición equivalente en ambos países.'],
 [null,'Septiembre 2026','Índice calculado, septiembre 2025 = 100',null,'Septiembre 2026','Índice calculado, septiembre 2025 = 100',
 'Cálculo propio: 100/(1 + inflación interanual de C27). Base común septiembre 2025 = 100 en cada país. Mide cuánto compra una unidad nominal frente a su propia canasta de hace un año. No mide poder de compra entre monedas ni tipo de cambio.',
 'Una unidad nominal conserva cerca de 96.67% de su compra inicial en México y 97.26% en Tailandia respecto de septiembre 2025.',
 'El deterioro relativo en doce meses fue menor en Tailandia. El resultado no convierte pesos y baht a una canasta internacional común.',src.inpc,src.tpso,
 'Barras del índice con referencia 100 y base explícita.','Carrito de compra y monedas locales, con la misma composición visual.'],
 [1974000,'Marzo 2026','Millones de MXN, saldo',null,'Agosto 2026','Millones de THB, saldo calculado',
 'Dato bancario: México incluye sofomes vinculadas a bancos. Tailandia: consumo personal bancario menos vivienda y terreno (5,217,001 − 2,710,872 − 25,914). Fechas y coberturas distintas. Los montos en MXN y THB no se comparan directamente.',
 'El crédito permite anticipar compras, pero crea pagos futuros. Los saldos deben interpretarse junto con ingreso, interés y morosidad.',
 'No hay ganador a partir de montos nominales en monedas distintas. Para una comparación de profundidad financiera conviene homologar cobertura y dividir por PIB o ingreso.',src.ref,src.loans,
 'Paneles separados de saldo en moneda local; para comparación futura, crédito/PIB con cobertura homogénea.','Personas revisando un préstamo bancario o presupuesto familiar.'],
 [ND,'Dato exacto no verificado','Promedio de todo el crédito al consumo',ND,'Dato exacto no verificado','Promedio de todo el crédito al consumo',
 'No se verificó un promedio agregado homogéneo. Referencia México: TEPP de tarjetas 22.82% anual, ene–feb 2026, incluye totaleros y promociones. UOB documenta un tope de 25% para préstamos personales, que no es una tasa promedio tailandesa.',
 'La composición del crédito cambia el promedio: tarjetas, nómina y automotriz tienen costos distintos. Un límite regulatorio tampoco equivale al costo observado.',
 'No comparar 22.82% con 25% como promedios nacionales. Falta tasa por producto y ponderación común para responder el indicador exacto.',src.rate,src.uob,
 'Sin gráfica comparativa hasta homologar productos y tasa efectiva; luego barras por tipo de préstamo.','Estado de cuenta y persona calculando intereses, sin datos personales visibles.'],
 [0.033,'Junio 2025','Cartera morosa de tarjetas / cartera total',ND,'Junio 2025 (referencia histórica)','IMOR exacto no verificado',
 'México: IMOR bancario 3.3%. Tailandia: saldo atrasado más de tres meses / saldo total = 10,273.12/457,559.61 = 2.2452% (bancos y no bancos), una aproximación distinta al IMOR. La tabla nueva de agosto 2026 muestra n.a. para atrasos.',
 'Los atrasos revelan presión sobre la capacidad de pago. La cifra tailandesa de referencia tiene cobertura y criterio distintos.',
 'No concluir que la morosidad sea menor en Tailandia sin homologar definiciones. Para México, 3.3% de la cartera estaba en condición morosa en el corte verificado.',src.mexcard,src.thcardold+'\nTabla nueva: '+src.thcard,
 'Barra México y recuadro metodológico para Tailandia; no presentar el proxy como IMOR.', 'Revisión de fechas de pago de tarjetas y calendario doméstico.'],
 [ND,'2024 (referencia relacionada)','Ahorro neto / ingreso disponible',ND,'2025 (referencia relacionada)','Ahorro neto / ingreso disponible',
 'Tasa neta no verificada. México: ahorro BRUTO 3,739,738 / ingreso disponible BRUTO 25,762,030 = 14.5165% (CSI 2024). Tailandia: ingreso mensual 28,308 y gasto 22,420 THB; su diferencia no equivale al ahorro neto de cuentas nacionales.',
 'El ahorro neto descuenta consumo de capital fijo y exige el mismo marco contable. Mezclar ahorro bruto con excedente de encuesta altera la medida.',
 'Falta extraer B.8n y B.6n del sector hogares y el ajuste de derechos de pensión aplicable. No clasificar a un país con los sustitutos disponibles.',src.csi,src.ses,
 'Cuando exista tasa neta homogénea: barras o líneas. Por ahora, ficha de definición y dato pendiente.','Familia planeando ahorro y compras futuras en una mesa clara.'],
 [ND,'1T 2026 (referencia relacionada)','Deuda / ingreso disponible',ND,'2T 2026 (referencia relacionada)','Deuda / ingreso disponible',
 'El cociente exacto no se verificó. Referencia deuda/PIB: México 17.7% en marzo 2026; Tailandia 85.2% en 2T 2026. No reemplazar ingreso disponible por PIB. Tampoco dividir stock nacional entre ingreso medio de una encuesta.',
 'La deuda reduce margen de consumo cuando aumentan sus pagos. El indicador deuda/PIB disponible apunta a mayor profundidad y exposición del crédito doméstico tailandés.',
 'Tailandia tiene mayor deuda/PIB en estos cortes; la comparación solicitada sobre ingreso disponible queda pendiente de un denominador sectorial homogéneo.',src.ref,src.debt,
 'Para el indicador exacto: deuda/ingreso anual disponible. Deuda/PIB sólo en un panel identificado aparte.','Hogar revisando hipoteca, tarjeta y presupuesto mensual.'],
 [62471.698979,2025,'Millones de USD, remesas familiares',11898.9094816796,2025,'Millones de USD, remesas personales (equivalente amplio)',
 'Comparación parcial. Banxico CA11: remesas familiares totales, revisables. WDI: remesas personales incluyen transferencias personales y remuneración de empleados. Referencia homologada WDI México = 65,086.797 millones USD en 2025; usarla para comparar con Tailandia.',
 'Los flujos recibidos aportan ingreso externo a los hogares. Con la definición WDI común, México recibe cerca de 5.47 veces el flujo tailandés.',
 'México recibe un flujo absoluto de remesas personales mayor. No calcular la razón entre Banxico y WDI sin señalar la diferencia conceptual.',src.rem+'\nHomologación: '+src.wbrem,src.wbrem,
 'Barras en millones USD con la definición WDI para ambos países; conservar la cifra Banxico en la ficha.','Persona recibiendo una transferencia y familias comunicándose desde países distintos.'],
 [0.0355152940400712,2025,'Remesas personales recibidas / PIB',0.0206216701117509,2025,'Remesas personales recibidas / PIB',
 'Serie homologada WDI, BX.TRF.PWKR.DT.GD.ZS. Numerador y PIB del mismo año y de la misma versión. Es más amplio que remesas familiares Banxico de C36. Diferencia: 1.49 puntos porcentuales.',
 'Las remesas personales tienen más peso relativo en la economía mexicana: 3.55% del PIB frente a 2.06% en Tailandia.',
 'México muestra mayor exposición relativa a ingresos enviados desde el exterior. Mayor participación no implica que todos los hogares reciban remesas.',src.wbshare,src.wbshare,
 'Barras en porcentaje del PIB, año 2025.','Mapa de conexiones familiares internacionales, acompañado de fotografía cotidiana.'],
 [45.1,'Septiembre 2026','Puntos, ICC desestacionalizado (0–100)',52.1,'Septiembre 2026','Puntos, índice UTCC (neutralidad = 100)',
 'No comparar niveles directamente. México: indicador 0–100; Tailandia: índice con umbral de neutralidad 100. México cayó 1.2 puntos mensuales; UTCC pasó de 53.2 a 52.1 (−1.1). Cuestionarios, escala y ajuste estacional difieren.',
 'La confianza disminuyó en ambos países durante septiembre. El deterioro puede moderar disposición a compras grandes, aunque no prueba por sí mismo una caída del consumo.',
 'Hay una señal común de menor confianza. El nivel 52.1 de Tailandia no permite decir que tenga más confianza que México por simple comparación numérica.',src.enco,src.utcc,
 'Dos líneas en paneles separados y cambios mensuales; evitar un único eje de niveles.','Personas comparando precios y decidiendo una compra de bienes duraderos.'],
 [0.020,'Julio 2026','Variación real anual, serie desestacionalizada',ND,'Julio 2026','Variación anual no verificada',
 'México: ingresos reales minoristas, +2.0% anual y −0.1% mensual (EMEC). Tailandia: índice real 129.92, base 2019 = 100; falta el nivel julio 2025 para calcular la variación anual. No confundir nivel de índice con tasa de crecimiento.',
 'El comercio mexicano creció frente a un año antes, pero retrocedió ligeramente frente a junio. La serie tailandesa incluye vehículos y combustible con cobertura fiscal.',
 'México presenta crecimiento anual positivo del comercio minorista. Falta calcular la tasa tailandesa y homologar ajuste estacional para comparar el impulso de consumo.',src.emec,src.retail,
 'Variaciones anuales en líneas cuando se disponga de julio 2025 tailandés; por ahora mostrar México y la nota de ausencia.','Locales de comercio minorista y personas comprando, con luz natural.'],
 [1524638,2025,'Vehículos ligeros vendidos en mercado interno',621166,2025,'Vehículos vendidos, total (proxy más amplio)',
 'Mismo año, cobertura distinta. México: vehículos ligeros RAIAVL. Tailandia: total automotor, con 239,236 de pasajeros y 381,930 comerciales; no se verificó el subtotal ligero homologable. Las ventas incluyen compras empresariales.',
 'México registró mayor volumen de ventas en su serie. La categoría tailandesa comprende vehículos comerciales y no puede atribuirse por completo al consumo privado.',
 'Los mercados tienen escalas distintas. No convertir este indicador en una comparación de bienestar o ventas per cápita sin homologar categorías.',src.cars,src.thcars,
 'Barras con la cobertura visible; para comparación rigurosa, homologar vehículos ligeros y añadir ventas por mil habitantes.','Agencias o exhibiciones de autos nuevos en ambos países.'],
 [0.037,2023,'Impuestos personales sobre ingreso / PIB',0.020,2023,'Personal income tax / PIB',
 'Comparación homologada categoría 1100 OCDE, año común 2023. México: 3.7% (dato 2024 = 3.9% en la nota OCDE 2026). Se excluye ISR corporativo; esta recaudación no mide la tasa efectiva de cada hogar.',
 'México recauda más impuesto personal sobre ingreso como proporción del PIB en el año común. La diferencia depende de base gravable, formalidad y cumplimiento.',
 'La recaudación personal mexicana supera la tailandesa. Eso no permite concluir que todos los hogares mexicanos paguen una tasa mayor.',src.mextax,src.thtax,
 'Barras de recaudación PIT/PIB de 2023; distinguir de tasas legales.','Persona revisando declaración fiscal y documentos, sin información confidencial.'],
 [ND,'Monto de trabajadores no verificado','Millones de MXN, aportación exclusiva de trabajadores',ND,'Monto de trabajadores no verificado','Millones de THB, aportación exclusiva de trabajadores',
 'Falta aislar cuotas pagadas por trabajadores de las patronales y estatales y consolidar IMSS/ISSSTE sin duplicación. México: SSC totales 852,362 millones MXN en 2024 (OCDE), no cuotas obreras. Tailandia: SSC totales 0.9% PIB en 2023, no el monto solicitado.',
 'Las contribuciones protegen ingresos y financian prestaciones, pero la aportación del trabajador es sólo una parte del financiamiento total.',
 'No sustituir cuotas obreras por recaudación total de seguridad social. Falta el desglose de pagadores y un año común para comparar.',src.imss+'\nReferencia total: '+src.mextax,src.thtax,
 'Barras separadas por pagador sólo cuando esté completo el desglose, en moneda local.','Recibo de nómina y acceso a servicios de seguridad social.'],
 [13654.69650,2025,'Millones de USD, egresos de viajeros',null,2025,'Millones de USD, conversión aproximada de viajes',
 'México: CA199 incluye turistas y excursionistas; original en miles USD dividido entre 1,000. Tailandia: pagos de viajes 485,521.91 millones THB / 32.882809 THB/USD promedio 2025. La conversión anual es aproximada; no incluye transporte internacional por separado.',
 'Ambas medidas recogen gasto de residentes durante viajes al extranjero. Los viajes de negocios y otras compras externas no se identifican exclusivamente como consumo de hogares.',
 'El gasto tailandés convertido es del mismo orden de magnitud que el mexicano. No atribuir todo el gasto en moneda extranjera a turismo ni interpretar la diferencia como bienestar.',src.travel,src.bop+'\nConversión: '+src.fx,
 'Barras anuales en millones USD con marca de aproximación en Tailandia.','Personas viajando por un aeropuerto, con señales de salida internacional.'],
 [0.783,2025,'Hogares con internet / total de hogares',null,'1T 2026','Hogares con internet / total de hogares',
 'México: ENDUTIH anual 2025. Tailandia: 23,131.3 mil hogares conectados / 24,818.3 mil hogares, 1T 2026, incluye conexión fija y móvil. Periodos distintos. No usar porcentaje de personas usuarias como porcentaje de hogares.',
 'La cobertura doméstica tailandesa verificada es mayor. La conexión favorece acceso a comercio digital, educación y servicios financieros.',
 'Tailandia presenta mayor cobertura en los periodos observados. La conectividad no informa por sí sola sobre velocidad, calidad o gasto digital.',src.internet,src.thinternet,
 'Barras de cobertura doméstica con fechas visibles y escala 0–100%.','Familias utilizando conexión doméstica y dispositivos en espacios luminosos.'],
 [null,2024,'Viviendas propias pagadas o en pago (proxy de hogares)',null,2024,'Hogares con vivienda propia con o sin terreno',
 'México: 59.4% propia + 10.4% propia aún en pago = 69.8% de viviendas (ENIGH). Tailandia: 71.1% vivienda y terreno propios + 2.5% vivienda propia en terreno arrendado = 73.6% de hogares. Vivienda y hogar no son unidades idénticas.',
 'La vivienda propia aporta estabilidad patrimonial, aunque una hipoteca crea obligaciones. Las tasas disponibles muestran predominio de la propiedad en ambos países.',
 'Tailandia presenta mayor proporción en la aproximación disponible de 2024. La propiedad no prueba calidad de vivienda ni ausencia de deuda.',src.house,src.thhouse,
 'Barras con propiedad pagada/en pago cuando exista desglose comparable; indicar vivienda frente a hogar.','Casas habitadas y vida familiar, con escenas urbanas y rurales equivalentes.'],
 [0.499,2025,'Viviendas con automóvil o camioneta (proxy)',ND,'2025, encuesta identificada','Hogares con automóvil propio, dato no verificado',
 'México: EIC 2025 mide disponibilidad en vivienda, no propiedad legal ni sólo automóvil (incluye camioneta). Tailandia SES identifica automóvil HH18 y pickup/van HH19 por separado; falta tabulado nacional y unión de hogares sin doble conteo.',
 'Disponer de automóvil amplía opciones de movilidad y exige gasto de operación. La cifra mexicana no mide por sí sola tenencia jurídica del vehículo.',
 'En México, casi la mitad de las viviendas dispone de automóvil o camioneta. Falta verificar el dato tailandés y homologar propiedad y tipo de vehículo.',src.carown,src.ses,
 'Barras de disponibilidad de automóvil/camioneta sólo tras homologación; no usar vehículos registrados por habitante.','Familia junto a automóvil o camioneta en una escena cotidiana.'],
 [null,2024,'kWh por habitante/año, estimación residencial',null,2024,'kWh por habitante/año, cálculo residencial',
 'Cálculo propio. México: 304,011 GWh de consumo final SEN × 27.1% residencial × 1,000,000 / 130,861,007 habitantes; aproximado porque la participación está redondeada. Tailandia: 62,187 GWh × 1,000,000 / 71,668,011 habitantes. No usar electricidad total per cápita.',
 'El consumo residencial por habitante calculado es mayor en Tailandia. Clima, aire acondicionado, tarifas y equipamiento pueden explicar parte de la diferencia.',
 'Tailandia presenta mayor consumo residencial per cápita en 2024. Un mayor consumo no equivale automáticamente a mayor bienestar ni menor eficiencia.',src.energy+'\nPoblación: '+src.pop,src.thenergy+'\nPoblación: '+src.pop,
 'Barras de kWh residenciales por habitante/año, con aproximación indicada en México.','Vivienda con iluminación y electrodomésticos, destacando medidor de electricidad.'],
 [35310033,'Junio 2025','Tarjetas en operación para personas físicas',26657156,'Agosto 2026','Cuentas/tarjetas emitidas, bancos y no bancos',
 'México: 35,310,033 en operación (Banxico, apéndice), no las 26,517,380 de cartera comparable. Tailandia: BOT total cuentas emitidas; excluye Fleet Card. Fechas, cobertura y criterio de actividad diferentes. Una persona puede tener varias tarjetas.',
 'El número de instrumentos indica acceso al crédito y medios de pago, pero no equivale al número de personas bancarizadas.',
 'La serie mexicana verificada registra más tarjetas, con una comparación limitada. No comparar las tasas de inclusión sin contar personas y homologar vigencia.',src.mexcard,src.thcard,
 'Barras en millones de instrumentos con fechas y cobertura; no rotular como personas.','Pago con tarjeta en comercios cotidianos, sin mostrar números de tarjeta.'],
 [ND,'Definición y dato no verificados','MXN por hogar/mes',ND,'Definición y dato no verificados','THB por hogar/mes',
 'Economía digital no define una canasta estadística única: compras en línea, suscripciones, conectividad y equipos pueden superponerse. ENDUTIH mide acceso/uso y SES recoge gastos, pero no se verificó un agregado mensual homogéneo con este nombre.',
 'Para medirlo hay que definir categorías, población (todos los hogares o compradores) y periodo. El total nacional de ventas electrónicas no se divide directamente entre hogares.',
 'El indicador requiere definición operativa del profesor y tabulación de microdatos. No se inventó un gasto medio a partir de usuarios o ventas totales.',src.digital,src.ses,
 'Después de definir canasta: barras apiladas por suscripciones, conectividad y compras, sin doble conteo.','Compra en línea y servicios digitales en el hogar, con pantalla sin marcas ni datos privados.'],
 [null,2024,'Beneficios gubernamentales / ingreso corriente total',ND,'2025, encuesta identificada','Subsidios directos / ingreso total no verificado',
 'México: beneficios de programas gubernamentales promedio mensual 833 MXN / ingreso corriente total 25,955 MXN = 3.2094%. Incluye ingreso no monetario en denominador. No sustituir por todas las transferencias (17.7%). SES Thailand tiene categorías de ayudas, pero falta sumar sólo subsidios públicos directos.',
 'Los beneficios gubernamentales representan cerca de 3.21% del ingreso corriente del conjunto de hogares mexicanos; su importancia para hogares receptores puede ser mayor.',
 'El apoyo directo tiene un peso identificable en México. No es posible comparar con Tailandia sin aislar prestaciones públicas equivalentes y el mismo denominador.',src.enigh,src.ses,
 'Barras de subsidio/ingreso total tras completar Tailandia; comparar promedio general con receptores si hay datos.','Persona beneficiaria revisando apoyo social y presupuesto del hogar.']
];
const headers=['Código','Nombre exacto del indicador','México: dato','México: año o periodo','México: unidad/medida','Tailandia: dato','Tailandia: año o periodo','Tailandia: unidad/medida','Comparabilidad y notas','Análisis conciso','Conclusión','Fuentes México','Fuentes Tailandia','Gráfica sugerida','Imagen sugerida'];
const rows=names.map((r,i)=>[r[0],r[1],...detail[i]]);
if(rows.length!==25 || rows.some(r=>r.length!==15)) throw Error('Incorrect row dimensions');
const wb=Workbook.create();
const sh=wb.worksheets.add('C26-C50');
sh.showGridLines=false;
sh.tabColor='#244F70';
sh.getRange('A1:O26').values=[headers,...rows];
sh.getRange('A1:O26').format.font={name:'Arial',size:11,color:'#25313A'};
sh.getRange('A1:O26').format.wrapText=true;
sh.getRange('A1:O26').format.verticalAlignment='top';
const widths=[9,54,19,22,30,19,22,30,74,55,57,66,66,43,43];
widths.forEach((w,i)=>sh.getRangeByIndexes(0,i,26,1).format.columnWidth=w);
sh.getRange('A1:O1').format.fill='#244F70';
sh.getRange('A1:O1').format.font={name:'Arial',size:11,bold:true,color:'#FFFFFF'};
sh.getRange('A1:O1').format.horizontalAlignment='center';
sh.getRange('A1:O1').format.verticalAlignment='center';
sh.getRange('A1:O1').format.rowHeight=44;
sh.getRange('A2:A26').format.font={name:'Arial',size:11,bold:true,color:'#244F70'};
sh.getRange('C2:C26').format.horizontalAlignment='right';
sh.getRange('F2:F26').format.horizontalAlignment='right';
sh.getRange('C2:C26').setNumberFormat('#,##0.00');
sh.getRange('F2:F26').setNumberFormat('#,##0.00');
for(let i=0;i<25;i++){
 const row=i+2;
 if(i%2===1)sh.getRange(`A${row}:O${row}`).format.fill='#EAF4FA';
 sh.getRange(`A${row}:O${row}`).format.rowHeight=145;
 for(const col of ['C','F']){
  const val=rows[i][col==='C'?2:5];
  if(val==='ND'){
   sh.getRange(`${col}${row}`).format.fill='#FFF2CC';
   sh.getRange(`${col}${row}`).format.font={name:'Arial',size:11,bold:true,color:'#8A5A00'};
  }
 }
}
for(const code of ['C27','C28','C29','C33','C37','C39','C41','C44','C45','C46','C50']){
 const row=Number(code.slice(1))-24;
 sh.getRange(`C${row}`).setNumberFormat('0.00%');
 sh.getRange(`F${row}`).setNumberFormat('0.00%');
}
for(const code of ['C40','C48']){
 const row=Number(code.slice(1))-24;
 sh.getRange(`C${row}`).setNumberFormat('#,##0');
 sh.getRange(`F${row}`).setNumberFormat('#,##0');
}
sh.getRange('C14').setNumberFormat('0.0');
sh.getRange('F14').setNumberFormat('0.0');
const table=sh.tables.add('A1:O26',true,'InvestigacionC26C50');
table.style='TableStyleLight9';
table.showFilterButton=true;
sh.freezePanes.freezeRows(1);
sh.freezePanes.freezeColumns(2);

const notes=[
 ['México y Tailandia: investigación C26–C50. Consulta de fuentes: 12 de octubre de 2026.'],
 ['Para copiar a la matriz: seleccione A2:O26 y pegue como valores. Las fórmulas de esta hoja utilizan insumos inferiores.'],
 ['ND = no se verificó una cifra que responda al concepto solicitado. Las referencias o aproximaciones se identifican expresamente. ND no equivale a cero.'],
 ['Los nombres se copiaron literalmente del Excel del profesor. Las unidades, cobertura, periodos y definiciones disponibles se aclaran por separado.'],
 ['Datos observados verificados, no pronósticos. Periodos distintos no describen una comparación simultánea. Las cifras oficiales pueden revisarse.'],
 ['Las gráficas e imágenes son propuestas para la web. No se han incorporado fotografías ni se atribuye un ganador cuando falta comparabilidad.']
];
sh.getRange('B28:B33').values=notes;
sh.getRange('B28:B33').format.font={name:'Arial',size:11,color:'#244F70'};
sh.getRange('B28:B33').format.wrapText=false;
sh.getRange('B28:B33').format.rowHeight=24;
// Sources for derived measures on the same worksheet, outside the copy block.
const inputs=[
 ['Código','Insumo para cálculo','Valor','Unidad / referencia'],
 ['C26','Tailandia: población ocupada',41.51,'Millones, 2T 2026, NSO, fuente M2'],
 ['C26','Tailandia: población desocupada',0.40,'Millones, 2T 2026, NSO, fuente M2'],
 ['C31','Tailandia: consumo personal bancario',5217001,'Millones THB, agosto 2026, fuente M7'],
 ['C31','Tailandia: vivienda bancaria',2710872,'Millones THB, agosto 2026, fuente M7'],
 ['C31','Tailandia: terreno bancario',25914,'Millones THB, agosto 2026, fuente M7'],
 ['C47','México: consumo final eléctrico SEN',304011,'GWh, 2024, fuente L23'],
 ['C47','México: proporción residencial',0.271,'Participación redondeada, 2024, fuente L23'],
 ['C47','México: población',130861007,'Personas, 2024, WDI SP.POP.TOTL, fuente L23'],
 ['C47','Tailandia: consumo eléctrico residencial',62187,'GWh, 2024, EPPO, fuente M23'],
 ['C47','Tailandia: población',71668011,'Personas, 2024, WDI SP.POP.TOTL, fuente M23'],
 ['C50','México: beneficios gubernamentales',833,'MXN mensuales por hogar, 2024, fuente L26'],
 ['C50','México: ingreso corriente total',25955,'MXN mensuales por hogar, 2024, fuente L26'],
 ['C43','Tailandia: viajes pagados 4T 2025',123446.87,'Millones THB, BOT, fuente M19'],
 ['C43','Tailandia: viajes pagados 3T 2025',115735.82,'Millones THB, BOT, fuente M19'],
 ['C43','Tailandia: viajes pagados 2T 2025',124892.97,'Millones THB, BOT, fuente M19'],
 ['C43','Tailandia: viajes pagados 1T 2025',121446.25,'Millones THB, BOT, fuente M19'],
 ['C43','Tailandia: tipo de cambio promedio 2025',32.882809252867,'THB/USD, WDI PA.NUS.FCRF, fuente M19'],
 ['C44','Tailandia: hogares conectados',23131.3,'Miles, 1T 2026, tabla 18, fuente M20'],
 ['C44','Tailandia: total hogares',24818.3,'Miles, 1T 2026, tabla 15, fuente M20'],
 ['C45','México: vivienda propia pagada',0.594,'2024, ENIGH, fuente L21'],
 ['C45','México: vivienda propia en pago',0.104,'2024, ENIGH, fuente L21'],
 ['C45','Tailandia: vivienda y terreno propios',0.711,'2024, NSO tabla 1.22, fuente M21'],
 ['C45','Tailandia: vivienda en terreno arrendado',0.025,'2024, NSO tabla 1.22, fuente M21'],
];
sh.getRange('A36:D59').values=inputs;
sh.getRange('A36:D59').format.font={name:'Arial',size:11,color:'#25313A'};
sh.getRange('A36:D59').format.wrapText=true;
sh.getRange('A36:D59').format.rowHeight=40;
sh.getRange('A36:D36').format.fill='#BFD9EC';
sh.getRange('A36:D36').format.font={name:'Arial',size:11,bold:true,color:'#244F70'};
sh.getRange('C37:C59').setNumberFormat('#,##0.000');
for(const r of [43,56,57,58,59])sh.getRange(`C${r}`).setNumberFormat('0.0%');
sh.getRange('F2').formulas=[['=SUM(C37:C38)']];
sh.getRange('C6').formulas=[['=100/(1+C3)']];
sh.getRange('F6').formulas=[['=100/(1+F3)']];
sh.getRange('F7').formulas=[['=C39-C40-C41']];
sh.getRange('F19').formulas=[['=SUM(C49:C52)/C53']];
sh.getRange('F20').formulas=[['=C54/C55']];
sh.getRange('C21').formulas=[['=SUM(C56:C57)']];
sh.getRange('F21').formulas=[['=SUM(C58:C59)']];
sh.getRange('C23').formulas=[['=C42*C43*1000000/C44']];
sh.getRange('F23').formulas=[['=C45*1000000/C46']];
sh.getRange('C26').formulas=[['=C47/C48']];
// Height estimates include actual font-size line count and long URL wrapping.
// Cap neither the content nor rows; keep long source notes fully readable.
for(let i=0;i<25;i++){
 const values=rows[i];
 const maxLines=Math.max(...values.map((v,j)=>String(v??'').split('\n').reduce((n,s)=>n+Math.ceil(Math.max(s.length,1)/(widths[j]*0.85)),0)));
 sh.getRange(`A${i+2}:O${i+2}`).format.rowHeight=Math.max(72,maxLines*15+14);
}
wb.recalculate();
console.log((await wb.inspect({kind:'table',range:'C26-C50!A1:H7',include:'values,formulas',tableMaxRows:7,tableMaxCols:8,maxChars:3500})).ndjson);
const computed={};
for(const a of ['F2','C6','F6','F7','F19','F20','C21','F21','C23','F23','C26'])computed[a]=sh.getRange(a).values[0][0];
await fs.writeFile(path.join(base,'work','computed.json'),JSON.stringify(computed,null,2));
console.log('Computed',JSON.stringify(computed));
const errors=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!',options:{useRegex:true,maxResults:30},maxChars:1500});
console.log(errors.ndjson);
for(const [name,range] of [['datos','A1:H7'],['notas','I1:K7'],['fuentes','L1:O4'],['final','A20:H26'],['insumos','A36:D43']]){
 const img=await wb.render({sheetName:'C26-C50',range,scale:1,format:'png'});
 await fs.writeFile(path.join(base,'work',name+'.png'),new Uint8Array(await img.arrayBuffer()));
}
const file=await SpreadsheetFile.exportXlsx(wb);
await file.save(path.join(out,'Investigacion_C26_C50.xlsx'));
console.log('Saved',path.join(out,'Investigacion_C26_C50.xlsx'));
