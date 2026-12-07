// SUKH — Gita 18.37–39: the three kinds of happiness. CHHAYA style.
// Signature device: the "सुख-पट्टी" — a leather strip from शुरू to अंत whose colour runs poison→nectar (सात्त्विक),
// nectar→poison (राजसिक) or grey→grey (तामसिक). A lamp-bead travels along it.
import { ctx, W, H, clamp, lerp, TAU } from './core/lib.js';
import { lineWords } from './core/timing.js';
import { screen, puppet, rod } from './puppet.js';
import { L, piece, hole, rosette } from './puppet.js';
import { humanP, MANAV, KRISHNA } from './puppet3.js';
import { appear, popIn, txt } from './kit2.js';
import { ease, bob, W2, tag, leatherText, lightWords, ground, glowAt, redWash, phoneP, cotP, blanketP, potP, outro } from './chh.js';

const POISON = [46, 110, 60], NECTAR = [240, 190, 70], GREY = [120, 110, 100];
const mix = (a, b, k) => a.map((v, i) => Math.round(lerp(v, b[i], k)));
const man = (o = {}) => humanP(MANAV, o);
// the strip. from/to = rgb; k = drawn-in 0..1; m = bead position 0..1
function strip(y, from, to, k, m, t, labels = ['शुरू', 'अंत']) {
  if (k <= 0) return; const x0 = 120, x1 = 960, w = (x1 - x0) * clamp(k);
  ctx.save(); ctx.globalCompositeOperation = 'multiply';
  const g = ctx.createLinearGradient(x0, 0, x1, 0); g.addColorStop(0, `rgb(${from})`); g.addColorStop(1, `rgb(${to})`);
  ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(x0, y - 34, w, 68, 20); ctx.fill(); ctx.strokeStyle = L.ink; ctx.lineWidth = 6; ctx.stroke(); ctx.restore();
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 14; i++) { const x = x0 + 30 + i * 60; if (x > x0 + w - 20) break; ctx.fillStyle = 'rgba(255,220,150,0.35)'; ctx.beginPath(); ctx.arc(x, y, 5, 0, TAU); ctx.fill(); } ctx.restore();
  if (k >= 1 && m >= 0) { const bx = lerp(x0 + 30, x1 - 30, clamp(m)), c = mix(from, to, clamp(m)); glowAt(bx, y, 90, 0.9, '255,235,170'); ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgb(${c})`; ctx.beginPath(); ctx.arc(bx, y, 20, 0, TAU); ctx.fill(); ctx.restore(); }
  leatherText(labels[0], x0 + 60, y + 90, k, 44); leatherText(labels[1], x1 - 60, y + 90, k, 44);
}
// a leather medallion with a number
function disc(n, x, y, k, t, hot = 0) {
  if (k <= 0) return;
  puppet((holes) => { piece(() => { ctx.beginPath(); ctx.arc(0, 0, 90, 0, TAU); }, '#C88A3A'); for (let i = 0; i < 12; i++) { const a = i * TAU / 12; hole(holes, Math.cos(a) * 72, Math.sin(a) * 72, 6); } }, { x, y: y + bob(t, 4, 1.6, x), s: k, glow: 0.4 + 0.6 * hot });
  { const yy = y + bob(t, 4, 1.6, x) + 8; ctx.save(); ctx.globalCompositeOperation = 'multiply'; txt(n, x, yy, { size: 110 * k, font: 'Jakarta', weight: 700, color: '#4A1408' }); ctx.restore(); }
}
function bigName(s, k, y = 470) { leatherText(s, 540, y, k, 120); glowAt(540, y, 460, 0.3 * k); }

export function buildShots() {
  const S = [], CUES = [];
  const add = (o) => S.push({ zoom: 0, punch: 0, cam: [540, 960], ...o });
  const cue = (t, type, o = {}) => CUES.push({ t: +t.toFixed(3), type, ...o });

  // S01 · hook: one pot that is poison first, one that is nectar first … and turns to poison
  const Z1 = W2('ज़हर', 0, 0), AM = W2('अमृत', 0), BA = W2('बाद', 0), Z2 = W2('ज़हर', 0, 1);
  add({ id: 'S01', at: 0, note: 'two kalash; left green "पहले ज़हर"; right gold "पहले अमृत" turns green on "बाद में ज़हर"', draw(lt, d, t) {
    const T = lt, a = appear(T, 0.2, 0.4), b = appear(T, AM - 0.3, 0.4), turn = ease(T, BA, Z2 + 0.4);
    screen(t, { lamps: 0.6 + 0.4 * a });
    puppet(potP(`rgb(${POISON})`), { x: 280, y: 1300 + bob(t, 5), s: 1.1 * a, glow: 0.5 });
    puppet(potP(`rgb(${mix(NECTAR, POISON, turn)})`), { x: 800, y: 1300 + bob(t, 5, 1.3, 2), s: 1.1 * b, glow: 0.7 * (1 - turn) + 0.2 });
    glowAt(800, 1200, 320, 0.5 * b * (1 - turn));
    ground(1460);
    tag('पहले ज़हर', 280, 900, popIn(T, Z1 - 0.1, 0.4), t, -0.05, 54, '#CFE0C0');
    tag('पहले अमृत', 800, 880, popIn(T, AM - 0.1, 0.4), t, 0.04, 54);
    tag('बाद में ज़हर', 800, 1050, popIn(T, Z2 - 0.1, 0.4), t, -0.03, 50, '#CFE0C0');
    tag('कुछ खुशियाँ…', 540, 420, popIn(T, 0.25, 0.4), t, -0.02, 66);
  } });
  cue(0.1, 'fire', { gain: 0.3 }); cue(Z1, 'thud', { gain: 0.5 }); cue(AM, 'shimmer', { gain: 0.5 }); cue(Z2, 'boing', { gain: 0.4 });

  // S02 · Gita 18: Krishna divides sukh into three
  const GI = W2('गीता', 1), TI = W2('तीन', 1);
  add({ id: 'S02', at: 5.75, note: 'Krishna; tag गीता · अध्याय 18; three numbered discs pop on तीन', draw(lt, d, t) {
    const T = 5.75 + lt; screen(t, { lamps: 1, heat: 0.2 });
    puppet(humanP(KRISHNA, { bless: true }), { x: 620, y: 1440, s: 0.78, glow: 0.8, flip: true }); rod(580, 1200, 540);
    tag('गीता · अध्याय 18', 540, 380, popIn(T, GI - 0.05, 0.45), t, -0.03, 62);
    ['1', '2', '3'].forEach((n, i) => disc(n, 230 + i * 310, 720, popIn(T, TI - 0.1 + i * 0.18, 0.4), t));
  } });
  cue(GI, 'ghanta', { gain: 0.6 }); [0, 1, 2].forEach((i) => cue(TI + i * 0.18, 'pop', { gain: 0.5 }));

  // S03 · verse 18.37 first half
  add({ id: 'S03', at: 10.2, note: 'disc १ + verse यत्तदग्रे विषमिव / परिणामेऽमृतोपमम् lighting up', draw(lt, d, t) {
    const T = 10.2 + lt; screen(t, { lamps: 1, heat: 0.2 }); const ws = lineWords(2);
    disc('1', 540, 1250, popIn(T, W2('पहला', 2) - 0.1, 0.4), t, 1);
    lightWords(['यत्तदग्रे', 'विषमिव'], ws.slice(1, 3), 560, T, 104);
    lightWords(['परिणामेऽमृतोपमम्'], ws.slice(3, 4), 730, T, 104);
  } });
  cue(W2('पहला', 2), 'pop', { gain: 0.5 }); cue(W2('परिणामेऽमृतोपमम्', 2), 'chimes', { gain: 0.5 });

  // S04 · सात्त्विक: poison→nectar; the morning run, study, the hard conversation
  const SH = W2('शुरू', 3), AN = W2('अंत', 3), DA = W2('दौड़', 3), PA = W2('पढ़ाई', 3), BT = W2('बातचीत', 3), SA = W2('सात्त्विक', 3);
  add({ id: 'S04', at: 14.3, note: 'strip green→gold; man walking, glow grows; tags दौड़ / पढ़ाई / मुश्किल बातचीत; name सात्त्विक', draw(lt, d, t) {
    const T = 14.3 + lt, m = ease(T, SH, SA), nm = appear(T, SA - 0.1, 0.4);
    screen(t, { lamps: 0.6 + 0.4 * m, heat: 0.4 * nm });
    strip(1640, POISON, NECTAR, ease(T, SH - 0.2, AN + 0.3), m, t);
    puppet(man({ walk: t * 6, armF: [1.1 + 0.3 * Math.sin(t * 6), -0.9], armB: [1.9 - 0.3 * Math.sin(t * 6), -0.5] }), { x: lerp(330, 760, m), y: 1150 + bob(t, 8, 12), s: 0.62, glow: 0.3 + 0.8 * m });
    glowAt(lerp(330, 760, m), 1000, 300, 0.5 * m);
    tag('सुबह की दौड़', 260, 330, popIn(T, DA - 0.4, 0.4), t, -0.06, 46);
    tag('पढ़ाई', 820, 360, popIn(T, PA - 0.1, 0.4), t, 0.05, 50);
    tag('मुश्किल बातचीत', 540, 530, popIn(T, BT - 0.2, 0.4), t, -0.03, 46);
    disc('1', 170, 1430, appear(T, SA - 0.2, 0.3), t, nm); bigName('सात्त्विक', nm, 740);
  } });
  cue(SH, 'riser', { gain: 0.3 }); cue(DA, 'tick', { gain: 0.5 }); cue(PA, 'tick', { gain: 0.5 }); cue(BT, 'tick', { gain: 0.5 }); cue(SA, 'chimes', { gain: 0.7 });

  // S05 · राजसिक: nectar→poison; midnight junk food, shopping, "one more episode"
  const DU = W2('दूसरा', 4), JF = W2('जंक', 4), SP = W2('शॉपिंग', 4), EP = W2('एपिसोड', 4), RA = W2('राजसिक', 4), S5 = W2('शुरू', 4);
  add({ id: 'S05', at: 22.1, note: 'strip gold→green; man on phone at night, glow fades into red; tags; name राजसिक', draw(lt, d, t) {
    const T = 22.1 + lt, m = ease(T, S5, RA), nm = appear(T, RA - 0.1, 0.4);
    screen(t, { lamps: lerp(0.95, 0.45, m), tint: 0.3 * m }); redWash(0.55 * m);
    disc('2', 540, 520, popIn(T, DU - 0.1, 0.4) * (1 - nm), t);
    strip(1640, NECTAR, POISON, ease(T, S5 - 0.2, S5 + 0.8), m, t);
    const X = 500, Y = 1300, s = 0.72;
    puppet(man({ armF: [0.3, -1.6] }), { x: X, y: Y + bob(t, 4), s, glow: 0.7 * (1 - m) + 0.2 });
    puppet(phoneP(1, t), { x: X + 217 * s, y: Y - 415 * s + bob(t, 4), s: 0.7, rot: -0.25, glow: 0.9 });
    glowAt(X + 160 * s, Y - 400 * s, 260, 0.4, '200,230,255');
    tag('आधी रात का जंक फ़ूड', 300, 760, popIn(T, JF - 0.4, 0.4), t, -0.05, 42, '#CFE0C0');
    tag('बिना सोचे शॉपिंग', 800, 840, popIn(T, SP - 0.3, 0.4), t, 0.05, 42, '#CFE0C0');
    tag('"बस एक और एपिसोड"', 540, 660, popIn(T, EP - 0.5, 0.4), t, -0.02, 50, '#CFE0C0');
    bigName('राजसिक', nm, 470);
  } });
  cue(DU, 'pop', { gain: 0.5 }); cue(JF, 'tock', { gain: 0.5 }); cue(SP, 'tock', { gain: 0.5 }); cue(EP, 'tock', { gain: 0.5 }); cue(RA, 'thud', { gain: 0.7 });

  // S06 · तामसिक: grey from start to end; asleep, numb
  const TI3 = W2('तीसरा', 5), BE = W2('बेहोश', 5), NI = W2('नींद', 5), AL = W2('आलस', 5), LA = W2('लापरवाही', 5), TA = W2('तामसिक', 5);
  add({ id: 'S06', at: 32.1, note: 'dim grey; man asleep on cot; strip grey→grey; tags नींद / आलस / लापरवाही; name तामसिक', draw(lt, d, t) {
    const T = 32.1 + lt, nm = appear(T, TA - 0.1, 0.4);
    screen(t, { lamps: 0.4, tint: 0.6 });
    ctx.save(); ctx.globalCompositeOperation = 'saturation'; ctx.fillStyle = `rgba(128,128,128,${0.75})`; ctx.fillRect(0, 0, W, H); ctx.restore();
    disc('3', 540, 520, popIn(T, TI3 - 0.1, 0.4) * (1 - nm), t);
    puppet(cotP(), { x: 520, y: 1320, s: 1, glow: 0.2 });
    puppet(man({ eye: 0.05 }), { x: 560, y: 1230, s: 0.72, rot: -Math.PI / 2, glow: 0.15 });
    puppet(blanketP('#5A5A6A'), { x: 600, y: 1270, s: 1, glow: 0.2 });
    strip(1640, GREY, GREY, ease(T, BE - 0.4, BE + 0.4), (T - BE) / 6, t);
    tag('नींद', 230, 860, popIn(T, NI - 0.1, 0.4), t, -0.06, 54, '#D0D0D0');
    tag('आलस', 540, 800, popIn(T, AL - 0.1, 0.4), t, 0.04, 54, '#D0D0D0');
    tag('लापरवाही', 850, 880, popIn(T, LA - 0.1, 0.4), t, -0.04, 50, '#D0D0D0');
    bigName('तामसिक', nm, 470);
  } });
  cue(TI3, 'pop', { gain: 0.5 }); cue(BE, 'inhale', { gain: 0.4 }); cue(TA, 'tock', { gain: 0.6 });

  // S07 · honestly — which was your biggest sukh today?
  const IM = W2('ईमानदारी', 6), SU = W2('सुख', 6);
  add({ id: 'S07', at: 40.15, note: 'man facing three discs; tag "आज का सबसे बड़ा सुख?"', draw(lt, d, t) {
    const T = 40.15 + lt; screen(t, { lamps: 0.9 });
    puppet(man({ armF: [-0.4, -2.4] }), { x: 540, y: 1400 + bob(t, 4), s: 0.72, glow: 0.5 });
    ['1', '2', '3'].forEach((n, i) => disc(n, 230 + i * 310, 760, 1, t, i === Math.floor((T * 1.5) % 3) ? 1 : 0));
    tag('ईमानदारी से…', 540, 330, popIn(T, IM - 0.05, 0.4), t, -0.02, 54);
    tag('आज का सबसे बड़ा सुख?', 540, 520, popIn(T, SU - 0.4, 0.4), t, 0.02, 56);
  } });
  cue(IM, 'pop', { gain: 0.4 });

  // S08 · CTA: only the number
  const CM = W2('कमेंट', 7), E1 = W2('एक', 7), D2 = W2('दो', 7), T3 = W2('तीन', 7);
  add({ id: 'S08', at: 45.15, note: 'three discs light one by one on एक/दो/तीन; tag कमेंट में सिर्फ़ नंबर', draw(lt, d, t) {
    const T = 45.15 + lt; screen(t, { lamps: 1 });
    tag('कमेंट में सिर्फ़ नंबर 👇', 540, 420, popIn(T, CM - 0.05, 0.4), t, -0.02, 54);
    [E1, D2, T3].forEach((w, i) => disc(['1', '2', '3'][i], 230 + i * 310, 960, 1.15, t, appear(T, w - 0.05, 0.25)));
    [['सात्त्विक', 0], ['राजसिक', 1], ['तामसिक', 2]].forEach(([s, i]) => leatherText(s, 230 + i * 310, 1150, appear(T, [E1, D2, T3][i] - 0.05, 0.3), 50));
  } });
  cue(CM, 'pop', { gain: 0.5 }); cue(E1, 'ping', { gain: 0.5 }); cue(D2, 'ping', { gain: 0.5 }); cue(T3, 'ping', { gain: 0.5 });

  outro(add, cue, 8, 9, 'भगवद्गीता · हर श्लोक, अर्थ के साथ');
  return { shots: S, cues: CUES };
}
