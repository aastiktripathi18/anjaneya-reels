// Hanuman puppet rig — flat-vector character with outlines + cel shading, drawn from parts.
// Local coords: origin = ground centre between the feet; up is -y. Standing height ≈ 1400 (crown tip).
import { ctx, clamp, lerp, TAU } from './core/lib.js';

export const C = {
  line: '#2A1206', fur: '#E0782C', furD: '#B45318', furL: '#F49A45', muzzle: '#F7D9A8', muzzleD: '#E3B97E',
  gold: '#F2BE3C', goldD: '#B7811A', goldL: '#FFE58A', red: '#B3231C', redD: '#7E1410', sindoor: '#D7261E',
  cloth: '#F08A1C', clothD: '#C2620C', white: '#FBF3E2', gem: '#C81E3A', gemB: '#2F6FD6',
};
const LW = 7;

// fill a path with outline + simple cel shading (light from upper-left)
function solid(path, fill, { shade = 0.22, light = 0.18, line = true, lw = LW, dir = 1 } = {}) {
  ctx.save();
  path(); ctx.fillStyle = fill; ctx.fill();
  if (shade || light) {
    ctx.clip();
    const b = ctx.getTransform ? null : null;
    const g = ctx.createLinearGradient(-200 * dir, -260, 220 * dir, 260);
    g.addColorStop(0, `rgba(255,240,210,${light})`); g.addColorStop(0.45, 'rgba(255,255,255,0)'); g.addColorStop(1, `rgba(60,10,0,${shade})`);
    ctx.fillStyle = g; ctx.fillRect(-2000, -3000, 4000, 6000);
  }
  ctx.restore();
  if (line) { ctx.save(); path(); ctx.lineWidth = lw; ctx.strokeStyle = C.line; ctx.lineJoin = 'round'; ctx.stroke(); ctx.restore(); }
}
const ell = (x, y, rx, ry, r = 0) => () => { ctx.beginPath(); ctx.ellipse(x, y, rx, ry, r, 0, TAU); };
// limb: a thick rounded stroke with outline
function limb(pts, w, color, { band = null } = {}) {
  const trace = () => { ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]); };
  ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  trace(); ctx.strokeStyle = C.line; ctx.lineWidth = w + LW * 2; ctx.stroke();
  trace(); ctx.strokeStyle = color; ctx.lineWidth = w; ctx.stroke();
  trace(); ctx.strokeStyle = 'rgba(255,235,200,0.22)'; ctx.lineWidth = w * 0.28; ctx.translate(-w * 0.18, -w * 0.12); ctx.stroke();
  ctx.restore();
  if (band) { const [i, f] = band; const a = pts[i], b = pts[i + 1], x = lerp(a[0], b[0], f), y = lerp(a[1], b[1], f), ang = Math.atan2(b[1] - a[1], b[0] - a[0]);
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); solid(() => { ctx.beginPath(); ctx.roundRect(-16, -w / 2 - 6, 32, w + 12, 8); }, C.gold, { shade: 0.3, light: 0.3, lw: 5 });
    ctx.fillStyle = C.gem; ctx.beginPath(); ctx.arc(0, 0, 7, 0, TAU); ctx.fill(); ctx.restore(); }
}
const fk = (x, y, l1, a1, l2, a2) => { const ex = x + Math.cos(a1) * l1, ey = y + Math.sin(a1) * l1; return [[x, y], [ex, ey], [ex + Math.cos(a1 + a2) * l2, ey + Math.sin(a1 + a2) * l2]]; };

