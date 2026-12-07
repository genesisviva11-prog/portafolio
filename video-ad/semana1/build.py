# Une motor + cuerpo del video + HUD -> semana1/<nombre>.html
# src_<nombre>.html = contenido del mundo  <!--SCREEN-->  capas de pantalla  <!--SCRIPT-->  <script>window.V={...}</script>
import sys
name=sys.argv[1]
src=open(f'src_{name}.html').read()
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
{open('hud.html').read()}
</div>
{script}
<script src="engine.js"></script>
</body></html>'''
open(f'{name}.html','w').write(html)
