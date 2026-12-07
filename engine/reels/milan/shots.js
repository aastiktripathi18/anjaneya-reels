// MILAN — the first meeting of Hanuman and Ram (Valmiki Kishkindha 3; Ramcharitmanas Kishkindha). CHHAYA style.
// Signature moments: the disguise falls away (pulled back from the screen → blur → snap), and when he recognises
// his Lord every lamp flares at once.
import { ctx, W, H, clamp, lerp, eo, eio, eob, rnd, TAU } from './core/lib.js';
import { Wd, lineWords } from './core/timing.js';
import { IMG } from './core/brand.js';
import { screen, puppet, rod, hanumanP } from './puppet.js';
import { vanaraHead } from './puppet2.js';
import { humanP, RAM, LAX, BRAHMIN, mountainP } from './puppet3.js';
import { txt, appear, popIn } from './kit2.js';

const ease = (t, a, b) => eio(clamp((t - a) / (b - a)));
const bob = (t, a = 6, f = 1.3, p = 0) => Math.sin(t * f + p) * a;
const tinted = (fn, hue) => (holes) => { ctx.save(); ctx.filter = `hue-rotate(${hue}deg)`; fn(holes); ctx.restore(); };
function tag(s, x, y, k, t, rot = -0.04, size = 46) {
  if (k <= 0) return; ctx.save(); ctx.translate(x, y + bob(t, 3, 2)); ctx.rotate(rot + Math.sin(t * 1.7) * 0.02); ctx.scale(k, k);
  ctx.strokeStyle = 'rgba(40,15,5,0.7)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(0, -size * 1.6); ctx.lineTo(0, -size * 0.8); ctx.stroke();
  ctx.font = `700 ${size}px NotoDeva`; const w = ctx.measureText(s).width + size;
  ctx.fillStyle = '#F3E2BE'; ctx.beginPath(); ctx.moveTo(-w / 2, -size * 0.8); ctx.lineTo(w / 2, -size * 0.8); ctx.lineTo(w / 2 - 6, size * 0.75); ctx.lineTo(-w / 2 + 4, size * 0.78); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = '#3B1A08'; ctx.lineWidth = 3; ctx.stroke(); ctx.fillStyle = '#3B1A08'; ctx.beginPath(); ctx.arc(0, -size * 0.55, 4, 0, TAU); ctx.fill();
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#2A0E00'; ctx.fillText(s, 0, size * 0.1); ctx.restore();
}
function leatherText(s, x, y, k, size = 120, col = '#4A1408') {
  if (k <= 0) return; ctx.save(); ctx.globalCompositeOperation = 'multiply'; txt(s, x, y, { size, font: 'NotoDeva', weight: 700, color: col, alpha: clamp(k) }); ctx.restore();
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; txt(s, x, y, { size, font: 'NotoDeva', weight: 700, color: 'rgba(0,0,0,0)', stroke: `rgba(255,200,110,${0.5 * clamp(k)})`, sw: 3 }); ctx.restore();
}
function lightWords(words, ws, y, T, size = 100) {
  ctx.save(); ctx.font = `700 ${size}px NotoDeva`; const sp = size * 0.3, wid = words.map((w) => ctx.measureText(w).width); const tot = wid.reduce((a, b) => a + b, 0) + sp * (words.length - 1), sc = Math.min(1, 980 / tot); ctx.restore();
  let x = 540 - tot * sc / 2;
  words.forEach((w, i) => { const on = appear(T, ws[Math.min(i, ws.length - 1)].s - 0.05, 0.25), cx = x + wid[i] * sc / 2;
    ctx.save(); ctx.translate(cx, y); ctx.scale(sc, sc); ctx.globalCompositeOperation = 'multiply'; txt(w, 0, 0, { size, font: 'NotoDeva', weight: 700, color: '#4A1408', alpha: 0.35 + 0.65 * on }); ctx.restore();
    if (on > 0) { ctx.save(); ctx.translate(cx, y); ctx.scale(sc, sc); ctx.globalCompositeOperation = 'lighter'; ctx.shadowColor = 'rgba(255,190,90,0.9)'; ctx.shadowBlur = 30 * on; txt(w, 0, 0, { size, font: 'NotoDeva', weight: 700, color: `rgba(255,214,120,${0.85 * on})` }); ctx.restore(); }
    x += (wid[i] + sp) * sc; });
}
const SYL = ['न', 'म', 'स्ते', 'प्र', 'भु', 'आ', 'प', 'कौ', 'न', 'हैं', 'स्वा', 'ग', 'त'];
function speech(x0, y0, x1, y1, t, a = 1) {
  if (a <= 0) return;
  for (let i = 0; i < 13; i++) { const u = ((t * 0.45 + i / 13) % 1), x = lerp(x0, x1, u), y = lerp(y0, y1, u) - Math.sin(u * Math.PI) * 120;
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.shadowColor = 'rgba(255,200,110,0.9)'; ctx.shadowBlur = 16; txt(SYL[i], x, y, { size: 46, font: 'NotoDeva', weight: 700, color: `rgba(255,220,140,${0.85 * a * Math.sin(u * Math.PI)})` }); ctx.restore(); }
}
const ground = (y) => { ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = '#6A4A30'; ctx.beginPath(); ctx.moveTo(0, y); for (let x = 0; x <= W; x += 60) ctx.lineTo(x, y + Math.sin(x * 0.02) * 10); ctx.lineTo(W, H); ctx.lineTo(0, H); ctx.fill(); ctx.restore(); };
const TAB = (t, k = 1) => { // the final tableau: Lakshman, Ram blessing, Hanuman at his feet
  puppet(humanP(LAX, { namaste: true }), { x: 930, y: 1390, s: 0.68, glow: 0.4, flip: true });
  puppet(hanumanP({ t, sit: 1, bow: 1, gada: false, armF: [0.25, 0.15], eye: 1 }), { x: 420, y: 1745, s: 0.66, rot: 1.1, glow: 0.9 });
  puppet(humanP(RAM, { bless: true }), { x: 760, y: 1360, s: 0.86, glow: 0.8, flip: true });
  ground(1760);
};

