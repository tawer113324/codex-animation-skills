// Called from the project directory by scripts/engine.py.
const { chromium } = require('playwright');
const { spawn } = require('node:child_process');
const { once } = require('node:events');
const { pathToFileURL } = require('node:url');
const path = require('node:path');
const fs = require('node:fs');

async function frame(page, f, quality) {
  const data = await page.evaluate(([n, q]) => {
    renderFrame(n);
    return grab(q);
  }, [f, quality]);
  return Buffer.from(data.split(',')[1], 'base64');
}

async function render(page, file, from, to) {
  const ff = spawn('ffmpeg', [
    '-y', '-v', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', file
  ], { stdio: ['pipe', 'inherit', 'inherit'] });
  const result = once(ff, 'close');
  try {
    for (let f = from; f < to; f++) {
      if (!ff.stdin.write(await frame(page, f, .95))) await once(ff.stdin, 'drain');
      if (f % 100 === 0) console.log('frame', f, 'of', to);
    }
  } finally {
    ff.stdin.end();
  }
  const [code] = await result;
  if (code !== 0) throw new Error('ffmpeg failed with exit code ' + code);
}

(async () => {
  const [mode, arg, limit, index, jobs] = process.argv.slice(2);
  const br = process.env.ANIM_BROWSER || 'bundled';
  const opts = br === 'bundled' ? {} : path.isAbsolute(br) ? { executablePath: br } : { channel: br };
  const browser = await chromium.launch({ ...opts, args: ['--allow-file-access-from-files'] });
  try {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
    page.on('pageerror', e => console.error('[page]', e.message));
    await page.goto(pathToFileURL(path.resolve('web/index.html')).href);
    const total = await page.evaluate(async () => {
      await Promise.all(['700 40px Poppins', '700 40px Lora', '600 40px Lora'].map(f => document.fonts.load(f, 'АаZ')));
      return window.TOTAL_FRAMES;
    });
    if (!Number.isInteger(total) || total < 1) throw new Error('Check shots.js and caption data');
    if (mode === 'stills') {
      fs.mkdirSync('stills', { recursive: true });
      for (const t of arg.split(',').map(Number)) {
        const f = Math.min(total - 1, Math.round(t * 30));
        fs.writeFileSync('stills/s_' + t.toFixed(2) + '.jpg', await frame(page, f, .9));
      }
    } else {
      const n = limit ? Math.min(total, Math.max(1, Math.floor(Number(limit) * 30))) : total;
      const workers = Math.min(n, Number(jobs));
      if (Number(index) < workers) {
        const from = Math.floor(n * Number(index) / workers);
        const to = Math.floor(n * (Number(index) + 1) / workers);
        await render(page, arg, from, to);
      }
    }
  } finally {
    await browser.close();
  }
})();
