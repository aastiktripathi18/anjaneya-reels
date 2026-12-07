// HAWA — Gita 6.34–35: चञ्चलं हि मनः … अभ्यासेन तु कौन्तेय वैराग्येण च गृह्यते. CHHAYA style.
// Signature: the mind is wind — streaks of lamp-light that slip through Arjuna's closed fist; two leather keys.
import { ctx, W, H, clamp, lerp, TAU } from './core/lib.js';
import { lineWords } from './core/timing.js';
import { screen, puppet, rod } from './puppet.js';
import { humanP, MANAV, KRISHNA, ARJUNA } from './puppet3.js';
import { appear, popIn, txt } from './kit2.js';
import { ease, bob, W2, tag, leatherText, lightWords, glowAt, redWash, phoneP, keyP, windStreaks, ground, outro } from './chh.js';

const man = (o = {}) => humanP(MANAV, o);
// swirling wind around a point (lighter streak arcs)
function swirl(t, cx, cy, r, a = 1, n = 9) { if (a <= 0) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
  for (let i = 0; i < n; i++) { const ph = t * (1.6 + 0.4 * (i % 3)) + i * 0.7, rr = r * (0.6 + 0.4 * ((i * 37) % 10) / 10);
    ctx.strokeStyle = `rgba(255,230,170,${0.45 * a})`; ctx.lineWidth = 3 + (i % 3) * 2; ctx.beginPath(); ctx.ellipse(cx, cy, rr, rr * 0.45, 0.2 * Math.sin(i), ph, ph + 1.3); ctx.stroke(); }
  ctx.restore(); }

