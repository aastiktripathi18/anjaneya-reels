// PAKSHI — Mundaka Upanishad 3.1.1–2 (= Rigveda 1.164.20): two birds on one tree. CHHAYA style.
// Signature: one tree, one branch, two birds — the blue one eats (sweet → joy, bitter → grief), the pale one only watches,
// its eye a punched hole that glows. When the eater turns and sees the watcher, every lamp flares.
import { ctx, W, H, clamp, lerp, TAU } from './core/lib.js';
import { lineWords } from './core/timing.js';
import { screen, puppet } from './puppet.js';
import { appear, popIn } from './kit2.js';
import { ease, bob, W2, tag, leatherText, lightWords, glowAt, redWash, treeP, birdP, outro } from './chh.js';

const EAT = '#2C5DA8', SEE = '#E8DCC0';
const BX = 300, WX = 790, BY = 1118; // birds on the branch (tree at 540,1650)
// whole scene; z = zoom around (fx,fy). eat = {beak, flap, rot, lift, eye, sad, turn}; see = {glow}
function scene(t, { z = 1, fx = 540, fy = 1000, eat = {}, see = {}, treeA = 1, treeBlur = 0, birds = 1 } = {}) {
  ctx.save(); ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-fx, -fy);
  puppet(treeP(1), { x: 540, y: 1650, s: 1, glow: 0.45, alpha: treeA, blur: treeBlur });
  if (birds > 0) {
    const e = { beak: 0, flap: 0, rot: 0, lift: 0, eye: 1, sad: 0, turn: 0, ...eat };
    puppet(birdP(EAT, { beak: e.beak, flap: e.flap, eye: e.eye }), { x: BX, y: BY - e.lift + bob(t, 3, 2), s: 0.78 * birds, rot: e.rot, glow: 0.5 - 0.3 * e.sad, flip: e.turn > 0.5 });
    puppet(birdP(SEE, { eye: 1, glowEye: see.glow ?? 0.4 }), { x: WX, y: BY + bob(t, 2, 0.8, 1), s: 0.78 * birds, glow: 0.5 + 0.5 * (see.glow ?? 0.4), flip: true });
  }
  ctx.restore();
}
const peck = (t, on = 1) => { const p = Math.max(0, Math.sin(t * 7)); return { beak: on * p, rot: on * 0.35 * p }; };

