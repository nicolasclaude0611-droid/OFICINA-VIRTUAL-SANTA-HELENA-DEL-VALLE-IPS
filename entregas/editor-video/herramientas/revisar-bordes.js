const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); await p.addInitScript(() => { window.__timelines = {}; });
  await p.goto('file://' + process.argv[2]); await p.waitForTimeout(1500);
  const total = await p.evaluate(() => window.__timelines.reel.duration());
  const malos = {};
  for (let t = 0; t < total; t += 0.5) {
    const r = await p.evaluate((t) => {
      const tl = window.__timelines.reel; tl.seek(t, false);
      const out = [];
      document.querySelectorAll('.obj, .sub, .chip, .tag').forEach(el => {
        let o = 1, e = el; while (e && e !== document.body) { o *= parseFloat(getComputedStyle(e).opacity); e = e.parentElement; }
        if (o < 0.05) return; const esc = el.closest('.esc'); if (esc && parseFloat(getComputedStyle(esc).opacity) < 0.99) return;
        const q = el.getBoundingClientRect();
        if (q.width === 0) return;
        if (q.left < -2 || q.right > 1082) out.push(`${el.id || el.className} [${Math.round(q.left)}, ${Math.round(q.right)}]`);
      });
      return out;
    }, t);
    r.forEach(x => { const k = x.split(' [')[0]; if (!malos[k]) malos[k] = `${t.toFixed(1)}s ${x}`; });
  }
  console.log(Object.values(malos).join('\n') || 'nada se sale');
  await b.close();
})();
