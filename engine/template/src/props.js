// Engine v1 props: extra leather pieces for the CHHAYA reels (same language as puppet.js: dyed fill, ink outline,
// punched holes that let the lamp through). Every export returns fn(holes) for puppet(). Origin = the prop's base centre.
import { ctx, lerp, clamp, rnd, TAU } from './core/lib.js';
import { L, P, piece, hole, holeRow, rosette, stripe, absHoles } from './puppet.js';

// a row of flame tongues cut out of the leather (the lamp shows through, so they read as fire). w = row width, h = height
export function fireP(t = 0, { w = 600, h = 260, n = 9, k = 1 } = {}) {
  return (holes) => {
    if (k <= 0) return;
    for (let i = 0; i < n; i++) {
      const x = (n === 1 ? 0 : (i / (n - 1) - 0.5) * w), f = 0.75 + 0.25 * Math.sin(t * (9 + i * 1.7) + i * 2.1) + 0.1 * Math.sin(t * 23 + i);
      const hh = h * k * (0.55 + 0.45 * rnd(i + 3)) * f, ww = (w / Math.max(1, n - 1)) * 0.75 + 30, sway = Math.sin(t * 5 + i) * 18 * k;
      ctx.fillStyle = '#7A1A08'; ctx.beginPath(); ctx.moveTo(x - ww * 0.62, 0); ctx.bezierCurveTo(x - ww * 0.7, -hh * 0.5, x - ww * 0.1 + sway, -hh * 0.75, x + sway * 1.3, -hh * 1.08);
      ctx.bezierCurveTo(x + ww * 0.15 + sway, -hh * 0.7, x + ww * 0.7, -hh * 0.45, x + ww * 0.62, 0); ctx.closePath(); ctx.fill();
      ctx.fillStyle = L.hole; ctx.beginPath(); ctx.moveTo(x - ww * 0.4, 0); ctx.bezierCurveTo(x - ww * 0.45, -hh * 0.4, x - ww * 0.05 + sway, -hh * 0.6, x + sway, -hh * 0.92);
      ctx.bezierCurveTo(x + ww * 0.1 + sway, -hh * 0.55, x + ww * 0.45, -hh * 0.35, x + ww * 0.4, 0); ctx.closePath(); ctx.fill();
      holes.push([x + sway * 0.5, -hh * 0.35, ww * 0.45, 1.6 * k]);
    }
  };
}
// a balance (तराज़ू). tilt -1..1 (+ = right pan down). Pans hang at ±280; items in pans are separate puppets.
export function balanceP(tilt = 0, left = null, right = null, ls = 0.5, rs = 0.5) { // left/right = fn(holes) drawn sitting in the pans
  return (holes) => {
    const base = ctx.getTransform(), a = clamp(tilt, -1, 1) * 0.32;
    piece(() => P([[-16, 0], [16, 0], [12, -560], [-12, -560]]), '#6A4220', 5);
    piece(() => P([[-140, 0], [140, 0], [110, -40], [-110, -40]]), '#7A4A22', 5); holeRow(holes, [[-100, -20], [100, -20]], 28, 4);
    ctx.save(); ctx.translate(0, -560); ctx.rotate(a);
    piece(() => P([[-320, -12], [320, -12], [320, 12], [-320, 12]]), L.gold, 5); holeRow(holes, [[-290, 0], [290, 0]], 36, 4.5);
    [-1, 1].forEach((sd) => {
      ctx.save(); ctx.translate(sd * 290, 0); ctx.rotate(-a);
      ctx.strokeStyle = L.ink; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-110, 260); ctx.moveTo(0, 0); ctx.lineTo(110, 260); ctx.stroke();
      const fn = sd < 0 ? left : right; if (fn) { ctx.save(); ctx.translate(0, 272); ctx.scale(sd < 0 ? ls : rs, sd < 0 ? ls : rs); fn(holes); ctx.restore(); }
      piece(() => { ctx.beginPath(); ctx.moveTo(-130, 260); ctx.quadraticCurveTo(0, 340, 130, 260); ctx.closePath(); }, '#B8782A', 5); rosette(holes, 0, 282, 12);
      ctx.restore();
    });
    ctx.restore();
    piece(() => { ctx.beginPath(); ctx.arc(0, -560, 26, 0, TAU); }, L.red, 5); hole(holes, 0, -560, 8);
    absHoles(holes, base);
  };
}
// where the pans of balanceP hang (local, unscaled): side -1 | 1 → [x, y] of the pan's bowl centre
export function panAt(tilt, side) { const a = clamp(tilt, -1, 1) * 0.32; return [side * 290 * Math.cos(a), -560 + side * 290 * Math.sin(a) + 290]; }