export function buildShots() {
  const S = [], CUES = [];
  const add = (o) => S.push({ zoom: 0, punch: 0, cam: [540, 960], ...o });
  const cue = (t, type, o = {}) => CUES.push({ t: +t.toFixed(3), type, ...o });

  // S01 · hook: picked up the phone … forgot why
  const PH = W2('फ़ोन', 0), BH = W2('भूल', 0), KY = W2('क्यों', 0);
  add({ id: 'S01', at: 0, note: 'man lifts a glowing phone on फ़ोन उठाया; freezes; big "?" on भूल गए; wind swirls round his head', draw(lt, d, t) {
    const T = lt, up = ease(T, PH - 0.3, PH + 0.3), q = appear(T, BH - 0.1, 0.3); screen(t, { lamps: 0.75 });
    const X = 400, Y = 1560, s = 1.0, a1 = lerp(1.35, 0.3, up), a2 = lerp(-0.9, -1.6, up);
    puppet(man({ armF: [a1, a2] }), { x: X, y: Y + bob(t, 4), s, glow: 0.5 });
    const ex = 20 + Math.cos(a1) * 165, ey = -340 + Math.sin(a1) * 165, hx = ex + Math.cos(a1 + a2) * 150, hy = ey + Math.sin(a1 + a2) * 150;
    puppet(phoneP(1, t), { x: X + hx * s, y: Y + hy * s + bob(t, 4), s: 0.9, rot: -0.25 * up, glow: 0.9 });
    glowAt(X + hx * s, Y + hy * s, 300, 0.4, '200,230,255');
    swirl(t, X + 10, Y - 470 * s, 190, q);
    leatherText('?', 700, 520, q, 260);
    tag('फ़ोन उठाया…', 760, 860, popIn(T, PH - 0.05, 0.4), t, 0.04, 54);
    tag('क्यों?', 300, 400, popIn(T, KY - 0.05, 0.4), t, -0.05, 66);
  } });
  cue(0.1, 'wind', { gain: 0.35 }); cue(PH, 'ping', { gain: 0.4 }); cue(BH, 'boing', { gain: 0.4 });

  // S02 · not new: Arjuna complained to Krishna
  const AR = W2('अर्जुन', 1), SH = W2('शिकायत', 1);
  add({ id: 'S02', at: 5.2, note: 'Arjuna (left) faces Krishna (right); tags नई नहीं / अर्जुन की शिकायत', draw(lt, d, t) {
    const T = 5.2 + lt, a = appear(T, AR - 0.3, 0.5); screen(t, { lamps: 0.7 + 0.3 * a });
    puppet(humanP(ARJUNA, { armF: [-0.3, -1.4] }), { x: 330, y: 1400 + bob(t, 4), s: 0.76, glow: 0.6, alpha: 0.4 + 0.6 * a });
    puppet(humanP(KRISHNA, { bless: true }), { x: 780, y: 1400 + bob(t, 4, 1.1, 2), s: 0.76, glow: 0.7, flip: true, alpha: 0.4 + 0.6 * a });
    ground(1720);
    tag('नई नहीं है', 540, 360, popIn(T, W2('नई', 1) - 0.05, 0.4), t, -0.03, 60);
    tag('अर्जुन की शिकायत', 540, 540, popIn(T, SH - 0.1, 0.4), t, 0.03, 60);
  } });
  cue(AR, 'ghanta', { gain: 0.5 });

  // S03 · verse 6.34 (first half)
  add({ id: 'S03', at: 9.9, note: 'verse चञ्चलं हि मनः कृष्ण / प्रमाथि बलवद्दृढम्', draw(lt, d, t) {
    const T = 9.9 + lt; screen(t, { lamps: 1, heat: 0.2 }); const ws = lineWords(2);
    puppet(humanP(ARJUNA, { armF: [-0.3, -1.4] }), { x: 540, y: 1500, s: 0.6, glow: 0.6 }); windStreaks(t, 0.8, 1150, 1500);
    lightWords(['चञ्चलं', 'हि', 'मनः', 'कृष्ण'], ws.slice(0, 4), 500, T, 100);
    lightWords(['प्रमाथि', 'बलवद्दृढम्'], ws.slice(4, 6), 670, T, 100);
  } });
  cue(W2('चञ्चलं', 2), 'wind', { gain: 0.4 }); cue(W2('बलवद्दृढम्', 2), 'thud', { gain: 0.4 });

  // S04 · four words for the mind, spinning in the wind round his head
  const WORDS = [['चंचल', W2('चंचल', 3)], ['बेचैन', W2('बेचैन', 3)], ['ताकतवर', W2('ताकतवर', 3)], ['ज़िद्दी', W2('ज़िद्दी', 3)]];
  add({ id: 'S04', at: 13.7, note: 'Arjuna; wind swirl; four tags pop and orbit his head', draw(lt, d, t) {
    const T = 13.7 + lt; screen(t, { lamps: 0.9 });
    puppet(humanP(ARJUNA, { armF: [-1.4, -0.6], armB: [-1.8, 0.5] }), { x: 540, y: 1480 + bob(t, 4), s: 0.74, glow: 0.5 });
    swirl(t, 560, 1100, 360, 1, 12); windStreaks(t, 0.5, 800, 1700);
    WORDS.forEach(([w, s], i) => { const a = t * 0.9 + i * TAU / 4; tag(w, 540 + Math.cos(a) * 330, 760 + Math.sin(a) * 140, popIn(T, s - 0.05, 0.4), t, Math.sin(a) * 0.1, 56); });
  } });
  WORDS.forEach(([, s]) => cue(s, 'swipe', { gain: 0.4 }));

  // S05 · like catching the wind in a fist: streaks slip through
  const HV = W2('हवा', 4), MU = W2('मुट्ठी', 4), PK = W2('पकड़ने', 4);
  add({ id: 'S05', at: 18.4, note: 'close on Arjuna reaching out; fist closes on पकड़ने; streaks pass straight through it', draw(lt, d, t) {
    const T = 18.4 + lt, cl = ease(T, PK - 0.2, PK + 0.2); screen(t, { lamps: 0.9 });
    const X = 280, Y = 1700, s = 1.1, a1 = -0.25, a2 = -0.15;
    puppet(humanP(ARJUNA, { armF: [a1, a2] }), { x: X, y: Y + bob(t, 3), s, glow: 0.5 });
    const hx = X + (20 + Math.cos(a1) * 165 + Math.cos(a1 + a2) * 150) * s, hy = Y + (-340 + Math.sin(a1) * 165 + Math.sin(a1 + a2) * 150) * s;
    windStreaks(t, 1, hy - 120, hy + 120);
    glowAt(hx, hy, 150, 0.6 * cl * (0.5 + 0.5 * Math.sin(t * 9)));
    tag('हवा', 760, 420, popIn(T, HV - 0.05, 0.4), t, 0.04, 70);
    tag('मुट्ठी में?', 760, 600, popIn(T, MU - 0.05, 0.4), t, -0.04, 60);
    tag('पकड़ में नहीं आती', 640, 1560, popIn(T, PK + 0.4, 0.4), t, 0.03, 50, '#E8B8A8');
  } });
  cue(HV, 'wind', { gain: 0.5 }); cue(PK, 'tock', { gain: 0.5 }); cue(PK + 0.2, 'whoosh', { gain: 0.5 });

  // S06 · the world's greatest archer, beaten by his own mind
  const DH = W2('धनुर्धर', 5), HR = W2('हारा', 5);
  add({ id: 'S06', at: 24.4, note: 'Arjuna lowers his head, bow slipping; lamps dim on हारा; tags', draw(lt, d, t) {
    const T = 24.4 + lt, h = ease(T, HR - 0.3, HR + 0.5); screen(t, { lamps: lerp(0.95, 0.5, h) }); redWash(0.4 * h);
    puppet(humanP(ARJUNA, { armF: [lerp(1.2, 1.6, h), -0.3], eye: 1 - 0.7 * h, bowDown: 0.6 * h }), { x: 540, y: 1420 + 60 * h, s: 0.78, rot: 0.08 * h, glow: 0.6 - 0.3 * h });
    swirl(t, 560, 1000, 300, 0.6 * h); ground(1760);
    tag('सबसे बड़ा धनुर्धर', 540, 360, popIn(T, DH - 0.1, 0.4), t, -0.03, 58);
    tag('अपने ही मन से हारा', 540, 560, popIn(T, HR - 0.2, 0.4), t, 0.03, 58, '#E8B8A8');
  } });
  cue(DH, 'ghanta', { gain: 0.4 }); cue(HR, 'thud', { gain: 0.6 });

  // S07 · Krishna doesn't deny it: "yes, Arjuna, it's hard"
  const MN = W2('मना', 6), HA = W2('हाँ', 6);
  add({ id: 'S07', at: 28.2, note: 'Krishna blesses Arjuna; tags "मना नहीं किया", "हाँ… मुश्किल है"', draw(lt, d, t) {
    const T = 28.2 + lt; screen(t, { lamps: 1, heat: 0.25 });
    puppet(humanP(ARJUNA, { namaste: true, bowDown: 0.3 }), { x: 340, y: 1440 + bob(t, 4), s: 0.72, glow: 0.6 });
    puppet(humanP(KRISHNA, { bless: true }), { x: 760, y: 1400 + bob(t, 4, 1.1, 2), s: 0.8, glow: 0.9, flip: true }); ground(1740);
    tag('मना नहीं किया', 540, 360, popIn(T, MN - 0.1, 0.4), t, -0.03, 56);
    tag('"हाँ अर्जुन… मुश्किल है"', 540, 560, popIn(T, HA - 0.1, 0.4), t, 0.03, 56);
  } });
  cue(HA, 'chimes', { gain: 0.4 });

  // S08 · verse 6.35 (second half)
  add({ id: 'S08', at: 33.8, note: 'verse अभ्यासेन तु कौन्तेय / वैराग्येण च गृह्यते; the two keys appear faint below', draw(lt, d, t) {
    const T = 33.8 + lt; screen(t, { lamps: 1, heat: 0.3 }); const ws = lineWords(7);
    lightWords(['अभ्यासेन', 'तु', 'कौन्तेय'], ws.slice(1, 4), 520, T, 104);
    lightWords(['वैराग्येण', 'च', 'गृह्यते'], ws.slice(4, 7), 690, T, 104);
    puppet(keyP(), { x: 300, y: 1260, s: 1.1 * popIn(T, W2('अभ्यासेन', 7), 0.4) + 0.001, rot: -0.3, glow: 0.7 });
    puppet(keyP('#D8D8D0'), { x: 560, y: 1460, s: 1.1 * popIn(T, W2('वैराग्येण', 7), 0.4) + 0.001, rot: 0.25, glow: 0.7 });
  } });
  cue(W2('अभ्यासेन', 7), 'chimes', { gain: 0.5 }); cue(W2('वैराग्येण', 7), 'chimes', { gain: 0.5 });

  // S09 · two keys: practice (a little every day — tally marks fill in) and detachment (the grip loosens)
  const DC = W2('चाबियाँ', 8), AB = W2('अभ्यास', 8), RZ = W2('रोज़', 8), VR = W2('वैराग्य', 8), DL = W2('ढीली', 8);
  add({ id: 'S09', at: 37.75, note: 'two keys; tally marks fill on रोज़ थोड़ा-थोड़ा; open hand releases a held streak on ढीली', draw(lt, d, t) {
    const T = 37.75 + lt; screen(t, { lamps: 1 });
    const a = appear(T, AB - 0.1, 0.3), v = appear(T, VR - 0.1, 0.3);
    puppet(keyP(), { x: 200, y: 760, s: 1.1, rot: 0, glow: 0.4 + 0.6 * a });
    leatherText('अभ्यास', 340, 920, a, 76);
    const n = Math.floor(clamp((T - RZ) / 2.2) * 21); for (let i = 0; i < n; i++) { const x = 160 + (i % 7) * 110, y = 1040 + Math.floor(i / 7) * 70; ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.strokeStyle = '#4A1408'; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x, y - 24); ctx.lineTo(x + 8, y + 24); ctx.stroke(); ctx.restore(); }
    puppet(keyP('#D8D8D0'), { x: 200, y: 1380, s: 1.1, glow: 0.4 + 0.6 * v, alpha: 0.3 + 0.7 * v });
    leatherText('वैराग्य', 340, 1540, v, 76);
    const op = ease(T, DL - 0.4, DL + 0.3); swirl(t, 820, 1420, 120 + 200 * op, v * (0.4 + 0.6 * op));
    tag('दो चाबियाँ', 540, 340, popIn(T, DC - 0.05, 0.4), t, -0.03, 64);
    tag('रोज़ थोड़ा-थोड़ा', 800, 760, popIn(T, RZ - 0.05, 0.4), t, 0.04, 46);
    tag('पकड़ थोड़ी ढीली', 800, 1260, popIn(T, W2('पकड़', 8) - 0.05, 0.4), t, -0.04, 46);
  } });
  cue(DC, 'pop', { gain: 0.5 }); cue(AB, 'chimes', { gain: 0.4 }); for (let i = 0; i < 6; i++) cue(RZ + i * 0.35, 'tick', { gain: 0.3 }); cue(VR, 'chimes', { gain: 0.4 }); cue(DL, 'wind', { gain: 0.4 });

  // S10 · CTA: which key are you missing?
  const CH = W2('चाबी', 9), KM = W2('कमेंट', 9), A2 = W2('अभ्यास', 9), V2 = W2('वैराग्य', 9);
  add({ id: 'S10', at: 45.15, note: 'two keys hanging; tag "कौन सी चाबी कम है?"; answer tags', draw(lt, d, t) {
    const T = 45.15 + lt; screen(t, { lamps: 1 });
    puppet(keyP(), { x: 220, y: 1180 + bob(t, 8, 1.4), s: 1.1, rot: -0.2, glow: 0.4 + 0.6 * appear(T, A2 - 0.1, 0.3) });
    puppet(keyP('#D8D8D0'), { x: 660, y: 1240 + bob(t, 8, 1.4, 2), s: 1.1, rot: 0.2, glow: 0.4 + 0.6 * appear(T, V2 - 0.1, 0.3) });
    tag('आज कौन सी चाबी कम है?', 540, 360, popIn(T, CH - 0.4, 0.4), t, -0.02, 54);
    tag('कमेंट करें 👇', 540, 530, popIn(T, KM - 0.05, 0.4), t, 0.02, 44);
    tag('अभ्यास', 290, 880, popIn(T, A2 - 0.1, 0.45), t, -0.05, 74);
    tag('वैराग्य', 790, 920, popIn(T, V2 - 0.1, 0.45), t, 0.05, 74);
  } });
  cue(KM, 'pop', { gain: 0.5 }); cue(A2, 'chimes', { gain: 0.4 }); cue(V2, 'chimes', { gain: 0.4 });

  outro(add, cue, 10, 11, 'भगवद्गीता · हर श्लोक, अर्थ के साथ');
  return { shots: S, cues: CUES };
}
