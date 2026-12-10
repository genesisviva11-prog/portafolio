# Une motor + cuerpo del video + HUD -> semana1/<nombre>.html
# src_<nombre>.html = contenido del mundo  <!--SCREEN-->  capas de pantalla  <!--SCRIPT-->  <script>window.V={...}</script>
import sys
name=sys.argv[1]
src=open(f'src_{name}.html').read()
import re,os
from cta import cta
def toon(i,x,y,c,sc='1',t='0',extra=''):
    return f'<div class="toon" id="{i}" data-a="pop" data-t="{t}" style="left:{float(x)/float(sc):.1f}px;top:{float(y)/float(sc):.1f}px;--c:{c};zoom:{sc}"><div class="leg l"></div><div class="leg r"></div><div class="tb"><i class="eye l"></i><i class="eye r"></i><i class="mouth"></i><i class="cheek l"></i><i class="cheek r"></i>{extra}</div></div>'
src=re.sub(r'<!--TOON (\S+) (\S+) (\S+) (\S+) (\S+) (\S+)(?: (.*?))?-->',lambda m: toon(m[1],m[2],m[3],m[4],m[5],m[6],m[7] or ''),src)
src=re.sub(r'<!--CTA (\S+) (\S+) (\S+)(?: "([^"]*)" "([^"]*)")?-->',lambda m: cta(int(m[1]),int(m[2]),float(m[3]),*( [m[4],m[5]] if m[4] else [])),src)
world,rest=src.split('<!--SCREEN-->'); screen,script=rest.split('<!--SCRIPT-->')
html=f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>{name}</title>
<link rel="stylesheet" href="../fonts/fonts.css"><style>
{open('engine.css').read()}
</style></head><body>
<div id="stage"><div id="bg"></div>
<div id="world">
{world}
</div>
{screen}
{open(os.environ.get('HUD','hud.html')).read()}
</div>
{script}
<script src="engine.js"></script>
</body></html>'''
open(f'{name}.html','w').write(html)
