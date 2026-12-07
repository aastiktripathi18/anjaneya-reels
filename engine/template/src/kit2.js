// kit2: shared pieces for the art-led reels (ratha, neend, …)
import { ctx, W, H, clamp, lerp, eo, eio, eob, rnd, TAU } from './core/lib.js';
import { B, IMG, pill, txt, appear, popIn } from './core/brand.js';

/** draw an art picture so image point (fx, fy) sits at frame point (ax, ay), zoom z (1 = cover);
 *  returns map(px, py) → frame [x, y] for placing labels on the art */
export function artAt(img, z, fx, fy, ax = 540, ay = 960) {
  const s = Math.max(W / img.width, H / img.height) * z, w = img.width * s, h = img.height * s;
  let dx = ax - fx * w, dy = ay - fy * h;
  dx = Math.min(0, Math.max(W - w, dx)); dy = Math.min(0, Math.max(H - h, dy));
  ctx.drawImage(img, dx, dy, w, h);
  return (px, py) => [dx + px * w, dy + py * h];
}
/** label pill at (lx, ly) with an ink leader line to (tx, ty); p = 0..1 appear */
export function pointer(text, lx, ly, tx, ty, p, { size = 54, bg = 'rgba(246,231,200,0.95)', fg = '#3B1A08', accent = '#9C3F00' } = {}) {
  if (p <= 0) return;
  const q = eo(clamp(p));
  ctx.save(); ctx.globalAlpha = Math.min(1, p * 2);
  ctx.strokeStyle = accent; ctx.lineWidth = 5; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(lx, ly); ctx.lineTo(lerp(lx, tx, q), lerp(ly, ty, q)); ctx.stroke();
  if (q > 0.95) { ctx.fillStyle = accent; ctx.beginPath(); ctx.arc(tx, ty, 11, 0, TAU); ctx.fill(); ctx.strokeStyle = 'rgba(255,255,255,0.9)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(tx, ty, 18 + 6 * Math.sin(p * 9), 0, TAU); ctx.stroke(); }
  ctx.translate(lx, ly); ctx.scale(lerp(0.6, 1, eob(clamp(p * 1.5))), lerp(0.6, 1, eob(clamp(p * 1.5))));
  pill(text, 0, 0, { font: 'NotoDeva', size, h: size * 1.9, padX: size * 0.6, bg, fg, border: accent });
  ctx.restore();
}
/** a phone with an endless, fast-scrolling feed of colourful posts (no real app UI) */
export function phoneFeed(cx, cy, s, t, speed = 900, { rot = 0, dark = 0, alpha = 1 } = {}) {
  const w = 420, h = 860, r = 56;
  ctx.save(); ctx.globalAlpha = alpha; ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s);
  ctx.shadowColor = 'rgba(0,0,0,0.55)'; ctx.shadowBlur = 50; ctx.shadowOffsetY = 20;
  ctx.fillStyle = '#0E0E10'; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, r); ctx.fill(); ctx.shadowColor = 'transparent';
  ctx.save(); ctx.beginPath(); ctx.roundRect(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28, r - 12); ctx.clip();
  ctx.fillStyle = '#151518'; ctx.fillRect(-w / 2, -h / 2, w, h);
  const cardH = 360, off = (t * speed) % cardH;
  for (let k = -1; k < 4; k++) {
    const y = -h / 2 + 14 + k * cardH - off, i = Math.floor((t * speed) / cardH) + k;
    const hue = (i * 67) % 360;
    const g = ctx.createLinearGradient(0, y, 0, y + cardH - 16); g.addColorStop(0, `hsl(${hue},70%,55%)`); g.addColorStop(1, `hsl(${(hue + 40) % 360},75%,35%)`);
    ctx.fillStyle = g; ctx.fillRect(-w / 2 + 14, y, w - 28, cardH - 16);
    ctx.fillStyle = 'rgba(255,255,255,0.85)'; ctx.beginPath(); ctx.moveTo(-18, y + 150); ctx.lineTo(-18, y + 200); ctx.lineTo(24, y + 175); ctx.closePath(); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,0.75)'; ctx.fillRect(-w / 2 + 34, y + cardH - 70, 180, 14); ctx.fillRect(-w / 2 + 34, y + cardH - 46, 120, 12);
    // heart
    ctx.fillStyle = 'rgba(255,90,110,0.95)'; const hx = w / 2 - 60, hy = y + cardH - 110;
    ctx.beginPath(); ctx.moveTo(hx, hy + 12); ctx.bezierCurveTo(hx - 26, hy - 8, hx - 12, hy - 28, hx, hy - 12); ctx.bezierCurveTo(hx + 12, hy - 28, hx + 26, hy - 8, hx, hy + 12); ctx.fill();
  }
  if (dark > 0) { ctx.fillStyle = `rgba(0,0,0,${dark})`; ctx.fillRect(-w / 2, -h / 2, w, h); }
  ctx.restore();
  ctx.fillStyle = '#0E0E10'; ctx.beginPath(); ctx.roundRect(-60, -h / 2 + 22, 120, 30, 15); ctx.fill(); // island
  ctx.restore();
}
/** a phone notification banner sliding in from the top */
export function notification(p, title, sub, y = 330) {
  if (p <= 0) return;
  const yy = lerp(-120, y, eob(clamp(p)));
  ctx.save(); ctx.translate(540, yy);
  ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 14;
  ctx.fillStyle = 'rgba(250,250,252,0.96)'; ctx.beginPath(); ctx.roundRect(-450, -80, 900, 160, 40); ctx.fill(); ctx.shadowColor = 'transparent';
  const g = ctx.createLinearGradient(-410, -40, -330, 40); g.addColorStop(0, '#FF7A59'); g.addColorStop(1, '#D6249F');
  ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(-410, -40, 80, 80, 20); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.moveTo(-380, -18); ctx.lineTo(-380, 18); ctx.lineTo(-350, 0); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#111'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.font = '700 44px NotoDeva'; ctx.fillText(title, -300, -18);
  ctx.fillStyle = '#555'; ctx.font = '700 34px NotoDeva'; ctx.fillText(sub, -300, 30);
  ctx.fillStyle = '#888'; ctx.font = '600 30px Jakarta'; ctx.textAlign = 'right'; ctx.fillText('अभी', 410, -30);
  ctx.restore();
}
/** deep night sky with twinkling stars */
export function nightSky(t, warm = 0) {
  const g = ctx.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, '#05071A'); g.addColorStop(0.6, `rgb(${lerp(20, 70, warm)},${lerp(16, 36, warm)},${lerp(52, 40, warm)})`); g.addColorStop(1, `rgb(${lerp(30, 120, warm)},${lerp(20, 60, warm)},${lerp(60, 30, warm)})`);
  ctx.fillStyle = g; ctx.fillRect(-300, -300, W + 600, H + 600);
  for (let i = 0; i < 160; i++) {
    const x = rnd(i) * W, y = rnd(i + 300) * H, tw = 0.35 + 0.65 * Math.abs(Math.sin(t * (0.6 + rnd(i + 5)) + i));
    ctx.fillStyle = `rgba(255,248,230,${(0.15 + 0.6 * rnd(i + 9)) * tw})`; const r = 1 + (i % 7 === 0 ? 1.6 : 0.6);
    ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  }
}
/** soft golden bloom */
export function bloom(x, y, r, a) {
  if (a <= 0) return;
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(255,230,160,${a})`); g.addColorStop(0.4, `rgba(255,190,90,${a * 0.4})`); g.addColorStop(1, 'rgba(255,170,60,0)');
  ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); ctx.restore();
}
/** ink chariot wheel (spokes) */
export function wheel(x, y, r, ang, color = '#3B1A08', a = 1) {
  ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.rotate(ang); ctx.strokeStyle = color; ctx.lineCap = 'round';
  ctx.lineWidth = r * 0.09; ctx.beginPath(); ctx.arc(0, 0, r, 0, TAU); ctx.stroke();
  ctx.lineWidth = r * 0.035; ctx.beginPath(); ctx.arc(0, 0, r * 0.82, 0, TAU); ctx.stroke();
  ctx.lineWidth = r * 0.05; for (let k = 0; k < 12; k++) { const a2 = (k / 12) * TAU; ctx.beginPath(); ctx.moveTo(Math.cos(a2) * r * 0.16, Math.sin(a2) * r * 0.16); ctx.lineTo(Math.cos(a2) * r * 0.82, Math.sin(a2) * r * 0.82); ctx.stroke(); }
  ctx.fillStyle = color; ctx.beginPath(); ctx.arc(0, 0, r * 0.16, 0, TAU); ctx.fill();
  ctx.restore();
}
/** shake offset for a hit at time a */
export const shake = (lt, a, amp = 14, dur = 0.45) => (lt > a && lt < a + dur ? [Math.sin((lt - a) * 70) * amp * (1 - (lt - a) / dur), Math.cos((lt - a) * 53) * amp * 0.6 * (1 - (lt - a) / dur)] : [0, 0]);
export { pill, txt, appear, popIn };