export function newsP() { // a folded newspaper with headline bars
  return (holes) => {
    piece(() => P([[-150, -110], [150, -120], [160, 110], [-140, 120]]), '#D8C8A0', 6);
    piece(() => P([[-130, -95], [130, -103], [132, -60], [-128, -52]]), '#4A2A18', 4);
    for (let r = 0; r < 4; r++) { stripe(() => P([[-120, -20 + r * 32], [-10, -22 + r * 32]]), '#6A4A30', 7); stripe(() => P([[20, -24 + r * 32], [130, -26 + r * 32]]), '#6A4A30', 7); }
    hole(holes, -70, -76, 6); hole(holes, 0, -78, 6); hole(holes, 70, -80, 6);
  };
}
export function plateP(full = 1) { // thali heaped with food (full = 0: empty)
  return (holes) => {
    piece(() => { ctx.beginPath(); ctx.ellipse(0, 0, 170, 46, 0, 0, TAU); }, '#C8A050', 6); holeRow(holes, [[-150, 0], [150, 0]], 26, 4);
    if (full) [[-80, -40, 50], [10, -60, 62], [95, -38, 44]].forEach(([x, y, r], i) => { piece(() => { ctx.beginPath(); ctx.arc(x, y, r, Math.PI, 0); ctx.closePath(); }, ['#D2612A', '#E6B03A', '#9A3A1A'][i], 5); hole(holes, x, y - r * 0.45, 6); });
  };
}
export function bagP() { // office bag (काम)
  return (holes) => {
    piece(() => { ctx.beginPath(); ctx.roundRect(-150, -170, 300, 200, 22); }, '#5A3A22', 6);
    ctx.strokeStyle = L.ink; ctx.lineWidth = 16; ctx.beginPath(); ctx.moveTo(-60, -170); ctx.lineTo(-60, -220); ctx.lineTo(60, -220); ctx.lineTo(60, -170); ctx.stroke();
    stripe(() => P([[-150, -110], [150, -110]]), L.gold, 10); piece(() => { ctx.beginPath(); ctx.roundRect(-22, -128, 44, 36, 6); }, L.gold, 4); hole(holes, 0, -110, 6);
    holeRow(holes, [[-130, -10], [130, -10]], 30, 4);
  };
}
export function bubbleP(dots = 3) { // speech bubble = other people's opinion (राय)
  return (holes) => {
    piece(() => { ctx.beginPath(); ctx.ellipse(0, -120, 170, 110, 0, 0, TAU); ctx.moveTo(-60, -20); ctx.lineTo(-120, 40); ctx.lineTo(-10, -14); }, '#E8D8B0', 6);
    for (let i = 0; i < dots; i++) hole(holes, (i - (dots - 1) / 2) * 70, -120, 18);
  };
}
export function ropeP(k = 1, w = 120) { // coils of rope (bandhan): k = how many coils are on (0..1)
  return (holes) => {
    const n = Math.round(5 * clamp(k)); for (let i = 0; i < n; i++) { const y = -i * 52;
      ctx.lineWidth = 22; ctx.strokeStyle = L.ink; ctx.beginPath(); ctx.ellipse(0, y, w, 26, -0.08, 0, TAU); ctx.stroke();
      ctx.lineWidth = 12; ctx.strokeStyle = '#B8904A'; ctx.stroke(); hole(holes, w * 0.6, y + 8, 4); }
  };
}
export function trophyP() { // a gold cup (जीत)
  return (holes) => {
    piece(() => P([[-90, 0], [90, 0], [70, -40], [-70, -40]]), '#6A4220', 5);
    piece(() => P([[-20, -40], [20, -40], [14, -120], [-14, -120]]), L.gold, 5);
    piece(() => { ctx.beginPath(); ctx.moveTo(-120, -300); ctx.lineTo(120, -300); ctx.bezierCurveTo(120, -170, 60, -120, 0, -120); ctx.bezierCurveTo(-60, -120, -120, -170, -120, -300); ctx.closePath(); }, L.gold, 6);
    ctx.strokeStyle = L.ink; ctx.lineWidth = 14; ctx.beginPath(); ctx.arc(-130, -240, 46, Math.PI * 0.5, Math.PI * 1.5); ctx.stroke(); ctx.beginPath(); ctx.arc(130, -240, 46, -Math.PI * 0.5, Math.PI * 0.5); ctx.stroke();
    rosette(holes, 0, -220, 26);
  };
}
// a road narrowing into the distance from y=0 (near, bottom) to y=-h (far). shiny = gold with glints, else rough with patches
export function pathP(shiny = 0, { h = 760, w0 = 600, w1 = 40, bend = 60 } = {}) {
  return (holes) => {
    const col = shiny ? '#E6B03A' : '#7A5A3A', fx = bend; // fx = how far the far end drifts sideways (a gentle winding)
    const mx = (sd) => lerp(sd * w0 / 2, fx + sd * w1 / 2, 0.5) - sd * (w0 - w1) * 0.14 + fx * 0.3;
    piece(() => { ctx.beginPath(); ctx.moveTo(-w0 / 2, 0); ctx.quadraticCurveTo(mx(-1), -h * 0.42, fx - w1 / 2, -h); ctx.lineTo(fx + w1 / 2, -h); ctx.quadraticCurveTo(mx(1), -h * 0.42, w0 / 2, 0); ctx.closePath(); }, col, 6);
    for (let i = 0; i < 10; i++) { const u = Math.pow(i / 10, 0.8), y = -u * h * 0.95, ww = lerp(w0, w1, Math.sqrt(u)) * 0.5, x = fx * u * u, r = lerp(16, 3, u);
      if (shiny) rosette(holes, x + (rnd(i) - 0.5) * ww, y, r * 1.3);
      else { ctx.fillStyle = '#4A3020'; ctx.beginPath(); ctx.ellipse(x + (rnd(i + 4) - 0.5) * ww, y, r * 2.4, r * 0.8, 0, 0, TAU); ctx.fill(); if (i % 2) hole(holes, x - ww * 0.3, y - r, r * 0.5); }
    }
  };
}
export function clockP(ang = 0) { // alarm clock
  return (holes) => {
    [-1, 1].forEach((sd) => piece(() => { ctx.beginPath(); ctx.arc(sd * 70, -190, 40, Math.PI, 0); ctx.closePath(); }, L.gold, 5));
    piece(() => { ctx.beginPath(); ctx.arc(0, -110, 110, 0, TAU); }, '#B8402A', 6);
    ctx.fillStyle = L.hole; ctx.beginPath(); ctx.arc(0, -110, 84, 0, TAU); ctx.fill(); holes.push([0, -110, 70, 0.7]);
    ctx.strokeStyle = L.ink; ctx.lineCap = 'round'; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(0, -110); ctx.lineTo(Math.sin(ang) * 60, -110 - Math.cos(ang) * 60); ctx.stroke();
    ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(0, -110); ctx.lineTo(Math.sin(ang / 12) * 40, -110 - Math.cos(ang / 12) * 40); ctx.stroke();
    [-1, 1].forEach((sd) => piece(() => P([[sd * 60, -20], [sd * 80, 10], [sd * 50, 10]]), '#6A1A12', 4));
  };
}
export function heartP() { // a leather heart (मन)
  return (holes) => {
    piece(() => { ctx.beginPath(); ctx.moveTo(0, 0); ctx.bezierCurveTo(-170, -110, -120, -260, 0, -180); ctx.bezierCurveTo(120, -260, 170, -110, 0, 0); ctx.closePath(); }, '#B3231C', 6);
    rosette(holes, 0, -130, 30);
  };
}
// a seated meditating figure (padmasana), facing the viewer-left in profile; origin = seat centre. eye 0..1
export function yogiP(skin = '#E8B482', cloth = '#E88A2A', eye = 1) {
  return (holes) => {
    piece(() => { ctx.beginPath(); ctx.ellipse(0, -20, 190, 60, 0, 0, TAU); }, cloth, 6); holeRow(holes, [[-160, -20], [160, -20]], 30, 4.5);
    piece(() => P([[-70, -40], [-80, -240], [-40, -340], [20, -350], [70, -300], [75, -200], [60, -40]]), skin, 6);
    holeRow(holes, [[-40, -330], [10, -200], [50, -60]], 24, 4.5); rosette(holes, 10, -230, 14);
    ctx.save(); ctx.lineCap = 'round'; const arm = () => { ctx.beginPath(); ctx.moveTo(40, -300); ctx.lineTo(110, -170); ctx.lineTo(150, -70); }; arm(); ctx.strokeStyle = L.ink; ctx.lineWidth = 50; ctx.stroke(); arm(); ctx.strokeStyle = skin; ctx.lineWidth = 38; ctx.stroke(); ctx.restore();
    piece(() => { ctx.beginPath(); ctx.arc(150, -70, 24, 0, TAU); }, skin, 4); hole(holes, 150, -70, 6);
    piece(() => { ctx.beginPath(); ctx.moveTo(-40, -400); ctx.bezierCurveTo(-50, -470, 10, -500, 50, -480); ctx.bezierCurveTo(80, -465, 90, -440, 88, -420); ctx.lineTo(104, -396); ctx.lineTo(86, -390); ctx.bezierCurveTo(90, -362, 60, -340, 20, -345); ctx.bezierCurveTo(-20, -350, -40, -370, -40, -400); ctx.closePath(); }, skin, 6);
    piece(() => { ctx.beginPath(); ctx.moveTo(-50, -420); ctx.bezierCurveTo(-60, -500, 30, -520, 60, -476); ctx.bezierCurveTo(10, -486, -20, -470, -30, -420); ctx.closePath(); }, '#1E120C', 4);
    piece(() => { ctx.beginPath(); ctx.ellipse(-10, -500, 34, 26, 0, 0, TAU); }, '#1E120C', 4);
    ctx.fillStyle = L.ink; ctx.beginPath(); ctx.ellipse(52, -424, 18, 9 * Math.max(0.15, eye), -0.1, 0, TAU); ctx.fill();
    if (eye > 0.2) { ctx.fillStyle = L.hole; ctx.beginPath(); ctx.ellipse(52, -424, 12, 5 * eye, -0.1, 0, TAU); ctx.fill(); holes.push([52, -424, 10, 1.6 * eye]); }
    else { ctx.strokeStyle = L.hole; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(52, -430, 12, 0.3, Math.PI - 0.3); ctx.stroke(); }
    ctx.strokeStyle = '#FFF4D8'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(40, -462); ctx.lineTo(70, -464); ctx.moveTo(40, -452); ctx.lineTo(70, -454); ctx.stroke();
  };
}

