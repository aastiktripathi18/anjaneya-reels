// Boot: fonts → script + timing → captions → shots. Then draw(t) renders film time t (pure function of t).
// window.OP is the API tools/capture.mjs drives: ready, bootError, duration(), draw(t), frame(t, q), cues(), shots().
import { W, H, setCtx, ctx, clamp, eo, eio } from './core/lib.js';
import { T, loadTiming } from './core/timing.js';
import { buildCaptions, drawCaption, captionList } from './core/captions.js';
import { buildShots } from './shots.js';
import { loadImages } from './core/brand.js';
import { atmos, filmGrain } from './atmos.js';

const cv = document.getElementById('cv');
setCtx(cv.getContext('2d'));
const OP = (window.OP = { ready: false });

function draw(t) {
  t = clamp(t, 0, T.dur - 1e-4);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.letterSpacing = '0px';
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  const S = OP._shots; let i = S.length - 1; while (i > 0 && S[i].at > t) i--;
  const sh = S[i], end = i < S.length - 1 ? S[i + 1].at : T.dur, d = end - sh.at, lt = t - sh.at;
  // camera v2: punch-in on the cut, a slow push + drift across the shot, a kick on every beat (tag / hook word),
  // and on the very first shot a pull-out reveal so frame 1 is already moving
  const punch = 1 + (sh.punch ?? 0.05) * (1 - eo(clamp(lt / 0.4)));
  const drift = 1 + (sh.zoom ?? 0.035) * eio(clamp(lt / d));
  const kick = 1 + (sh.kicks || []).reduce((a, k) => (t >= k && t < k + 0.6 ? a + 0.035 * Math.exp(-(t - k) / 0.11) : a), 0);
  const reveal = i === 0 && sh.reveal ? 1 + sh.reveal * (1 - eo(clamp(t / 1.5))) : 1;
  const [cx, cy] = sh.cam || [540, 900];
  const pan = (sh.pan ?? 0) * (eio(clamp(lt / d)) - 0.5);
  ctx.save(); ctx.translate(cx + pan, cy); const z = punch * drift * kick * reveal; ctx.scale(z, z); ctx.rotate((sh.roll ?? 0) * Math.sin(t * 0.5)); ctx.translate(-cx, -cy);
  sh.draw(lt, d, t);
  ctx.restore();
  ctx.globalAlpha = 1; ctx.letterSpacing = '0px';
  if (sh.overlay) { ctx.save(); sh.overlay(t); ctx.restore(); }
  if (sh.atmos !== false && OP.atmos) atmos(t, sh.id === 'OUT' ? 0.35 : sh.atmos ?? 1);
  if (i > 0 && lt < 0.14) { ctx.fillStyle = '#FFE7B0'; ctx.globalAlpha = 0.22 * (1 - lt / 0.14); ctx.fillRect(0, 0, W, H); ctx.globalAlpha = 1; }
  // fade from / to black on the first and last 0.25 s (v2: no fade-in — frame 1 must already show the scene)
  const fade = Math.min(OP.atmos ? 1 : clamp(t / 0.25), clamp((T.dur - t) / 0.35));
  if (fade < 1) { ctx.fillStyle = '#000'; ctx.globalAlpha = 1 - fade; ctx.fillRect(0, 0, W, H); ctx.globalAlpha = 1; }
  drawCaption(t);
  if (OP.atmos) filmGrain(t, 0.07);
}

(async () => {
  try {
    await Promise.all(['700 100px Jakarta','600 100px Jakarta','600 100px Literata','italic 400 100px Literata','100px Yatra','700 100px NotoDeva','700 100px Kalam'].map((f)=>document.fonts.load(f, f.includes('Deva')||f.includes('Yatra')?'जय श्री राम':'Aa')));
    await loadImages();
    const script = await (await fetch('script.json', { cache: 'no-store' })).json();
    await loadTiming();
    buildCaptions(script);
    // engine v1: reel.json (+ optional src/custom.js scene functions); hand-written shots.js ignore the arguments
    let reel = null, custom = {};
    const rr = await fetch('reel.json', { cache: 'no-store' }); if (rr.ok) reel = await rr.json();
    if (reel && reel.custom) custom = await import('./custom.js');
    const { shots, cues } = buildShots(reel, custom);
    shots.sort((a, b) => a.at - b.at);
    OP._shots = shots; OP.script = script; OP.atmos = !!(reel && reel.style !== 'v1');
    OP.duration = () => T.dur;
    OP.draw = draw;
    OP.frame = (t, q = 0.92) => { draw(t); return cv.toDataURL('image/jpeg', q); };
    OP.shots = () => shots.map((s, i) => ({ id: s.id, at: +s.at.toFixed(3), end: +(i < shots.length - 1 ? shots[i + 1].at : T.dur).toFixed(3), note: s.note || '' }));
    OP.captions = () => captionList().map((c) => ({ s: +c.s.toFixed(3), e: +c.e.toFixed(3), text: c.words.map((w) => (w.hi ? '*' : '') + w.txt).join(' ') }));
    OP.cues = () => cues.slice().sort((a, b) => a.t - b.t);
    OP.ready = true;
    // preview mode (not capture): play in real time, ?t=12.3 to hold a frame
    const q = new URLSearchParams(location.search);
    if (!q.has('capture')) {
      if (q.has('t')) draw(+q.get('t'));
      else {
        const audio = new Audio('data/mix.wav'); let t0 = null;
        const btn = document.getElementById('play'); btn.hidden = false;
        btn.onclick = () => { btn.hidden = true; t0 = performance.now(); audio.currentTime = 0; audio.play().catch(() => {}); };
        const loop = (now) => { const t = t0 == null ? 0 : (now - t0) / 1000; draw(t0 == null ? 0 : t); if (t0 != null && t > T.dur) { t0 = null; btn.hidden = false; } requestAnimationFrame(loop); };
        requestAnimationFrame(loop);
      }
    }
  } catch (e) { OP.bootError = String(e && e.stack || e); console.error(e); }
})();