// ---------------------------------------------------------------- HEAD
// o: { open 0..1, glow 0..1, look [x,y], brow -1..1 (1 = fierce), mouth 0..1 (open), smile 0..1, wind t }
export function head(o = {}) {
  const { open = 1, glow = 0, look = [0, 0], brow = 0, mouth = 0, smile = 0.4, t = 0 } = o;
  // earrings (kundal) behind ears
  [-1, 1].forEach((s) => { solid(ell(s * 160, 60, 20, 34), C.gold, { lw: 5 }); });
  // ears
  [-1, 1].forEach((s) => { solid(ell(s * 150, -20, 52, 56, s * 0.3), C.fur); solid(ell(s * 152, -16, 30, 34, s * 0.3), C.muzzleD, { line: false, shade: 0.1 }); });
  // cheek fur tufts
  [-1, 1].forEach((k) => solid(() => { ctx.beginPath(); ctx.moveTo(k * 120, -10); ctx.lineTo(k * 178, 30); ctx.lineTo(k * 150, 44); ctx.lineTo(k * 182, 76); ctx.lineTo(k * 142, 84); ctx.lineTo(k * 158, 116); ctx.lineTo(k * 100, 110); ctx.closePath(); }, C.furL, { shade: 0.25, dir: k }));
  // skull
  solid(() => { ctx.beginPath(); ctx.moveTo(-140, 10); ctx.bezierCurveTo(-150, -150, 150, -150, 140, 10); ctx.bezierCurveTo(150, 90, -150, 90, -140, 10); }, C.fur, { shade: 0.28 });
  // eye mask (cream, heart-ish)
  solid(() => { ctx.beginPath(); ctx.moveTo(0, 20); ctx.bezierCurveTo(-40, -70, -125, -70, -118, -10); ctx.bezierCurveTo(-112, 40, -50, 45, 0, 25); ctx.bezierCurveTo(50, 45, 112, 40, 118, -10); ctx.bezierCurveTo(125, -70, 40, -70, 0, 20); }, C.muzzle, { line: false, shade: 0.1, light: 0.1 });
  // jaw / muzzle (the "hanu")
  solid(() => { ctx.beginPath(); ctx.moveTo(-108, 30); ctx.bezierCurveTo(-125, 120, -70, 175, 0, 178); ctx.bezierCurveTo(70, 175, 125, 120, 108, 30); ctx.bezierCurveTo(70, 55, -70, 55, -108, 30); }, C.muzzle, { shade: 0.2 });
  // mouth
  if (mouth > 0.05) {
    solid(() => { ctx.beginPath(); ctx.moveTo(-52, 108); ctx.quadraticCurveTo(0, 112 + 70 * mouth, 52, 108); ctx.quadraticCurveTo(0, 100, -52, 108); }, '#5A120C', { shade: 0, light: 0, lw: 5 });
    ctx.fillStyle = C.white; ctx.beginPath(); ctx.moveTo(-40, 107); ctx.quadraticCurveTo(0, 116, 40, 107); ctx.lineTo(38, 114); ctx.quadraticCurveTo(0, 122, -38, 114); ctx.fill();
  } else {
    ctx.save(); ctx.strokeStyle = C.line; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(-50, 108); ctx.quadraticCurveTo(0, 108 + 26 * smile, 50, 108); ctx.stroke(); ctx.restore();
  }
  // nose
  solid(ell(0, 55, 24, 13), '#4A1A0A', { lw: 4, shade: 0.1, light: 0.25 });
  // eyes
  [-1, 1].forEach((s) => {
    const ex = s * 54, ey = -12, h = 36 * clamp(open);
    if (glow > 0.01) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(ex, ey, 20, ex, ey, 62 + 26 * glow); g.addColorStop(0, `rgba(255,210,110,${0.38 * glow})`); g.addColorStop(1, 'rgba(255,150,30,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(ex, ey, 92, 0, TAU); ctx.fill(); ctx.restore(); }
    if (h > 2) {
      solid(ell(ex, ey, 34, h), C.white, { shade: 0.08, light: 0, lw: 5 });
      ctx.save(); ctx.beginPath(); ctx.ellipse(ex, ey, 34, h, 0, 0, TAU); ctx.clip();
      const ix = ex + look[0] * 12, iy = ey + look[1] * 10;
      if (glow > 0.01) { const g = ctx.createRadialGradient(ix, iy, 0, ix, iy, 34); g.addColorStop(0, '#FFFBEA'); g.addColorStop(0.4, '#FFD65B'); g.addColorStop(1, `rgba(230,140,20,${0.4 + 0.6 * glow})`); ctx.fillStyle = g; ctx.fillRect(ex - 40, ey - 40, 80, 80);
        ctx.fillStyle = `rgba(74,26,10,${1 - glow})`; ctx.beginPath(); ctx.arc(ix, iy, 19, 0, TAU); ctx.fill(); }
      else { ctx.fillStyle = '#5B2A0E'; ctx.beginPath(); ctx.arc(ix, iy, 20, 0, TAU); ctx.fill(); ctx.fillStyle = '#140600'; ctx.beginPath(); ctx.arc(ix, iy, 10, 0, TAU); ctx.fill(); }
      ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(ix + 7, iy - 9, 6, 0, TAU); ctx.fill();
      ctx.restore();
      if (glow > 0.01) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g2 = ctx.createRadialGradient(ix, iy, 4, ix, iy, 46); g2.addColorStop(0, `rgba(255,240,180,${0.8 * glow})`); g2.addColorStop(1, 'rgba(255,170,40,0)'); ctx.fillStyle = g2; ctx.beginPath(); ctx.arc(ix, iy, 46, 0, TAU); ctx.fill(); ctx.restore(); }
    }
    // upper lid line
    ctx.save(); ctx.strokeStyle = C.line; ctx.lineWidth = 7; ctx.lineCap = 'round'; ctx.beginPath();
    if (h > 2) ctx.ellipse(ex, ey, 36, h + 2, 0, Math.PI * 1.05, Math.PI * 1.95); else { ctx.moveTo(ex - 32, ey); ctx.quadraticCurveTo(ex, ey + 14, ex + 32, ey); }
    ctx.stroke(); ctx.restore();
    // brow
    ctx.save(); ctx.strokeStyle = '#3A1606'; ctx.lineWidth = 15; ctx.lineCap = 'round';
    const bi = ey - 52 + 14 * brow, bo = ey - 62 - 6 * brow;
    ctx.beginPath(); ctx.moveTo(s * 20, bi); ctx.quadraticCurveTo(s * 50, ey - 70 + 4 * brow, s * 88, bo); ctx.stroke(); ctx.restore();
  });
  // sindoor tilak
  solid(() => { ctx.beginPath(); ctx.moveTo(-12, -112); ctx.lineTo(12, -112); ctx.lineTo(6, -64); ctx.quadraticCurveTo(0, -56, -6, -64); ctx.closePath(); }, C.sindoor, { lw: 3, shade: 0.1 });
  // crown (mukut)
  crown(t);
}
function crown(t) {
  ctx.save(); ctx.translate(0, -118);
  // side pendants
  [-1, 1].forEach((k) => { solid(ell(k * 118, 18, 10, 14), C.gold, { lw: 4 }); solid(ell(k * 118, 40, 7, 9), C.gem, { lw: 3, light: 0.5 }); });
  const tier = (y, w1, w2, h) => solid(() => { ctx.beginPath(); ctx.moveTo(-w1, y); ctx.quadraticCurveTo(-w1 + 6, y - h * 0.6, -w2, y - h); ctx.lineTo(w2, y - h); ctx.quadraticCurveTo(w1 - 6, y - h * 0.6, w1, y); ctx.closePath(); }, C.gold, { shade: 0.35, light: 0.3, lw: 6 });
  tier(-46, 110, 86, 50); tier(-94, 84, 56, 42);
  // lotus dome + finial
  solid(() => { ctx.beginPath(); ctx.moveTo(-56, -134); ctx.bezierCurveTo(-60, -190, -20, -205, 0, -232); ctx.bezierCurveTo(20, -205, 60, -190, 56, -134); ctx.closePath(); }, C.gold, { shade: 0.35, light: 0.4, lw: 6 });
  [-1, 1].forEach((k) => { ctx.save(); ctx.strokeStyle = C.goldD; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(k * 30, -140); ctx.quadraticCurveTo(k * 26, -185, 0, -215); ctx.stroke(); ctx.restore(); });
  solid(ell(0, -246, 12, 16), C.goldL, { lw: 5 });
  [[0, -72, 15, C.gem], [-52, -72, 8, C.gemB], [52, -72, 8, C.gemB], [0, -114, 11, C.gem], [0, -170, 10, C.gemB]].forEach(([x, y, r, c]) => solid(ell(x, y, r, r), c, { lw: 4, light: 0.5 }));
  // band
  solid(() => { ctx.beginPath(); ctx.roundRect(-126, -50, 252, 54, 16); }, C.gold, { shade: 0.35, light: 0.3, lw: 6 });
  for (let i = -4; i <= 4; i++) { ctx.fillStyle = i % 2 ? C.goldL : C.goldD; ctx.beginPath(); ctx.arc(i * 26, -23, 7, 0, TAU); ctx.fill(); }
  solid(ell(0, -23, 18, 18), C.gem, { lw: 4, light: 0.5 });
  ctx.restore();
}

