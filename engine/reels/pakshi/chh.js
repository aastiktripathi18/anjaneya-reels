// CHHAYA series kit: shared helpers + modern-life leather props for the Gita/Upanishad "one-word" reels.
import { ctx, W, H, clamp, lerp, eio, rnd, TAU } from './core/lib.js';
import { lineWords } from './core/timing.js';
import { IMG } from './core/brand.js';
import { screen, puppet, rod, moonP } from './puppet.js';
import { L, P, piece, hole, holeRow, rosette, stripe } from './puppet.js';
import { txt, appear, popIn } from './kit2.js';

export const ease = (t, a, b) => eio(clamp((t - a) / (b - a)));
export const bob = (t, a = 6, f = 1.3, p = 0) => Math.sin(t * f + p) * a;
export const W2 = (w, l, n = 0) => { const ws = lineWords(l).filter((x) => x.w.replace(/[।,.…"?!]/g, '') === w); if (!ws.length) throw new Error(`no word ${w} in line ${l}`); return (ws[n] || ws[0]).s; };
export const WE = (w, l, n = 0) => { const ws = lineWords(l).filter((x) => x.w.replace(/[।,.…"?!]/g, '') === w); return (ws[n] || ws[0]).e; };

export function tag(s, x, y, k, t, rot = -0.04, size = 46, col = '#F3E2BE') {
  if (k <= 0) return; ctx.save(); ctx.translate(x, y + bob(t, 3, 2)); ctx.rotate(rot + Math.sin(t * 1.7) * 0.02); ctx.scale(k, k);
  ctx.strokeStyle = 'rgba(40,15,5,0.7)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(0, -size * 1.6); ctx.lineTo(0, -size * 0.8); ctx.stroke();
  ctx.font = `700 ${size}px NotoDeva`; const w = ctx.measureText(s).width + size;
  ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(-w / 2, -size * 0.8); ctx.lineTo(w / 2, -size * 0.8); ctx.lineTo(w / 2 - 6, size * 0.75); ctx.lineTo(-w / 2 + 4, size * 0.78); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = '#3B1A08'; ctx.lineWidth = 3; ctx.stroke(); 
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#2A0E00'; ctx.fillText(s, 0, size * 0.14); ctx.restore();
}
export function leatherText(s, x, y, k, size = 120, col = '#4A1408') {
  if (k <= 0) return; ctx.save(); ctx.globalCompositeOperation = 'multiply'; txt(s, x, y, { size, font: 'NotoDeva', weight: 700, color: col, alpha: clamp(k) }); ctx.restore();
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; txt(s, x, y, { size, font: 'NotoDeva', weight: 700, color: 'rgba(0,0,0,0)', stroke: `rgba(255,200,110,${0.5 * clamp(k)})`, sw: 3 }); ctx.restore();
}
// verse words lighting up in sync with the voice. ws = word objects ({s}) for the words
export function lightWords(words, ws, y, T, size = 100) {
  ctx.save(); ctx.font = `700 ${size}px NotoDeva`; const sp = size * 0.3, wid = words.map((w) => ctx.measureText(w).width); const tot = wid.reduce((a, b) => a + b, 0) + sp * (words.length - 1), sc = Math.min(1, 980 / tot); ctx.restore();
  let x = 540 - tot * sc / 2;
  words.forEach((w, i) => { const on = appear(T, ws[Math.min(i, ws.length - 1)].s - 0.05, 0.25), cx = x + wid[i] * sc / 2;
    ctx.save(); ctx.translate(cx, y); ctx.scale(sc, sc); ctx.globalCompositeOperation = 'multiply'; txt(w, 0, 0, { size, font: 'NotoDeva', weight: 700, color: '#4A1408', alpha: 0.35 + 0.65 * on }); ctx.restore();
    if (on > 0) { ctx.save(); ctx.translate(cx, y); ctx.scale(sc, sc); ctx.globalCompositeOperation = 'lighter'; ctx.shadowColor = 'rgba(255,190,90,0.9)'; ctx.shadowBlur = 30 * on; txt(w, 0, 0, { size, font: 'NotoDeva', weight: 700, color: `rgba(255,214,120,${0.85 * on})` }); ctx.restore(); }
    x += (wid[i] + sp) * sc; });
}
// a verse line: words from the voice line `li` (in order), shown in 1–2 rows
export function verse(li, T, rows, y0 = 520, size = 96, gap = 150) {
  const ws = lineWords(li); let k = 0;
  rows.forEach((row, r) => { const n = row.length; lightWords(row, ws.slice(k, k + n), y0 + r * gap, T, size); k += n; });
}
export const ground = (y, col = '#6A4A30') => { ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(0, y); for (let x = 0; x <= W; x += 60) ctx.lineTo(x, y + Math.sin(x * 0.02) * 10); ctx.lineTo(W, H); ctx.lineTo(0, H); ctx.fill(); ctx.restore(); };
export function glowAt(x, y, r, a, col = '255,230,160') { if (a <= 0) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(1, `rgba(${col},0)`); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill(); ctx.restore(); }
// a red "enemy" lamp wash from one side
export function redWash(a, side = 1) { if (a <= 0) return; ctx.save(); ctx.globalCompositeOperation = 'multiply'; const g = ctx.createLinearGradient(side > 0 ? W : 0, 0, side > 0 ? 0 : W, 0); g.addColorStop(0, `rgba(170,40,20,${0.75 * a})`); g.addColorStop(0.6, 'rgba(255,255,255,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore(); }
export function strike(x, y, w, k) { if (k <= 0) return; ctx.save(); ctx.strokeStyle = '#9A1C18'; ctx.lineWidth = 10; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x - w / 2, y + 6); ctx.lineTo(x - w / 2 + w * clamp(k), y - 4); ctx.stroke(); ctx.restore(); }

// ---------- props (leather) ----------
export function phoneP(lit = 1, t = 0) { // a smartphone cut from leather: the screen is one big punched hole
  return (holes) => {
    piece(() => { ctx.beginPath(); ctx.roundRect(-70, -140, 140, 280, 26); }, '#2A1A12', 7);
    ctx.fillStyle = L.hole; ctx.beginPath(); ctx.roundRect(-56, -116, 112, 220, 10); ctx.fill();
    for (let i = 0; i < 4; i++) holes.push([0, -90 + i * 56 + ((t * 120) % 56), 40, 0.5 * lit, ctx.getTransform()]);
    ctx.fillStyle = 'rgba(42,26,18,0.55)'; for (let i = 0; i < 4; i++) { const y = -100 + i * 56 + ((t * 120) % 56); if (y < 90) ctx.fillRect(-46, y, 92, 30); }
    hole(holes, 0, 122, 7, 0.5);
  };
}
export function cotP() { // a charpai
  return (holes) => {
    [[-330, 0], [300, 0]].forEach(([x]) => piece(() => P([[x, -10], [x + 30, -10], [x + 26, 110], [x + 4, 110]]), '#7A4A22', 5));
    piece(() => P([[-360, -40], [360, -40], [360, 0], [-360, 0]]), '#8A5A2A', 6);
    holeRow(holes, [[-340, -20], [340, -20]], 30, 4);
  };
}
export function blanketP(col = '#6A3FA0') {
  return (holes) => { piece(() => { ctx.beginPath(); ctx.moveTo(-320, 0); ctx.bezierCurveTo(-250, -150, 60, -170, 200, -110); ctx.bezierCurveTo(280, -80, 320, -30, 330, 0); ctx.closePath(); }, col, 6);
    for (let i = 0; i < 6; i++) rosette(holes, -220 + i * 85, -60 - Math.sin(i) * 30, 12); };
}
export function sunP() {
  return (holes) => {
    for (let i = 0; i < 12; i++) { ctx.save(); ctx.rotate(i * TAU / 12); piece(() => P([[-22, -130], [22, -130], [0, -200]]), L.gold, 5); ctx.restore(); }
    piece(() => { ctx.beginPath(); ctx.arc(0, 0, 120, 0, TAU); }, '#F0A030'); rosette(holes, 0, 0, 50);
    for (let k = 0; k < 12; k++) { const a = k * TAU / 12; hole(holes, Math.cos(a) * 92, Math.sin(a) * 92, 8); }
  };
}
export { moonP };
export function chainP(n = 6, broken = -1, gap = 0) { // vertical chain
  return (holes) => {
    for (let i = 0; i < n; i++) { const y = i * 90 + (i > broken && broken >= 0 ? gap : 0); ctx.save(); ctx.translate(i % 2 ? 0 : 0, y);
      ctx.lineWidth = 26; ctx.strokeStyle = L.ink; ctx.beginPath(); ctx.ellipse(0, 0, i % 2 ? 18 : 36, 56, 0, 0, TAU); ctx.stroke();
      ctx.lineWidth = 14; ctx.strokeStyle = '#6A6A70'; ctx.stroke(); hole(holes, 0, 0, 6, 0.4); ctx.restore(); }
  };
}
export function potP(col = '#B85A2A', label = 0) { // kalash
  return (holes) => {
    piece(() => { ctx.beginPath(); ctx.moveTo(-60, -150); ctx.lineTo(60, -150); ctx.lineTo(50, -120); ctx.bezierCurveTo(150, -90, 160, 60, 80, 110); ctx.lineTo(-80, 110); ctx.bezierCurveTo(-160, 60, -150, -90, -50, -120); ctx.closePath(); }, col);
    stripe(() => { ctx.beginPath(); ctx.moveTo(-120, -30); ctx.quadraticCurveTo(0, 10, 120, -30); }, L.gold, 12); rosette(holes, 0, 30, 22); holeRow(holes, [[-100, -50], [100, -50]], 30, 4.5);
  };
}
export function treeP(fruits = 1) { // a big peepal tree with a branch at local y=-520
  return (holes) => {
    piece(() => P([[-70, 400], [70, 400], [60, -200], [140, -480], [110, -500], [20, -300], [0, -560], [-30, -560], [-30, -300], [-120, -470], [-150, -450], [-60, -200]]), '#5A3418');
    holeRow(holes, [[-30, 380], [-20, -200]], 34, 4);
    piece(() => P([[-22, -520], [22, -520], [16, -820], [-16, -820]]), '#5A3418', 5);
    piece(() => P([[60, -200], [140, -480], [260, -760], [230, -770], [110, -500], [40, -300]]), '#5A3418', 5);
    piece(() => P([[-60, -200], [-120, -470], [-250, -760], [-220, -770], [-100, -480], [-40, -300]]), '#5A3418', 5);
    [[-260, -900, 230, 130], [250, -910, 240, 135], [0, -1040, 300, 160], [-470, -800, 110, 70], [470, -810, 110, 70]].forEach(([x, y, rx, ry], i) => {
      piece(() => { ctx.beginPath(); ctx.ellipse(x, y, rx, ry, 0, 0, TAU); }, i % 2 ? '#2F7A4C' : '#3A8A50', 6);
      for (let k = 0; k < 7; k++) hole(holes, x + (rnd(i * 9 + k) - 0.5) * rx * 1.4, y + (rnd(i * 7 + k + 3) - 0.5) * ry * 1.2, 6 + 4 * rnd(k + i));
    });
    // the branch the birds sit on
    piece(() => P([[-420, -515], [420, -535], [420, -505], [-420, -490]]), '#6A4220', 5);
    if (fruits) [[-300, -470], [-160, -460], [120, -470], [260, -480], [-40, -470]].forEach(([x, y], i) => { piece(() => { ctx.beginPath(); ctx.arc(x, y, 24, 0, TAU); }, i % 2 ? '#C2452A' : '#E6B03A', 4); hole(holes, x - 6, y - 6, 5); });
  };
}
export function birdP(col = '#2C5DA8', { beak = 0, flap = 0, eye = 1, glowEye = 0 } = {}) { // facing right, feet at 0
  return (holes) => {
    piece(() => { ctx.beginPath(); ctx.moveTo(-120, -40); ctx.lineTo(-190, -70); ctx.lineTo(-180, -30); ctx.lineTo(-110, -10); ctx.closePath(); }, col, 5); // tail
    piece(() => { ctx.beginPath(); ctx.ellipse(0, -60, 120, 70, -0.1, 0, TAU); }, col);
    ctx.save(); ctx.translate(-10, -80); ctx.rotate(-0.3 - flap * 0.9);
    piece(() => { ctx.beginPath(); ctx.moveTo(-10, 0); ctx.bezierCurveTo(-60, -90, -150, -60, -140, 10); ctx.closePath(); }, L.gold, 5); holeRow(holes, [[-40, -20], [-120, -20]], 28, 4.5); ctx.restore();
    piece(() => { ctx.beginPath(); ctx.arc(100, -130, 52, 0, TAU); }, col);
    ctx.save(); ctx.translate(145, -130 + beak * 30); ctx.rotate(beak * 0.8); piece(() => P([[0, -18], [60, 0], [0, 14]]), L.gold, 4); ctx.restore();
    ctx.fillStyle = L.hole; ctx.beginPath(); ctx.ellipse(115, -142, 12, 12 * Math.max(0.15, eye), 0, 0, TAU); ctx.fill(); holes.push([115, -142, 9, 1.2 + 2 * glowEye, ctx.getTransform()]);
    [[-20, 0], [30, 0]].forEach(([x]) => { ctx.strokeStyle = L.ink; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(x, -10); ctx.lineTo(x + 6, 20); ctx.stroke(); });
    rosette(holes, -10, -50, 16);
  };
}
export function stairsP(n = 8, w = 110, h = 120) { // a staircase going DOWN to the right from (0,0)
  return (holes) => { for (let i = 0; i < n; i++) { piece(() => P([[i * w, i * h], [(i + 1) * w + 20, i * h], [(i + 1) * w + 20, i * h + 34], [i * w, i * h + 34]]), i < 3 ? '#8A6A3A' : i < 6 ? '#7A4A2A' : '#5A2A1A', 5); hole(holes, i * w + w / 2, i * h + 17, 6, 0.8); } };
}
export function keyP(col = L.gold) {
  return (holes) => { piece(() => { ctx.beginPath(); ctx.arc(0, 0, 60, 0, TAU); }, col); hole(holes, 0, 0, 24);
    piece(() => P([[50, -14], [260, -14], [260, 14], [50, 14]]), col, 5); piece(() => P([[200, 10], [230, 10], [230, 60], [200, 60]]), col, 4); piece(() => P([[240, 10], [260, 10], [260, 46], [240, 46]]), col, 4); };
}
// wind: streaks of light (lighter) blowing across
export function windStreaks(t, a = 1, y0 = 800, y1 = 1400) { if (a <= 0) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
  for (let i = 0; i < 14; i++) { const y = lerp(y0, y1, rnd(i)), sp = 500 + 500 * rnd(i + 3), x = ((t * sp + rnd(i + 7) * 1400) % 1500) - 200, len = 160 + 200 * rnd(i + 1);
    ctx.strokeStyle = `rgba(255,230,170,${0.35 * a})`; ctx.lineWidth = 3 + 4 * rnd(i + 2); ctx.beginPath(); ctx.moveTo(x, y); ctx.bezierCurveTo(x + len * 0.3, y - 20, x + len * 0.6, y + 20, x + len, y); ctx.stroke(); } ctx.restore(); }

// ---------- outro: app + stores (lines li1 = "… अंजनेय …", li2 = iPhone/App Store/Play Store) ----------
export function outro(add, cue, li1, li2, sub) {
  const AJ = W2('अंजनेय', li1), a1 = lineWords(li1)[0].s - 0.2;
  add({ id: 'APP', at: a1, note: 'app icon + leather title + tag', draw(lt, d, t) {
    const T = a1 + lt; screen(t, { lamps: 1 });
    const p = popIn(T, a1 + 0.15, 0.5); if (p > 0) { ctx.save(); ctx.translate(540, 760); ctx.scale(p, p); ctx.globalCompositeOperation = 'multiply'; ctx.beginPath(); ctx.roundRect(-170, -170, 340, 340, 80); ctx.clip(); ctx.drawImage(IMG.icon, -170, -170, 340, 340); ctx.restore(); }
    leatherText('अंजनेय', 540, 1080, appear(T, AJ - 0.2, 0.35), 140);
    tag(sub, 540, 1300, popIn(T, a1 + 0.3, 0.4), t, -0.02, 42);
  } });
  cue(AJ, 'shimmer', { gain: 0.5 });
  const APs = W2('App', li2), PL = W2('Play', li2), a2 = lineWords(li2)[0].s - 0.15;
  add({ id: 'END', at: a2, note: 'App Store / Play Store tags', draw(lt, d, t) {
    const T = a2 + lt; screen(t, { lamps: 1 });
    ctx.save(); ctx.translate(540, 700); ctx.globalCompositeOperation = 'multiply'; ctx.beginPath(); ctx.roundRect(-140, -140, 280, 280, 64); ctx.clip(); ctx.drawImage(IMG.icon, -140, -140, 280, 280); ctx.restore();
    leatherText('अंजनेय', 540, 960, 1, 120);
    tag('App Store पर उपलब्ध', 540, 1200, popIn(T, APs - 0.1, 0.4), t, -0.02, 50);
    tag('Play Store · जल्द', 540, 1400, popIn(T, PL - 0.1, 0.4), t, 0.03, 44);
  } });
  cue(APs, 'pop', { gain: 0.6 }); cue(PL, 'pop', { gain: 0.5 }); cue(PL + 0.4, 'bell', { gain: 0.6 });
}
// two hanging answer tags for the one-word comment CTA
export function answerTags(a, b, T, ta, tb, t, y = 1180) {
  tag(a, 300, y, popIn(T, ta - 0.1, 0.45), t, -0.06, 78);
  tag(b, 780, y + 40, popIn(T, tb - 0.1, 0.45), t, 0.06, 78);
}
