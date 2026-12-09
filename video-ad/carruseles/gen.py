# Genera los carruseles (1080x1350) como HTML: python3 gen.py  ->  cN.html
# Luego: node shoot.js  ->  png/cN_XX.png
import html as H

CSS = '''
*{margin:0;padding:0;box-sizing:border-box}
:root{--o:#FF5A1F;--k:#0A0A0A;--k2:#141414;--k3:#1E1E1E;--w:#F5F3EF;--g:#8A8780}
body{background:#222;font-family:Inter,sans-serif;color:var(--w);-webkit-font-smoothing:antialiased}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;margin:0 0 40px;
  background:radial-gradient(120% 80% at 50% 35%,#17120f 0%,#0a0a0a 55%,#050505 100%)}
.s::before{content:'';position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px);background-size:90px 90px}
.a{position:absolute}
.top{position:absolute;left:70px;right:70px;top:56px;display:flex;justify-content:space-between;font-size:24px;letter-spacing:.18em;text-transform:uppercase;color:var(--g);font-weight:600}
.top b{color:var(--w);font-weight:900;letter-spacing:-.02em;font-size:30px;text-transform:none}
.top b i{color:var(--o);font-style:normal}
.bot{position:absolute;left:70px;right:70px;bottom:56px;display:flex;justify-content:space-between;align-items:center;font-size:24px;letter-spacing:.16em;text-transform:uppercase;color:var(--g);font-weight:600}
.bot .sw{color:var(--k);background:var(--o);padding:14px 24px;letter-spacing:.06em;font-weight:900}
.h{font-weight:900;text-transform:uppercase;letter-spacing:-.045em;line-height:.92}
.h em{font-style:normal;color:var(--o)}
.hl{background:var(--o);color:var(--k);padding:0 .12em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.p{font-size:42px;line-height:1.3;font-weight:500;color:#d9d6cf}
.p b{color:var(--w);font-weight:800}
.p em{font-style:normal;color:var(--o);font-weight:800}
.mono{font-family:ui-monospace,Menlo,monospace;font-size:26px;letter-spacing:.12em;text-transform:uppercase;color:var(--g)}
.num{display:inline-flex;align-items:center;justify-content:center;width:120px;height:120px;background:var(--o);color:var(--k);font-weight:900;font-size:68px}
.chip{display:inline-flex;align-items:center;gap:12px;padding:16px 28px;background:var(--o);color:var(--k);font-weight:800;font-size:34px}
.chip.o{background:transparent;color:var(--w);border:3px solid rgba(245,243,239,.25)}
.row{position:absolute;left:70px;right:70px;padding:30px 36px;background:rgba(245,243,239,.05);border:2px solid rgba(245,243,239,.13);display:flex;justify-content:space-between;align-items:center;font-size:40px;font-weight:700}
.row b{font-weight:900;font-size:50px}
.row.on{background:var(--o);color:var(--k);border:0}
.ph{position:absolute;border:12px solid #050505;border-radius:58px;overflow:hidden;background:#fff;box-shadow:0 0 0 2px #333,0 50px 120px rgba(0,0,0,.7),0 0 140px rgba(255,90,31,.22)}
.ph img{position:absolute;left:0;top:0;width:100%}
.ring{position:absolute;border:6px solid var(--o);border-radius:14px;box-shadow:0 0 0 8px rgba(255,90,31,.25),0 0 40px rgba(255,90,31,.7)}
.big{font-size:300px;line-height:1}
.tbl{position:absolute;left:70px;right:70px;border-collapse:collapse;font-size:34px}
.tbl td,.tbl th{padding:22px 20px;border-bottom:2px solid rgba(245,243,239,.12);text-align:left}
.tbl th{font-size:26px;letter-spacing:.12em;text-transform:uppercase;color:var(--g);font-weight:700}
.tbl td.y{color:var(--o);font-weight:900}
.bub{position:absolute;padding:28px 38px;border-radius:40px 40px 40px 10px;background:#fff;color:#111;font-weight:800;font-size:54px;box-shadow:0 20px 50px rgba(0,0,0,.5)}
.bub small{display:block;font-size:22px;color:#888;font-weight:600;margin-top:6px;text-align:right}
.kw{display:inline-block;border:8px solid var(--o);padding:.05em .25em .1em;color:var(--o)}
.btn{display:inline-flex;align-items:center;gap:20px;background:var(--o);color:var(--k);font-weight:900;text-transform:uppercase;font-size:44px;padding:30px 56px;border-radius:100px}
/* muñequitos */
.toon{position:absolute;width:300px;height:360px}
.toon .tb{position:absolute;left:0;top:0;width:300px;height:300px;border-radius:48% 48% 44% 44%;background:var(--c);box-shadow:inset -22px -26px 0 rgba(0,0,0,.13),0 30px 60px rgba(0,0,0,.45)}
.toon .eye{position:absolute;top:92px;width:64px;height:76px;background:#fff;border-radius:50%}
.toon .eye.l{left:68px}.toon .eye.r{right:68px}
.toon .eye::after{content:'';position:absolute;left:var(--px,18px);top:var(--py,22px);width:30px;height:36px;background:#111;border-radius:50%}
.toon .mouth{position:absolute;left:50%;top:188px;width:72px;height:var(--mh,26px);margin-left:-36px;background:#3a1010;border-radius:6px 6px 40px 40px}
.toon .cheek{position:absolute;top:178px;width:42px;height:22px;border-radius:50%;background:rgba(255,110,140,.55)}
.toon .cheek.l{left:38px}.toon .cheek.r{right:38px}
.toon .leg{position:absolute;top:282px;width:46px;height:70px;border-radius:0 0 24px 24px;background:var(--c);filter:brightness(.8)}
.toon .leg.l{left:80px}.toon .leg.r{right:80px}
.toon .prop{position:absolute;font-size:110px;line-height:1}
.toon.zz .eye{height:10px;top:125px}.toon.zz .eye::after{display:none}
'''

