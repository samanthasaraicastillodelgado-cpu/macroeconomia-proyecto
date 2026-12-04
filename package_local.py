import pathlib,base64,re
p=pathlib.Path(__file__).parent;d=p/'dist';s=(d/'index.html').read_text(encoding='utf8');css=(d/'style.css').read_text(encoding='utf8');js=(d/'app.js').read_text(encoding='utf8');data=(d/'data.json').read_text(encoding='utf8').replace('<','\\u003c')
s=s.replace('<link rel="stylesheet" href="style.css">','<style>'+css+'</style>').replace('<script src="app.js" defer></script>','<script>window.MACRO_DATA='+data+';</script><script>'+js+'</script>')
s=s.replace('<link rel="stylesheet" href="enrichment.css">','<style>'+(d/'enrichment.css').read_text(encoding='utf8')+'</style>')
for name in ['charts-data.js','charts.js']:s=s.replace(f'<script src="{name}" defer></script>','<script>'+(d/name).read_text(encoding='utf8')+'</script>')
for image in (d/'assets').glob('*.webp'):s=s.replace('assets/'+image.name,'data:image/webp;base64,'+base64.b64encode(image.read_bytes()).decode())
out=p/'Entre_dos_economias.html';out.write_text(s,encoding='utf8');print(out.resolve());print('Bytes',out.stat().st_size)