export function buildShots() {
  const S = [], CUES = [];
  const add = (o) => S.push({ zoom: 0, punch: 0, cam: [540, 960], ...o });
  const cue = (t, type, o = {}) => CUES.push({ t: +t.toFixed(3), type, ...o });

  // S01 · one tree … two birds
  const PE = W2('पेड़', 0), DO = W2('दो', 0);
  add({ id: 'S01', at: 0, note: 'tree comes into focus on पेड़; two birds pop onto the branch on दो पक्षी', draw(lt, d, t) {
    const T = lt, k = ease(T, 0.1, PE + 0.5), b = popIn(T, DO - 0.1, 0.45);
    screen(t, { lamps: 0.5 + 0.5 * k });
    scene(t, { treeA: 0.4 + 0.6 * k, treeBlur: 14 * (1 - k), birds: b });
    tag('एक पेड़', 540, 330, popIn(T, PE - 0.1, 0.4), t, -0.03, 64);
    tag('दो पक्षी', 540, 500, popIn(T, DO - 0.05, 0.4), t, 0.03, 64);
  } });
  cue(0.1, 'wind', { gain: 0.25 }); cue(DO, 'pop', { gain: 0.5 }); cue(DO + 0.15, 'pop', { gain: 0.4 });

  // S02 · friends, on the same branch: a thread of light between them
  const DS = W2('दोस्त', 1), DA = W2('डाल', 1);
  add({ id: 'S02', at: 3.4, note: 'push in on the branch; light thread between the birds; tags दोस्त / एक ही डाल', draw(lt, d, t) {
    const T = 3.4 + lt, z = lerp(1, 1.5, ease(T, 3.4, 6.2)); screen(t, { lamps: 0.95 });
    scene(t, { z, fx: 545, fy: 1080 });
    const th = appear(T, DS - 0.1, 0.5); if (th > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = `rgba(255,220,150,${0.7 * th})`; ctx.lineWidth = 5; ctx.shadowColor = 'rgba(255,200,110,1)'; ctx.shadowBlur = 18; const y = 1000 - (1000 - 1020) * 0; ctx.beginPath(); ctx.moveTo(lerp(540, 540 + (BX + 110 - 545) * z, 1), 960 + (BY - 120 - 1080) * z); ctx.quadraticCurveTo(540, 960 + (BY - 260 - 1080) * z, 540 + (WX - 110 - 545) * z, 960 + (BY - 120 - 1080) * z); ctx.stroke(); ctx.restore(); }
    tag('दोस्त', 540, 360, popIn(T, DS - 0.05, 0.4), t, -0.03, 70);
    tag('एक ही डाल', 540, 1500, popIn(T, DA - 0.1, 0.4), t, 0.03, 56);
  } });
  cue(DS, 'chimes', { gain: 0.4 });

  // S03 · the eater: sweet → joy, bitter → grief
  const FA = W2('फल', 2), MI = W2('मीठा', 2), KA = W2('कड़वा', 2), KH = W2('खुश', 2), DU = W2('दुखी', 2);
  add({ id: 'S03', at: 6.4, note: 'close on the blue bird pecking; मीठा (gold flash, flaps on खुश) / कड़वा (red, droops on दुखी)', draw(lt, d, t) {
    const T = 6.4 + lt, joy = appear(T, KH - 0.1, 0.2) * (1 - appear(T, KA + 1.6, 0.3)), sad = appear(T, DU - 0.1, 0.3);
    const sweet = appear(T, MI - 0.1, 0.2) * (1 - appear(T, KA - 0.2, 0.2)), bitter = appear(T, KA - 0.1, 0.2) * (1 - appear(T, KH - 0.3, 0.2)) + sad;
    screen(t, { lamps: 0.95 - 0.35 * sad, heat: 0.4 * (sweet + joy) }); redWash(0.6 * clamp(bitter));
    const pk = T < KH - 0.2 ? peck(T) : { beak: 0, rot: 0 };
    scene(t, { z: 1.9, fx: 390, fy: 1060, eat: { ...pk, flap: joy * Math.abs(Math.sin(t * 14)), lift: 30 * joy, eye: 1 - 0.7 * sad, rot: pk.rot + 0.25 * sad } });
    glowAt(540, 1000, 340, 0.5 * clamp(sweet + joy));
    tag('फल', 280, 1500, popIn(T, FA - 0.1, 0.4), t, -0.04, 54);
    tag('मीठा', 270, 360, popIn(T, MI - 0.05, 0.4), t, -0.05, 64);
    tag('कड़वा', 810, 380, popIn(T, KA - 0.05, 0.4), t, 0.05, 64, '#CFE0C0');
    tag('खुश ↑', 270, 560, popIn(T, KH - 0.05, 0.4), t, 0.03, 52);
    tag('दुखी ↓', 810, 580, popIn(T, DU - 0.05, 0.4), t, -0.03, 52, '#E8B8A8');
  } });
  cue(FA, 'tick', { gain: 0.5 }); cue(MI, 'shimmer', { gain: 0.5 }); cue(KA, 'thud', { gain: 0.5 }); cue(KH, 'boing', { gain: 0.4 }); cue(DU, 'tock', { gain: 0.5 });

  // S04 · the watcher: eats nothing, only watches — its eye glows
  const DR = W2('दूसरा', 3), KN = W2('कुछ', 3), DE = W2('देखता', 3);
  add({ id: 'S04', at: 13.8, note: 'close on the pale bird; its eye glows on देखता; tags', draw(lt, d, t) {
    const T = 13.8 + lt, g = appear(T, DE - 0.2, 0.5); screen(t, { lamps: 0.85, heat: 0.3 * g });
    scene(t, { z: 1.9, fx: 700, fy: 1060, see: { glow: 0.4 + 1.2 * g } });
    glowAt(540 + (WX - 90 - 700) * 1.9, 960 + (BY - 111 - 1060) * 1.9, 160 * (1 + g), 0.7 * g);
    tag('दूसरा पक्षी', 540, 330, popIn(T, DR - 0.05, 0.4), t, -0.03, 60);
    tag('कुछ नहीं खाता', 300, 1480, popIn(T, KN - 0.05, 0.4), t, -0.04, 50);
    tag('बस… देखता है', 760, 1580, popIn(T, DE - 0.1, 0.4), t, 0.04, 56);
  } });
  cue(DE, 'shimmer', { gain: 0.6 });

  // S05 · the mantra
  add({ id: 'S05', at: 18.95, note: 'verse in two rows over the small tree', draw(lt, d, t) {
    const T = 18.95 + lt; screen(t, { lamps: 1, heat: 0.25 }); const ws = lineWords(4);
    ctx.save(); ctx.translate(540, 1400); ctx.scale(0.62, 0.62); ctx.translate(-540, -1400); scene(t, { see: { glow: 0.8 } }); ctx.restore();
    lightWords(['द्वा', 'सुपर्णा', 'सयुजा', 'सखाया'], ws.slice(0, 4), 430, T, 92);
    lightWords(['समानं', 'वृक्षं', 'परिषस्वजाते'], ws.slice(4, 7), 590, T, 92);
  } });
  cue(W2('द्वा', 4), 'ghanta', { gain: 0.5 }); cue(W2('परिषस्वजाते', 4), 'chimes', { gain: 0.4 });

  // S06 · Mundaka Upanishad … and the same mantra in the Rigveda
  const MU = W2('मुण्डक', 5), RV = W2('ऋग्वेद', 5);
  add({ id: 'S06', at: 24.35, note: 'tree; tags मुण्डक उपनिषद 3.1.1 and ऋग्वेद 1.164.20; lamps lift on ऋग्वेद', draw(lt, d, t) {
    const T = 24.35 + lt, r = appear(T, RV - 0.1, 0.4); screen(t, { lamps: 0.85 + 0.15 * r, heat: 0.35 * r });
    scene(t, {});
    tag('मुण्डक उपनिषद · 3.1.1', 540, 340, popIn(T, MU - 0.05, 0.4), t, -0.03, 56);
    tag('ऋग्वेद · 1.164.20', 540, 520, popIn(T, RV - 0.05, 0.4), t, 0.03, 60);
    tag('सबसे पुराने ग्रंथ में भी', 540, 680, popIn(T, RV + 0.3, 0.4), t, -0.02, 42);
  } });
  cue(MU, 'pop', { gain: 0.5 }); cue(RV, 'ghanta', { gain: 0.6 });

  // S07 · the tree is your life; the eater is you — up on praise, broken by taunts
  const JI = W2('जीवन', 6), AP = W2('आप', 6), TR = W2('तारीफ़', 6), UD = W2('उड़ते', 6), TN = W2('ताने', 6), TU = W2('टूटते', 6);
  add({ id: 'S07', at: 29.6, note: 'tags पेड़ = जीवन, खाने वाला = आप; eater flies up on उड़ते, drops on टूटते', draw(lt, d, t) {
    const T = 29.6 + lt, up = ease(T, UD - 0.2, UD + 0.3) * (1 - ease(T, TU - 0.2, TU + 0.15)), br = appear(T, TU - 0.1, 0.2);
    screen(t, { lamps: 0.95 - 0.3 * br, heat: 0.4 * up }); redWash(0.6 * br);
    scene(t, { z: 1.25, fx: 540, fy: 1000, eat: { lift: 260 * up, flap: up * Math.abs(Math.sin(t * 14)), eye: 1 - 0.6 * br, rot: 0.3 * br } });
    tag('पेड़ = आपका जीवन', 540, 300, popIn(T, JI - 0.1, 0.4), t, -0.03, 52);
    tag('खाने वाला = आप', 270, 470, popIn(T, AP - 0.05, 0.4), t, 0.04, 50);
    tag('तारीफ़ ↑', 760, 520, popIn(T, TR - 0.05, 0.4), t, -0.04, 52);
    tag('ताने ↓', 760, 700, popIn(T, TN - 0.05, 0.4), t, 0.04, 52, '#E8B8A8');
  } });
  cue(AP, 'pop', { gain: 0.5 }); cue(UD, 'whoosh', { gain: 0.5 }); cue(TU, 'thud', { gain: 0.7 });

  // S08 · the watcher: the witness within
  const DV = W2('देखने', 7), SK = W2('साक्षी', 7), CH = W2('चुपचाप', 7);
  add({ id: 'S08', at: 36.95, note: 'push in on the watcher; leather साक्षी; eye glow', draw(lt, d, t) {
    const T = 36.95 + lt, g = appear(T, SK - 0.2, 0.5); screen(t, { lamps: 0.8, heat: 0.4 * g });
    scene(t, { z: lerp(1.3, 1.9, ease(T, 37, 42.6)), fx: 720, fy: 1060, see: { glow: 0.6 + 1.2 * g } });
    tag('देखने वाला', 540, 330, popIn(T, DV - 0.05, 0.4), t, -0.03, 56);
    leatherText('साक्षी', 540, 560, g, 150); glowAt(540, 560, 380, 0.35 * g);
    tag('भीतर का', 540, 740, popIn(T, W2('भीतर', 7) - 0.05, 0.4), t, 0.03, 46);
    tag('चुपचाप', 760, 1560, popIn(T, CH - 0.1, 0.4), t, -0.03, 48);
  } });
  cue(SK, 'shimmer', { gain: 0.7 });

  // S09 · when the eater turns and sees the other — grief leaves
  const MD = W2('मुड़कर', 8), DK = W2('देख', 8), SO = W2('शोक', 8), CL = W2('चला', 8);
  add({ id: 'S09', at: 42.8, note: 'eater turns (flip) on मुड़कर, sees the watcher; a dark cloud over it dissolves on शोक चला जाता; every lamp flares', draw(lt, d, t) {
    const T = 42.8 + lt, turn = ease(T, MD - 0.1, MD + 0.3), see = appear(T, DK - 0.1, 0.4), gone = ease(T, CL - 0.3, CL + 0.8);
    screen(t, { lamps: 0.7 + 0.3 * gone, heat: 0.8 * gone }); redWash(0.4 * (1 - gone) * (1 - turn * 0.5));
    scene(t, { z: 1.45, fx: 545, fy: 1060, eat: { turn, eye: 1 }, see: { glow: 0.6 + 1.4 * see } });
    // grief cloud above the eater
    const ca = clamp(1 - gone); if (ca > 0) { ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.filter = `blur(${6 + 30 * gone}px)`; ctx.fillStyle = `rgba(60,40,50,${0.75 * ca})`;
      const cx = 540 + (BX - 545) * 1.45, cy = 960 + (BY - 230 - 1060) * 1.45; [[-80, 0, 90], [20, -30, 110], [110, 10, 80]].forEach(([dx, dy, r]) => { ctx.beginPath(); ctx.arc(cx + dx, cy + dy - 120 * gone, r * (1 + gone), 0, TAU); ctx.fill(); }); ctx.restore(); }
    glowAt(540, 900, 700, 0.5 * gone);
    tag('मुड़कर देखा', 540, 340, popIn(T, MD - 0.05, 0.4), t, -0.03, 60);
    tag('शोक… चला गया', 540, 1560, popIn(T, SO - 0.05, 0.4), t, 0.03, 60);
  } });
  cue(MD, 'swipe', { gain: 0.5 }); cue(DK, 'shimmer', { gain: 0.5 }); cue(CL, 'shankh', { gain: 0.5 });

  // S10 · CTA
  const JE = W2('जीता', 9), KM = W2('कमेंट', 9), KV = W2('खाने', 9), DV2 = W2('देखने', 9);
  add({ id: 'S10', at: 50.65, note: 'both birds; tag "आज कौन सा पक्षी जीता?"; answer tags over each bird', draw(lt, d, t) {
    const T = 50.65 + lt; screen(t, { lamps: 1 });
    scene(t, { z: 1.3, fx: 545, fy: 1120, eat: peck(T, 0.5), see: { glow: 1 } });
    tag('आज कौन सा पक्षी जीता?', 540, 330, popIn(T, JE - 0.4, 0.4), t, -0.02, 56);
    tag('कमेंट करें 👇', 540, 500, popIn(T, KM - 0.05, 0.4), t, 0.02, 44);
    tag('खाने वाला', 290, 760, popIn(T, KV - 0.1, 0.45), t, -0.05, 64);
    tag('देखने वाला', 790, 800, popIn(T, DV2 - 0.1, 0.45), t, 0.05, 64);
  } });
  cue(KM, 'pop', { gain: 0.5 }); cue(KV, 'pop', { gain: 0.5 }); cue(DV2, 'shimmer', { gain: 0.5 });

  outro(add, cue, 10, 11, 'उपनिषद · मंत्र, अर्थ और पाठ');
  return { shots: S, cues: CUES };
}
