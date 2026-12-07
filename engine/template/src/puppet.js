// CHHAYA style: Indian leather shadow-puppet theatre (Tholu Bommalata / Tholpavakoothu / Ravanachhaya).
// Lamp-lit cloth screen; translucent dyed-leather puppets in profile, drawn offscreen and MULTIPLIED onto the screen,
// so colours read as light through leather and punched holes (white) show the lamp. Rods visible. Distance from the
// screen = scale + blur (the theatre's own "grow" trick).
import { ctx, setCtx, W, H, clamp, lerp, rnd, TAU } from './core/lib.js';

export const L = { ink: '#160803', body: '#D2612A', bodyD: '#A8461C', face: '#F1C062', jaw: '#E9A94A', red: '#9A1C18', green: '#2F7A4C', gold: '#E6B03A', blue: '#2C5DA8', hole: '#FFFFFF' };

let tex = null, off = null, offCtx = null;
function texture() {
  if (tex) return tex;
  tex = document.createElement('canvas'); tex.width = W; tex.height = H; const c = tex.getContext('2d');
  c.fillStyle = 'rgba(0,0,0,0)'; c.fillRect(0, 0, W, H);
  for (let y = 0; y < H; y += 3) { c.fillStyle = `rgba(90,50,20,${0.035 + 0.03 * rnd(y)})`; c.fillRect(0, y, W, 1); }
  for (let x = 0; x < W; x += 4) { c.fillStyle = `rgba(90,50,20,${0.025 + 0.02 * rnd(x + 7)})`; c.fillRect(x, 0, 1, H); }
  for (let i = 0; i < 9; i++) { const g = c.createLinearGradient(0, 0, W, H); const y = rnd(i * 5) * H; c.strokeStyle = 'rgba(80,40,10,0.06)'; c.lineWidth = 18 + 30 * rnd(i); c.beginPath(); c.moveTo(-50, y); c.bezierCurveTo(W * 0.3, y + 80 * (rnd(i) - 0.5), W * 0.7, y - 120 * (rnd(i + 2) - 0.5), W + 50, y + 60 * (rnd(i + 3) - 0.5)); c.stroke(); }
  return tex;
}
// lamp-lit screen. lamps: 0..1 (how many lamps are lit), heat: extra flare
export function screen(t, { lamps = 1, heat = 0, tint = 0 } = {}) {
  const fl = 0.93 + 0.04 * Math.sin(t * 11) + 0.03 * Math.sin(t * 17.3 + 1);
  ctx.fillStyle = '#0A0402'; ctx.fillRect(0, 0, W, H);
  const k = clamp(lamps) * fl;
  const g = ctx.createRadialGradient(540, 1250, 80, 540, 1100, 1250);
  g.addColorStop(0, `rgba(255,${226 - 30 * tint},${160 - 60 * tint},${k})`); g.addColorStop(0.45, `rgba(244,${168 - 30 * tint},${82 - 30 * tint},${k})`); g.addColorStop(1, `rgba(70,26,8,${k})`);
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  if (heat > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const h = ctx.createRadialGradient(540, 1100, 0, 540, 1100, 900); h.addColorStop(0, `rgba(255,200,120,${0.35 * heat})`); h.addColorStop(1, 'rgba(255,120,40,0)'); ctx.fillStyle = h; ctx.fillRect(0, 0, W, H); ctx.restore(); }
  ctx.save(); ctx.globalAlpha = 0.9; ctx.drawImage(texture(), 0, 0); ctx.restore();
  // lamp hot-spots along the bottom (the row of oil lamps behind the screen)
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 7; i++) { const on = clamp(lamps * 7 - i); if (on <= 0) continue; const x = 90 + i * 150, f = 0.8 + 0.2 * Math.sin(t * (9 + i) + i * 2);
    const lg = ctx.createRadialGradient(x, 1960, 0, x, 1960, 260); lg.addColorStop(0, `rgba(255,210,130,${0.5 * on * f})`); lg.addColorStop(1, 'rgba(255,140,40,0)'); ctx.fillStyle = lg; ctx.fillRect(x - 260, 1700, 520, 260); }
  ctx.restore();
  // dark wooden frame + vignette
  const v = ctx.createRadialGradient(540, 1050, 500, 540, 1000, 1200); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(10,3,0,0.75)'); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
}
// draw a puppet: fn draws in local coords on an offscreen; composited by multiply (leather) + lighter (holes glow)
export function puppet(fn, { x = 540, y = 1200, s = 1, rot = 0, blur = 0, alpha = 1, glow = 0.4, flip = false } = {}) {
  if (!off) { off = document.createElement('canvas'); off.width = W; off.height = H; offCtx = off.getContext('2d'); }
  const main = ctx; offCtx.setTransform(1, 0, 0, 1, 0, 0); offCtx.clearRect(0, 0, W, H);
  setCtx(offCtx); ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(flip ? -s : s, s);
  const holes = []; fn(holes); ctx.restore(); setCtx(main);
  ctx.save(); ctx.globalAlpha = alpha; if (blur > 0.3) ctx.filter = `blur(${blur}px)`;
  ctx.globalCompositeOperation = 'multiply'; ctx.drawImage(off, 0, 0); ctx.restore();
  // light bleeding through the punched holes
  if (glow > 0 && holes.length) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = alpha;
    holes.forEach(([hx, hy, r, k = 1]) => { const c = Math.cos(rot), sn = Math.sin(rot), X = x + (hx * c - hy * sn) * s * (flip ? -1 : 1), Y = y + (hx * sn + hy * c) * s, R = r * s * 2.6 + blur;
      const g = ctx.createRadialGradient(X, Y, 0, X, Y, R); g.addColorStop(0, `rgba(255,220,150,${glow * k})`); g.addColorStop(1, 'rgba(255,150,60,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(X, Y, R, 0, TAU); ctx.fill(); });
    ctx.restore(); }
}
// rods (bamboo sticks held from below) — drawn straight onto the screen as soft dark lines
export function rod(x1, y1, x2 = null, y2 = 2100, blur = 0) {
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; if (blur) ctx.filter = `blur(${blur * 0.6 + 1}px)`; else ctx.filter = 'blur(1.2px)';
  ctx.strokeStyle = 'rgba(40,18,6,0.85)'; ctx.lineWidth = 7; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2 ?? x1 + 30, y2); ctx.stroke(); ctx.restore();
}

// ---------- drawing helpers (in puppet-local space, on the offscreen ctx) ----------
const P = (pts) => { ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]); ctx.closePath(); };
function piece(path, fill, lw = 6) { path(); ctx.fillStyle = fill; ctx.fill(); ctx.lineJoin = 'round'; ctx.lineWidth = lw; ctx.strokeStyle = L.ink; ctx.stroke(); }
function hole(holes, x, y, r, k = 1) { ctx.fillStyle = L.hole; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill(); const m = ctx.getTransform(); holes.push([x, y, r, k, m]); }
// line of holes along a polyline
function holeRow(holes, pts, gap = 22, r = 4.5) { for (let i = 0; i < pts.length - 1; i++) { const [ax, ay] = pts[i], [bx, by] = pts[i + 1], n = Math.max(1, Math.floor(Math.hypot(bx - ax, by - ay) / gap)); for (let j = 0; j < n; j++) hole(holes, lerp(ax, bx, j / n), lerp(ay, by, j / n), r); } }
function rosette(holes, x, y, r) { hole(holes, x, y, r * 0.35); for (let k = 0; k < 6; k++) { const a = k * TAU / 6; hole(holes, x + Math.cos(a) * r, y + Math.sin(a) * r, r * 0.22); } }
function stripe(path, col, lw) { path(); ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.stroke(); }

