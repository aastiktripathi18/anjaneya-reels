// Anjaneya brand kit: the app's own palette, fonts, screens and paintings.
import { ctx, W, H, clamp, lerp, seg, eo, eob, eio, TAU, rnd } from './lib.js';

export const B = {
  sindoor: '#9C3F00', saffron: '#C05410', ember: '#7A2E00', deep: '#341000', night: '#1C0D06',
  gold: '#E9C349', goldLight: '#FED65B', goldPale: '#FFE088', cream: '#FCF9F4', peach: '#FFDBCB',
  red: '#B3261E', ink: '#2A0E00', white: '#FFFFFF',
};

export const IMG = {};
const FILES = {
  d1: 'darshan-01.jpg', d2: 'darshan-02.jpg', d3: 'darshan-03.jpg', d4: 'darshan-04.jpg', d5: 'darshan-05.jpg',
  dawn: 'dawn.jpg', night: 'night.jpg', chalisa: 'chalisa.jpg', maruti: 'maruti.jpg',
  sundarBanner: 'banner-sundarkand.jpg', sundarCover: 'cover-sundarkand.jpg',
  r1: 'ramayan-1-bal-c08.jpg', r4: 'ramayan-4-kishkindha-c03.jpg', r5: 'ramayan-5-sundar-c07.jpg',
  icon: 'icon.png', om: 'icon_fg.png',
  home: 'scr-home.png', player: 'scr-player.png', gita: 'scr-gita.png', ramayan: 'scr-ramayan.png',
  voice: 'scr-voice.png', iosHome: 'ios-home.png', surya: 'katha-surya.jpg', sage: 'art-sage.png', burden: 'art-burden.png', release: 'art-release.png', iosPlayer: 'ios-player.png', iosGita: 'ios-gita.png', dhyana: 'scr-dhyana.png', japa: 'scr-japalive.png', plan: 'scr-plan.png',
};
export async function loadImages() {
  await Promise.all(Object.entries(FILES).map(([k, f]) => new Promise((res, rej) => {
    const im = new Image(); im.onload = () => { IMG[k] = im; res(); }; im.onerror = () => rej(new Error('missing img/' + f)); im.src = 'img/' + f;
  })));
}

// ---------- backgrounds ----------
/** warm saffron radial background with a slowly turning Om watermark and soft light rays */
export function saffronBg(t, { dark = 0, om = true, rays = true, cy = 760 } = {}) {
  const g = ctx.createRadialGradient(540, cy, 60, 540, cy, 1500);
  g.addColorStop(0, mix('#E0782A', '#5A2408', dark)); g.addColorStop(0.45, mix(B.saffron, '#3A1505', dark));
  g.addColorStop(1, mix(B.ember, B.night, dark));
  ctx.fillStyle = g; ctx.fillRect(-300, -300, W + 600, H + 600);
  if (rays) {
    ctx.save(); ctx.translate(540, cy); ctx.rotate(t * 0.05); ctx.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 14; i++) {
      ctx.rotate(TAU / 14); const gr = ctx.createLinearGradient(0, 0, 0, -1400);
      gr.addColorStop(0, 'rgba(255,214,140,0.10)'); gr.addColorStop(1, 'rgba(255,214,140,0)');
      ctx.fillStyle = gr; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-70, -1400); ctx.lineTo(70, -1400); ctx.closePath(); ctx.fill();
    }
    ctx.restore();
  }
  if (om) { ctx.save(); ctx.globalAlpha = 0.06; ctx.translate(860, 250); ctx.rotate(Math.sin(t * 0.3) * 0.05); ctx.drawImage(IMG.om, -260, -260, 520, 520); ctx.restore(); }
  // gentle drifting embers
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 26; i++) {
    const x = (rnd(i) * 1200 + Math.sin(t * 0.6 + i) * 30) % 1180 - 50, y = 1950 - ((rnd(i + 50) * 2000 + t * (40 + rnd(i + 9) * 50)) % 2100);
    const r = 2 + rnd(i + 3) * 4; ctx.fillStyle = `rgba(255,200,110,${0.18 + 0.2 * rnd(i + 7)})`; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  }
  ctx.restore();
}
function mix(a, b, k) {
  const p = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)); const A = p(a), Bc = p(b);
  return `rgb(${A.map((v, i) => Math.round(lerp(v, Bc[i], k))).join(',')})`;
}

