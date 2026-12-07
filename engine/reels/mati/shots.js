// MATI — Ashtavakra Gita 1.11: मुक्ताभिमानी मुक्तो हि बद्धो बद्धाभिमान्यपि … या मतिः सा गतिर्भवेत्. CHHAYA style.
// Signature: the chain is made of his own sentences — paper tags linked by iron rings. On "मुक्त" it breaks.
import { ctx, W, H, clamp, lerp, TAU } from './core/lib.js';
import { lineWords } from './core/timing.js';
import { screen, puppet, rod } from './puppet.js';
import { humanP, MANAV, RISHI, RAM } from './puppet3.js';
import { appear, popIn } from './kit2.js';
import { ease, bob, W2, tag, leatherText, lightWords, glowAt, redWash, strike, chainP, ground, outro } from './chh.js';

const GOLD = { ...MANAV, skin: '#F0C060', dhoti: '#E6B03A', pagdi: '#F6D98A', scarf: '#FFF0C0' };
const DARK = { ...MANAV, skin: '#8A5A3A', dhoti: '#3A3A4A', pagdi: '#3A2A2A', scarf: '#5A4A4A' };
const JANAK = { ...RAM, skin: '#E0A060', dhoti: '#9A1C18', border: '#E6B03A', bow: false, scarf: '#E6B03A' };
const man = (o = {}, look = MANAV) => humanP(look, o);
// iron links drawn as screen-space rings between two points
function links(x0, y0, x1, y1, k = 1, broken = 0) {
  const n = Math.max(2, Math.round(Math.hypot(x1 - x0, y1 - y0) / 34)); ctx.save(); ctx.globalCompositeOperation = 'multiply';
  for (let i = 0; i <= n * clamp(k); i++) { const u = i / n; if (broken > 0 && Math.abs(u - 0.5) < 0.12) continue; const x = lerp(x0, x1, u) + (broken > 0 ? (u < 0.5 ? -1 : 1) * 60 * broken : 0), y = lerp(y0, y1, u) + Math.sin(u * Math.PI) * 30 + (broken > 0 ? 200 * broken * broken : 0);
    ctx.strokeStyle = '#2A2A30'; ctx.lineWidth = 9; ctx.beginPath(); ctx.ellipse(x, y, i % 2 ? 9 : 18, i % 2 ? 18 : 10, Math.atan2(y1 - y0, x1 - x0), 0, TAU); ctx.stroke(); }
  ctx.restore();
}

