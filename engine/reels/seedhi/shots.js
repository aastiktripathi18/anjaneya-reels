// SEEDHI — Gita 2.62–63: the eight steps from one thought to ruin. CHHAYA style.
// Signature: a leather staircase going down into the dark; the man steps down one stair per word, the lamps
// dim as he goes, and every stair keeps its name.
import { ctx, W, H, clamp, lerp, TAU } from './core/lib.js';
import { lineWords } from './core/timing.js';
import { screen, puppet, rod } from './puppet.js';
import { humanP, MANAV, KRISHNA } from './puppet3.js';
import { appear, popIn, txt } from './kit2.js';
import { ease, bob, W2, tag, leatherText, lightWords, glowAt, redWash, phoneP, stairsP, outro } from './chh.js';

const NAMES = ['सोचना', 'लगाव', 'कामना', 'क्रोध', 'मोह', 'स्मृति भ्रम', 'बुद्धि नाश', 'पतन'];
const SX = 70, SY = 560, SW = 110, SH = 150;
const stepX = (i) => SX + i * SW + SW / 2 + 10, stepY = (i) => SY + i * SH;
const man = (o = {}) => humanP(MANAV, o);
function num(n, x, y, k, size = 64) { if (k <= 0) return; ctx.save(); ctx.globalCompositeOperation = 'multiply'; txt(String(n), x, y, { size, font: 'Jakarta', weight: 700, color: '#3A1006', alpha: clamp(k) }); ctx.restore(); }

