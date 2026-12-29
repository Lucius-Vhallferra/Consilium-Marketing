"""Genera el manual desde los módulos y las dos muestras históricas. Requiere Playwright y Chromium."""
from pathlib import Path as P
from playwright.sync_api import sync_playwright
import re,html,base64,shutil
root=P(__file__).resolve().parents[1]
ref=root/'consilium-marketing/references'
def pages(name):
    result=[]
    for part in re.split(r'^## ',(ref/(name+'.md')).read_text(),flags=re.M)[1:]:
        lines=[]
        for s in part.strip().splitlines():
            if not s.strip() or s.startswith('|---'):continue
            if s.startswith('|'):s='@'+s.strip('|').strip()
            elif s.startswith('### '):s=s[1:]
            lines.append(s)
        result.append(lines)
    return result
front,extra,supervision=map(pages,['manual','canales','supervision'])
cases=[pages('caso-'+s) for s in 'ABCD']
assert list(map(len,[front,extra,supervision,*cases]))==[10,7,5,9,9,9,10]
allmods=[];areas=[]
for i in range(1,51):
    raw=(ref/f'M{i:02d}.md').read_text().split('\n\n')
    area=next(t for t in raw if t.startswith('Área ·')).strip()[7:]
    if area not in areas:areas.append(area)
    allmods.append((area,[raw[0][2:]]+raw[1:5]))
assert len(areas)==9
esc=lambda s:re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',html.escape(s))
def render(p):
 h='<h1>'+esc(p[0])+'</h1><p class="lead">'+esc(p[1])+'</p>'
 table=False
 for l in p[2:]:
  if l.startswith('@'):
   if not table:h+='<table>'
   h+='<tr>'+''.join('<td>'+esc(cell.strip())+'</td>' for cell in l[1:].split('|'))+'</tr>'
   table=True;continue
  if table:h+='</table>';table=False
  h+=('<h2>'+esc(l[3:])+'</h2>' if l.startswith('## ') else '<p>'+esc(l)+'</p>')
 if table:h+='</table>'
 if p[0]=='Las dos muestras históricas':
  photos='<div class="pair">'
  for name,label in [('A','A · Categoría ausente'),('B','B · Falta la condición de acceso')]:
   img=base64.b64encode((root/'tools/muestras'/(name+'.png')).read_bytes()).decode()
   photos+=f'<figure><img src="data:image/png;base64,{img}"><figcaption>{label}</figcaption></figure>'
  h=h.replace('</p>','</p>'+photos+'</div>',1)
 return h
sheets=[]
for p in front:sheets.append(('Fundamentos' if len(sheets)<2 else 'Guía de operación',render(p)))
for k in range(0,50,2):
 h=''.join('<article><small>'+area+'</small>'+render(p)+'</article>' for area,p in allmods[k:k+2])
 sheets.append(('Atlas de módulos',h))
for p in extra:sheets.append(('Taller de aplicación',render(p)))
for p in supervision:sheets.append(('Identificación y supervisión',render(p)))
for j,c in enumerate(cases):
 for p in c:sheets.append(('Caso '+'ABCD'[j]+'  /  '+c[0][0],render(p)))
