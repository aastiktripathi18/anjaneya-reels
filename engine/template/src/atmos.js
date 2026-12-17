// Atmosphere v2 (Dec 2026): what makes the lamp-lit screen feel like a real, breathing theatre instead of a flat slide.
// Drawn in screen space after the shot: drifting smoke, dust motes in the lamp light, lamp-gust flicker, film grain.
// All cheap: pre-rendered sprites + a handful of drawImage calls per frame.
import { ctx, W, H, clamp, rnd, TAU } from './core/lib.js';

let smoke = null, grain = null;
function sprites() {
  if (smoke) return;
  smoke = document.createElement('canvas'); smoke.width = smoke.height = 512;
  const c = smoke.getContext('2d');
  for (let k = 0; k < 7; k++) {
    const x = 120 + rnd(k) * 270, y = 120 + rnd(k + 3) * 270, r = 110 + rnd(k + 6) * 130;
    const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, 'rgba(255,214,160,0.22)'); g.addColorStop(1, 'rgba(255,190,120,0)');
    c.fillStyle = g; c.fillRect(0, 0, 512, 512);
  }
  grain = [];
  for (let f = 0; f < 4; f++) {
    const g = document.createElement('canvas'); g.width = g.height = 256; const gc = g.getContext('2d'), im = gc.createImageData(256, 256);
    for (let i = 0; i < im.data.length; i += 4) { const v = 128 + (rnd(i * 0.37 + f * 991) - 0.5) * 120; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; }
    gc.putImageData(im, 0, 0); grain.push(g);
  }
}

/** a: overall strength 0..1 (verse/outro can turn it down) */
export function atmos(t, a = 1) {
  if (a <= 0) return;
  sprites();
  ctx.save();
  // drifting smoke from the lamps, rising slowly
  ctx.globalCompositeOperation = 'screen';
  for (let i = 0; i < 6; i++) {
    const sp = 18 + rnd(i + 1) * 22, x = ((rnd(i) * 1400 + t * (8 + rnd(i + 2) * 10) * (i % 2 ? 1 : -1)) % 1500) - 210;
    const y = 1900 - ((rnd(i + 5) * 2200 + t * sp) % 2400), s = 1.6 + rnd(i + 9) * 1.4;
    ctx.globalAlpha = a * (0.2 + 0.14 * Math.sin(t * 0.4 + i)) * clamp((y + 300) / 900);
    ctx.drawImage(smoke, x - 256 * s, y - 256 * s, 512 * s, 512 * s);
  }
  ctx.globalCompositeOperation = 'lighter';
  // dust motes catching the lamp light (brighter low in frame, near the lamps)
  for (let i = 0; i < 70; i++) {
    const x = ((rnd(i) * W + Math.sin(t * 0.35 + i) * 40 + t * (rnd(i + 4) - 0.5) * 14) % W + W) % W;
    const y = ((rnd(i + 9) * H - t * (12 + rnd(i + 2) * 30)) % H + H) % H;
    const r = 1.2 + rnd(i + 3) * 3.2, tw = 0.5 + 0.5 * Math.sin(t * (1.5 + rnd(i + 7) * 3) + i * 2);
    const near = 0.35 + 0.65 * clamp((y - 500) / 1200);
    ctx.globalAlpha = a * 0.55 * tw * near; ctx.fillStyle = '#FFE2B0';
    ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  }
  ctx.restore();
  // lamp gust: the whole screen dips a touch now and then
  const gust = Math.max(0, Math.sin(t * 0.9) * Math.sin(t * 2.3 + 1) - 0.55) * 0.22;
  if (gust > 0) { ctx.save(); ctx.fillStyle = `rgba(12,4,0,${gust * a})`; ctx.fillRect(0, 0, W, H); ctx.restore(); }
}

/** film grain, over everything */
export function filmGrain(t, a = 0.07) {
  sprites();
  const g = grain[Math.floor(t * 24) % 4]; ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = a;
  const ox = Math.floor(rnd(Math.floor(t * 24)) * 256);
  for (let y = -ox; y < H; y += 256) for (let x = -ox; x < W; x += 256) ctx.drawImage(g, x, y);
  ctx.restore();
}
