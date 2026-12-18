// "कृष्ण से चैट" — a reel that is a phone chat. Data: chat.json + data/lines.json + data/words.json (voice timings).
// OP API for tools/capture.mjs: ready, duration(), draw(t), frame(t,q), cues(), shots(), captions().
const cv = document.getElementById('cv'), ctx = cv.getContext('2d'), W = 1080, H = 1920;
const OP = (window.OP = { ready: false });
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const eo = (x) => 1 - Math.pow(1 - clamp(x), 3), eob = (x) => { x = clamp(x); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const rnd = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const F = (w, s) => `${w} ${s}px Mukta, MuktaL, sans-serif`;

const TOP = 236, BOTTOM = H - 196, PADX = 36, MAXW = 900, FS = 54, LH = 72;
let C, L, WD, DUR, MSG = [], CUES = [];

function wrap(words, font, maxw) {
  ctx.font = font; const sp = ctx.measureText(' ').width, rows = [[]]; let x = 0;
  words.forEach((w) => {
    const ww = ctx.measureText(w.t).width;
    if (x > 0 && x + ww > maxw) { rows.push([]); x = 0; }
    rows[rows.length - 1].push({ ...w, x, ww }); x += ww + sp;
  });
  return rows;
}

function build() {
  let y = TOP + 30;
  const add = (m) => { m.y = y; y += m.h + 26; MSG.push(m); };
  C.messages.forEach((spec) => {
    const line = L[spec.line], ws = WD.filter((w) => w.line === spec.line), toks = line.text.split(/\s+/);
    const words = toks.map((t, i) => ({ t, s: ws[i] ? ws[i].s : line.start, e: ws[i] ? ws[i].e : line.end, emph: (spec.emph || {})[t.replace(/[…।,"?]/g, '')] }));
    const m = { ...spec, words, start: line.start, end: line.end };
    if (spec.side === 'shloka') {
      m.font = `400 80px Tiro, NotoDeva, serif`; m.rows = wrap(words, m.font, 820); m.w = 940; m.h = 130 + m.rows.length * 108 + 40; m.appear = line.start - 0.25;
    } else if (spec.side === 'app') {
      m.w = 720; m.h = 640; m.appear = line.start - 0.1;
    } else {
      m.font = F(600, FS); m.rows = wrap(words, m.font, MAXW - 64);
      const wmax = Math.max(...m.rows.map((r) => (r.length ? r[r.length - 1].x + r[r.length - 1].ww : 0)));
      m.w = Math.max(220, wmax + 64); m.h = m.rows.length * LH + 54;
      m.appear = spec.side === 'me' ? line.end + 0.08 : line.start - 0.15;   // my messages are typed live, then sent
    }
    add(m);
  });
  // sound cues
  CUES.push({ t: 0.0, type: 'ping', gain: 0.9 });
  MSG.forEach((m) => {
    if (m.side === 'me') { m.words.forEach((w) => CUES.push({ t: w.s, type: 'tap', gain: 0.45 })); CUES.push({ t: m.appear, type: 'swipe', gain: 0.8 }); }
    else if (m.side === 'k') CUES.push({ t: m.appear, type: 'pop', gain: 0.55 });
    else if (m.side === 'shloka') CUES.push({ t: m.appear, type: 'ghanta', gain: 0.8 });
    else if (m.side === 'app') CUES.push({ t: m.appear, type: 'shimmer', gain: 1 });
  });
  CUES.sort((a, b) => a.t - b.t);
}

// ---------- pieces ----------
function rr(x, y, w, h, r) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); }
function feather(x, y, s, a = 1) {           // a small peacock feather (avatar / wallpaper)
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.globalAlpha *= a;
  ctx.strokeStyle = '#3E8E5A'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, 60); ctx.quadraticCurveTo(4, 0, 0, -40); ctx.stroke();
  for (let i = -6; i <= 6; i++) { ctx.strokeStyle = i % 2 ? '#2F7A4E' : '#4FA36A'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(0, 30 + Math.abs(i) * 2); ctx.lineTo(i * 6, -30 + Math.abs(i) * 4); ctx.stroke(); }
  ctx.fillStyle = '#1F8A7A'; ctx.beginPath(); ctx.ellipse(0, -36, 22, 28, 0, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#E8B23A'; ctx.beginPath(); ctx.ellipse(0, -34, 14, 18, 0, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#1D3F9C'; ctx.beginPath(); ctx.ellipse(0, -32, 8, 10, 0, 0, Math.PI * 2); ctx.fill();
  ctx.restore();
}
function gada(x, y, s) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(-0.5); ctx.scale(s, s);
  ctx.fillStyle = '#F6D27A'; ctx.fillRect(-5, -6, 10, 62); ctx.fillStyle = '#E8B23A'; ctx.beginPath(); ctx.arc(0, -26, 26, 0, Math.PI * 2); ctx.fill();
  ctx.strokeStyle = '#9A5A10'; ctx.lineWidth = 3; for (let i = -1; i <= 1; i++) { ctx.beginPath(); ctx.moveTo(-26, -26 + i * 12); ctx.lineTo(26, -26 + i * 12); ctx.stroke(); }
  ctx.fillStyle = '#F6D27A'; ctx.beginPath(); ctx.arc(0, -56, 7, 0, Math.PI * 2); ctx.fill(); ctx.restore();
}
function avatar(x, y, r) {
  if (C && C.avatar === 'gada') {
    const g = ctx.createRadialGradient(x - r * 0.3, y - r * 0.3, 2, x, y, r); g.addColorStop(0, '#FF9A3C'); g.addColorStop(1, '#B5420E');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill(); gada(x, y + 4, r / 60); return;
  }
  const g = ctx.createRadialGradient(x - r * 0.3, y - r * 0.3, 2, x, y, r); g.addColorStop(0, '#4E7BE0'); g.addColorStop(1, '#1B2F78');
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
  ctx.save(); ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.clip(); feather(x + 4, y + 6, r / 52); ctx.restore();
}
let WALL = null;
function wallpaper() {
  if (!WALL) {
    WALL = document.createElement('canvas'); WALL.width = W; WALL.height = H; const c = WALL.getContext('2d');
    const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0C1330'); g.addColorStop(1, '#070A18'); c.fillStyle = g; c.fillRect(0, 0, W, H);
    const save = ctx; // draw doodles with the same helpers on the offscreen canvas
    for (let i = 0; i < 46; i++) {
      const x = rnd(i) * W, y = rnd(i + 50) * H, s = 0.55 + rnd(i + 9) * 0.5;
      c.save(); c.translate(x, y); c.rotate((rnd(i + 3) - 0.5) * 1.6); c.globalAlpha = 0.07;
      if (i % 3 === 0) { c.fillStyle = '#E8C07A'; c.font = `700 ${70 * s}px Mukta`; c.fillText('ॐ', 0, 0); }
      else { c.strokeStyle = '#9FC7FF'; c.lineWidth = 3; c.beginPath(); c.ellipse(0, 0, 18 * s, 26 * s, 0, 0, Math.PI * 2); c.stroke(); c.beginPath(); c.moveTo(0, 26 * s); c.lineTo(0, 80 * s); c.stroke(); }
      c.restore();
    }
  }
  ctx.drawImage(WALL, 0, 0);
}
function header(t, typing) {
  ctx.fillStyle = 'rgba(16,22,48,0.97)'; ctx.fillRect(0, 0, W, TOP);
  ctx.fillStyle = '#E7ECF8'; ctx.font = F(700, 36); ctx.textBaseline = 'middle'; ctx.fillText('2:13', 56, 46);
  ctx.fillRect(930, 36, 56, 22); ctx.fillStyle = '#101630'; ctx.fillRect(934, 40, 20, 14); ctx.fillStyle = '#E7ECF8'; ctx.fillRect(988, 42, 5, 10);
  for (let i = 0; i < 4; i++) ctx.fillRect(840 + i * 16, 58 - i * 7, 10, 6 + i * 7);
  ctx.strokeStyle = '#E7ECF8'; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(70, 150); ctx.lineTo(48, 128); ctx.lineTo(70, 106); ctx.stroke();
  avatar(150, 128, 52);
  ctx.fillStyle = '#F4F6FC'; ctx.font = F(700, 46); ctx.fillText(C.contact || 'कृष्ण', 222, 112);
  ctx.font = F(500, 32); ctx.fillStyle = typing ? '#7CE3A8' : '#9AA6C8'; ctx.fillText(typing ? 'टाइप कर रहे हैं…' : 'online', 222, 156);
  ctx.fillStyle = '#E7ECF8'; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.arc(1010, 104 + i * 20, 5, 0, Math.PI * 2); ctx.fill(); }
  ctx.strokeStyle = 'rgba(255,255,255,0.06)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(0, TOP); ctx.lineTo(W, TOP); ctx.stroke();
}
function inputBar(t) {
  const y0 = BOTTOM; ctx.fillStyle = 'rgba(10,14,32,0.98)'; ctx.fillRect(0, y0, W, H - y0);
  rr(32, y0 + 34, 836, 108, 54); ctx.fillStyle = '#1C2447'; ctx.fill();
  // live typing: the "me" message whose line is being spoken
  const m = MSG.find((m, i) => m.side === 'me' && !(i === 0 && C.hook) && t >= m.start - 0.05 && t < m.appear);
  ctx.textBaseline = 'middle';
  if (m) {
    const txt = m.words.filter((w) => w.s <= t).map((w) => w.t).join(' ');
    ctx.font = F(600, 42); let s = txt; while (ctx.measureText(s).width > 720 && s.length > 4) s = s.slice(1);
    ctx.fillStyle = '#F4F6FC'; ctx.fillText(s, 74, y0 + 88);
    const cx = 74 + ctx.measureText(s).width + 6; if (Math.floor(t * 2.5) % 2 === 0) ctx.fillRect(cx, y0 + 64, 4, 48);
  } else { ctx.font = F(500, 42); ctx.fillStyle = '#6E7AA3'; ctx.fillText('संदेश लिखें', 74, y0 + 88); }
  ctx.fillStyle = m ? '#2E9E6B' : '#2A3561'; ctx.beginPath(); ctx.arc(966, y0 + 88, 56, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#F4F6FC'; ctx.beginPath(); ctx.moveTo(944, y0 + 62); ctx.lineTo(996, y0 + 88); ctx.lineTo(944, y0 + 114); ctx.lineTo(954, y0 + 88); ctx.closePath(); ctx.fill();
}
function drawWords(m, t, x0, y0, rowH, baseCol, dimCol) {
  ctx.font = m.font; ctx.textBaseline = 'middle';
  m.rows.forEach((row, ri) => row.forEach((w) => {
    const said = t >= w.s, cur = t >= w.s && t < w.e + 0.05, k = clamp((t - w.s) / 0.12);
    let col = said ? (w.emph || baseCol) : dimCol;
    ctx.save(); const cx = x0 + w.x + w.ww / 2, cy = y0 + ri * rowH;
    if (cur) { ctx.translate(cx, cy); ctx.scale(1 + 0.06 * (1 - k), 1 + 0.06 * (1 - k)); ctx.translate(-cx, -cy); }
    ctx.fillStyle = col; ctx.fillText(w.t, x0 + w.x, cy);
    if (w.emph && said) { ctx.fillStyle = w.emph; ctx.globalAlpha = 0.9; ctx.fillRect(x0 + w.x, cy + rowH * 0.34, w.ww * eo((t - w.s) / 0.3), 5); }
    ctx.restore();
  }));
}
function bubble(m, t, y) {
  const k = clamp((t - m.appear) / 0.32); if (k <= 0) return;
  const sc = 0.82 + 0.18 * eob(k), me = m.side === 'me';
  const x = me ? W - PADX - m.w : PADX, ox = me ? x + m.w : x, oy = y + m.h;
  ctx.save(); ctx.globalAlpha = clamp(k * 2.5); ctx.translate(ox, oy); ctx.scale(sc, sc); ctx.translate(-ox, -oy);
  if (m.side === 'shloka') {
    const g = ctx.createLinearGradient(x, y, x + m.w, y + m.h); g.addColorStop(0, '#3A2408'); g.addColorStop(1, '#5B3A0C');
    ctx.shadowColor = 'rgba(255,190,80,0.35)'; ctx.shadowBlur = 40; rr(x, y, m.w, m.h, 34); ctx.fillStyle = g; ctx.fill(); ctx.shadowBlur = 0;
    ctx.strokeStyle = '#E9B44C'; ctx.lineWidth = 3; ctx.stroke();
    ctx.fillStyle = '#E9B44C'; ctx.font = F(700, 34); ctx.textBaseline = 'middle'; ctx.fillText('🪔  ' + (m.ref || 'भगवद्गीता'), x + 40, y + 58);
    drawWords(m, t, x + 60, y + 165, 108, '#FFE6A8', 'rgba(255,230,168,0.28)');
  } else if (m.side === 'app') {
    rr(x, y, m.w, m.h, 30); ctx.fillStyle = '#F2EBDC'; ctx.fill();
    ctx.save(); rr(x + 16, y + 16, m.w - 32, 360, 20); ctx.clip(); const im = IMG.scr; const s = (m.w - 32) / im.width;
    ctx.drawImage(im, x + 16, y + 16 - (C.appImgY || 0) * im.height * s - 40 * eo((t - m.appear) / 3), im.width * s, im.height * s); ctx.restore();
    ctx.drawImage(IMG.icon, x + 30, y + 400, 96, 96);
    ctx.fillStyle = '#2A1606'; ctx.font = F(800, 50); ctx.textBaseline = 'middle'; ctx.fillText('अंजनेय', x + 146, y + 430);
    ctx.font = F(500, 32); ctx.fillStyle = '#6A4E2E'; ctx.fillText(C.appSub || 'गीता · हर श्लोक अर्थ और पाठ के साथ', x + 146, y + 476);
    ['App Store', 'Play Store'].forEach((s, i) => { const bx = x + 30 + i * 336; rr(bx, y + 530, 320, 80, 40); ctx.fillStyle = '#1F2A5C'; ctx.fill(); ctx.fillStyle = '#fff'; ctx.font = F(700, 36); ctx.textAlign = 'center'; ctx.fillText(s, bx + 160, y + 571); ctx.textAlign = 'left'; });
  } else {
    rr(x, y, m.w, m.h, 34); ctx.fillStyle = me ? '#2F7D5B' : '#F3E9D6'; ctx.fill();
    ctx.beginPath(); if (me) { ctx.moveTo(x + m.w - 30, y + m.h); ctx.lineTo(x + m.w + 14, y + m.h + 6); ctx.lineTo(x + m.w - 6, y + m.h - 30); }
    else { ctx.moveTo(x + 30, y + m.h); ctx.lineTo(x - 14, y + m.h + 6); ctx.lineTo(x + 6, y + m.h - 30); } ctx.fill();
    if (me) drawWords(m, 1e9, x + 32, y + 27 + LH / 2, LH, '#F4FFF8', '#F4FFF8');
    else drawWords(m, t, x + 32, y + 27 + LH / 2, LH, '#2A1606', 'rgba(42,22,6,0.22)');
    ctx.font = F(500, 26); ctx.fillStyle = me ? 'rgba(230,255,240,0.75)' : 'rgba(80,60,40,0.6)'; ctx.textBaseline = 'alphabetic';
    const stamp = me ? '2:13 ✓✓' : '2:14'; ctx.fillText(stamp, x + m.w - ctx.measureText(stamp).width - 22, y + m.h - 12);
  }
  ctx.restore();
}
function typingDots(t, y) {
  rr(PADX, y, 170, 96, 40); ctx.fillStyle = '#F3E9D6'; ctx.fill();
  for (let i = 0; i < 3; i++) { const b = Math.sin(t * 9 - i * 0.9) * 0.5 + 0.5; ctx.fillStyle = `rgba(90,60,30,${0.35 + 0.5 * b})`; ctx.beginPath(); ctx.arc(PADX + 50 + i * 36, y + 48 - b * 10, 11, 0, Math.PI * 2); ctx.fill(); }
}
const LOCK = () => (C.hook ? L[C.messages[0].line].end + 0.1 : -1);
function lockScreen(t) {
  const n = C.hook, t1 = LOCK(), out = eo((t - t1) / 0.45); if (out >= 1) return;
  ctx.save(); ctx.translate(0, -H * out * 0.9); ctx.globalAlpha = 1 - out * 0.6;
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0E1A4A'); g.addColorStop(0.55, '#1A1036'); g.addColorStop(1, '#05060E');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.globalAlpha *= 0.35; if (C.avatar === 'gada') gada(540, 1500, 6); else feather(540, 1500, 6.5); ctx.globalAlpha = 1 - out * 0.6;
  ctx.fillStyle = '#EDEFFA'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.font = F(700, 200); ctx.fillText('2:13', 540, 330); ctx.font = F(500, 42); ctx.fillStyle = 'rgba(237,239,250,0.75)'; ctx.fillText('रात', 540, 200);
  // the notification drops in, the hook lines appear one by one
  const k = eob((t - 0.05) / 0.45), y = 560 - 260 * (1 - k), x = 40, w = W - 80, lines = n.t.split('\n'), lh = 84, h = 150 + lines.length * lh + 30;
  ctx.globalAlpha = clamp(k * 2) * (1 - out * 0.6);
  ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 60; rr(x, y, w, h, 48); ctx.fillStyle = 'rgba(246,241,232,0.97)'; ctx.fill(); ctx.restore();
  avatar(x + 86, y + 84, 48); ctx.textAlign = 'left'; ctx.fillStyle = '#1B1306'; ctx.font = F(700, 42); ctx.fillText(C.contact || 'कृष्ण', x + 156, y + 70);
  ctx.font = F(500, 32); ctx.fillStyle = '#7A6B55'; ctx.fillText('अभी', x + w - 96, y + 70);
  lines.forEach((l, i) => { const u = clamp((t - 0.35 - i * 0.6) / 0.22); if (u <= 0) return; ctx.save(); ctx.globalAlpha *= u;
    ctx.font = F(800, 62); let sz = 62; while (ctx.measureText(l).width > w - 100 && sz > 40) { sz -= 2; ctx.font = F(800, sz); }
    ctx.translate(x + 52, y + 170 + i * lh); ctx.scale(1 + 0.15 * (1 - eo(u)), 1 + 0.15 * (1 - eo(u))); ctx.fillStyle = i === lines.length - 1 ? '#8A3B00' : '#1B1306'; ctx.fillText(l, 0, 0); ctx.restore(); });
  // quick reply: my first message types live under the notification
  const m = MSG[0], ry = y + h + 34, kr = eo((t - 0.6) / 0.3);
  if (m && m.side === 'me' && kr > 0) {
    ctx.globalAlpha = kr * (1 - out * 0.6); rr(x, ry, w, 128, 64); ctx.fillStyle = 'rgba(40,52,100,0.95)'; ctx.fill();
    const txt = m.words.filter((w) => w.s <= t).map((w) => w.t).join(' ');
    ctx.font = F(600, 46); let s = txt || 'जवाब दें…'; while (ctx.measureText(s).width > w - 220 && s.length > 4) s = s.slice(1);
    ctx.fillStyle = txt ? '#F4F6FC' : '#8A96C2'; ctx.fillText(s, x + 48, ry + 64);
    if (txt && Math.floor(t * 2.5) % 2 === 0) ctx.fillRect(x + 48 + ctx.measureText(s).width + 6, ry + 38, 4, 52);
    ctx.fillStyle = '#2E9E6B'; ctx.beginPath(); ctx.arc(x + w - 72, ry + 64, 46, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.moveTo(x + w - 92, ry + 42); ctx.lineTo(x + w - 48, ry + 64); ctx.lineTo(x + w - 92, ry + 86); ctx.lineTo(x + w - 84, ry + 64); ctx.closePath(); ctx.fill();
  }
  ctx.restore(); ctx.textAlign = 'left';
}
function outroFollow(t) {
  const t0 = DUR - 2.4, k = eo((t - t0) / 0.5); if (k <= 0) return;
  ctx.save(); ctx.globalAlpha = k; rr(140, TOP + 26, 800, 104, 52); ctx.fillStyle = '#E9B44C'; ctx.fill();
  ctx.fillStyle = '#2A1606'; ctx.font = F(800, 46); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(C.follow || 'फ़ॉलो करें 🙏 रोज़ कृष्ण से एक बात', 540, TOP + 78); ctx.restore();
}

// ---------- frame ----------
function draw(t) {
  t = clamp(t, 0, DUR - 1e-4);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.textAlign = 'left';
  wallpaper();
  // which bubbles are in, where the list is scrolled to (smoothly)
  const shown = MSG.filter((m) => t >= m.appear);
  const kNext = MSG.find((m) => m.side === 'k' && t < m.appear && t > m.appear - 0.9 && MSG[MSG.indexOf(m) - 1] && MSG[MSG.indexOf(m) - 1].side === 'me');
  let bottom = shown.length ? shown[shown.length - 1].y + shown[shown.length - 1].h : TOP;
  if (kNext) bottom = kNext.y + 96;
  // smooth scroll: ease toward target over 0.35 s using the previous target
  const target = bottom - (BOTTOM - 50);
  const prevShown = MSG.filter((m) => t - 0.35 >= m.appear), pb = prevShown.length ? prevShown[prevShown.length - 1].y + prevShown[prevShown.length - 1].h : TOP;
  const prev = pb - (BOTTOM - 50), last = shown[shown.length - 1];
  const sc = last ? (prevShown.length ? prev : target) + (target - (prevShown.length ? prev : target)) * eo((t - last.appear) / 0.35) : 0;
  ctx.save(); ctx.beginPath(); ctx.rect(0, TOP, W, BOTTOM - TOP); ctx.clip(); ctx.translate(0, -sc);
  shown.forEach((m) => bubble(m, t, m.y));
  if (kNext) typingDots(t, kNext.y);
  ctx.restore();
  header(t, !!kNext || MSG.some((m) => m.side !== 'me' && t >= m.appear && t < m.end));
  inputBar(t);
  outroFollow(t);
  if (C.hook && t < LOCK() + 0.5) lockScreen(t);
  // fade out
  const f = clamp((DUR - t) / 0.35); if (f < 1) { ctx.fillStyle = `rgba(0,0,0,${1 - f})`; ctx.fillRect(0, 0, W, H); }
}

const IMG = {};
const load = (src) => new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.src = src; });
(async () => {
  try {
    await document.fonts.load(F(600, 50), 'कृष्ण'); await document.fonts.load(F(800, 50), 'कृष्ण'); await document.fonts.load('400 66px Tiro', 'शान्ति');
    await document.fonts.load('700 40px NotoDeva', 'शान्ति');
    C = await (await fetch('chat.json')).json(); L = (await (await fetch('data/lines.json')).json()).lines; WD = await (await fetch('data/words.json')).json();
    IMG.scr = await load(C.appImg || 'img/scr-gita.png'); IMG.icon = await load('img/icon.png');
    DUR = L[L.length - 1].end + (C.pad ?? 1.6);
    build();
    OP.duration = () => DUR; OP.draw = draw; OP.frame = (t, q = 0.92) => { draw(t); return cv.toDataURL('image/jpeg', q); };
    OP.cues = () => CUES; OP.shots = () => [{ id: 'CHAT', at: 0, end: +DUR.toFixed(3), note: 'chat' }]; OP.captions = () => [];
    OP.ready = true;
    const q = new URLSearchParams(location.search); if (!q.has('capture')) { if (q.has('t')) draw(+q.get('t')); else { const t0 = performance.now(); const loop = () => { draw((performance.now() - t0) / 1000 % DUR); requestAnimationFrame(loop); }; loop(); } }
  } catch (e) { OP.bootError = String(e && e.stack || e); }
})();
