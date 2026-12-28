// Render a local, prepared composition. Every animation step uses an explicit timestamp.
const { chromium } = require("playwright");
const fs = require("node:fs");
const path = require("node:path");
const { once } = require("node:events");
const { spawn } = require("node:child_process");
const { pipeline } = require("node:stream/promises");

const [base, out, duration, fps, ...snapshots] = process.argv.slice(2);
const origin = "http://reel.local";
const files = {
  ".js": "text/javascript", ".html": "text/html; charset=utf-8", ".woff2": "font/woff2",
  ".json": "application/json", ".png": "image/png", ".jpg": "image/jpeg", ".svg": "image/svg+xml"
};

async function main() {
  const br = process.env.ANIM_BROWSER || "bundled";
  const launch = br === "bundled" ? {} : path.isAbsolute(br) ? {executablePath:br} : {channel:br};
  const args = process.env.GL === "swiftshader" ? ["--use-angle=swiftshader", "--enable-unsafe-swiftshader"] : ["--enable-gpu"];
  const browser = await chromium.launch({ ...launch, args });
  try {
    const page = await browser.newPage({viewport: {width:1080, height:1920}, serviceWorkers:"block"});
    const errors = [];
    page.on("pageerror", e => errors.push(e.stack || e.message));
    page.on("console", m => { if (m.type() === "error") errors.push(m.text()); });
    // Playwright fulfills the local origin in memory. No open TCP port or remote asset fetches.
    await page.route("**/*", async route => {
      const url = new URL(route.request().url());
      if (url.origin !== origin) return route.abort();
      const p = path.resolve(base, "." + decodeURIComponent(url.pathname));
      if (!p.startsWith(base + path.sep) || !fs.existsSync(p) || !fs.statSync(p).isFile()) {
        errors.push("Missing local resource " + url.pathname);
        return route.fulfill({status:404});
      }
      return route.fulfill({path:p, contentType:files[path.extname(p)] || "application/octet-stream"});
    });
    await page.addInitScript(() => {
      // Some module templates register only after asynchronous texture and font loading.
      const orig = window.addEventListener;
      window.addEventListener = function(type, ...rest) {
        if (type === "hf-seek") window.reelCanSeek = true;
        return orig.call(this, type, ...rest);
      };
      window.addEventListener("error", () => { window.reelError = true; });
      window.addEventListener("unhandledrejection", () => { window.reelError = true; });
    });
    await page.goto(origin + "/index.html");
    await page.waitForFunction(() => window.reelError || window.reelCanSeek || !!window.__timelines?.main,
      undefined, {timeout: 60000}).catch(err => {throw Error(errors.join("\n") || err.message);});
    if (errors.length) throw Error(errors.join("\n"));
    await page.evaluate(async () => {
      await document.fonts.ready;
      await Promise.all(Object.values(window.__hf?.buildReady || {}));
      window.gsap?.ticker.sleep();
    });
    const seek = async time => {
      await page.evaluate(t => {
        window.__hfThreeTime = t;
        window.__timelines?.main?.totalTime(t, false);
        window.dispatchEvent(new CustomEvent("hf-seek", {detail:{time:t}}));
      }, time);
      if (errors.length) throw Error(errors.join("\n"));
    };
    if (snapshots.length) {
      fs.mkdirSync(out, {recursive:true});
      for (const stamp of snapshots) {
        await seek(Number(stamp));
        await page.screenshot({path:path.join(out, "frame-" + Number(stamp).toFixed(3) + ".png")});
      }
    } else {
      const frames = Math.round(Number(duration) * Number(fps));
      const ff = spawn("ffmpeg", ["-nostdin", "-v", "error", "-f", "image2pipe", "-framerate", fps,
        "-c:v", "mjpeg", "-i", "pipe:0", "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-crf", "16", "-preset", "medium", "-movflags", "+faststart", out],
        {stdio:["pipe","ignore","inherit"], windowsHide:true});
      async function* framesForEncoder() {
        for (let n = 0; n < frames; n++) {
          await seek(n / Number(fps));
          yield await page.screenshot({type:"jpeg", quality:98});
          if ((n+1) % 30 === 0 || n+1 === frames) console.log("Frame " + (n+1) + "/" + frames);
        }
      }
      const [[code]] = await Promise.all([once(ff,"close"), pipeline(framesForEncoder(), ff.stdin)]);
      if (code !== 0) throw Error("ffmpeg exited with code " + code);
    }
    if (errors.length) throw Error(errors.join("\n"));
  } finally {
    await browser.close();
  }
}
main().catch(e => { console.error(e.message); process.exitCode = 1; });