// Surasa: a serpent head with jaws opening to the LEFT; origin = jaw hinge. open 0..1
export function surasaP(open = 0.6) {
  return (holes) => {
    const base = ctx.getTransform(), a = 0.12 + 0.5 * clamp(open);
    piece(() => { ctx.beginPath(); ctx.moveTo(60, -70); ctx.bezierCurveTo(270, -10, 220, 300, 400, 440); ctx.lineTo(480, 400); ctx.bezierCurveTo(330, 270, 360, -30, 130, -140); ctx.closePath(); }, '#2F6A4C', 6);
    holeRow(holes, [[160, -50], [270, 150], [400, 380]], 22, 4);
    ctx.save(); ctx.rotate(a * 0.6);
    piece(() => { ctx.beginPath(); ctx.moveTo(30, 0); ctx.lineTo(-400, 18); ctx.quadraticCurveTo(-430, 50, -380, 74); ctx.lineTo(-40, 130); ctx.quadraticCurveTo(90, 120, 110, 40); ctx.closePath(); }, '#24503A', 6);
    for (let i = 0; i < 6; i++) { const x = -70 - i * 52; ctx.fillStyle = '#F3E2BE'; ctx.beginPath(); ctx.moveTo(x, 16); ctx.lineTo(x - 20, 16); ctx.lineTo(x - 10, -22); ctx.closePath(); ctx.fill(); }
    ctx.restore();
    ctx.save(); ctx.rotate(-a);
    piece(() => { ctx.beginPath(); ctx.moveTo(40, 0); ctx.lineTo(-420, -26); ctx.quadraticCurveTo(-450, -62, -400, -92); ctx.lineTo(-60, -210); ctx.quadraticCurveTo(90, -230, 130, -80); ctx.closePath(); }, '#2F6A4C', 6);
    for (let i = 0; i < 7; i++) { const x = -60 - i * 50; ctx.fillStyle = '#F3E2BE'; ctx.beginPath(); ctx.moveTo(x, -16); ctx.lineTo(x - 20, -16); ctx.lineTo(x - 10, 24); ctx.closePath(); ctx.fill(); }
    ctx.fillStyle = '#B3231C'; ctx.beginPath(); ctx.ellipse(-60, -150, 26, 18, 0, 0, TAU); ctx.fill(); hole(holes, -60, -150, 10, 1.8);
    ctx.restore();
    absHoles(holes, base);
  };
}
// a small boat on the water line (origin = waterline centre)
export function boatP() {
  return (holes) => {
    piece(() => { ctx.beginPath(); ctx.moveTo(-270, -70); ctx.lineTo(270, -70); ctx.quadraticCurveTo(230, 30, 150, 40); ctx.lineTo(-150, 40); ctx.quadraticCurveTo(-230, 30, -270, -70); ctx.closePath(); }, '#7A4A22', 6);
    holeRow(holes, [[-210, -30], [210, -30]], 42, 5);
    stripe(() => P([[0, -70], [0, -440]]), '#4A2A12', 12);
    piece(() => P([[12, -420], [210, -130], [12, -110]]), '#E8D8B0', 5); rosette(holes, 80, -210, 14);
  };
}
