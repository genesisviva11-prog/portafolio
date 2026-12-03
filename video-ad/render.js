// Uso:
//   node render.js video                      -> renderiza el video (sin audio)
//   node render.js stills <carpeta> t1 t2 ...  -> capturas de prueba
// Variables: AD=archivo.html  THEME=naranja  NOAUDIO=salida.mp4
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const [,, mode = 'video', out = 'frames'] = process.argv;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const q = process.env.THEME ? `?theme=${process.env.THEME}` : '';
  await p.goto('file://' + path.resolve(__dirname, process.env.AD || 'ad.html') + q);
  await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => {}))); if (window.fit) fit(); });
  const DUR = await p.evaluate(() => window.DUR || 32);
  if (mode === 'stills') {
    const ts = process.argv.slice(4).map(Number);
    for (const t of ts) { await p.evaluate(t => seek(t), t); await p.screenshot({ path: `${out}/s_${String(t.toFixed(2)).padStart(6, '0')}.jpg`, type: 'jpeg', quality: 70 }); }
  } else {
    const FPS = 30;
    const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', process.env.NOAUDIO || 'video_noaudio.mp4'], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = 0; f < Math.round(FPS * DUR); f++) {
      await p.evaluate(t => seek(t), f / FPS);
      const buf = await p.screenshot({ type: 'jpeg', quality: 94 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (f % 150 === 0) console.log('frame', f);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await b.close();
})();