def toon(x, y, c, sc=1.0, prop='', px=18, py=22, mh=26, sleep=False):
    return (f'<div class="toon{" zz" if sleep else ""}" style="left:{x/sc:.0f}px;top:{y/sc:.0f}px;--c:{c};zoom:{sc};--px:{px}px;--py:{py}px;--mh:{mh}px">'
            f'<div class="leg l"></div><div class="leg r"></div><div class="tb"><i class="eye l"></i><i class="eye r"></i>'
            f'<i class="mouth"></i><i class="cheek l"></i><i class="cheek r"></i>{prop}</div></div>')

def phone(img, x, y, w, h, ofs=0, rings=()):
    s = (w - 24) / 430
    r = ''.join(f'<div class="ring" style="left:{rx*s-8:.0f}px;top:{(ry-ofs)*s-8:.0f}px;width:{rw*s+16:.0f}px;height:{rh*s+16:.0f}px"></div>' for rx, ry, rw, rh in rings)
    return f'<div class="ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><img src="../shots/{img}.jpg" style="top:{-ofs*s:.0f}px">{r}</div>'

def page(name, slides, tag):
    n = len(slides)
    out = []
    for i, body in enumerate(slides, 1):
        last = i == n
        bot = ('<span>diseñadora web · valencia</span><span class="sw">guárdalo 🔖</span>' if last
               else f'<span>{tag}</span><span class="sw">desliza →</span>')
        out.append(f'<div class="s" id="s{i}"><div class="top"><b>Alejandra<i>.</i></b><span>{i:02d} / {n:02d}</span></div>{body}<div class="bot">{bot}</div></div>')
    open(f'{name}.html', 'w').write(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{name}</title><style>{CSS}</style></head><body>{"".join(out)}</body></html>')

def cta(line='¿Quieres el tuyo?'):
    fs = 110 if len(line) <= 16 else 74
    return f'''
  <div class="a h" style="left:70px;top:{300 if fs==110 else 340}px;font-size:{fs}px;white-space:nowrap">{line}</div>
  <div class="a h" style="left:70px;top:470px;font-size:110px">Escríbeme</div>
  <div class="a h" style="left:62px;top:600px;font-size:150px"><span class="kw">CATÁLOGO</span></div>
  <div class="a p" style="left:70px;top:860px">y te explico todo por WhatsApp 👇</div>
  <div class="a" style="left:70px;top:960px"><span class="btn">Escríbeme →</span></div>
  <div class="a mono" style="left:70px;top:1150px">promo diseño $50 · tú cubres hosting y dominio</div>'''

# ---------- 1 · SUBIR UN PRODUCTO AL ALMACÉN ----------
page('c1', [
 f'''<div class="a mono" style="left:70px;top:190px">// tutorial · guárdalo 🔖</div>
  <div class="a h" style="left:70px;top:250px;font-size:130px">Cómo subir<br>un producto<br>a tu <span class="hl">almacén</span></div>
  <div class="a p" style="left:70px;top:690px">En <b>menos de 1 minuto</b> ⏱️<br>paso a paso 👉</div>
  {phone('admin_list', 600, 640, 400, 640)}''',
 f'''<div class="a" style="left:70px;top:180px"><span class="num">1</span></div>
  <div class="a h" style="left:220px;top:190px;font-size:80px">Entra a tu<br><em>almacén</em></div>
  <div class="a p" style="left:70px;top:400px;width:440px">Desde tu celular, con tu usuario y clave. <b>Ahí ves todos tus productos.</b></div>
  {phone('admin_list', 540, 360, 470, 900)}''',
 f'''<div class="a" style="left:70px;top:180px"><span class="num">2</span></div>
  <div class="a h" style="left:220px;top:190px;font-size:80px">Toca<br>“<em>+ Agregar</em>”</div>
  <div class="a p" style="left:70px;top:400px;width:440px">El botón de arriba. Se abre la ficha de tu producto nuevo ✨</div>
  {phone('admin_list', 540, 360, 470, 900, 0, [(14,186,402,46)])}''',
 f'''<div class="a" style="left:70px;top:180px"><span class="num">3</span></div>
  <div class="a h" style="left:220px;top:190px;font-size:80px">Sube tus<br><em>fotos</em> 📸</div>
  <div class="a p" style="left:70px;top:400px;width:440px">Directo de tu galería. <b>La primera es la portada.</b></div>
  {phone('admin_edit', 540, 360, 470, 900, 0, [(44,160,112,112)])}''',
 f'''<div class="a" style="left:70px;top:180px"><span class="num">4</span></div>
  <div class="a h" style="left:220px;top:190px;font-size:80px">Nombre,<br>marca y <em>colores</em></div>
  <div class="a p" style="left:70px;top:400px;width:440px">Así tu cliente lo encuentra rápido en el buscador 🔍</div>
  {phone('admin_edit', 540, 360, 470, 900, 300, [(44,477,342,49),(44,553,168,49),(44,629,342,49)])}''',
 f'''<div class="a" style="left:70px;top:180px"><span class="num">5</span></div>
  <div class="a h" style="left:220px;top:190px;font-size:80px">Pon el<br><em>precio</em> 💵</div>
  <div class="a p" style="left:70px;top:400px;width:440px">Detal y mayor, en dólares. <b>El cliente lo ve en Bs a tasa BCV solito.</b></div>
  {phone('admin_list', 540, 360, 470, 900, 0, [(100,314,172,30)])}''',
 f'''<div class="a" style="left:70px;top:180px"><span class="num">6</span></div>
  <div class="a h" style="left:220px;top:190px;font-size:80px">¿Se acabó?<br>Márcalo <em>agotado</em></div>
  <div class="a p" style="left:70px;top:400px;width:440px">Un toque y listo. <b>Nadie te pregunta por algo que no tienes</b> 🙌</div>
  {phone('admin_list', 540, 360, 470, 900, 0, [(350,280,60,60)])}''',
 cta('¿Así de fácil?'),
], 'almacén paso a paso')

# ---------- 2 · CATÁLOGO O PÁGINA WEB ----------
page('c2', [
 '''<div class="a mono" style="left:70px;top:190px">// te lo explico fácil</div>
  <div class="a h" style="left:70px;top:240px;font-size:150px">¿Catálogo</div>
  <div class="a h" style="left:70px;top:410px;font-size:90px;color:var(--g)">o</div>
  <div class="a h" style="left:70px;top:510px;font-size:125px;white-space:nowrap"><span class="hl">página web?</span></div>
  <div class="a p" style="left:70px;top:720px">¿Cuál necesita <b>tu negocio</b>? 🤔<br>Desliza y sal de dudas 👉</div>''',
 '''<div class="a mono" style="left:70px;top:190px">① opción 1</div>
  <div class="a h" style="left:70px;top:250px;font-size:150px"><em>Catálogo</em></div>
  <div class="a p" style="left:70px;top:440px;width:940px">Una tienda con <b>tus productos, fotos y precios</b> que compartes <em>por link</em> 🔗</div>
  <div class="row" style="top:680px"><span>✆ WhatsApp</span><b>✓</b></div>
  <div class="row" style="top:810px"><span>◎ Instagram</span><b>✓</b></div>
  <div class="row" style="top:940px"><span>◔ Estados</span><b>✓</b></div>''',
 '''<div class="a h" style="left:70px;top:200px;font-size:100px">Catálogo es<br><span class="hl">ideal si…</span></div>
  <div class="a p" style="left:70px;top:470px;width:940px;line-height:1.6">
   ✓ Ya tienes <b>clientes</b> que te escriben<br>
   ✓ Vendes por <b>WhatsApp e Instagram</b><br>
   ✓ Quieres dejar de mandar <b>fotos y precios</b> uno por uno<br>
   ✓ Quieres empezar <b>rápido</b> 🚀</div>''',
 '''<div class="a mono" style="left:70px;top:190px">② opción 2</div>
  <div class="a h" style="left:70px;top:250px;font-size:140px"><em>Página web</em></div>
  <div class="a p" style="left:70px;top:430px;width:940px">Todo lo del catálogo <b>+ te encuentran en Google</b> 🔍</div>
  <div class="a" style="left:70px;top:620px;width:940px;height:480px;background:#f1f3f4;border-radius:30px">
    <div class="a" style="left:40px;right:40px;top:40px;height:96px;border-radius:48px;background:#fff;display:flex;align-items:center;padding:0 34px;font-size:34px;color:#222">🔍 carteras en Valencia</div>
    <div class="a" style="left:40px;right:40px;top:170px;padding:26px 30px;border-radius:22px;background:#fff;box-shadow:0 0 0 6px var(--o);font-family:Arial,sans-serif"><div style="color:#1a7f37;font-size:22px">tutienda.com</div><div style="color:#1a0dab;font-size:32px;margin:4px 0">Tu Tienda · Carteras al mayor y detal</div><div style="color:#555;font-size:22px">Catálogo, precios en $ y Bs, envíos…</div></div>
    <div class="a" style="left:40px;right:40px;top:350px;padding:26px 30px;border-radius:22px;background:#fff;opacity:.5;font-family:Arial,sans-serif"><div style="color:#1a7f37;font-size:22px">otrositio.com</div><div style="color:#1a0dab;font-size:32px">Otra tienda…</div></div>
  </div>''',
 '''<div class="a h" style="left:70px;top:200px;font-size:100px">Página web es<br><span class="hl">ideal si…</span></div>
  <div class="a p" style="left:70px;top:470px;width:940px;line-height:1.6">
   ✓ Quieres que te encuentre <b>gente nueva</b><br>
   ✓ Quieres verte más <b>profesional</b> ✨<br>
   ✓ Tienes <b>local o marca</b> que crecer<br>
   ✓ Quieres vender <b>24/7</b> 🌙</div>''',
 '''<div class="a h" style="left:70px;top:190px;font-size:90px">Comparación</div>
  <table class="tbl" style="top:330px"><tr><th></th><th>Catálogo</th><th>Página web</th></tr>
   <tr><td>Se comparte por link</td><td class="y">✓</td><td class="y">✓</td></tr>
   <tr><td>Precios en $ y Bs</td><td class="y">✓</td><td class="y">✓</td></tr>
   <tr><td>Carrito → WhatsApp</td><td class="y">✓</td><td class="y">✓</td></tr>
   <tr><td>Almacén incluido</td><td class="y">✓</td><td class="y">✓</td></tr>
   <tr><td>Aparece en Google</td><td>—</td><td class="y">✓</td></tr>
   <tr><td>Más secciones y marca</td><td>—</td><td class="y">✓</td></tr></table>
  <div class="a mono" style="left:70px;top:1130px">los dos traen tu almacén 📦</div>''',
 cta('¿Ya sabes cuál?'),
], 'catálogo vs página web')

# ---------- 3 · CUÁNTO CUESTA ----------
page('c3', [
 '''<div class="a big" style="left:720px;top:170px;font-size:220px">💸</div>
  <div class="a mono" style="left:70px;top:190px">// sin letra pequeña</div>
  <div class="a h" style="left:70px;top:420px;font-size:140px">¿Cuánto<br>cuesta tu<br><span class="hl">página web?</span></div>
  <div class="a p" style="left:70px;top:900px">Son <b>3 cosas</b>. Te las explico 👉</div>''',
 '''<div class="a" style="left:70px;top:190px"><span class="num">1</span></div>
  <div class="a h" style="left:220px;top:200px;font-size:110px"><em>Dominio</em> 🌐</div>
  <div class="a p" style="left:70px;top:400px;width:940px">Es tu <b>dirección</b> en internet. Como la dirección de tu casa 🏡</div>
  <div class="a" style="left:70px;top:640px;width:940px;height:200px;border-radius:30px;background:#f1f3f4"><div class="a" style="left:40px;right:40px;top:52px;height:96px;border-radius:48px;background:#fff;display:flex;align-items:center;padding:0 34px;font-size:40px;color:#222">🔒 tutienda<b style="color:var(--o)">.com</b></div></div>
  <div class="a mono" style="left:70px;top:900px">se paga 1 vez al año · lo cubres tú</div>''',
 '''<div class="a" style="left:70px;top:190px"><span class="num">2</span></div>
  <div class="a h" style="left:220px;top:200px;font-size:110px"><em>Hosting</em> ☁️</div>
  <div class="a p" style="left:70px;top:400px;width:940px">Es el <b>lugar donde vive</b> tu página, para que esté en línea 24/7.</div>
  <div class="a big" style="left:0;right:0;top:600px;text-align:center">🏠</div>
  <div class="a" style="left:0;right:0;top:960px;text-align:center"><span class="chip">🟢 en línea 24/7</span></div>
  <div class="a mono" style="left:70px;top:1110px">lo cubres tú · te ayudo a elegirlo</div>''',
 f'''<div class="a" style="left:70px;top:190px"><span class="num">3</span></div>
  <div class="a h" style="left:220px;top:200px;font-size:110px"><em>Diseño</em> 🎨</div>
  <div class="a p" style="left:70px;top:400px;width:940px">Tu catálogo o página <b>+ tu almacén</b>. Esto es lo que hago yo 👩‍💻</div>
  {phone('store_usd', 120, 580, 380, 580)}{phone('admin_list', 580, 600, 380, 580)}''',
 '''<div class="a h" style="left:70px;top:200px;font-size:100px">¿Qué trae<br>el <span class="hl">diseño?</span></div>
  <div class="a p" style="left:70px;top:470px;width:940px;line-height:1.6">
   ✓ Tu tienda con <b>fotos y precios</b><br>
   ✓ Precios en <b>$ y Bs (BCV)</b><br>
   ✓ Detal y <b>mayor</b><br>
   ✓ Carrito → pedido a <b>tu WhatsApp</b><br>
   ✓ <b>Almacén</b> para subir y editar<br>
   ✓ Te <b>enseño a usarlo</b> 👩‍🏫</div>''',
 '''<div class="a mono" style="left:70px;top:190px">// en resumen 🧾</div>
  <div class="a h" style="left:70px;top:240px;font-size:120px">Ahorita:</div>
  <div class="row on" style="top:440px"><span>🎨 Diseño · PROMO</span><b style="font-size:90px">$50</b></div>
  <div class="row" style="top:640px"><span>🌐 Dominio</span><span>lo cubres tú</span></div>
  <div class="row" style="top:770px"><span>☁️ Hosting</span><span>lo cubres tú</span></div>
  <div class="a p" style="left:70px;top:940px">✨ <b>Y la página es tuya.</b></div>''',
 cta('¿Te digo cuánto te sale?'),
], 'precios claros')

# ---------- 4 · FINANZAS ----------
page('c4', [
 '''<div class="a big" style="left:740px;top:170px;font-size:200px">🤯</div>
  <div class="a mono" style="left:70px;top:190px">// tips de emprendimiento</div>
  <div class="a h" style="left:70px;top:400px;font-size:112px;white-space:nowrap">¿Vendes mucho<br>pero no sabes<br><span class="hl">cuánto ganas?</span></div>
  <div class="a p" style="left:70px;top:800px">Haz esto <b>todos los días</b> y <b>a fin de mes</b> 👉</div>''',
 '''<div class="a mono" style="left:70px;top:190px">// todos los días 📅</div>
  <div class="a h" style="left:70px;top:240px;font-size:110px;white-space:nowrap">Anota <em>3</em> cosas</div>
  <div class="row" style="top:470px"><span>💰 Lo que vendiste</span><b>$120</b></div>
  <div class="row" style="top:600px"><span>🧾 Lo que gastaste</span><b>$35</b></div>
  <div class="row on" style="top:730px"><span>📈 La tasa del día</span><b>✍️</b></div>
  <div class="a p" style="left:70px;top:900px;width:940px">Te toma <b>2 minutos</b> antes de dormir 😴</div>
  <div class="a mono" style="left:70px;top:1150px">*cifras de ejemplo</div>''',
 '''<div class="a h" style="left:70px;top:190px;font-size:90px">Tu hoja <em>diaria</em></div>
  <table class="tbl" style="top:330px"><tr><th>Día</th><th>Vendí</th><th>Gasté</th><th>Tasa</th></tr>
   <tr><td>Lun</td><td>$120</td><td>$35</td><td>36,4</td></tr>
   <tr><td>Mar</td><td>$80</td><td>$10</td><td>36,5</td></tr>
   <tr><td>Mié</td><td>$150</td><td>$60</td><td>36,9</td></tr>
   <tr><td>Jue</td><td>$95</td><td>$20</td><td>37,2</td></tr>
   <tr><td>Vie</td><td>$210</td><td>$45</td><td>37,6</td></tr>
   <tr><td>Total</td><td class="y">$655</td><td class="y">$170</td><td></td></tr></table>
  <div class="a mono" style="left:70px;top:1130px">*cifras de ejemplo · cópiala en tu cuaderno ✏️</div>''',
 '''<div class="a mono" style="left:70px;top:190px">// a fin de mes 🗓️</div>
  <div class="a h" style="left:70px;top:240px;font-size:130px">Suma y resta</div>
  <div class="row" style="top:470px"><span>Ventas del mes</span><b>$2.400</b></div>
  <div class="row" style="top:600px"><span>− Gastos del mes</span><b>$1.500</b></div>
  <div class="a" style="left:70px;top:740px;width:940px;height:8px;background:var(--o)"></div>
  <div class="row on" style="top:790px"><span>= Ganancia real</span><b style="font-size:90px">$900</b></div>
  <div class="a mono" style="left:70px;top:1150px">*cifras de ejemplo</div>''',
 '''<div class="a h" style="left:70px;top:200px;font-size:110px">Separa tu plata<br>de la del <em>negocio</em></div>
  <div class="a" style="left:70px;top:520px;width:450px;height:440px;background:rgba(245,243,239,.05);border:2px solid rgba(245,243,239,.13);text-align:center;padding-top:60px"><div style="font-size:150px">👛</div><div class="h" style="font-size:52px;margin-top:20px">Tu plata</div></div>
  <div class="a" style="left:560px;top:520px;width:450px;height:440px;background:var(--o);color:var(--k);text-align:center;padding-top:60px"><div style="font-size:150px">🏪</div><div class="h" style="font-size:52px;margin-top:20px">El negocio</div></div>
  <div class="a p" style="left:70px;top:1020px;width:940px">Págate un <b>sueldo fijo</b>. Lo demás se queda para reinvertir 🔁</div>''',
 '''<div class="a h" style="left:70px;top:200px;font-size:110px">Mira tu<br><span class="hl">más vendido</span> 🏆</div>
  <div class="a" style="left:70px;top:530px;width:940px">
   <div style="height:110px;width:100%;background:var(--o);color:var(--k);display:flex;align-items:center;padding-left:30px;font-weight:800;font-size:38px;margin-bottom:24px">👜 Cartera negra · 24</div>
   <div style="height:110px;width:62%;background:rgba(245,243,239,.15);display:flex;align-items:center;padding-left:30px;font-weight:800;font-size:38px;margin-bottom:24px">👛 Monedero · 15</div>
   <div style="height:110px;width:35%;background:rgba(245,243,239,.15);display:flex;align-items:center;padding-left:30px;font-weight:800;font-size:38px">🎒 Morral · 8</div></div>
  <div class="a p" style="left:70px;top:1010px;width:940px">Compra <b>más de lo que se vende</b>, menos de lo que no 💡</div>
  <div class="a mono" style="left:70px;top:1180px">*cifras de ejemplo</div>''',
 '''<div class="a h" style="left:70px;top:280px;font-size:120px">¿Te sirvió?</div>
  <div class="a h" style="left:70px;top:440px;font-size:120px"><span class="hl">Guárdalo</span> 🔖</div>
  <div class="a p" style="left:70px;top:640px;width:940px">y compártelo con una amiga emprendedora 💌</div>
  <div class="a" style="left:70px;top:820px"><span class="btn">+ Seguir</span></div>
  <div class="a p" style="left:70px;top:1010px;width:940px">Y si quieres tu <b>catálogo con almacén</b>, escríbeme <em>CATÁLOGO</em> 👇</div>''',
], 'finanzas fáciles')

# ---------- 5 · ASÍ COMPRA TU CLIENTE ----------
page('c5', [
 f'''<div class="a mono" style="left:70px;top:190px">// proceso de compra</div>
  <div class="a h" style="left:70px;top:250px;font-size:130px">Así compra<br><span class="hl">tu cliente</span> 🛍️</div>
  <div class="a p" style="left:70px;top:560px;width:470px">…sin que tengas que <b>responder nada</b> 🤐</div>
  {phone('store_usd', 580, 500, 420, 760)}''',
 f'''<div class="a" style="left:70px;top:180px"><span class="num">1</span></div>
  <div class="a h" style="left:220px;top:190px;font-size:80px">Entra por<br>tu <em>link</em> 🔗</div>
  <div class="a p" style="left:70px;top:400px;width:440px">Se lo mandas por WhatsApp, Instagram o lo pones en tu bio.</div>
  {phone('store_usd', 540, 360, 470, 900)}''',
 f'''<div class="a" style="left:70px;top:180px"><span class="num">2</span></div>
  <div class="a h" style="left:220px;top:190px;font-size:80px">Ve fotos<br>y <em>precios</em></div>
  <div class="a p" style="left:70px;top:400px;width:440px">Detal y mayor. <b>Sin preguntarte “¿precio?”</b> 🙌</div>
  {phone('store_usd', 540, 360, 470, 900, 0, [(26,622,385,100)])}''',
 f'''<div class="a" style="left:70px;top:180px"><span class="num">3</span></div>
  <div class="a h" style="left:220px;top:190px;font-size:80px">Paga en<br>$ o en <em>Bs</em></div>
  <div class="a p" style="left:70px;top:400px;width:440px">Con un toque ve el precio a <b>tasa BCV</b> 🇻🇪</div>
  {phone('store_bcv', 540, 360, 470, 900, 0, [(150,96,268,46)])}''',
 f'''<div class="a" style="left:70px;top:180px"><span class="num">4</span></div>
  <div class="a h" style="left:220px;top:190px;font-size:80px">Lo agrega<br>al <em>carrito</em> 🛒</div>
  <div class="a p" style="left:70px;top:400px;width:440px">Elige color, cantidad y <b>ve el total</b>.</div>
  {phone('store_cart', 540, 360, 470, 900, 0, [(12,90,406,212)])}''',
 f'''<div class="a" style="left:70px;top:180px"><span class="num">5</span></div>
  <div class="a h" style="left:220px;top:190px;font-size:80px">Pone sus<br><em>datos</em> y envía</div>
  <div class="a p" style="left:70px;top:400px;width:440px">Nombre, entrega y forma de pago ✍️</div>
  {phone('store_enviar', 540, 360, 470, 900, 330, [(18,778,394,66)])}''',
 '''<div class="a" style="left:70px;top:180px"><span class="num">6</span></div>
  <div class="a h" style="left:220px;top:190px;font-size:80px">¡Pedido a tu<br><em>WhatsApp</em>! ✆</div>
  <div class="a" style="left:70px;top:430px;width:940px;padding:34px 38px;border-radius:34px;background:#F5F3EF;color:#19151f;box-shadow:0 30px 80px rgba(0,0,0,.5)">
   <div style="display:flex;gap:14px;align-items:center;font-size:26px;color:#555;font-weight:600"><span style="width:50px;height:50px;border-radius:12px;background:#25D366;color:#fff;display:inline-flex;align-items:center;justify-content:center">✆</span>WhatsApp · ahora</div>
   <div style="font-size:36px;margin-top:16px;line-height:1.4"><b>🛍️ ¡Nuevo pedido!</b><br>2 piezas · Al detal · Divisas<br>• Cartera de mano — $25<br>• Cartera Alex&amp;Mia — $25<br><b>Total: $50</b> · <span style="color:#888">Cliente de ejemplo</span></div></div>
  <div class="a" style="left:70px;top:1000px"><span class="chip">✅ Confirmas</span>&nbsp;&nbsp;<span class="chip">📦 Despachas</span></div>''',
 cta('¿Lo quieres?'),
], 'proceso de compra')

# ---------- 6 · FRASES DEL CLIENTE (COMEDIA) ----------
def meme(n, frase, sub, color, prop='', px=18, py=22, mh=26, sleep=False, extra=''):
    return f'''<div class="a" style="left:70px;top:180px"><span class="num">{n}</span></div>
  <div class="bub" style="left:70px;top:380px;max-width:940px">{frase}<small>{sub}</small></div>
  {toon(390, 720, color, 1.4, prop, px, py, mh, sleep)}{extra}'''

page('c6', [
 f'''<div class="a mono" style="left:70px;top:190px">// edición comedia 😂</div>
  <div class="a h" style="left:70px;top:250px;font-size:120px">Frases que<br>todo emprendedor<br>escucha en<br><span class="hl" style="background:#25D366">WhatsApp</span></div>
  {toon(70, 900, '#4FA3FF', .7)}{toon(320, 930, '#FF7EB6', .7)}{toon(570, 900, '#4CD07D', .7)}{toon(820, 930, '#9B6BFF', .7)}''',
 meme(1, '¿precio? 👀', '9:02 a. m.', '#4FA3FF', '<span class="prop" style="left:250px;top:120px;font-size:90px">📱</span>', 30, 30),
 meme(2, '¿me mandas más fotos? 📸', '9:05 a. m.', '#FF7EB6', '<span class="prop" style="left:-70px;top:120px;font-size:100px">📸</span>', 10, 14),
 meme(3, '¿y en bolívares cuánto es? 🧮', '12:00 p. m.', '#4CD07D', '<span class="prop" style="left:250px;top:130px;font-size:100px">🤔</span>', 24, 10),
 meme(4, 'lo pienso y te aviso 👋', 'visto hace 3 semanas 🦗', '#FFC94D', '', 30, 30, 10),
 meme(5, '¿estás disponible? 🌙', '3:00 a. m.', '#9B6BFF', '<span class="prop" style="left:220px;top:110px;font-size:90px">📱</span>', 30, 34, extra='<div class="a" style="left:820px;top:200px;font-size:150px">🌙</div>'),
 meme(6, '¿me lo apartas? 🙏', 'sin fecha de pago 🫠', '#FF8A3D', '<span class="prop" style="left:250px;top:120px;font-size:90px">🛍️</span>', 18, 22),
 f'''<div class="a h" style="left:70px;top:220px;font-size:110px">Con un<br><span class="hl">catálogo</span><br>se responden<br>solitas ✨</div>
  {toon(600, 640, '#FFC94D', 1.2, '<span class="prop" style="left:250px;top:150px;font-size:90px">☕</span>')}
  <div class="a h" style="left:70px;top:820px;font-size:70px">¿Cuál te ha<br>tocado? 👇</div>
  <div class="a p" style="left:70px;top:1020px;width:940px">Coméntame el número 💬<br>y escríbeme <em>CATÁLOGO</em></div>''',
], 'tipos de clientes')
print('ok')