/** cover-fit an image into the frame with a Ken Burns move: from/to = [cx, cy, zoom] in image fractions */
export function kenBurns(img, p, from, to, { x = 0, y = 0, w = W, h = H } = {}) {
  const e = eio(clamp(p)), cx = lerp(from[0], to[0], e), cy = lerp(from[1], to[1], e), z = lerp(from[2], to[2], e);
  const base = Math.max(w / img.width, h / img.height) * z, dw = img.width * base, dh = img.height * base;
  let dx = x + w / 2 - cx * dw, dy = y + h / 2 - cy * dh;
  dx = Math.min(x, Math.max(x + w - dw, dx)); dy = Math.min(y, Math.max(y + h - dh, dy));
  ctx.drawImage(img, dx, dy, dw, dh);
}
/** dark warm scrim from the top (so captions read) and bottom */
export function scrim(top = 0.55, bottom = 0.5) {
  let g = ctx.createLinearGradient(0, 0, 0, 760); g.addColorStop(0, `rgba(28,13,6,${top})`); g.addColorStop(1, 'rgba(28,13,6,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, 760);
  g = ctx.createLinearGradient(0, 1250, 0, H); g.addColorStop(0, 'rgba(28,13,6,0)'); g.addColorStop(1, `rgba(28,13,6,${bottom})`);
  ctx.fillStyle = g; ctx.fillRect(0, 1250, W, H - 1250);
}
export function vignette(a = 0.5) {
  const g = ctx.createRadialGradient(540, 960, 500, 540, 960, 1300); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(20,8,2,${a})`);
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}

// ---------- the phone ----------
// Screens are 760 × 1258 (the top of the real app screen). A phone is placed by its centre x, the screen's top y and a scale.
// sx/sy: a point on the screen (screen pixels) → frame position.
export const SCR = { w: 760, h: 1258 };
export const ph = (P, sx, sy) => [P.cx + (sx - 380) * P.s, P.top + sy * P.s];
const off = document.createElement('canvas'); off.width = 820; off.height = 1340; const oc = off.getContext('2d');
export function phone(img, P, { fadeFrom = 0.78, alpha = 1, rot = 0, fadeTop = null } = {}) {
  const bez = 20, r = 92;
  oc.setTransform(1, 0, 0, 1, 0, 0); oc.globalCompositeOperation = 'source-over'; oc.clearRect(0, 0, off.width, off.height);
  oc.fillStyle = '#141110'; oc.beginPath(); oc.roundRect(10, 10, 800, 1400, r); oc.fill();
  oc.strokeStyle = 'rgba(255,220,180,0.22)'; oc.lineWidth = 3; oc.beginPath(); oc.roundRect(11.5, 11.5, 797, 1400, r); oc.stroke();
  oc.save(); oc.beginPath(); oc.roundRect(10 + bez, 10 + bez, 760, 1400, r - bez); oc.clip(); oc.drawImage(img, 10 + bez, 10 + bez); oc.restore();
  // fade the bottom of the phone away (the screen is cut there)
  oc.globalCompositeOperation = 'destination-in';
  const g = oc.createLinearGradient(0, 0, 0, off.height); g.addColorStop(0, '#000'); g.addColorStop(fadeFrom, '#000'); g.addColorStop(1, 'rgba(0,0,0,0)');
  oc.fillStyle = g; oc.fillRect(0, 0, off.width, off.height);
  if (fadeTop) { // fade the phone out above frame y fadeTop[1] (fully gone at fadeTop[0]) so the caption band stays clear
    const a = (fadeTop[0] - P.top) / P.s + 30, b = (fadeTop[1] - P.top) / P.s + 30;
    if (b > 0) { const g2 = oc.createLinearGradient(0, a, 0, b); g2.addColorStop(0, 'rgba(0,0,0,0)'); g2.addColorStop(1, '#000');
      oc.fillStyle = g2; oc.fillRect(0, 0, off.width, off.height); }
  }
  ctx.save(); ctx.globalAlpha = alpha; ctx.translate(P.cx, P.top); ctx.rotate(rot); ctx.scale(P.s, P.s);
  ctx.shadowColor = 'rgba(20,6,0,0.55)'; ctx.shadowBlur = 60; ctx.shadowOffsetY = 30;
  ctx.drawImage(off, -380 - bez - 10, -bez - 10); ctx.restore();
}
/** phone entering: rises from below with a little overshoot */
export const rise = (lt, dur = 0.55, dist = 900) => dist * (1 - eob(clamp(lt / dur)));

// ---------- highlights ----------
/** glowing gold outline drawn on (p 0→1) then breathing */
export function glowBox(x, y, w, h, r, p, t = 0) {
  if (p <= 0) return;
  ctx.save(); ctx.lineJoin = 'round';
  const per = 2 * (w + h); ctx.setLineDash([per * eo(clamp(p)), per]);
  const br = 0.75 + 0.25 * Math.sin(t * 5);
  ctx.shadowColor = 'rgba(255,210,90,0.9)'; ctx.shadowBlur = 30 * br; ctx.strokeStyle = B.goldLight; ctx.lineWidth = 9;
  ctx.beginPath(); ctx.roundRect(x, y, w, h, r); ctx.stroke();
  ctx.restore();
  if (p > 0.6) { ctx.save(); ctx.globalAlpha = 0.10 * clamp((p - 0.6) / 0.4); ctx.fillStyle = B.goldLight; ctx.beginPath(); ctx.roundRect(x, y, w, h, r); ctx.fill(); ctx.restore(); }
}
export function ripple(x, y, lt) {
  if (lt < 0 || lt > 0.9) return;
  for (let k = 0; k < 2; k++) {
    const q = clamp((lt - k * 0.15) / 0.7); if (q <= 0) continue;
    ctx.save(); ctx.globalAlpha = 0.8 * (1 - q); ctx.strokeStyle = B.white; ctx.lineWidth = 8;
    ctx.beginPath(); ctx.arc(x, y, 30 + 130 * eo(q), 0, TAU); ctx.stroke(); ctx.restore();
  }
  if (lt < 0.35) { ctx.save(); ctx.globalAlpha = 0.55 * (1 - lt / 0.35); ctx.fillStyle = B.white; ctx.beginPath(); ctx.arc(x, y, 46, 0, TAU); ctx.fill(); ctx.restore(); }
}
/** pill button / chip */
export function pill(text, x, y, { size = 44, bg = B.saffron, fg = B.white, padX = 44, h = 100, sc = 1, font = 'Jakarta', weight = 700, border = null } = {}) {
  ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc);
  ctx.font = `${weight} ${size}px ${font}`; const w = ctx.measureText(text).width + padX * 2;
  ctx.shadowColor = 'rgba(30,8,0,0.45)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 10;
  ctx.fillStyle = bg; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, h / 2); ctx.fill(); ctx.shadowColor = 'transparent';
  if (border) { ctx.strokeStyle = border; ctx.lineWidth = 4; ctx.stroke(); }
  ctx.fillStyle = fg; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(text, 0, 3);
  ctx.restore(); return w;
}
/** text helper */
export function txt(s, x, y, { size = 80, font = 'Literata', weight = 600, style = '', color = B.cream, align = 'center', alpha = 1, shadow = true, spacing = 0, stroke = null, sw = 0 } = {}) {
  ctx.save(); ctx.globalAlpha *= alpha; ctx.font = `${style} ${weight} ${size}px ${font}`.trim(); ctx.letterSpacing = spacing + 'px';
  ctx.textAlign = align; ctx.textBaseline = 'middle';
  if (shadow) { ctx.shadowColor = 'rgba(25,8,0,0.6)'; ctx.shadowBlur = 22; ctx.shadowOffsetY = 6; }
  if (stroke) { ctx.lineJoin = 'round'; ctx.lineWidth = sw; ctx.strokeStyle = stroke; ctx.strokeText(s, x, y); }
  ctx.fillStyle = color; ctx.fillText(s, x, y); ctx.restore();
}
/** appear: fade + rise + scale, from time a */
export const appear = (lt, a, d = 0.35) => eo(clamp((lt - a) / d));
export const popIn = (lt, a, d = 0.4) => (lt < a ? 0 : eob(clamp((lt - a) / d)));
export { seg };