toc=[(3,'Carta del fundador y filosofía'),(5,'Instalación y modalidades'),(7,'Investigación y entrega'),(9,'Embudos y finanzas'),(11,'Simulador y gestión de incidentes')]+[(13+(i-1)//2,f'M{i:02d}–M{k:02d}  ·  '+a) for i,k,a in zip([1,6,11,16,22,28,31,37,49],[5,10,15,21,27,30,36,48,50],areas)]+[(38,'Plataformas, anuncios y talento'),(43,'Continuidad y biblioteca'),(45,'Rúbrica, veto y segunda revisión'),(50,'A  ·  Kilómetro Naranja'),(59,'B  ·  TurnoNexo'),(68,'C  ·  Mesa de Ida'),(77,'D  ·  La campaña de Consilium Marketing')]
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Arial,sans-serif;color:#192f32;background:#fffcf6}section{width:210mm;height:296.9mm;position:relative;break-after:page;padding:15mm 17mm 14mm;--sz:18px}section:last-child{break-after:auto}header,footer{color:#091e69;font-size:12px;letter-spacing:1.2px;display:flex;justify-content:space-between;border-bottom:1px solid #83aca2;padding-bottom:12px;text-transform:uppercase;font-weight:bold}footer{position:absolute;bottom:12mm;left:17mm;right:17mm;border-bottom:0;border-top:1px solid #83aca2;padding:11px 0 0;font-size:10px}main{font-size:var(--sz);margin-top:1.45em}h1{font:normal 2.45em/1.05 'Liberation Serif',serif;letter-spacing:-.025em;color:#091e69;margin:0 0 .35em}h2,small{color:#805711;font-weight:bold;font-size:1.03em;margin:1.2em 0 .32em}p{margin:0 0 .72em;line-height:1.42}.lead{font:italic 1.26em/1.31 'Liberation Serif',serif;color:#091e69;margin-bottom:1.05em}strong{color:#091e69}article{padding:1.28em;background:#eef1fa;border-top:4px solid #091e69;margin-bottom:1.35em}article:last-child{background:#f8eee0;border-color:#d8ab45}article h1{font-size:1.78em;margin-top:.35em}article p:last-child{margin-bottom:0}small{font-size:.74em;letter-spacing:1.6px;text-transform:uppercase}table{font-size:.85em;border-collapse:collapse;width:100%;line-height:1.35}td{padding:.58em .46em;border-bottom:1px solid #c2d3cb;vertical-align:top}tr:first-child{background:#091e69;color:white;font-weight:bold}tr:nth-child(even){background:#eef1fa}a{text-decoration:none;color:inherit}nav a{display:flex;justify-content:space-between;padding:6px 0;border-bottom:1px solid #cee0d5;font-size:16px}nav b{color:#805711}.cover{background:#0c3f3d;color:white;overflow:hidden}.cover h1{font-size:97px;color:#fff8e9;line-height:.96;margin:150px 0 42px}.cover header,.cover footer{color:#ecf5dc}.cover p{font:28px/1.35 'Liberation Serif';max-width:580px}.orb{position:absolute;width:590px;height:590px;border:76px solid #ffaf68;outline:25px solid #e8743a;border-radius:100%;right:-195px;bottom:-265px}.cover footer{right:auto;letter-spacing:1px;font-size:11px;line-height:1.7;bottom:18mm}"""
css+=' .pair{display:flex;gap:4%;margin:1em 0}.pair figure{margin:0;width:48%}.pair img{width:100%}.pair figcaption{font-weight:bold;font-size:.8em;color:#091e69}article p{line-height:1.34} tr{break-inside:avoid}'
logo=base64.b64encode((root/'web/concilio.png').read_bytes()).decode()
css+='''.cover{background:#091e69;color:#fffaef;text-align:center;outline:2px solid #d8ab45;outline-offset:-34px}.cover h1{font:bold 78px Georgia,serif;margin:42px 0 0;letter-spacing:3px}.cover img{width:375px;border-radius:50%;margin:52px auto 35px}.cover h2{color:#fffaef;font:32px Georgia,serif;letter-spacing:18px;margin:0}.cover p{font:54px Georgia,serif;margin:0 auto}.cover footer{left:18mm;right:18mm;display:block;text-align:center;bottom:25mm;font-size:15px;border-color:#d8ab45}.cover header{color:#fffaef;border-color:#d8ab45}'''
doc='<html lang="es"><meta charset="utf-8"><title>Consilium Marketing 2.1 · Manual</title><style>'+css+'''</style><body><section class="cover"><header>Skill de marketing para IA<span>Edición 2.1</span></header><h1>CONSILIUM</h1><h2>MARKETING</h2><img src="data:image/png;base64,'''+logo+'''"><p>Manual de uso</p><footer>Luis Saúz (Lucius Vhallferra)<br>ACEMV Strategy &amp; Unitology Studio</footer></section>'''
sheets.insert(0,('Índice','<h1>Guía de lectura</h1><p class="lead">Elige una sección. Pulsa «Índice» al pie para regresar.</p><nav>'+''.join(f'<a href="#p{i}">{v}<b>{i:02d}</b></a>' for i,v in toc)+'</nav>'))
for i,(name,h) in enumerate(sheets,2):
 doc+=f'<section id="p{i}"><header>{name}<span>Consilium Marketing  /  2.1</span></header><main>{h}</main><footer><a href="#p2">Índice</a><span>ACEMV Strategy &amp; Unitology Studio</span><span>{i:02d} / 86</span></footer></section>'
doc+='</body></html>'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
 p=b.new_page();p.set_content(doc)
 print(p.evaluate("""()=>Array.from(document.querySelectorAll('main')).map(m=>{let s=18.6;let r=m.closest('section');while(m.getBoundingClientRect().bottom>r.querySelector('footer').getBoundingClientRect().top-22 && s>10){s-=0.2;r.style.setProperty('--sz',s+'px')}return [r.id,s.toFixed(1)]}).filter(v=>v[1]<15)"""))
 assert len(sheets)==85
 assert p.evaluate("Array.from(document.querySelectorAll('main')).every(m=>m.getBoundingClientRect().bottom < m.closest('section').querySelector('footer').getBoundingClientRect().top-12 && m.scrollWidth<=m.clientWidth+2)")
 p.pdf(path=str(root/'Manual'/'Consilium-Manual-2.1.pdf'),prefer_css_page_size=True,print_background=True,tagged=True)
 b.close()