// ---------------------------------------------------------------- BODY
// p: { pose:'stand'|'sit'|'crouch', head:{...}, tilt (rad), bow 0..1, armL/armR: [shoulder, elbow] (rad), fistL/R, tail t, wind 0..1, breath, gada bool }
export function hanuman(p = {}) {
  const { pose = 'stand', tilt = 0, bow = 0, t = 0, wind = 0.3, breath = 0, gada = true } = p;
  const sit = pose === 'sit', crouch = pose === 'crouch';
  const hipY = sit ? -170 : crouch ? -380 : -560, shY = hipY - 330 + breath * 6, neckY = shY - 30;
  // ---- tail (behind)
  tail(sit ? 150 : 110, hipY - 40, t, sit ? 0.7 : 1);
  // ---- scarf back panel
  scarf(shY, t, wind, true);
  // ---- legs
  if (sit) {
    solid(() => { ctx.beginPath(); ctx.moveTo(-320, -40); ctx.bezierCurveTo(-330, -190, -140, -210, 0, -190); ctx.bezierCurveTo(140, -210, 330, -190, 320, -40); ctx.bezierCurveTo(200, 10, -200, 10, -320, -40); }, C.red, { shade: 0.35 });
    goldBorder(() => { ctx.beginPath(); ctx.moveTo(-318, -46); ctx.bezierCurveTo(-200, 2, 200, 2, 318, -46); }, 14);
    [-1, 1].forEach((s) => solid(ell(s * 200, -40, 70, 34, s * 0.25), C.fur));
  } else {
    const kneeY = crouch ? hipY + 170 : hipY + 300, spread = crouch ? 230 : 120;
    [-1, 1].forEach((s) => { limb([[s * 70, hipY + 120], [s * spread, kneeY], [s * (spread - 20), -40]], 104, C.fur);
      solid(() => { ctx.beginPath(); ctx.roundRect(s * (spread - 20) - 18 - 30, -50, 96 * 1, 30, 10); }, C.gold, { lw: 5, shade: 0.3 });
      solid(ell(s * (spread - 20) + s * 20, -12, 68, 28), C.fur); });
    // dhoti
    const dy = crouch ? hipY + 200 : hipY + 290;
    solid(() => { ctx.beginPath(); ctx.moveTo(-135, hipY - 10); ctx.lineTo(135, hipY - 10); ctx.lineTo(170 + (crouch ? 80 : 0), dy); ctx.quadraticCurveTo(0, dy + 40, -170 - (crouch ? 80 : 0), dy); ctx.closePath(); }, C.red, { shade: 0.4 });
    goldBorder(() => { ctx.beginPath(); ctx.moveTo(-168 - (crouch ? 80 : 0), dy - 6); ctx.quadraticCurveTo(0, dy + 32, 168 + (crouch ? 80 : 0), dy - 6); }, 14);
    // front pleats
    ctx.save(); ctx.strokeStyle = 'rgba(60,5,0,0.5)'; ctx.lineWidth = 5; for (let k = -1; k <= 1; k++) { ctx.beginPath(); ctx.moveTo(k * 22, hipY + 20); ctx.lineTo(k * 30 + Math.sin(t * 3 + k) * 4 * wind, dy + 20); ctx.stroke(); } ctx.restore();
  }
  // ---- torso
  ctx.save(); ctx.translate(0, hipY); ctx.rotate(tilt * 0.4); ctx.translate(0, -hipY);
  solid(() => { ctx.beginPath(); ctx.moveTo(-180, shY + 10); ctx.bezierCurveTo(-200, shY + 140, -130, hipY - 80, -112, hipY); ctx.lineTo(112, hipY); ctx.bezierCurveTo(130, hipY - 80, 200, shY + 140, 180, shY + 10); ctx.bezierCurveTo(100, shY - 30, -100, shY - 30, -180, shY + 10); }, C.fur, { shade: 0.32 });
  // chest muscle lines
  ctx.save(); ctx.strokeStyle = 'rgba(110,40,8,0.55)'; ctx.lineWidth = 6; ctx.lineCap = 'round';
  [-1, 1].forEach((s) => { ctx.beginPath(); ctx.moveTo(s * 18, shY + 60); ctx.quadraticCurveTo(s * 90, shY + 150, s * 150, shY + 90); ctx.stroke(); });
  ctx.beginPath(); ctx.moveTo(0, shY + 150); ctx.lineTo(0, hipY - 40); ctx.stroke();
  for (let k = 0; k < 2; k++) { ctx.beginPath(); ctx.moveTo(-40, shY + 200 + k * 55); ctx.lineTo(40, shY + 200 + k * 55); ctx.stroke(); }
  ctx.restore();
  // belt
  solid(() => { ctx.beginPath(); ctx.roundRect(-122, hipY - 34, 244, 44, 12); }, C.gold, { shade: 0.35, light: 0.3, lw: 6 });
  solid(ell(0, hipY - 12, 22, 22), C.gem, { lw: 4, light: 0.5 });
  // janeu (sacred thread)
  ctx.save(); ctx.strokeStyle = C.white; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(-120, shY + 4); ctx.quadraticCurveTo(-10, shY + 170, 104, hipY - 40); ctx.stroke(); ctx.restore();
  // necklace
  ctx.save(); for (let i = 0; i <= 12; i++) { const a = Math.PI * (0.15 + 0.7 * i / 12); const x = Math.cos(a) * 120, y = shY + 10 + Math.sin(a) * 90; solid(ell(x, y, 11, 11), i === 6 ? C.gem : C.gold, { lw: 3, light: 0.4 }); } ctx.restore();
  // scarf front
  scarf(shY, t, wind, false);
  // ---- arms
  const [aL1, aL2] = p.armL || (sit ? [1.9, -0.6] : [1.75, -0.25]);
  const [aR1, aR2] = p.armR || (sit ? [1.25, 0.6] : [1.35, 0.3]);
  const L = fk(-185, shY + 30, 210, aL1, 200, aL2), R = fk(185, shY + 30, 210, aR1, 200, aR2);
  
  [-1, 1].forEach((k) => solid(ell(k * 178, shY + 46, 62, 70), C.fur, { shade: 0.3, dir: k }));
  limb(L, 92, C.fur, { band: [0, 0.45] }); limb(R, 92, C.fur, { band: [0, 0.45] });
  [L[2], R[2]].forEach(([x, y], k) => { solid(() => { ctx.beginPath(); ctx.roundRect(x - 26, y - 64, 52, 24, 8); }, C.gold, { lw: 5, shade: 0.3 }); solid(ell(x, y - 6, 44, 46), C.furL, { shade: 0.3 }); ctx.save(); ctx.strokeStyle = 'rgba(80,25,5,0.7)'; ctx.lineWidth = 4; for (let j = -1; j <= 1; j++) { ctx.beginPath(); ctx.moveTo(x - 22, y + j * 14); ctx.lineTo(x + 20, y + j * 14); ctx.stroke(); } ctx.restore(); });
  if (gada && !sit) gadaAt(R[2][0], R[2][1], p.gadaAng ?? 0.28, t);
  // ---- neck + head
  solid(() => { ctx.beginPath(); ctx.roundRect(-55, neckY - 60, 110, 80, 30); }, C.fur, { line: false, shade: 0.4 });
  ctx.save(); ctx.translate(0, neckY - 150 + bow * 60); ctx.rotate(tilt + bow * 0.05); ctx.scale(1.08, 1.08 - bow * 0.04);
  head({ ...(p.head || {}), t });
  ctx.restore();
  ctx.restore();
}
function goldBorder(path, w) { ctx.save(); path(); ctx.strokeStyle = C.line; ctx.lineWidth = w + 6; ctx.stroke(); path(); ctx.strokeStyle = C.gold; ctx.lineWidth = w; ctx.stroke(); ctx.restore(); }
function scarf(shY, t, wind, back) {
  ctx.save();
  if (back) { // flowing ends behind shoulders
    [-1, 1].forEach((s) => { const w = Math.sin(t * 3.2 + s) * 40 * wind;
      solid(() => { ctx.beginPath(); ctx.moveTo(s * 170, shY + 10); ctx.bezierCurveTo(s * (300 + w), shY + 60, s * (330 + w * 1.5), shY + 220, s * (380 + w * 2.2), shY + 330 - 80 * wind); ctx.lineTo(s * (320 + w * 2), shY + 340 - 70 * wind); ctx.bezierCurveTo(s * (270 + w), shY + 220, s * 230, shY + 90, s * 150, shY + 40); ctx.closePath(); }, C.cloth, { shade: 0.35, dir: s }); });
  } else { // drape across shoulders
    solid(() => { ctx.beginPath(); ctx.moveTo(-190, shY + 5); ctx.quadraticCurveTo(0, shY + 70, 190, shY + 5); ctx.lineTo(176, shY + 46); ctx.quadraticCurveTo(0, shY + 110, -176, shY + 46); ctx.closePath(); }, C.cloth, { shade: 0.3 });
  }
  ctx.restore();
}
function tail(x, y, t, k) {
  const sw = Math.sin(t * 1.8) * 30, sw2 = Math.sin(t * 1.8 + 1.2) * 40;
  const pts = [[x, y], [x + 190 * k, y - 60 + sw * 0.3], [x + 260 * k + sw * 0.4, y - 330], [x + 200 * k + sw2 * 0.5, y - 560 * k], [x + 90 * k + sw2, y - 600 * k], [x + 70 * k + sw2 * 0.8, y - 520 * k]];
  const trace = () => { ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); ctx.bezierCurveTo(pts[1][0], pts[1][1], pts[2][0] + 20, pts[2][1] + 120, pts[2][0], pts[2][1]); ctx.bezierCurveTo(pts[2][0] - 10, pts[2][1] - 140, pts[3][0] + 40, pts[3][1] + 40, pts[3][0], pts[3][1]); ctx.bezierCurveTo(pts[3][0] - 30, pts[3][1] - 40, pts[4][0], pts[4][1], pts[5][0], pts[5][1]); };
  ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  trace(); ctx.strokeStyle = C.line; ctx.lineWidth = 34 + 14; ctx.stroke();
  trace(); ctx.strokeStyle = C.fur; ctx.lineWidth = 34; ctx.stroke();
  trace(); ctx.strokeStyle = 'rgba(255,230,190,0.25)'; ctx.lineWidth = 10; ctx.stroke();
  ctx.restore();
  solid(ell(pts[5][0], pts[5][1], 26, 30), C.furL);
}
function gadaAt(x, y, ang, t) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(ang);
  solid(() => { ctx.beginPath(); ctx.roundRect(-14, -430, 28, 520, 12); }, C.goldD, { lw: 6, shade: 0.3, light: 0.3 });
  for (let k = 0; k < 3; k++) solid(() => { ctx.beginPath(); ctx.roundRect(-22, -40 - k * 120, 44, 22, 8); }, C.gold, { lw: 5 });
  solid(ell(0, -540, 120, 140), C.gold, { shade: 0.45, light: 0.45, lw: 7 });
  ctx.save(); ctx.beginPath(); ctx.ellipse(0, -540, 120, 140, 0, 0, TAU); ctx.clip(); ctx.strokeStyle = C.goldD; ctx.lineWidth = 6;
  for (let k = -2; k <= 2; k++) { ctx.beginPath(); ctx.ellipse(0, -540, Math.abs(k) * 48 + 6, 140, 0, 0, TAU); ctx.stroke(); }
  ctx.beginPath(); ctx.moveTo(-120, -540); ctx.lineTo(120, -540); ctx.stroke(); ctx.restore();
  solid(() => { ctx.beginPath(); ctx.moveTo(-24, -670); ctx.lineTo(0, -740); ctx.lineTo(24, -670); ctx.closePath(); }, C.goldL, { lw: 5 });
  ctx.restore();
}