// holes are recorded in local space; puppet() maps them with its own x/y/s/rot. Arms are drawn under a local
// transform, so for those we store the absolute transform and convert.
function absHoles(holes, base) { /* convert any hole that stored a transform into base-local coords */
  const inv = base.inverse();
  for (const h of holes) { if (!h[4]) continue; const p = new DOMPoint(h[0], h[1]).matrixTransform(h[4]); const q = p.matrixTransform(inv); h[0] = q.x; h[1] = q.y; h.length = 4; }
}

// ---------- HANUMAN in profile (facing right). origin = pelvis; feet at +430; crown tip ≈ -720 ----------
// o: { armF: [shoulder, elbow], armB: [...], legStride 0..1, crouch 0..1, gada bool, gadaUp 0..1, jaw 0..1, tailT }
export function hanumanP(o = {}) {
  return (holes) => {
    const base = ctx.getTransform();
    const { armF = [1.2, -1.6], armB = [1.9, -0.6], crouch = 0, gadaUp = 0, jaw = 0, t = 0, eye = 1, sit = 0, bow = 0, walk = 0, gada = true } = o;
    const ws = Math.sin(walk) * 60, wl = Math.max(0, Math.cos(walk)) * 30;
    const cy = crouch * 90;
    // tail (behind)
    const sw = Math.sin(t * 1.6) * 25;
    // tail: o.tail = length (1 = normal; >1 grows and coils), o.wrap = 0..1 cloth wrapped along it, o.fire = 0..1 flames
    const tk = o.tail ?? 1, tx0 = -70, ty0 = -10 + cy;
    const TP = (x, y) => [tx0 + (x - tx0) * tk, ty0 + (y - ty0) * Math.min(tk, 1.35)];
    const c1 = TP(-260, 10), c2 = TP(-330 + sw, -260), e1 = TP(-240 + sw, -420), c3 = TP(-200, -480), c4 = TP(-130 + sw, -450), e2 = TP(-160 + sw, -400);
    ctx.save(); ctx.lineCap = 'round';
    const tail = () => { ctx.beginPath(); ctx.moveTo(tx0, ty0); ctx.bezierCurveTo(...c1, ...c2, ...e1); ctx.bezierCurveTo(...c3, ...c4, ...e2); };
    tail(); ctx.strokeStyle = L.ink; ctx.lineWidth = 46; ctx.stroke(); tail(); ctx.strokeStyle = L.body; ctx.lineWidth = 34; ctx.stroke(); ctx.restore();
    const bz = (p0, a, b, p1, u) => [0, 1].map((k) => (1 - u) ** 3 * p0[k] + 3 * (1 - u) ** 2 * u * a[k] + 3 * (1 - u) * u * u * b[k] + u ** 3 * p1[k]);
    const tailPt = (u) => (u < 0.75 ? bz([tx0, ty0], c1, c2, e1, u / 0.75) : bz(e1, c3, c4, e2, (u - 0.75) / 0.25));
    [0.15, 0.35, 0.55, 0.72, 0.9].forEach((u) => { const [x, y] = tailPt(u); hole(holes, x, y, 5); });
    if (o.wrap > 0) for (let i = 0; i < Math.round(22 * o.wrap); i++) { const [x, y] = tailPt(0.12 + i * 0.04); if (i * 0.04 > 0.88) break;
      ctx.fillStyle = '#E8D8B0'; ctx.strokeStyle = L.ink; ctx.lineWidth = 4; ctx.beginPath(); ctx.ellipse(x, y, 30, 15, 0.6 + i * 0.3, 0, TAU); ctx.fill(); ctx.stroke(); }
    if (o.fire > 0) for (let i = 0; i < 7; i++) { const u = 0.55 + i * 0.065; if (u > 1) break; const [x, y] = tailPt(u), f = o.fire * (0.75 + 0.25 * Math.sin(t * (10 + i) + i * 2)), hh = 90 * f * (0.6 + 0.4 * (i / 6)), sway = Math.sin(t * 6 + i) * 12;
      ctx.fillStyle = '#7A1A08'; ctx.beginPath(); ctx.moveTo(x - 34, y); ctx.quadraticCurveTo(x - 30 + sway, y - hh * 0.8, x + sway, y - hh * 1.3); ctx.quadraticCurveTo(x + 30 + sway, y - hh * 0.8, x + 34, y); ctx.closePath(); ctx.fill();
      ctx.fillStyle = L.hole; ctx.beginPath(); ctx.moveTo(x - 20, y); ctx.quadraticCurveTo(x - 18 + sway, y - hh * 0.7, x + sway, y - hh * 1.1); ctx.quadraticCurveTo(x + 18 + sway, y - hh * 0.7, x + 20, y); ctx.closePath(); ctx.fill();
      holes.push([x, y - hh * 0.4, 34, 1.8 * o.fire, ctx.getTransform()]); }
    // back arm
    limbP(holes, -40, -320 + cy, armB, L.bodyD);
    if (sit > 0.5) {
      legP(holes, -10, 40, [150, 30], [130, 215], 0);
      piece(() => P([[-85, -20], [85, -20], [190, 10], [185, 90], [-110, 90]]), L.red);
      stripe(() => P([[-105, 80], [180, 80], [180, 62], [-105, 62]]), L.gold, 10);
      rosette(holes, 40, 30, 16); holeRow(holes, [[-80, 60], [170, 60]], 26, 4);
      legP(holes, 30, 40, [180, 50], [170, 220], 1);
    } else {
    legP(holes, -10, 40, [-70 - ws, 250 - cy * 0.6], [-50 - ws * 1.4, 425 - (walk ? Math.max(0, -Math.sin(walk)) * 40 : 0)], 0);
    piece(() => P([[-85, -20 + cy], [85, -20 + cy], [125, 205 - cy * 0.3], [-125, 215 - cy * 0.3]]), L.red);
    stripe(() => P([[-120, 200 - cy * 0.3], [120, 192 - cy * 0.3], [118, 168 - cy * 0.3], [-118, 176 - cy * 0.3]]), L.gold, 10);
    for (let i = 0; i < 9; i++) { const x = -105 + i * 26; ctx.fillStyle = L.hole; ctx.beginPath(); ctx.moveTo(x, 186 - cy * 0.3); ctx.lineTo(x + 9, 170 - cy * 0.3); ctx.lineTo(x + 18, 186 - cy * 0.3); ctx.fill(); }
    holeRow(holes, [[-80, 20 + cy], [-100, 150]], 26, 4); rosette(holes, 20, 80, 16);
    legP(holes, 30, 40, [100 - crouch * 30 + ws, 240 - cy * 0.6], [80 + ws * 1.4, 425 - (walk ? Math.max(0, Math.sin(walk)) * 40 : 0)], 1);
    }
    // torso
    piece(() => P([[-75, -15 + cy], [-95, -200 + cy], [-60, -335 + cy], [-5, -365 + cy], [85, -310 + cy], [95, -230 + cy], [62, -120 + cy], [75, -15 + cy]]), L.body);
    piece(() => P([[-80, -30 + cy], [80, -30 + cy], [80, 0 + cy], [-80, 0 + cy]]), L.gold, 5);
    holeRow(holes, [[-70, -15 + cy], [70, -15 + cy]], 20, 4);
    // janeu + necklace as holes
    holeRow(holes, [[-50, -330 + cy], [10, -200 + cy], [60, -60 + cy]], 24, 4.5);
    holeRow(holes, [[-20, -350 + cy], [30, -300 + cy], [80, -300 + cy]], 18, 4);
    rosette(holes, 30, -240 + cy, 18);
    // head (bow = head drops forward, pivot at the neck)
    ctx.save(); ctx.translate(0, -360 + cy); ctx.rotate(bow * 0.55); ctx.translate(0, 360 - cy); headP(holes, 15, -455 + cy, jaw, eye); ctx.restore();
    // front arm + gada
    limbP(holes, 25, -320 + cy, armF, L.body, gada, gadaUp);
    absHoles(holes, base);
  };
}
function legP(holes, hx, hy, knee, foot, front) {
  ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  const tr = () => { ctx.beginPath(); ctx.moveTo(hx, hy); ctx.lineTo(knee[0], knee[1]); ctx.lineTo(foot[0], foot[1]); };
  tr(); ctx.strokeStyle = L.ink; ctx.lineWidth = 64; ctx.stroke(); tr(); ctx.strokeStyle = front ? L.body : L.bodyD; ctx.lineWidth = 52; ctx.stroke(); ctx.restore();
  piece(() => { ctx.beginPath(); ctx.ellipse(foot[0] + 34, foot[1] + 6, 52, 18, 0, 0, TAU); }, front ? L.body : L.bodyD, 5);
  stripe(() => { ctx.beginPath(); ctx.moveTo(foot[0] - 26, foot[1] - 30); ctx.lineTo(foot[0] + 26, foot[1] - 30); }, L.gold, 12);
  hole(holes, knee[0], knee[1], 7);
}
function limbP(holes, sx, sy, [a1, a2], col, front = false, gadaUp = 0) {
  const ex = sx + Math.cos(a1) * 165, ey = sy + Math.sin(a1) * 165, hx = ex + Math.cos(a1 + a2) * 150, hy = ey + Math.sin(a1 + a2) * 150;
  if (front) gadaP(holes, hx, hy, lerp(-0.15, -1.2, gadaUp));
  ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  const tr = () => { ctx.beginPath(); ctx.moveTo(sx, sy); ctx.lineTo(ex, ey); ctx.lineTo(hx, hy); };
  tr(); ctx.strokeStyle = L.ink; ctx.lineWidth = 58; ctx.stroke(); tr(); ctx.strokeStyle = col; ctx.lineWidth = 46; ctx.stroke(); ctx.restore();
  piece(() => { ctx.beginPath(); ctx.arc(hx, hy, 30, 0, TAU); }, L.face, 5);
  stripe(() => { ctx.beginPath(); ctx.moveTo(lerp(sx, ex, 0.45) - 22, lerp(sy, ey, 0.45)); ctx.lineTo(lerp(sx, ex, 0.45) + 22, lerp(sy, ey, 0.45)); }, L.gold, 14);
  hole(holes, ex, ey, 7); hole(holes, sx, sy, 6);
  return [hx, hy];
}
function gadaP(holes, x, y, ang) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(ang);
  piece(() => { ctx.beginPath(); ctx.roundRect(-11, -330, 22, 380, 10); }, L.gold, 5);
  piece(() => { ctx.beginPath(); ctx.ellipse(0, -420, 78, 96, 0, 0, TAU); }, L.gold, 6);
  // lattice of holes on the mace head
  for (let r = -2; r <= 2; r++) for (let c = -2; c <= 2; c++) { if (r * r + c * c > 6) continue; hole(holes, c * 26, -420 + r * 32, 7); }
  piece(() => P([[-18, -510], [0, -566], [18, -510]]), L.gold, 5);
  ctx.restore();
}
function headP(holes, x, y, jaw, eye) {
  ctx.save(); ctx.translate(x, y);
  // back flare of the crown (kirita fan)
  piece(() => { ctx.beginPath(); ctx.moveTo(-40, -60); ctx.bezierCurveTo(-160, -120, -190, -10, -120, 30); ctx.bezierCurveTo(-90, -10, -70, -30, -40, -20); ctx.closePath(); }, L.green);
  holeRow(holes, [[-60, -55], [-130, -70], [-160, -20]], 22, 5);
  // ear
  piece(() => { ctx.beginPath(); ctx.arc(-38, 8, 30, 0, TAU); }, L.bodyD);
  hole(holes, -38, 8, 9);
  // skull
  piece(() => { ctx.beginPath(); ctx.arc(10, -10, 82, 0, TAU); }, L.body);
  // muzzle + jaw (the "hanu")
  piece(() => { ctx.beginPath(); ctx.moveTo(40, -40); ctx.bezierCurveTo(120, -60, 170, -20, 160, 20); ctx.bezierCurveTo(150, 45, 110, 50, 80, 45); ctx.bezierCurveTo(60, 40, 40, 20, 40, -40); }, L.face);
  piece(() => { ctx.beginPath(); ctx.moveTo(52, 30); ctx.bezierCurveTo(90, 52 + 22 * jaw, 150, 60 + 26 * jaw, 150, 34 + 14 * jaw); ctx.bezierCurveTo(130, 92 + 20 * jaw, 70, 96 + 20 * jaw, 46, 60); ctx.closePath(); }, L.jaw);
  if (jaw > 0.1) { ctx.fillStyle = L.ink; ctx.beginPath(); ctx.moveTo(80, 40); ctx.quadraticCurveTo(120, 52 + 20 * jaw, 150, 34 + 10 * jaw); ctx.lineTo(150, 30); ctx.quadraticCurveTo(115, 40, 80, 36); ctx.fill(); }
  ctx.strokeStyle = L.ink; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(78, 42); ctx.quadraticCurveTo(110, 48, 146, 34); ctx.stroke();
  ctx.fillStyle = L.ink; ctx.beginPath(); ctx.ellipse(152, -6, 10, 7, 0.3, 0, TAU); ctx.fill();
  // eye = an almond-shaped punched hole (the lamp shines through it)
  ctx.fillStyle = L.ink; ctx.beginPath(); ctx.ellipse(58, -38, 30, 17 * Math.max(0.15, eye), -0.15, 0, TAU); ctx.fill();
  ctx.fillStyle = L.hole; ctx.beginPath(); ctx.ellipse(58, -38, 22, 11 * Math.max(0.05, eye), -0.15, 0, TAU); ctx.fill();
  holes.push([58, -38, 14, 2.2 * eye, ctx.getTransform()]);
  ctx.strokeStyle = L.ink; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(28, -62); ctx.quadraticCurveTo(60, -78, 92, -62); ctx.stroke();
  // tilak
  ctx.fillStyle = '#D72A1E'; ctx.beginPath(); ctx.moveTo(28, -92); ctx.lineTo(40, -92); ctx.lineTo(36, -62); ctx.closePath(); ctx.fill();
  // crown: band + leaning spire, full of cut-work
  piece(() => P([[-62, -70], [88, -86], [94, -118], [-58, -104]]), L.gold);
  holeRow(holes, [[-50, -88], [84, -102]], 18, 4.5);
  piece(() => P([[-50, -104], [86, -118], [60, -200], [30, -290], [8, -330], [-8, -290], [-26, -200]]), L.gold);
  stripe(() => P([[-30, -160], [68, -170], [62, -190], [-26, -178]]), L.red, 6);
  rosette(holes, 20, -230, 14); rosette(holes, 18, -150, 12); hole(holes, 8, -300, 6);
  piece(() => { ctx.beginPath(); ctx.arc(8, -340, 14, 0, TAU); }, L.red, 5);
  ctx.restore();
}

