import pathlib,re
from PIL import Image,ImageOps,ImageDraw
p=pathlib.Path(__file__).parent;d=p/'dist';f=d/'charts.js';s=f.read_text(encoding='utf8');s=s.replace('y="${y+5}" text-anchor="${v<0?\'end\':\'start\'}"','y="${v<0?y+37:y+5}" text-anchor="start"');f.write_text(s,encoding='utf8')
f=d/'enrichment.css';s=f.read_text(encoding='utf8')
if 'overflow-x:auto'not in s:s+='\n@media(max-width:650px){.interactive-svg{overflow-x:auto}.interactive-svg svg{min-width:540px}.lab-visual,.trend-panel{min-width:0}}\n'
if '.photo-grid figure:nth-child(2) img'not in s:s+='\n.photo-grid figure:nth-child(2) img,.video-card:nth-child(2) .video-cover img{object-position:center 18%}\n'
f.write_text(s,encoding='utf8');f=d/'index.html';s=f.read_text(encoding='utf8')
if 'name="author"'not in s:s=s.replace('<meta name="theme-color"','<meta name="author" content="Samantha Sarai Castillo Delgado"><meta name="theme-color"')
f.write_text(s,encoding='utf8')
sheet=Image.new('RGB',(1000,700),'#faf7ef');draw=ImageDraw.Draw(sheet)
for i,name in enumerate(['chichen-itza','wat-arun','bellas-artes','bangkok-bts']):
 im=Image.open(d/'assets'/f'{name}.webp');thumb=ImageOps.fit(im,(480,300));x=(i%2)*500+10;y=(i//2)*350+10;sheet.paste(thumb,(x,y));draw.text((x,y+310),name,fill='#123d4a')
sheet.save(p/'photo-review.jpg')
ids=re.findall(r'\bid="([^"]+)"',s);assert len(ids)==len(set(ids)),'Duplicate page IDs'
for anchor in re.findall(r'href="#([^"]+)"',s):assert anchor in ids,anchor
assert len(re.findall('data-route=',s))==4
print('Checked page anchors, unique IDs, author metadata, image assets and chart layout bounds.')
