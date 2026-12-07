// Extra chhaya puppets for ANIRVED: Jambavan (bear), Angad / vanara army (hue-shifted Hanuman heads), Sita seated,
// Ashoka tree, Lanka palaces (windows lit or dark), clay diya (flame = punched hole), roots, despair cloud.
import { ctx, lerp, rnd, TAU, clamp } from './core/lib.js';
import { L, P, piece, hole, holeRow, rosette, stripe, absHoles, headP } from './puppet.js';

export function bearHead() {
  return (holes) => {
    piece(() => { ctx.beginPath(); ctx.arc(-40, -95, 32, 0, TAU); }, '#4A2E1A'); hole(holes, -40, -95, 10);
    piece(() => { ctx.beginPath(); ctx.arc(0, 0, 115, 0, TAU); }, '#5A3A22');
    piece(() => { ctx.beginPath(); ctx.ellipse(110, 30, 78, 52, 0.1, 0, TAU); }, '#8A6A4A');
    ctx.fillStyle = L.ink; ctx.beginPath(); ctx.ellipse(182, 14, 18, 13, 0.2, 0, TAU); ctx.fill();
    // old, white beard
    piece(() => P([[20, 60], [140, 70], [120, 120], [90, 105], [70, 150], [40, 115], [10, 160], [-10, 100]]), '#D8CCB0');
    holeRow(holes, [[0, 80], [120, 90]], 22, 5);
    ctx.fillStyle = L.ink; ctx.beginPath(); ctx.ellipse(60, -30, 18, 11, 0, 0, TAU); ctx.fill(); ctx.fillStyle = L.hole; ctx.beginPath(); ctx.ellipse(60, -30, 11, 6, 0, 0, TAU); ctx.fill(); holes.push([60, -30, 8, 1.2]);
    ctx.strokeStyle = L.ink; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(30, -58); ctx.quadraticCurveTo(62, -70, 94, -56); ctx.stroke();
    piece(() => P([[-70, -100], [70, -110], [60, -150], [-60, -140]]), L.gold); holeRow(holes, [[-55, -125], [55, -132]], 18, 4.5);
    for (let i = 0; i < 9; i++) hole(holes, -90 + i * 10, -20 + Math.sin(i) * 30, 4);
  };
}
export function vanaraHead(hue = 90) {
  return (holes) => { ctx.save(); ctx.filter = `hue-rotate(${hue}deg)`; headP(holes, 0, 0, 0, 1); ctx.restore(); absHoles(holes, ctx.getTransform()); };
}
export function armyRow(n = 9) {
  return (holes) => { for (let i = 0; i < n; i++) { const x = (i - (n - 1) / 2) * 120, y = (i % 2) * 30, s = 0.55 + 0.1 * rnd(i);
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.filter = `hue-rotate(${(i * 37) % 120}deg)`; headP(holes, 0, 0, 0, 1); ctx.restore(); }
    absHoles(holes, ctx.getTransform()); };
}
// Sita seated beneath the tree, head bowed (faces right; flip in puppet() to face left)
export function sitaP(o = {}) {
  const { bow = 0.4, t = 0 } = o;
  return (holes) => {
    const base = ctx.getTransform();
    // braid down the back
    ctx.save(); ctx.lineCap = 'round'; ctx.strokeStyle = L.ink; ctx.lineWidth = 34; ctx.beginPath(); ctx.moveTo(-50, -330); ctx.quadraticCurveTo(-110, -180, -90, -20); ctx.stroke(); ctx.strokeStyle = '#2A1A10'; ctx.lineWidth = 24; ctx.stroke(); ctx.restore();
    for (let i = 0; i < 6; i++) hole(holes, -70 - i * 4, -300 + i * 50, 4);
    // saree, seated
    piece(() => P([[-150, 200], [-120, 40], [-80, -120], [-40, -250], [40, -260], [80, -150], [110, -40], [170, 80], [190, 200]]), '#E2B23A');
    stripe(() => P([[-150, 200], [190, 200], [186, 178], [-146, 178]]), '#B3231C', 8);
    stripe(() => { ctx.beginPath(); ctx.moveTo(-40, -250); ctx.quadraticCurveTo(-90, -60, -140, 180); }, '#B3231C', 12);
    holeRow(holes, [[-120, 150], [170, 150]], 24, 4.5); rosette(holes, 30, 40, 18); rosette(holes, -40, -100, 14);
    // arm resting, hand at the cheek
    ctx.save(); ctx.lineCap = 'round'; ctx.strokeStyle = L.ink; ctx.lineWidth = 40; ctx.beginPath(); ctx.moveTo(10, -220); ctx.lineTo(90, -120); ctx.lineTo(70, -270); ctx.stroke(); ctx.strokeStyle = '#EDB07A'; ctx.lineWidth = 28; ctx.stroke(); ctx.restore();
    // head
    ctx.save(); ctx.translate(10, -260); ctx.rotate(bow * 0.4); ctx.translate(-10, 260);
    piece(() => { ctx.beginPath(); ctx.arc(-40, -340, 36, 0, TAU); }, '#2A1A10');
    piece(() => { ctx.beginPath(); ctx.moveTo(-30, -390); ctx.bezierCurveTo(30, -400, 75, -370, 70, -330); ctx.lineTo(84, -318); ctx.lineTo(70, -308); ctx.bezierCurveTo(74, -290, 60, -276, 40, -276); ctx.bezierCurveTo(0, -270, -40, -290, -40, -330); ctx.closePath(); }, '#EDB07A');
    piece(() => { ctx.beginPath(); ctx.moveTo(-40, -330); ctx.bezierCurveTo(-40, -380, 0, -404, 50, -390); ctx.bezierCurveTo(20, -380, 0, -360, -10, -330); ctx.closePath(); }, '#2A1A10', 4);
    ctx.fillStyle = L.ink; ctx.beginPath(); ctx.ellipse(38, -334, 14, 6, 0.1, 0, TAU); ctx.fill(); ctx.fillStyle = L.hole; ctx.beginPath(); ctx.ellipse(38, -334, 8, 3, 0.1, 0, TAU); ctx.fill(); holes.push([38, -334, 6, 1]);
    hole(holes, 10, -372, 5); // bindi light
    piece(() => { ctx.beginPath(); ctx.ellipse(0, -300, 10, 16, 0, 0, TAU); }, L.gold, 3);
    ctx.restore();
    absHoles(holes, base);
  };
}
export function ashokaTree(o = {}) {
  const { t = 0, bloom = 1 } = o;
  return (holes) => {
    piece(() => P([[-70, 400], [-40, 100], [-60, -60], [-20, -200], [30, -220], [40, -60], [70, 100], [110, 400]]), '#5A3418');
    ctx.save(); ctx.lineCap = 'round'; [[[0, -150], [-260, -360]], [[10, -120], [250, -330]], [[0, -60], [-300, -140]], [[20, -50], [320, -120]]].forEach(([a, b]) => { ctx.strokeStyle = L.ink; ctx.lineWidth = 40; ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(...b); ctx.stroke(); ctx.strokeStyle = '#5A3418'; ctx.lineWidth = 28; ctx.stroke(); }); ctx.restore();
    const C = [[-280, -380, 170], [-40, -470, 200], [240, -380, 170], [-330, -170, 140], [330, -150, 140], [0, -260, 150]];
    C.forEach(([x, y, r], i) => { piece(() => { ctx.beginPath(); ctx.ellipse(x, y, r, r * 0.72, 0, 0, TAU); }, '#2F7A4C');
      for (let k = 0; k < 14; k++) { const a = rnd(k + i * 20) * TAU, d = rnd(k * 3 + i) * r * 0.8; hole(holes, x + Math.cos(a) * d, y + Math.sin(a) * d * 0.7, 5 + 3 * rnd(k)); }
      for (let k = 0; k < 5 * bloom; k++) { const a = rnd(k + i * 9 + 99) * TAU, d = rnd(k * 5 + i + 7) * r * 0.75; piece(() => { ctx.beginPath(); ctx.arc(x + Math.cos(a) * d, y + Math.sin(a) * d * 0.7, 14, 0, TAU); }, '#D2452A', 3); } });
  };
}
// a Lanka palace: tiers + onion domes; windows punched (lit) or painted dark
export function palaceP(o = {}) {
  const { seed = 1, lit = 1, w = 300, h = 520 } = o;
  return (holes) => {
    const tiers = 2 + Math.floor(rnd(seed) * 2);
    piece(() => P([[-w / 2, 0], [-w / 2, -h * 0.55], [w / 2, -h * 0.55], [w / 2, 0]]), seed % 2 ? '#4A3A6A' : '#5A3A55');
    for (let k = 0; k < tiers; k++) { const ww = w * (0.8 - k * 0.2), y0 = -h * 0.55 - k * h * 0.16; piece(() => P([[-ww / 2, y0], [-ww / 2, y0 - h * 0.16], [ww / 2, y0 - h * 0.16], [ww / 2, y0]]), '#3A2A55'); }
    const top = -h * 0.55 - tiers * h * 0.16, dw = w * (0.8 - (tiers - 1) * 0.2) * 0.45;
    piece(() => { ctx.beginPath(); ctx.moveTo(-dw, top); ctx.bezierCurveTo(-dw * 1.3, top - dw * 0.9, -dw * 0.2, top - dw * 1.2, 0, top - dw * 1.9); ctx.bezierCurveTo(dw * 0.2, top - dw * 1.2, dw * 1.3, top - dw * 0.9, dw, top); ctx.closePath(); }, L.gold);
    rosette(holes, 0, top - dw * 0.7, dw * 0.25);
    // arched windows
    const cols = 3, rows = 3;
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const x = (c - 1) * w * 0.28, y = -h * 0.12 - r * h * 0.14, on = clamp(lit * (cols * rows) - (r * cols + c));
      const arch = () => { ctx.beginPath(); ctx.moveTo(x - 20, y + 30); ctx.lineTo(x - 20, y - 10); ctx.quadraticCurveTo(x, y - 40, x + 20, y - 10); ctx.lineTo(x + 20, y + 30); ctx.closePath(); };
      arch(); ctx.fillStyle = on > 0.5 ? L.hole : '#160803'; ctx.fill(); if (on > 0.5) holes.push([x, y, 18, 0.9]); }
  };
}
export function diyaP(flame = 1, t = 0) {
  return (holes) => {
    const f = Math.max(0.05, flame), fl = 1 + 0.08 * Math.sin(t * 13) + 0.05 * Math.sin(t * 7.3);
    // flame = a punched teardrop
    ctx.fillStyle = L.hole; ctx.beginPath(); ctx.moveTo(0, -40); ctx.bezierCurveTo(-30 * f, -60 * f, -18 * f, -150 * f * fl, 0, -190 * f * fl); ctx.bezierCurveTo(18 * f, -150 * f * fl, 30 * f, -60 * f, 0, -40); ctx.fill();
    holes.push([0, -40 - 70 * f, 40 * f, 2.6 * f]);
    piece(() => { ctx.beginPath(); ctx.moveTo(-200, -40); ctx.quadraticCurveTo(-180, 70, 0, 80); ctx.quadraticCurveTo(180, 70, 200, -40); ctx.quadraticCurveTo(0, -10, -200, -40); }, '#B5602A');
    holeRow(holes, [[-150, 10], [150, 10]], 24, 5); rosette(holes, 0, 30, 16);
    stripe(() => { ctx.beginPath(); ctx.moveTo(-180, -24); ctx.quadraticCurveTo(0, 4, 180, -24); }, L.gold, 8);
  };
}
// sapling with roots that grow (k) — roots glow through holes at their tips
export function roots(k = 1, bloomK = 0) {
  return (holes) => {
    ctx.save(); ctx.lineCap = 'round';
    for (let i = 0; i < 9; i++) { const a = Math.PI * (0.15 + 0.7 * i / 8), len = (180 + 160 * rnd(i)) * clamp(k * 1.3 - i * 0.04);
      if (len <= 1) continue; const ex = Math.cos(a) * len, ey = Math.sin(a) * len;
      ctx.strokeStyle = L.ink; ctx.lineWidth = 22 - i % 3 * 4; ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(ex * 0.5 + 30 * Math.sin(i), ey * 0.4, ex, ey); ctx.stroke();
      ctx.strokeStyle = '#8A5A2A'; ctx.lineWidth = 12 - i % 3 * 3; ctx.stroke(); hole(holes, ex, ey, 7); }
    ctx.restore();
    piece(() => P([[-260, 0], [260, 0], [260, 14], [-260, 14]]), '#4A2E1A', 4);
    ctx.save(); ctx.lineCap = 'round'; ctx.strokeStyle = L.ink; ctx.lineWidth = 20; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -220 * clamp(k)); ctx.stroke(); ctx.strokeStyle = L.green; ctx.lineWidth = 10; ctx.stroke(); ctx.restore();
    if (k > 0.5) { [-1, 1].forEach((s) => piece(() => { ctx.beginPath(); ctx.ellipse(s * 50, -170 * k, 50, 20, s * -0.5, 0, TAU); }, L.green, 5)); }
    if (bloomK > 0) { const b = bloomK; for (let i = 0; i < 8; i++) { const a = i * TAU / 8; piece(() => { ctx.beginPath(); ctx.ellipse(Math.cos(a) * 40 * b, -240 + Math.sin(a) * 40 * b, 30 * b, 14 * b, a, 0, TAU); }, '#E85A8A', 4); } hole(holes, 0, -240, 16 * b, 2 * b); }
  };
}
export function cloudP(seed = 3) {
  return () => { ctx.fillStyle = '#1E1A2E'; for (let i = 0; i < 9; i++) { ctx.beginPath(); ctx.arc((rnd(i + seed) - 0.5) * 420, (rnd(i * 3 + seed) - 0.5) * 160, 90 + 70 * rnd(i + 5), 0, TAU); ctx.fill(); } };
}