// ---------- scenery puppets ----------
export function waves(off2 = 0, col = '#2B5E8A') {
  return (holes) => { ctx.beginPath(); ctx.moveTo(-700, 0); for (let x = -700; x <= 700; x += 70) { ctx.quadraticCurveTo(x + 35, -60, x + 70, 0); } ctx.lineTo(700, 200); ctx.lineTo(-700, 200); ctx.closePath();
    ctx.fillStyle = col; ctx.fill(); ctx.strokeStyle = L.ink; ctx.lineWidth = 6; ctx.stroke();
    for (let x = -665; x <= 665; x += 70) { hole(holes, x + off2, 40, 6); hole(holes, x + 35 + off2, 90, 4); } };
}
export function moonP() { return (holes) => { piece(() => { ctx.beginPath(); ctx.arc(0, 0, 110, 0, TAU); }, '#F7E3A6'); for (let k = 0; k < 16; k++) { const a = k * TAU / 16; hole(holes, Math.cos(a) * 82, Math.sin(a) * 82, 7); } rosette(holes, 0, 0, 36); }; }
export function lankaP() {
  return (holes) => { piece(() => P([[-220, 0], [-200, -80], [-150, -80], [-140, -160], [-110, -160], [-100, -230], [-80, -290], [-60, -230], [-50, -160], [-10, -160], [0, -250], [20, -330], [40, -250], [50, -160], [100, -160], [110, -110], [170, -110], [180, -60], [220, 0]]), '#3A2A55');
    [[-120, -120], [-80, -200], [20, -280], [20, -200], [70, -120], [140, -80], [-170, -40], [-40, -60], [100, -40]].forEach(([x, y]) => { ctx.fillStyle = L.hole; ctx.fillRect(x - 6, y - 10, 12, 18); holes.push([x, y, 9, 1.4]); }); };
}
export function rockP() { return (holes) => { piece(() => P([[-260, 120], [-230, 10], [-150, -30], [-40, -40], [80, -20], [200, 20], [260, 120]]), '#5A3A2A'); holeRow(holes, [[-200, 40], [180, 50]], 40, 4); }; }
export { P, piece, hole, holeRow, rosette, stripe, absHoles, legP, limbP, gadaP, headP };
