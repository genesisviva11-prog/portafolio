# Bloque CTA reutilizable: python3 -c ... no; se importa desde gen.py
def cta(x,y,t,line1='Escríbeme',sub='y te explico 👇'):
    return f'''
  <section class="scene" style="left:{x}px;top:{y}px">
    <div class="deco" data-a="spin" style="left:680px;top:120px;width:480px;height:480px"></div>
    <div class="abs h fit" style="left:84px;top:520px;font-size:120px"><span class="m"><span class="mi" data-a="up" data-t="{t:.2f}">{line1}</span></span></div>
    <div class="abs h fit" data-maxw="940" style="left:70px;top:670px;font-size:150px"><span class="kw" data-a="pop" data-t="{t+.35:.2f}" data-d=".6"><em>CATÁLOGO</em></span></div>
    <div class="abs" style="left:90px;top:920px;font-size:54px;color:var(--g);white-space:nowrap"><span class="m"><span class="mi" data-a="up" data-t="{t+.8:.2f}">{sub}</span></span></div>
    <div class="abs" data-a="pop" data-t="{t+1.1:.2f}" data-d=".6" style="left:90px;top:1040px"><span class="btn" id="cta">Escribir por WhatsApp <span>→</span></span></div>
    <div class="abs" style="left:90px;top:1300px">
      <div class="h" style="font-size:110px"><span class="m"><span class="mi" data-a="up" data-t="{t+1.5:.2f}">Alejandra</span></span><span class="m"><span class="mi" data-a="up" data-t="{t+1.65:.2f}" style="color:var(--o)">.</span></span></div>
      <div class="mono" style="font-size:22px;color:var(--g);margin-top:18px"><span class="m"><span class="mi" data-a="up" data-t="{t+1.8:.2f}">diseñadora web · valencia · venezuela</span></span></div>
    </div>
  </section>'''