export function buildShots() {
  const S = [], CUES = [];
  const add = (o) => S.push({ zoom: 0, punch: 0, cam: [540, 960], ...o });
  const cue = (t, type, o = {}) => CUES.push({ t: +t.toFixed(3), type, ...o });

  // S01 · hook: the free one and the bound one — same man
  const AZ = W2('आज़ाद', 0, 1), BD = W2('बंधा', 0, 0), BD2 = W2('बंधा', 0, 1);
  add({ id: 'S01', at: 0, note: 'left: gold man, arms open, glow on आज़ाद; right: dark man chained to the ground on बंधा', draw(lt, d, t) {
    const T = lt, a = appear(T, 0.4, 0.4), b = appear(T, BD - 0.2, 0.4);
    screen(t, { lamps: 0.6 + 0.4 * a }); redWash(0.6 * b);
    puppet(man({ armF: [-1.0, -0.6], armB: [-1.9, 0.4] }, GOLD), { x: 270, y: 1360 + bob(t, 6), s: 0.7, glow: 0.4 + 0.7 * appear(T, AZ - 0.1, 0.4), alpha: 0.4 + 0.6 * a });
    glowAt(300, 1060, 320, 0.5 * appear(T, AZ - 0.1, 0.4));
    puppet(man({ armF: [1.4, -0.3], eye: 0.5 }, DARK), { x: 800, y: 1370, s: 0.7, glow: 0.2, alpha: 0.3 + 0.7 * b, flip: true });
    if (b > 0) links(800 - 150, 1370 - 140, 700, 1700, b);
    ground(1680);
    tag('आज़ाद', 270, 520, popIn(T, W2('आज़ाद', 0, 0) - 0.1, 0.4), t, -0.05, 72);
    tag('बंधा', 810, 560, popIn(T, BD - 0.1, 0.4), t, 0.05, 72, '#D0D0D0');
    tag('मानता है → है', 540, 340, popIn(T, BD2 - 0.1, 0.4), t, -0.02, 56);
  } });
  cue(0.1, 'fire', { gain: 0.3 }); cue(AZ, 'shimmer', { gain: 0.5 }); cue(BD, 'thud', { gain: 0.5 }); cue(BD + 0.1, 'bead', { gain: 0.6 });

  // S02 · not a motivational speaker — the Ashtavakra Gita
  const MO = W2('मोटिवेशनल', 1), AG = W2('अष्टावक्र', 1);
  add({ id: 'S02', at: 6.7, note: 'tag मोटिवेशनल स्पीकर struck out; tag अष्टावक्र गीता with the boy-rishi lit', draw(lt, d, t) {
    const T = 6.7 + lt, k = appear(T, AG - 0.3, 0.5); screen(t, { lamps: 0.7 + 0.3 * k, heat: 0.3 * k });
    puppet(man({ armF: [-1.2, -0.3] }, { ...MANAV, pagdi: '#2C5DA8' }), { x: 540, y: 1380, s: 0.7, glow: 0.2, blur: 14 * k, alpha: 1 - 0.8 * k });
    if (k > 0.02) puppet(man({ bless: true }, RISHI), { x: 540, y: 1460, s: 0.55 * k, rot: 0.06, glow: 0.8, alpha: k, flip: true });
    tag('मोटिवेशनल स्पीकर', 540, 400, popIn(T, MO - 0.1, 0.4), t, -0.03, 56); strike(540, 400, 480, ease(T, W2('नहीं', 1) - 0.1, W2('नहीं', 1) + 0.3));
    tag('अष्टावक्र गीता', 540, 620, popIn(T, AG - 0.05, 0.4), t, 0.03, 70);
  } });
  cue(W2('नहीं', 1), 'zip', { gain: 0.5 }); cue(AG, 'ghanta', { gain: 0.6 });

  // S03 · a twelve-year-old rishi speaking to King Janak
  const BR = W2('बारह', 2), JN = W2('जनक', 2);
  add({ id: 'S03', at: 11.35, note: 'boy-rishi (small) facing King Janak (tall crown); tags', draw(lt, d, t) {
    const T = 11.35 + lt; screen(t, { lamps: 1 });
    puppet(man({ bless: true }, RISHI), { x: 330, y: 1500 + bob(t, 4), s: 0.55, rot: 0.06, glow: 0.8 });
    puppet(man({ namaste: true }, JANAK), { x: 760, y: 1380 + bob(t, 4, 1.1, 1), s: 0.78, glow: 0.6, flip: true });
    ground(1690);
    tag('12 साल के ऋषि', 300, 560, popIn(T, BR - 0.05, 0.4), t, -0.05, 54);
    tag('राजा जनक', 780, 520, popIn(T, JN - 0.1, 0.4), t, 0.05, 60);
  } });
  cue(BR, 'pop', { gain: 0.5 }); cue(JN, 'ghanta', { gain: 0.4 });

  // S04/S05 · the verse
  add({ id: 'S04', at: 15.15, note: 'verse line 1', draw(lt, d, t) {
    const T = 15.15 + lt; screen(t, { lamps: 1, heat: 0.25 }); const ws = lineWords(3);
    puppet(man({ bless: true }, RISHI), { x: 540, y: 1520, s: 0.5, glow: 0.8, flip: true });
    lightWords(['मुक्ताभिमानी', 'मुक्तो', 'हि'], ws.slice(0, 3), 520, T, 96);
    lightWords(['बद्धो', 'बद्धाभिमान्यपि'], ws.slice(3, 5), 690, T, 96);
  } });
  cue(W2('मुक्ताभिमानी', 3), 'chimes', { gain: 0.4 }); cue(W2('बद्धो', 3), 'bead', { gain: 0.5 });
  add({ id: 'S05', at: 19.6, note: 'verse line 2', draw(lt, d, t) {
    const T = 19.6 + lt; screen(t, { lamps: 1, heat: 0.25 }); const ws = lineWords(4);
    puppet(man({ bless: true }, RISHI), { x: 540, y: 1520, s: 0.5, glow: 0.8, flip: true });
    lightWords(['किंवदन्तीह', 'सत्येयं'], ws.slice(0, 2), 520, T, 96);
    lightWords(['या', 'मतिः', 'सा', 'गतिर्भवेत्'], ws.slice(2, 6), 690, T, 96);
  } });
  cue(W2('मतिः', 4), 'chimes', { gain: 0.5 });

  // S06 · जैसी मति… वैसी गति — his feet follow the line his thought draws
  const JM = W2('जैसी', 5), VG = W2('वैसी', 5);
  add({ id: 'S06', at: 24.1, note: 'a glowing path is drawn ahead (मति) and the man walks along it (गति)', draw(lt, d, t) {
    const T = 24.1 + lt, path = ease(T, JM - 0.2, JM + 0.8), walk = ease(T, VG - 0.2, VG + 1.2); screen(t, { lamps: 0.95 });
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = 'rgba(255,220,140,0.85)'; ctx.lineWidth = 8; ctx.shadowColor = 'rgba(255,200,110,1)'; ctx.shadowBlur = 24; ctx.setLineDash([2, 22]); ctx.lineCap = 'round';
    ctx.beginPath(); const N = 40; for (let i = 0; i <= N * path; i++) { const u = i / N, x = lerp(180, 980, u), y = 1620 - Math.sin(u * Math.PI * 1.2) * 160; i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke(); ctx.restore();
    const u = walk * 0.8, x = lerp(180, 980, u), y = 1620 - Math.sin(u * Math.PI * 1.2) * 160;
    puppet(man({ walk: walk * 18 }), { x, y: y - 420 * 0.7, s: 0.7, glow: 0.6 });
    leatherText('जैसी मति', 540, 520, appear(T, JM - 0.05, 0.35), 120);
    leatherText('वैसी गति', 540, 720, appear(T, VG - 0.05, 0.35), 120);
  } });
  cue(JM, 'swipe', { gain: 0.4 }); cue(VG, 'whoosh', { gain: 0.4 });

  // S07 · his own sentences, linked into a chain from his wrist to the ground
  const S1 = W2('मैं', 6), S2 = W2('मेरी', 6), S3 = W2('मेरे', 6);
  const SENT = [['"मैं ये नहीं कर सकता"', S1, 640, 700], ['"मेरी किस्मत ही ऐसी है"', S2, 700, 1000], ['"मेरे साथ हमेशा यही होता है"', S3, 640, 1300]];
  function chainScene(T, t, brk = 0, red = 0) {
    const hx = 190 + 0.7 * 300, hy = 1450 - 0.7 * 330; // his front hand
    puppet(man({ armF: [0.6, -0.2], eye: 1 - 0.5 * red }, red > 0.5 ? DARK : MANAV), { x: 190, y: 1450 + bob(t, 4), s: 0.7, glow: 0.4 + 0.8 * brk });
    let px = hx, py = hy;
    SENT.forEach(([s, w, x, y], i) => { const k = popIn(T, w - 0.1, 0.4); if (k <= 0) return; links(px, py, x, y - 60, k, brk * (i === 0 ? 1 : 0)); tag(s, x + (brk > 0 ? (i - 1) * 120 * brk : 0), y + 400 * brk * brk, k, t, (i - 1) * 0.04, 48, red > 0 ? '#E8C8B8' : '#F3E2BE'); px = x; py = y + 40; });
    if (popIn(T, S3, 0.4) > 0) links(px, py, 860, 1760, popIn(T, S3 + 0.2, 0.4), brk);
    ground(1740);
  }
  add({ id: 'S07', at: 28.95, note: 'each sentence appears as a tag linked by iron rings: wrist → tag → tag → tag → ground', draw(lt, d, t) {
    const T = 28.95 + lt; screen(t, { lamps: 0.9 - 0.2 * appear(T, S3, 0.5) }); chainScene(T, t);
  } });
  SENT.forEach(([, w]) => cue(w, 'bead', { gain: 0.6 }));

  // S08 · we think the chain is outside: a big chain hanging from above
  const ZB = W2('ज़ंजीर', 7), BH = W2('बाहर', 7);
  add({ id: 'S08', at: 33.7, note: 'big iron chain swinging down from the top; tag बाहर?', draw(lt, d, t) {
    const T = 33.7 + lt, k = ease(T, ZB - 0.3, ZB + 0.3); screen(t, { lamps: 0.8 });
    puppet(chainP(8), { x: 540 + Math.sin(t * 2) * 20, y: lerp(-700, 200, k), s: 1.4, rot: Math.sin(t * 2) * 0.05, glow: 0.3 });
    puppet(man({ armF: [-0.6, -1.4] }), { x: 420, y: 1420, s: 0.7, glow: 0.4 });
    tag('बाहर?', 800, 620, popIn(T, BH - 0.05, 0.4), t, 0.04, 70);
  } });
  cue(ZB, 'bead', { gain: 0.7 });

  // S09 · …the chain is in your own sentence: tags glow red
  const VK = W2('वाक्य', 8), AP = W2('अपने', 8);
  add({ id: 'S09', at: 35.85, note: 'back to the sentence-chain; on अपने वाक्य the tags turn red and glow', draw(lt, d, t) {
    const T = 35.85 + lt, r = appear(T, AP - 0.1, 0.4); screen(t, { lamps: 0.85 }); redWash(0.6 * r);
    chainScene(T + 10, t, 0, r);
    tag('आपके अपने वाक्य', 540, 330, popIn(T, AP - 0.1, 0.4), t, -0.03, 60, '#E8B8A8');
  } });
  cue(AP, 'thud', { gain: 0.5 }); cue(VK, 'boom', { gain: 0.3 });

  // S10 · CTA: मुक्त या बद्ध? — the chain breaks on मुक्त
  const AA = W2('आज', 9), MU = W2('मुक्त', 9), BA = W2('बद्ध', 9);
  add({ id: 'S10', at: 41.0, note: 'sentence-chain; tag "आज आपने खुद को क्या माना?"; on मुक्त the chain bursts with light', draw(lt, d, t) {
    const T = 41.0 + lt, b = ease(T, MU - 0.05, MU + 0.6); screen(t, { lamps: 0.85 + 0.15 * b, heat: 0.6 * b });
    chainScene(T + 10, t, b);
    glowAt(450, 1000, 600, 0.6 * appear(T, MU, 0.2) * (1 - appear(T, MU + 0.8, 0.8)));
    tag('आज आपने खुद को क्या माना?', 560, 300, popIn(T, AA - 0.05, 0.4), t, -0.02, 50);
    tag('मुक्त', 760, 520, popIn(T, MU - 0.1, 0.45), t, 0.05, 78);
    tag('बद्ध', 380, 540, popIn(T, BA - 0.1, 0.45), t, -0.05, 78, '#D0D0D0');
  } });
  cue(MU, 'shankh', { gain: 0.4 }); cue(MU, 'zip', { gain: 0.6 }); cue(BA, 'bead', { gain: 0.5 });

  outro(add, cue, 10, 11, 'अष्टावक्र गीता · अर्थ और पाठ');
  return { shots: S, cues: CUES };
}
