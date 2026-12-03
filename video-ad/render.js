const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const [,, mode='video', out='frames'] = process.argv;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(__dirname, process.env.AD || 'ad.html'));
  await p.evaluate(() => document.fonts.ready);
  if (mode === 'stills') {
    const ts = process.argv.slice(4).map(Number);
    for (const t of ts) { await p.evaluate(t => seek(t), t); await p.screenshot({ path: `${out}/s_${String(t).padStart(5,'0')}.jpg`, type: 'jpeg', quality: 70 }); }
  } else {
    const FPS = 30, DUR = 32;
    const ff = spawn('ffmpeg', ['-y','-v','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',process.env.NOAUDIO || 'video_noaudio.mp4'], { stdio: ['pipe','inherit','inherit'] });
    for (let f = 0; f < FPS * DUR; f++) {
      await p.evaluate(t => seek(t), f / FPS);
      const buf = await p.screenshot({ type: 'jpeg', quality: 94 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (f % 90 === 0) console.log('frame', f);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await b.close();
})();