export function buildShots() {
  const S = [], CUES = [];
  const add = (o) => S.push({ zoom: 0, punch: 0, cam: [540, 960], ...o });
  const cue = (t, type, o = {}) => CUES.push({ t: +t.toFixed(3), type, ...o });
  const W2 = (w, l, n = 0) => { const ws = lineWords(l).filter((x) => x.w.replace(/[।,.…"?]/g, '') === w); return (ws[n] || ws[0]).s; };

  // S1 · 0–3.5 · two lamps, two names
  add({ id: 'S01', at: 0, note: 'left lamp lights Hanuman, right lamp lights Ram on "राम"; tag पहली मुलाक़ात', draw(lt, d, t) {
    const a = appear(lt, 0.15, 0.4), b = appear(lt, Wd('राम', 0) - 0.1, 0.4);
    screen(t, { lamps: 0.25 + 0.35 * a + 0.4 * b });
    puppet(hanumanP({ t, gada: true, eye: 1 }), { x: 270, y: 1350 + bob(t, 5), s: 0.72, glow: 0.2 + 0.6 * a, alpha: 0.3 + 0.7 * a });
    puppet(humanP(RAM, {}), { x: 800, y: 1330 + bob(t, 5, 1.2, 1), s: 0.78, glow: 0.2 + 0.6 * b, alpha: 0.3 + 0.7 * b, flip: true });
    rod(300, 1130, 360); rod(800, 1120, 760);
    tag('पहली मुलाक़ात', 540, 360, popIn(lt, Wd('पहली', 0) - 0.1, 0.45), t, -0.03, 54);
  } });
  cue(0.15, 'fire', { gain: 0.35 }); cue(Wd('राम', 0), 'ghanta', { gain: 0.5 });

  // S2 · 3.5–6.6 · "हनुमान बनकर गए ही नहीं थे"
  add({ id: 'S02', at: 3.5, note: 'Hanuman blurs away (pulled back) on "नहीं"; "?"', draw(lt, d, t) {
    const T = 3.5 + lt, bl = ease(T, W2('नहीं', 1) - 0.4, W2('नहीं', 1) + 0.6);
    screen(t, { lamps: 0.75 });
    puppet(hanumanP({ t, gada: false, armF: [1.2, -1.5] }), { x: 520, y: lerp(1500, 1700, bl), s: lerp(0.85, 1.4, bl), blur: 18 * bl, alpha: 1 - 0.5 * bl, glow: 0.6 * (1 - bl) });
    leatherText('?', 540, 520, appear(T, W2('नहीं', 1), 0.3), 300);
  } });
  cue(W2('नहीं', 1), 'whoosh', { gain: 0.5 });

  // S3 · 6.6–13.2 · Rishyamuka; Sugriva afraid on the peak; two archers below; Bali flashes in his fear
  const RM = W2('ऋष्यमूक', 2), SG = W2('सुग्रीव', 2), DD = W2('दो', 2), BL = W2('बाली', 2);
  add({ id: 'S03', at: 6.6, note: 'mountain; Sugriva on top; Ram & Lakshman walking below; red blurred Bali on "बाली"', draw(lt, d, t) {
    const T = 6.6 + lt; screen(t, { lamps: 0.9 });
    const bk = appear(T, BL - 0.2, 0.3) * (1 - appear(T, BL + 1.0, 0.5));
    if (bk > 0) puppet(vanaraHead(330), { x: 600, y: 560, s: 2.2, blur: 14, alpha: 0.55 * bk, glow: 0, flip: true });
    puppet(mountainP(), { x: 330, y: 1500, s: 1.0, glow: 0.4 });
    puppet(tinted(hanumanP({ t, gada: false, armF: [-0.3, -1.4] }), 55), { x: 300, y: 950 + bob(t, 3), s: 0.3, glow: 0.4 });
    const wk = ease(T, DD - 0.6, 13.2);
    puppet(humanP(LAX, { walk: t * 6 }), { x: lerp(1250, 830, wk), y: 1620, s: 0.42, glow: 0.4, flip: true });
    puppet(humanP(RAM, { walk: t * 6 + 1 }), { x: lerp(1150, 700, wk), y: 1610, s: 0.44, glow: 0.4, flip: true });
    ground(1800);
    tag('ऋष्यमूक पर्वत', 330, 300, popIn(T, RM - 0.1, 0.4), t, -0.04, 44);
    tag('सुग्रीव', 300, 720, popIn(T, SG - 0.1, 0.4), t, 0.03, 40);
    tag('दो धनुर्धारी', 780, 1150, popIn(T, DD - 0.1, 0.4), t, 0.03, 42);
    tag('"कहीं बाली ने तो नहीं भेजा?"', 640, 560, popIn(T, BL - 0.3, 0.4), t, 0, 36);
  } });
  cue(BL, 'boom', { gain: 0.35 });

  // S4 · 13.2–19.0 · the disguise: blur away as a vanara, snap back as a brahmin, walk down
  const CH = W2('छोड़ा', 3), BR = W2('ब्राह्मण', 3), UT = W2('उतर', 3);
  add({ id: 'S04', at: 13.2, note: 'blur on "छोड़ा"; snaps into the brahmin on "ब्राह्मण"; walks on "उतर आए"', draw(lt, d, t) {
    const T = 13.2 + lt, out = ease(T, CH - 0.5, CH + 0.4), inn = ease(T, BR - 0.1, BR + 0.5), wk = ease(T, UT - 0.2, 19.0);
    screen(t, { lamps: 0.9, heat: 0.4 * out * (1 - inn) });
    puppet(mountainP(), { x: 200, y: 1750, s: 1.1, glow: 0.35 });
    if (inn < 1) puppet(hanumanP({ t, gada: false }), { x: 520, y: lerp(1400, 1600, out), s: lerp(0.75, 1.5, out), blur: 20 * out, alpha: 1 - inn, glow: 0.5 * (1 - out) });
    if (inn > 0) puppet(humanP(BRAHMIN, { walk: wk > 0 && wk < 1 ? t * 6 : 0 }), { x: lerp(520, 780, wk), y: lerp(lerp(1600, 1380, inn), 1450, wk), s: lerp(1.3, 0.72, inn), blur: 16 * (1 - inn), alpha: inn, glow: 0.5 * inn });
    tag('ब्राह्मण का भेष', 540, 360, popIn(T, BR - 0.05, 0.4), t, -0.03, 50);
  } });
  cue(CH, 'whoosh', { gain: 0.6 }); cue(BR + 0.4, 'thud', { gain: 0.6 }); cue(BR + 0.4, 'shimmer', { gain: 0.5 });

  // S5 · 19.0–25.3 · soft, sweet, respectful — then silent
  const BT = W2('बात', 4), NR = W2('नरम', 4), MD = W2('मधुर', 4), SMN = W2('सम्मान', 4), CP = W2('चुप', 4);
  add({ id: 'S05', at: 19.0, note: 'brahmin speaks to Ram & Lakshman; glowing syllables; tags; stops on "चुप"', draw(lt, d, t) {
    const T = 19.0 + lt; screen(t, { lamps: 1 });
    puppet(humanP(BRAHMIN, { namaste: true }), { x: 260, y: 1360 + bob(t, 4), s: 0.72, glow: 0.5 });
    puppet(humanP(LAX, {}), { x: 920, y: 1380 + bob(t, 4, 1.1, 2), s: 0.66, glow: 0.4, flip: true });
    puppet(humanP(RAM, {}), { x: 760, y: 1350 + bob(t, 4, 1.2, 1), s: 0.74, glow: 0.5, flip: true });
    ground(1690);
    speech(330, 1030, 690, 1040, t, appear(T, BT, 0.4) * (1 - appear(T, CP - 0.2, 0.5)));
    tag('नरम', 220, 520, popIn(T, NR - 0.05, 0.35), t, -0.06, 50); tag('मधुर', 540, 470, popIn(T, MD - 0.05, 0.35), t, 0.02, 50); tag('सम्मान से', 860, 520, popIn(T, SMN - 0.05, 0.35), t, 0.06, 50);
  } });
  cue(NR, 'bead', { gain: 0.4 }); cue(MD, 'bead', { gain: 0.4 }); cue(SMN, 'bead', { gain: 0.4 });

  // S6 · 25.3–33.9 · Ram turns to Lakshman (a puppeteer's flip) · Valmiki tag
  const VL = W2('वाल्मीकि', 6), LK = W2('लक्ष्मण', 5);
  add({ id: 'S06', at: 25.3, note: 'Ram flips to face Lakshman; tag वाल्मीकि रामायण · किष्किंधा कांड · सर्ग 3', draw(lt, d, t) {
    const T = 25.3 + lt, fl = ease(T, LK - 0.2, LK + 0.2); screen(t, { lamps: 1 });
    puppet(humanP(BRAHMIN, { namaste: true }), { x: 200, y: 1360, s: 0.66, glow: 0.4, alpha: 0.85 });
    puppet(humanP(LAX, {}), { x: 900, y: 1380 + bob(t, 4, 1.1, 2), s: 0.7, glow: 0.4, flip: true });
    const sx = Math.cos(fl * Math.PI);
    ctx.save(); ctx.translate(600, 0); ctx.scale(Math.max(0.05, Math.abs(sx)), 1); ctx.translate(-600, 0);
    puppet(humanP(RAM, {}), { x: 600, y: 1330 + bob(t, 4, 1.2, 1), s: 0.82, glow: 0.6, flip: sx > 0 }); ctx.restore();
    ground(1690);
    tag('वाल्मीकि रामायण · किष्किंधा कांड · सर्ग 3', 540, 380, popIn(T, VL - 0.1, 0.4), t, -0.02, 38);
    leatherText('सबसे बड़ी तारीफ़', 540, 600, appear(T, W2('तारीफ़', 6) - 0.2, 0.4), 90);
  } });
  cue(LK, 'swipe', { gain: 0.5 }); cue(VL, 'ghanta', { gain: 0.45 });

  // S7 · 33.9–39.9 · the verse (Valmiki 4.3.29)
  add({ id: 'S07', at: 33.9, note: 'verse in light, 4 rows; Ram & Lakshman small below', draw(lt, d, t) {
    const T = 33.9 + lt, ws = lineWords(7); screen(t, { lamps: 1, heat: 0.15 });
    puppet(humanP(RAM, {}), { x: 620, y: 1640, s: 0.5, glow: 0.5, flip: true }); puppet(humanP(LAX, {}), { x: 800, y: 1660, s: 0.45, glow: 0.4, flip: true });
    lightWords(['नूनं', 'व्याकरणं'], ws.slice(0, 2), 520, T, 104); lightWords(['कृत्स्नमनेन', 'बहुधा', 'श्रुतम्'], ws.slice(2, 5), 660, T, 96);
    lightWords(['बहु', 'व्याहरतानेन'], ws.slice(5, 7), 840, T, 104); lightWords(['न', 'किंचिदपशब्दितम्'], ws.slice(7), 980, T, 104);
  } });
  lineWords(7).forEach((w) => cue(w.s, 'bead', { gain: 0.45 }));

  // S8 · 39.9–45.3 · not a single word wrong
  const GN = W2('ग़लत', 8);
  add({ id: 'S08', at: 39.9, note: 'syllables flow brahmin → Ram; tags पूरा व्याकरण / एक भी शब्द ग़लत नहीं ✓', draw(lt, d, t) {
    const T = 39.9 + lt; screen(t, { lamps: 1 });
    puppet(humanP(BRAHMIN, { namaste: true }), { x: 240, y: 1400, s: 0.7, glow: 0.5 });
    puppet(humanP(RAM, {}), { x: 840, y: 1390, s: 0.74, glow: 0.5, flip: true });
    ground(1720); speech(310, 1080, 760, 1080, t, 1);
    tag('पूरा व्याकरण · कई बार', 540, 420, popIn(T, W2('व्याकरण', 8) - 0.1, 0.4), t, -0.03, 46);
    tag('एक भी शब्द ग़लत नहीं ✓', 540, 620, popIn(T, GN - 0.1, 0.4), t, 0.03, 46);
  } });
  cue(GN, 'ping', { gain: 0.6 });

  // S9 · 45.3–49.4 · Ram recognised him by his speech alone
  add({ id: 'S09', at: 45.3, note: 'close on Ram; eye glows on "पहचान"; tag', draw(lt, d, t) {
    const T = 45.3 + lt; screen(t, { lamps: 1, heat: 0.2 });
    puppet(humanP(RAM, {}), { x: 620, y: 2350, s: 2.0, glow: 0.4 + 0.8 * appear(T, W2('पहचान', 9) - 0.2, 0.4), flip: true });
    tag('सिर्फ़ बोली से पहचान लिया', 540, 380, popIn(T, W2('बोली', 9) - 0.1, 0.4), t, -0.02, 50);
  } });
  cue(W2('पहचान', 9), 'shimmer', { gain: 0.5 });

  // S10 · 49.4–53.0 · Hanuman did not yet know who stood before him
  add({ id: 'S10', at: 49.4, note: 'close on the brahmin; tag "सामने कौन है?"', draw(lt, d, t) {
    const T = 49.4 + lt; screen(t, { lamps: 0.8 });
    puppet(humanP(BRAHMIN, { namaste: true, eye: 0.8 }), { x: 460, y: 2350, s: 2.0, glow: 0.5 });
    tag('सामने कौन है?', 540, 380, popIn(T, W2('कौन', 10) - 0.15, 0.4), t, 0.03, 54);
  } });

  // S11 · 53.0–57.3 · Ram tells who he is · Tulsidas tag
  const PR = W2('परिचय', 11), TL = W2('तुलसीदास', 12);
  add({ id: 'S11', at: 53.0, note: 'Ram raises his hand; lamps warm; tags श्री राम / रामचरितमानस', draw(lt, d, t) {
    const T = 53.0 + lt; screen(t, { lamps: 1, heat: 0.3 * ease(T, PR, 57.3) });
    puppet(humanP(BRAHMIN, { namaste: true }), { x: 230, y: 1380, s: 0.7, glow: 0.4 });
    puppet(humanP(RAM, { bless: T > PR }), { x: 760, y: 1340 + bob(t, 4), s: 0.86, glow: 0.6 + 0.5 * appear(T, PR, 0.5), flip: true });
    ground(1720);
    tag('श्री राम', 760, 330, popIn(T, PR - 0.1, 0.4), t, 0.03, 56);
    tag('रामचरितमानस · किष्किंधा कांड', 540, 520, popIn(T, TL - 0.1, 0.4), t, -0.02, 40);
  } });
  cue(PR, 'shankh', { gain: 0.5 });

  // S12 · 57.3–63.0 · प्रभु पहिचानि परेउ गहि चरना — the disguise falls; at his feet; every lamp flares
  const PB = W2('प्रभु', 13), PRU = W2('परेउ', 13);
  add({ id: 'S12', at: 57.3, note: 'disguise blurs off; Hanuman falls at Ram\'s feet; heat flare; verse in light', draw(lt, d, t) {
    const T = 57.3 + lt, dis = ease(T, PB - 0.1, PB + 0.6), fall = ease(T, PRU - 0.2, PRU + 0.7), fl = appear(T, PRU, 0.3) * (1 - 0.6 * appear(T, PRU + 1.0, 1.2));
    screen(t, { lamps: 1, heat: 0.9 * fl });
    if (dis < 1) puppet(humanP(BRAHMIN, { namaste: true }), { x: 330, y: lerp(1390, 1300, dis), s: lerp(0.72, 1.2, dis), blur: 18 * dis, alpha: 1 - dis, glow: 0.3 });
    if (dis > 0) puppet(hanumanP({ t, sit: fall > 0.5 ? 1 : 0, bow: fall, gada: false, armF: [lerp(1.2, 0.25, fall), lerp(-1.4, 0.15, fall)], eye: 1 }), { x: lerp(330, 420, fall), y: lerp(1360, 1745, fall), s: lerp(0.78, 0.66, fall), rot: 1.1 * fall, glow: 0.5 + 0.8 * fl, alpha: dis });
    puppet(humanP(RAM, { bless: true }), { x: 760, y: 1360, s: 0.86, glow: 0.7 + 0.6 * fl, flip: true });
    ground(1760);
    lightWords(['प्रभु', 'पहिचानि', 'परेउ', 'गहि', 'चरना'], lineWords(13).slice(0, 5), 430, T, 92);
    lightWords(['सो', 'सुख', 'उमा', 'जाइ', 'नहिं', 'बरना'], lineWords(13).slice(5), 570, T, 92);
  } });
  cue(PB, 'whoosh', { gain: 0.5 }); cue(PRU, 'boom', { gain: 0.6 }); cue(PRU, 'ghanta', { gain: 0.8 }); cue(PRU + 0.1, 'shankh', { gain: 0.6 });

  // S13 · 63.0–69.4 · the tableau
  add({ id: 'S13', at: 63.0, note: 'Hanuman at Ram\'s feet, Ram blessing, Lakshman; slow push; tags', draw(lt, d, t) {
    const T = 63.0 + lt, z = lerp(1, 1.12, ease(lt, 0, d)); screen(t, { lamps: 1, heat: 0.35 });
    ctx.save(); ctx.translate(540, 1500); ctx.scale(z, z); ctx.translate(-540, -1500); TAB(t); ctx.restore();
    tag('प्रभु को पहचाना', 300, 420, popIn(T, W2('पहचाना', 14) - 0.1, 0.4), t, -0.04, 46);
    tag('वो सुख… शब्दों से परे', 700, 600, popIn(T, W2('शब्दों', 14) - 0.1, 0.4), t, 0.04, 44);
  } });

  // S14 · 69.4–75.5 · every word perfect — and now no words left
  const NB = W2('बचा', 15);
  add({ id: 'S14', at: 69.4, note: 'syllables orbit Hanuman, drift away and fade on "कोई शब्द नहीं बचा"', draw(lt, d, t) {
    const T = 69.4 + lt; screen(t, { lamps: 1, heat: 0.3 });
    puppet(hanumanP({ t, sit: 1, bow: 1, gada: false, armF: [0.25, 0.15], eye: 1 }), { x: 420, y: 1745, s: 0.66, rot: 1.1, glow: 0.9 });
    puppet(humanP(RAM, { bless: true }), { x: 820, y: 1360, s: 0.8, glow: 0.7, flip: true });
    ground(1760);
    const fade = ease(T, NB - 1.2, NB + 0.5);
    for (let i = 0; i < 13; i++) { const a = t * 0.8 + i * TAU / 13, r = 220 + 400 * fade, x = 470 + Math.cos(a) * r, y = 1250 + Math.sin(a) * r * 0.5 - 300 * fade;
      ctx.save(); ctx.globalCompositeOperation = 'lighter'; txt(SYL[i], x, y, { size: 48, font: 'NotoDeva', weight: 700, color: `rgba(255,220,140,${0.8 * (1 - fade) * appear(T, 69.5, 0.5)})` }); ctx.restore(); }
    tag('एक भी शब्द ग़लत नहीं था…', 540, 360, popIn(T, W2('जिसके', 15) - 0.1, 0.4) * (1 - appear(T, W2('उसके', 15) - 0.2, 0.3)), t, -0.03, 44);
    tag('…आज कोई शब्द नहीं बचा', 540, 360, popIn(T, W2('उसके', 15) - 0.05, 0.4), t, 0.03, 44);
  } });
  cue(NB, 'chimes', { gain: 0.5 });

  // S15 · 75.5–81.0 · Ram: by his speech, not his strength
  const TK = W2('ताकत', 16), BO = W2('बोली', 16), NH16 = W2('नहीं', 16);
  add({ id: 'S15', at: 75.5, note: 'Ram; tags ताकत से नहीं (struck) / बोली से ✓', draw(lt, d, t) {
    const T = 75.5 + lt; screen(t, { lamps: 1 });
    puppet(humanP(RAM, { bless: true }), { x: 600, y: 1800, s: 1.3, glow: 0.7, flip: true });
    tag('ताकत से नहीं', 300, 420, popIn(T, TK - 0.1, 0.4), t, -0.05, 48);
    if (T > NH16) { ctx.save(); ctx.strokeStyle = '#B3231C'; ctx.lineWidth = 10; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(170, 425); ctx.lineTo(lerp(170, 430, ease(T, NH16, NH16 + 0.3)), 415); ctx.stroke(); ctx.restore(); }
    tag('बोली से ✓', 780, 580, popIn(T, BO - 0.1, 0.4), t, 0.05, 52);
  } });

  // S16 · 81.0–85.5 · Hanuman: by his heart, not his eyes — the chest blazes
  const DL = W2('दिल', 17);
  add({ id: 'S16', at: 81.0, note: 'Hanuman close; heart glow on "दिल"; tags', draw(lt, d, t) {
    const T = 81.0 + lt, hg = appear(T, DL - 0.1, 0.5); screen(t, { lamps: 1, heat: 0.4 * hg });
    const X = 470, Y = 1800, s = 1.3;
    puppet(hanumanP({ t, gada: false, armF: [-0.2, -2.2], eye: 1 }), { x: X, y: Y + bob(t, 5), s, glow: 0.6 + hg });
    if (hg > 0) { const hx = X + 30 * s, hy = Y - 240 * s; ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(hx, hy, 0, hx, hy, 260 * hg); g.addColorStop(0, `rgba(255,235,170,${0.9 * hg})`); g.addColorStop(1, 'rgba(255,150,60,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(hx, hy, 260, 0, TAU); ctx.fill(); ctx.restore(); }
    tag('आँखों से नहीं', 780, 420, popIn(T, W2('आँखों', 17) - 0.1, 0.4), t, 0.05, 46);
    tag('दिल से', 780, 600, popIn(T, DL - 0.05, 0.4), t, -0.04, 56);
  } });
  cue(DL, 'shimmer', { gain: 0.7 }); cue(DL, 'heartbeat', { gain: 0.5 });

  // S17 · 85.5–88.2 · comment: जय श्री राम
  add({ id: 'S17', at: 85.5, note: 'tableau; tag कमेंट में लिखिए; leather जय श्री राम', draw(lt, d, t) {
    const T = 85.5 + lt; screen(t, { lamps: 1, heat: 0.3 }); TAB(t);
    tag('कमेंट में लिखिए', 540, 380, popIn(T, W2('कमेंट', 18) - 0.1, 0.4), t, -0.03, 46);
    leatherText('जय श्री राम', 540, 600, appear(T, W2('जय', 18) - 0.1, 0.35), 130);
  } });
  cue(W2('जय', 18), 'bell', { gain: 0.5 });

  // S18 · app ; S19 · end
  const AJ = W2('अंजनेय', 19);
  add({ id: 'S18', at: 88.2, note: 'app icon + leather title + tag', draw(lt, d, t) {
    const T = 88.2 + lt; screen(t, { lamps: 1 });
    const p = popIn(T, 88.35, 0.5); if (p > 0) { ctx.save(); ctx.translate(540, 760); ctx.scale(p, p); ctx.globalCompositeOperation = 'multiply'; ctx.beginPath(); ctx.roundRect(-170, -170, 340, 340, 80); ctx.clip(); ctx.drawImage(IMG.icon, -170, -170, 340, 340); ctx.restore(); }
    leatherText('अंजनेय', 540, 1080, appear(T, AJ - 0.2, 0.35), 140);
    tag('रामायण · हनुमान जी की हर कथा', 540, 1300, popIn(T, 88.4, 0.4), t, -0.02, 42);
  } });
  cue(AJ, 'shimmer', { gain: 0.5 });
  const APs = W2('App', 20), PL = W2('Play', 20);
  add({ id: 'S19', at: 92.3, note: 'App Store / Play Store tags', draw(lt, d, t) {
    const T = 92.3 + lt; screen(t, { lamps: 1 });
    ctx.save(); ctx.translate(540, 700); ctx.globalCompositeOperation = 'multiply'; ctx.beginPath(); ctx.roundRect(-140, -140, 280, 280, 64); ctx.clip(); ctx.drawImage(IMG.icon, -140, -140, 280, 280); ctx.restore();
    leatherText('अंजनेय', 540, 960, 1, 120);
    tag('App Store पर उपलब्ध', 540, 1200, popIn(T, APs - 0.1, 0.4), t, -0.02, 50);
    tag('Play Store · जल्द', 540, 1400, popIn(T, PL - 0.1, 0.4), t, 0.03, 44);
  } });
  cue(APs, 'pop', { gain: 0.6 }); cue(PL, 'pop', { gain: 0.5 }); cue(PL + 0.4, 'bell', { gain: 0.6 });
  return { shots: S, cues: CUES };
}
