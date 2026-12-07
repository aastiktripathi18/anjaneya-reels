import { ctx, W, H, clamp, lerp, eo, rnd, TAU } from './core/lib.js';
import { B } from './core/brand.js';

// ---- helpers for this reel ----
/** karaoke verse line: words light up gold as they are spoken (ws = that line's timed words) */
export function verseLine(words, ws, y, t, { size = 92, dimA = 0.35, done = false, maxW = 960 } = {}) {
  ctx.save(); ctx.font = `700 ${size}px NotoDeva`; ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
  const sp = size * 0.32, wid = words.map((w) => ctx.measureText(w).width);
  const total = wid.reduce((a, b) => a + b, 0) + sp * (words.length - 1), sc = Math.min(1, maxW / total);
  ctx.translate(540, y); ctx.scale(sc, sc);
  let x = -total / 2;
  words.forEach((w, k) => {
    const tw = ws[Math.min(k, ws.length - 1)], on = done ? 1 : clamp((t - tw.s + 0.05) / 0.18);
    const pulse = !done && t >= tw.s && t < tw.e + 0.1 ? 1.06 : 1;
    ctx.save(); ctx.translate(x + wid[k] / 2, 0); ctx.scale(pulse, pulse);
    ctx.shadowColor = 'rgba(20,5,0,0.7)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 6;
    ctx.globalAlpha = dimA + (1 - dimA) * on; ctx.fillStyle = B.cream; ctx.fillText(w, -wid[k] / 2, 0);
    if (on > 0) { ctx.shadowColor = 'rgba(255,190,70,0.9)'; ctx.shadowBlur = 28 * on; ctx.shadowOffsetY = 0; ctx.globalAlpha = on; ctx.fillStyle = B.goldLight; ctx.fillText(w, -wid[k] / 2, 0); }
    ctx.restore(); x += wid[k] + sp;
  });
  ctx.restore();
}
/** a lit clay diya with a flickering flame */
export function diya(x, y, s, t) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const fl = 1 + 0.06 * Math.sin(t * 13) + 0.04 * Math.sin(t * 23.7 + 1) + 0.03 * Math.sin(t * 7.1);
  let g = ctx.createRadialGradient(188, -150, 10, 188, -150, 560 * fl);
  g.addColorStop(0, 'rgba(255,200,100,0.55)'); g.addColorStop(0.35, 'rgba(255,140,40,0.18)'); g.addColorStop(1, 'rgba(255,120,20,0)');
  ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = g; ctx.fillRect(-500, -800, 1300, 1200); ctx.globalCompositeOperation = 'source-over';
  // bowl
  g = ctx.createLinearGradient(0, -30, 0, 110); g.addColorStop(0, '#B4572A'); g.addColorStop(1, '#5A2210');
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-190, -20); ctx.quadraticCurveTo(-170, 110, 0, 115); ctx.quadraticCurveTo(170, 110, 220, -40);
  ctx.quadraticCurveTo(250, -55, 270, -50); ctx.quadraticCurveTo(220, -10, 190, -20); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#7A3214'; ctx.beginPath(); ctx.ellipse(0, -22, 192, 34, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = '#E39B2E'; ctx.beginPath(); ctx.ellipse(0, -20, 165, 24, 0, 0, TAU); ctx.fill();
  ctx.strokeStyle = 'rgba(255,210,140,0.5)'; ctx.lineWidth = 4; ctx.beginPath(); ctx.ellipse(0, -22, 192, 34, 0, Math.PI * 1.05, Math.PI * 1.95); ctx.stroke();
  // wick
  ctx.strokeStyle = '#3A1A0A'; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(150, -40); ctx.lineTo(185, -78); ctx.stroke();
  // flame
  const sway = Math.sin(t * 3.3) * 8 + Math.sin(t * 7.9) * 4, hgt = 150 * fl;
  ctx.translate(188, -86);
  const flame = (w, h, c0, c1) => {
    const gg = ctx.createRadialGradient(0, -h * 0.25, 2, 0, -h * 0.3, h * 0.7); gg.addColorStop(0, c0); gg.addColorStop(1, c1);
    ctx.fillStyle = gg; ctx.beginPath(); ctx.moveTo(0, 8); ctx.bezierCurveTo(w, 0, w * 0.6, -h * 0.6, sway, -h);
    ctx.bezierCurveTo(-w * 0.6, -h * 0.6, -w, 0, 0, 8); ctx.fill();
  };
  ctx.globalCompositeOperation = 'lighter';
  flame(52, hgt, 'rgba(255,170,60,0.9)', 'rgba(255,90,10,0)');
  flame(34, hgt * 0.78, 'rgba(255,236,170,1)', 'rgba(255,170,40,0.2)');
  flame(16, hgt * 0.45, 'rgba(255,255,240,1)', 'rgba(255,230,160,0.3)');
  ctx.restore();
}
/** light burst (for a release moment) */
export function burst(x, y, q) {
  if (q <= 0 || q >= 1) return;
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const g = ctx.createRadialGradient(x, y, 0, x, y, 200 + 900 * eo(q)); g.addColorStop(0, `rgba(255,230,160,${0.7 * (1 - q)})`); g.addColorStop(1, 'rgba(255,200,100,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  for (let k = 0; k < 28; k++) {
    const a = rnd(k) * TAU, r = 80 + 700 * eo(q) * (0.5 + rnd(k + 5) * 0.6);
    ctx.fillStyle = `rgba(255,220,130,${0.9 * (1 - q)})`; ctx.beginPath(); ctx.arc(x + Math.cos(a) * r, y + Math.sin(a) * r, 4 + 5 * rnd(k + 2), 0, TAU); ctx.fill();
  }
  ctx.restore();
}
/** marigold petals falling */
export function petals(t, a = 1) {
  if (a <= 0) return;
  ctx.save();
  for (let i = 0; i < 34; i++) {
    const x = (rnd(i) * 1200 + Math.sin(t * 1.2 + i) * 40) % 1160 - 40, y = ((rnd(i + 30) * 2100 + t * (160 + rnd(i + 3) * 140)) % 2150) - 120;
    ctx.save(); ctx.globalAlpha = a * (0.75 + 0.25 * rnd(i + 8)); ctx.translate(x, y); ctx.rotate(t * (1 + rnd(i + 4) * 2) + i);
    ctx.fillStyle = i % 3 ? '#F59E0B' : '#EA580C'; ctx.beginPath(); ctx.ellipse(0, 0, 16 + 8 * rnd(i + 1), 9, 0, 0, TAU); ctx.fill(); ctx.restore();
  }
  ctx.restore();
}