export function buildShots() {
  const S = [], CUES = [];
  const add = (o) => S.push({ zoom: 0, punch: 0, cam: [540, 960], ...o });
  const cue = (t, type, o = {}) => CUES.push({ t: +t.toFixed(3), type, ...o });

  const ST = [W2('पहली', 3), W2('दूसरी', 4), W2('तीसरी', 4), W2('चौथी', 5), W2('पाँचवीं', 6), W2('छठी', 6), W2('सातवीं', 7), W2('आठवीं', 7)];
  const PT = W2('पतन', 7), KR = W2('क्रोध', 5), MO = W2('मोह', 6), KM = W2('कामना', 4), PH = W2('फ़ोन', 3);
  // where the man is (step index, float)
  const pos = (T) => ST.slice(1).reduce((a, s) => a + ease(T, s - 0.35, s + 0.25), 0);
  // the whole staircase world. T = film time. follow = 0..1 camera follows the man; back = 0..1 rewind to step 1
  function world(T, t, { follow = 1, z = 1.3, back = 0, fall = 1, reveal = 1 } = {}) {
    const p = lerp(pos(T), 0, back), i0 = Math.floor(p), fr = p - i0;
    const mx = lerp(stepX(i0), stepX(Math.min(7, i0 + 1)), fr), my = lerp(stepY(i0), stepY(Math.min(7, i0 + 1)), fr) - Math.sin(fr * Math.PI) * 50;
    const drop = fall ? ease(T, PT, PT + 0.6) * (1 - back) : 0;
    const dark = clamp(p / 7);
    screen(t, { lamps: lerp(1, 0.32, dark), tint: 0.4 * dark });
    redWash(0.8 * appear(T, KR - 0.1, 0.2) * (1 - appear(T, ST[4] - 0.2, 0.4)) * (1 - back));
    const fx = lerp(540, clamp(mx, 380, 700), follow), fy = lerp(1000, clamp(my - 120, 700, 1400), follow), zz = lerp(1, z, follow);
    ctx.save(); ctx.translate(540, 960); ctx.scale(zz, zz); ctx.translate(-fx, -fy);
    puppet(stairsP(8, SW, SH), { x: SX, y: SY, s: 1, glow: 0.35 });
    for (let i = 0; i < 8; i++) { const on = i === 0 ? appear(T, ST[0] - 0.1, 0.3) : appear(T, ST[i] - 0.1, 0.3); num(i + 1, stepX(i) - 10, stepY(i) + 72, reveal * (0.25 + 0.75 * on), 46);
      if (on > 0) { ctx.save(); ctx.translate(stepX(i) - 70, stepY(i) - 24); ctx.rotate(-0.0); ctx.restore(); leatherText(NAMES[i], stepX(i) - 4, stepY(i) + 120, on * reveal, 34); } }
    // the thing he wants: a phone in a thought-bubble at the top
    const want = appear(T, PH - 0.3, 0.4) * (1 - appear(T, ST[4] + 0.6, 0.8)) * (1 - back * 0.5);
    if (want > 0) { const sh = appear(T, KR - 0.1, 0.1) * (1 - appear(T, KR + 0.5, 0.2)), jx = Math.sin(t * 60) * 10 * sh;
      glowAt(250 + jx, 380, 160 + 120 * appear(T, KM - 0.1, 0.4), 0.6 * want, '200,230,255');
      puppet(phoneP(1, t), { x: 250 + jx, y: 380 + bob(t, 8, 1.5), s: 0.9 * want + 0.4 * appear(T, KM - 0.1, 0.4), glow: 0.9 * want, alpha: want }); }
    const blur = 10 * appear(T, MO - 0.1, 0.4) * (1 - back);
    puppet(man({ walk: fr * Math.PI * 2, armF: [1.3, -0.9] }), { x: mx + 160 * drop, y: my - 168 + 900 * drop * drop, s: 0.4, rot: 1.2 * drop, glow: lerp(0.6, 0.2, dark), blur });
    ctx.restore();
    return { p, dark };
  }

  // S01 · hook: one small thought … ruin … only 8 steps
  const KH = W2('ख्याल', 0), BA = W2('बर्बादी', 0), AA = W2('आठ', 0);
  add({ id: 'S01', at: 0, note: 'a tiny glowing thought-bead; stairs drop in one by one on आठ; dark at the bottom on बर्बादी', draw(lt, d, t) {
    const T = lt; screen(t, { lamps: 0.9 - 0.4 * appear(T, BA, 0.4) });
    const b = popIn(T, KH - 0.1, 0.4);
    puppet(stairsP(8, SW, SH), { x: SX, y: SY, s: 1, glow: 0.3 + 0.4 * appear(T, AA, 0.4) });
    for (let i = 0; i < 8; i++) num(i + 1, stepX(i) - 10, stepY(i) + 72, popIn(T, AA - 0.2 + i * 0.07, 0.3), 52);
    puppet(man({}), { x: stepX(0), y: stepY(0) - 168, s: 0.4, glow: 0.5 });
    glowAt(820, 1780, 300, 0.0); ctx.save(); ctx.globalCompositeOperation = 'multiply'; const gd = ctx.createLinearGradient(0, 1100, 0, H); gd.addColorStop(0, 'rgba(255,255,255,0)'); gd.addColorStop(1, `rgba(40,10,0,${0.8 * appear(T, BA, 0.5)})`); ctx.fillStyle = gd; ctx.fillRect(0, 0, W, H); ctx.restore();
    tag('एक ख्याल', 300, 300, popIn(T, KH - 0.1, 0.4), t, -0.04, 54); glowAt(stepX(0) + 40, stepY(0) - 300, 120, 0.9 * b); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = `rgba(255,240,190,${b})`; ctx.beginPath(); ctx.arc(stepX(0) + 40, stepY(0) - 300, 16 * b, 0, TAU); ctx.fill(); ctx.restore();
    tag('बर्बादी', 820, 1780, popIn(T, BA - 0.05, 0.4), t, 0.04, 60, '#E8B8A8');
    tag('सिर्फ़ 8 सीढ़ियाँ', 700, 420, popIn(T, AA, 0.4), t, 0.03, 60);
  } });
  cue(0.1, 'fire', { gain: 0.3 }); cue(KH, 'ping', { gain: 0.5 }); cue(BA, 'thud', { gain: 0.6 }); for (let i = 0; i < 8; i++) cue(AA - 0.2 + i * 0.07, 'tick', { gain: 0.35 });

  // S02 · Krishna counted them
  const GI = W2('गीता', 1), GN = W2('गिनकर', 1);
  add({ id: 'S02', at: 4.2, note: 'Krishna; tag गीता · 2.62–63; counting beads', draw(lt, d, t) {
    const T = 4.2 + lt; screen(t, { lamps: 1, heat: 0.2 });
    puppet(humanP(KRISHNA, { bless: true }), { x: 620, y: 1420, s: 0.8, glow: 0.8, flip: true }); rod(580, 1180, 540);
    tag('गीता · 2.62–63', 540, 380, popIn(T, GI - 0.05, 0.45), t, -0.03, 64);
    for (let i = 0; i < 8; i++) num(i + 1, 150 + i * 112, 620, popIn(T, GN - 0.1 + i * 0.08, 0.3), 64);
  } });
  cue(GI, 'ghanta', { gain: 0.6 }); for (let i = 0; i < 8; i++) cue(GN + i * 0.08, 'bead', { gain: 0.35 });

  // S03 · verse
  add({ id: 'S03', at: 7.9, note: 'verse ध्यायतो विषयान्पुंसः / सङ्गस्तेषूपजायते', draw(lt, d, t) {
    const T = 7.9 + lt; screen(t, { lamps: 1, heat: 0.25 }); const ws = lineWords(2);
    lightWords(['ध्यायतो', 'विषयान्पुंसः'], ws.slice(0, 2), 820, T, 104);
    lightWords(['सङ्गस्तेषूपजायते'], ws.slice(2, 3), 990, T, 104);
  } });
  cue(W2('ध्यायतो', 2), 'chimes', { gain: 0.4 });

  // S04–S08 · down the stairs (cuts at the step words; the world is continuous)
  const cur = (T) => { let k = 0; ST.forEach((s, i) => { if (T >= s - 0.1) k = i; }); return k; };
  const desc = (id, at, note, extra) => add({ id, at, note, draw(lt, d, t) { const T = at + lt; const { p } = world(T, t, { z: 1.35 });
    const k = cur(T); tag(`${k + 1} · ${NAMES[k]}`, 540, 300, popIn(T, ST[k] - 0.05, 0.4), t, -0.03, 72, k >= 3 ? '#E8B8A8' : '#F3E2BE'); extra && extra(T, t, p); } });
  desc('S04', 11.55, 'step 1 सोचना; the phone appears in a thought-bubble', (T, t) => tag('एक नया फ़ोन', 760, 1700, popIn(T, PH - 0.3, 0.4), t, 0.03, 50));
  desc('S05', 16.6, 'steps 2 लगाव, 3 कामना ("मुझे ये चाहिए ही")', (T, t) => tag('"मुझे ये चाहिए ही"', 540, 1700, popIn(T, W2('मुझे', 4) - 0.1, 0.4), t, -0.02, 50));
  desc('S06', 21.55, 'step 4 क्रोध: red wash, shake', (T, t) => tag('जब नहीं मिलता…', 540, 1700, popIn(T, W2('जब', 5) - 0.1, 0.4), t, 0.02, 50));
  desc('S07', 24.4, 'steps 5 मोह (blur), 6 स्मृति भ्रम', (T, t) => tag('आप क्या चाहते थे?', 540, 1700, popIn(T, W2('भूल', 6) - 0.1, 0.4), t, -0.02, 50, '#E8B8A8'));
  desc('S08', 32.2, 'steps 7 बुद्धि नाश, 8 पतन: he falls off the last stair', null);
  cue(ST[0], 'tock', { gain: 0.5 }); ST.slice(1).forEach((s) => cue(s, 'thud', { gain: 0.45 })); cue(KR, 'boom', { gain: 0.45 }); cue(MO, 'whoosh', { gain: 0.4 }); cue(PT, 'swipe', { gain: 0.5 }); cue(PT + 0.5, 'thud', { gain: 0.8 });

  // S09 · …and it all began with one thought: pull back, light runs up to step 1
  const SB = W2('शुरू', 8), EK = W2('एक', 8);
  add({ id: 'S09', at: 37.9, note: 'pull back to the whole staircase; glow runs up the stairs to step 1 on एक ख्याल', draw(lt, d, t) {
    const T = 37.9 + lt, run = ease(T, SB - 0.2, EK + 0.3);
    world(T, t, { follow: 1 - ease(T, 37.9, 38.8), fall: 1 });
    const i = 7 * (1 - run); glowAt(stepX(Math.round(i)) , stepY(Math.round(i)), 160, 0.8);
    tag('सिर्फ़ एक ख्याल से', 540, 300, popIn(T, EK - 0.1, 0.4), t, -0.03, 62);
  } });
  cue(SB, 'riser', { gain: 0.35 }); cue(EK, 'ping', { gain: 0.6 });

  // S10 · easiest: stop on the first stair — a glowing bar seals step 2
  const PS = W2('पहली', 9), RU = W2('रुकना', 9);
  add({ id: 'S10', at: 40.65, note: 'man back on step 1; a glowing bar closes after it; tag "पहली सीढ़ी पर रुकिए"', draw(lt, d, t) {
    const T = 40.65 + lt, bar = ease(T, RU - 0.3, RU + 0.2);
    world(T, t, { follow: 0, back: 1, fall: 0 });
    if (bar > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = `rgba(255,220,140,${bar})`; ctx.lineWidth = 12; ctx.shadowColor = 'rgba(255,200,110,1)'; ctx.shadowBlur = 30; const x = SX + SW + 20; ctx.beginPath(); ctx.moveTo(x, SY - 260 * bar); ctx.lineTo(x, SY + 40); ctx.stroke(); ctx.restore(); }
    tag('सबसे आसान', 700, 330, popIn(T, W2('आसान', 9) - 0.1, 0.4), t, -0.03, 56);
    tag('पहली सीढ़ी पर रुकिए', 640, 480, popIn(T, PS - 0.05, 0.4), t, 0.03, 54);
  } });
  cue(RU, 'ghanta', { gain: 0.5 });

  // S11 · CTA: which stair do you usually stop on? number in the comments
  const KS = W2('किस', 10), NM = W2('नंबर', 10);
  add({ id: 'S11', at: 43.8, note: 'whole staircase, numbers glowing in turn; tags', draw(lt, d, t) {
    const T = 43.8 + lt; world(T, t, { follow: 0, back: 1, fall: 0 });
    const k = Math.floor((T * 3) % 8); glowAt(stepX(k), stepY(k) + 60, 110, 0.8);
    tag('आप किस सीढ़ी पर रुकते हैं?', 560, 300, popIn(T, KS - 0.3, 0.4), t, -0.02, 52);
    tag('कमेंट में सिर्फ़ नंबर 👇', 560, 460, popIn(T, NM - 0.2, 0.4), t, 0.02, 48);
  } });
  cue(NM, 'pop', { gain: 0.5 });

  outro(add, cue, 11, 12, 'भगवद्गीता · हर श्लोक, अर्थ के साथ');
  return { shots: S, cues: CUES };
}
