// BANDHU — Gita 6.5: आत्मैव ह्यात्मनो बन्धुरात्मैव रिपुरात्मनः. CHHAYA style.
// Signature: the man's two shadow-doubles — a gold one (friend) and a red one (enemy) — are both HIM.
import { ctx, W, H, clamp, lerp, TAU } from './core/lib.js';
import { screen, puppet, rod } from './puppet.js';
import { humanP, MANAV, KRISHNA } from './puppet3.js';
import { appear, popIn } from './kit2.js';
import { ease, bob, W2, tag, leatherText, verse, ground, glowAt, redWash, strike, phoneP, cotP, blanketP, sunP, moonP, outro, answerTags } from './chh.js';

const GOLD = { ...MANAV, skin: '#F0C060', dhoti: '#E6B03A', pagdi: '#F6D98A', scarf: '#FFF0C0' };
const RED = { ...MANAV, skin: '#B8402A', dhoti: '#6A1A12', pagdi: '#3A0A06', scarf: '#9A1C18' };
const man = (o = {}) => humanP(MANAV, o);
// the man flanked by his two doubles. g, r = 0..1 presence of each double; m = merge (0 apart → 1 inside him)
function trio(t, x, y, s, g, r, m = 0, o = {}) {
  if (g > 0) puppet(humanP(GOLD, { armF: [0.2, -0.4] }), { x: lerp(x - 360, x, m), y: y + bob(t, 6, 1.1), s: s * 1.08, blur: 3 + 4 * (1 - g), alpha: 0.8 * g * (1 - 0.6 * m), glow: 0.9 * g });
  if (r > 0) puppet(humanP(RED, { armF: [0.2, -0.4] }), { x: lerp(x + 360, x, m), y: y + bob(t, 6, 1.1, 2), s: s * 1.08, blur: 3 + 4 * (1 - r), alpha: 0.8 * r * (1 - 0.6 * m), glow: 0.3 * r, flip: true });
  puppet(man(o), { x, y: y + bob(t, 5), s, glow: 0.5 + 0.4 * m });
  rod(x + 20, y - 300 * s, x + 60);
}

export function buildShots() {
  const S = [], CUES = [];
  const add = (o) => S.push({ zoom: 0, punch: 0, cam: [540, 960], ...o });
  const cue = (t, type, o = {}) => CUES.push({ t: +t.toFixed(3), type, ...o });

  // S01 · hook: friend (gold) + enemy (red) … are one man
  const DO = W2('दोस्त', 0), DU = W2('दुश्मन', 0), EK = W2('एक', 0), IN = W2('इंसान', 0);
  add({ id: 'S01', at: 0, note: 'man; gold double on दोस्त, red double on दुश्मन; both merge into him on "एक ही इंसान"', draw(lt, d, t) {
    const T = lt, g = appear(T, DO - 0.15, 0.4), r = appear(T, DU - 0.15, 0.4), m = ease(T, EK - 0.1, IN + 0.2);
    screen(t, { lamps: 0.55 + 0.45 * g }); redWash(r * (1 - m) * 0.8);
    trio(t, 540, 1330, 0.8, g, r, m);
    glowAt(540, 1050, 520, 0.5 * appear(T, IN, 0.2) * (1 - appear(T, IN + 0.5, 0.6)));
    tag('दोस्त', 220, 520, popIn(T, DO - 0.05, 0.4) * (1 - m), t, -0.05, 64);
    tag('दुश्मन', 860, 560, popIn(T, DU - 0.05, 0.4) * (1 - m), t, 0.05, 64, '#E8B8A8');
    tag('एक ही इंसान', 540, 400, popIn(T, EK, 0.45), t, -0.02, 70);
  } });
  cue(0.1, 'fire', { gain: 0.35 }); cue(DO, 'shimmer', { gain: 0.5 }); cue(DU, 'thud', { gain: 0.7 }); cue(EK, 'whoosh', { gain: 0.6 }); cue(IN, 'ghanta', { gain: 0.5 });

  // S02 · …and he is watching this video right now: phone lights his face
  const VI = W2('वीडियो', 1), VO = W2('वो', 1);
  add({ id: 'S02', at: 5.75, note: 'close on the man holding a glowing phone; tag "आप"', draw(lt, d, t) {
    const T = 5.75 + lt; screen(t, { lamps: 0.45 });
    const X = 430, Y = 1700, s = 1.25;
    puppet(man({ armF: [0.3, -1.6] }), { x: X, y: Y + bob(t, 4), s, glow: 0.5 });
    const px = X + 217 * s, py = Y - 415 * s + bob(t, 4);
    puppet(phoneP(1, t), { x: px, y: py, s: 1.0, rot: -0.25, glow: 0.9 });
    glowAt(px - 60, py - 30, 380, 0.45 + 0.1 * Math.sin(t * 6), '200,230,255');
    tag('आप', 840, 480, popIn(T, VO - 0.05, 0.4), t, 0.05, 90);
    tag('इस वक़्त', 820, 700, popIn(T, W2('वक़्त', 1) - 0.1, 0.4), t, -0.04, 48);
  } });
  cue(VO, 'pop', { gain: 0.6 }); cue(VI, 'ping', { gain: 0.35 });

  // S03 · Gita 6.5 — Krishna lit by the lamps
  const GI = W2('भगवद्गीता', 2);
  add({ id: 'S03', at: 8.85, note: 'Krishna puppet rises in; tag भगवद्गीता · अध्याय 6 · श्लोक 5', draw(lt, d, t) {
    const T = 8.85 + lt, k = ease(T, 8.85, 9.6); screen(t, { lamps: 0.6 + 0.4 * k, heat: 0.2 * k });
    puppet(humanP(KRISHNA, { bless: true }), { x: 600, y: lerp(1600, 1350, k), s: 0.85, glow: 0.8, blur: 10 * (1 - k), alpha: 0.4 + 0.6 * k, flip: true });
    rod(560, 1100, 520);
    tag('भगवद्गीता', 540, 380, popIn(T, GI - 0.05, 0.45), t, -0.03, 70);
    tag('अध्याय 6 · श्लोक 5', 540, 560, popIn(T, W2('छठा', 2) - 0.05, 0.45), t, 0.03, 48);
  } });
  cue(GI, 'ghanta', { gain: 0.6 }); cue(9.0, 'riser', { gain: 0.3 });

  // S04 · the verse lights up word by word
  add({ id: 'S04', at: 11.6, note: 'verse in light over small Krishna', draw(lt, d, t) {
    const T = 11.6 + lt; screen(t, { lamps: 1, heat: 0.25 });
    puppet(humanP(KRISHNA, { bless: true }), { x: 600, y: 1480, s: 0.62, glow: 0.7, flip: true });
    verse(3, T, [['आत्मैव', 'ह्यात्मनो', 'बन्धुः'], ['आत्मैव', 'रिपुरात्मनः']], 520, 104, 170);
  } });
  cue(W2('बन्धुः', 3), 'chimes', { gain: 0.5 }); cue(W2('रिपुरात्मनः', 3), 'thud', { gain: 0.5 });

  // S05 · आप ही बंधु … आप ही रिपु
  const BA = W2('बंधु', 4), RI = W2('रिपु', 4);
  add({ id: 'S05', at: 15.5, note: 'man centre; gold double left on बंधु, red double right on रिपु', draw(lt, d, t) {
    const T = 15.5 + lt, g = appear(T, BA - 0.15, 0.4), r = appear(T, RI - 0.15, 0.4);
    screen(t, { lamps: 0.85 }); redWash(0.7 * r);
    trio(t, 540, 1360, 0.78, g, r);
    tag('बंधु', 220, 560, popIn(T, BA - 0.05, 0.4), t, -0.05, 80);
    tag('रिपु', 860, 600, popIn(T, RI - 0.05, 0.4), t, 0.05, 80, '#E8B8A8');
    tag('यानी शत्रु', 860, 790, popIn(T, W2('शत्रु', 4) - 0.1, 0.4), t, -0.04, 44, '#E8B8A8');
  } });
  cue(BA, 'shimmer', { gain: 0.6 }); cue(RI, 'thud', { gain: 0.7 });

  // S06 · not someone outside: strangers at the edges blur away, the light goes to his chest
  const BH = W2('बाहर', 5);
  add({ id: 'S06', at: 19.85, note: 'strangers at both edges blur out on बाहर; glow on his chest', draw(lt, d, t) {
    const T = 19.85 + lt, out = ease(T, BH, BH + 1.0); screen(t, { lamps: 0.85 });
    puppet(humanP({ ...MANAV, pagdi: '#2F7A4C', dhoti: '#7A4A22' }, {}), { x: lerp(140, -200, out), y: 1400, s: 0.7, blur: 2 + 14 * out, alpha: 1 - 0.8 * out, glow: 0.2 });
    puppet(humanP({ ...MANAV, pagdi: '#2C5DA8', dhoti: '#9A6A3A' }, {}), { x: lerp(940, 1280, out), y: 1400, s: 0.7, blur: 2 + 14 * out, alpha: 1 - 0.8 * out, glow: 0.2, flip: true });
    puppet(man({ armF: [-0.4, -2.4] }), { x: 540, y: 1360 + bob(t, 5), s: 0.8, glow: 0.6 });
    glowAt(560, 1150, 260, 0.7 * out);
    tag('बाहर वाला', 540, 430, popIn(T, BH - 0.05, 0.4), t, -0.03, 60); strike(540, 430, 360, ease(T, BH + 0.6, BH + 1.0));
    tag('अंदर वाला', 540, 640, popIn(T, BH + 1.1, 0.4), t, 0.03, 60);
  } });
  cue(BH, 'whoosh', { gain: 0.5 }); cue(BH + 1.1, 'pop', { gain: 0.5 });

  // S07 · night: "कल से पक्का" … morning: still in bed
  const KAL = W2('कल', 6, 0), TAL = W2('टाल', 6), K2 = W2('सुबह', 6);
  add({ id: 'S07', at: 22.7, note: 'moon; man with raised fist, tag "कल से पक्का"; on सुबह: sun, man under blanket, tag "फिर टाल दिया"', draw(lt, d, t) {
    const T = 22.7 + lt, day = ease(T, K2 - 0.3, K2 + 0.5);
    screen(t, { lamps: lerp(0.35, 0.95, day), tint: 0.3 * (1 - day) });
    puppet(moonP(), { x: 820, y: lerp(440, 200, day), s: 0.9, glow: 0.6, alpha: 1 - day });
    puppet(sunP(), { x: 820, y: lerp(900, 420, day), s: 0.9, glow: 0.8, alpha: day });
    if (day < 0.5) { puppet(man({ armF: [-0.8, -0.7] }), { x: 470, y: 1360 + bob(t, 5), s: 0.82, glow: 0.5, alpha: 1 - 2 * day }); rod(490, 1110, 520); }
    if (day > 0.3) { const a = clamp((day - 0.3) / 0.4);
      puppet(cotP(), { x: 520, y: 1520, s: 1, glow: 0.3, alpha: a });
      puppet(man({ eye: 0.1 }), { x: 560, y: 1430, s: 0.72, rot: -Math.PI / 2, glow: 0.3, alpha: a });
      puppet(blanketP(), { x: 600, y: 1470, s: 1, glow: 0.6, alpha: a }); }
    ground(1640);
    tag('"कल से पक्का"', 470, 520, popIn(T, KAL - 0.05, 0.4) * (1 - day), t, -0.04, 64);
    tag('फिर टाल दिया', 540, 600, popIn(T, TAL - 0.1, 0.4), t, 0.03, 64, '#E8B8A8');
  } });
  cue(22.8, 'wind', { gain: 0.25 }); cue(KAL, 'pop', { gain: 0.5 }); cue(K2, 'alarm', { gain: 0.4, dur: 1.0 }); cue(TAL, 'boing', { gain: 0.4 });

  // S08 · the promise thread: gold self holds it, red self snaps it
  const VA = W2('वादा', 7, 0), DST = W2('दोस्त', 7), TO = W2('तोड़ता', 7), DSH = W2('दुश्मन', 7);
  add({ id: 'S08', at: 28.75, note: 'gold self (left) and red self (right) hold a glowing thread = promise; it snaps on तोड़ता', draw(lt, d, t) {
    const T = 28.75 + lt, sn = ease(T, TO, TO + 0.25), r = appear(T, TO - 0.6, 0.4);
    screen(t, { lamps: 0.9 }); redWash(0.6 * r);
    const s = 0.72, Y = 1380;
    puppet(humanP(GOLD, { armF: [0.1, -0.3] }), { x: 230, y: Y + bob(t, 5), s, glow: 0.9 });
    puppet(humanP(RED, { armF: [0.1, -0.3] }), { x: 850, y: Y + bob(t, 5, 1.3, 2), s, glow: 0.3, flip: true });
    // hand of armF [0.1,-0.3] from shoulder (20,-340 incl. torso shift): ≈ (334,-363) local
    const ax = 230 + 334 * s, ay = Y - 363 * s, bx = 850 - 334 * s, by = ay, mx = (ax + bx) / 2;
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = 'rgba(255,220,140,0.9)'; ctx.lineWidth = 6; ctx.shadowColor = 'rgba(255,200,110,1)'; ctx.shadowBlur = 20;
    if (sn <= 0) { ctx.beginPath(); ctx.moveTo(ax, ay); ctx.quadraticCurveTo(mx, ay + 50, bx, by); ctx.stroke(); }
    else { ctx.beginPath(); ctx.moveTo(ax, ay); ctx.quadraticCurveTo(ax + 40, ay + 120 * sn, ax + 20, ay + 200 * sn); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(bx, by); ctx.quadraticCurveTo(bx - 40, by + 120 * sn, bx - 20, by + 200 * sn); ctx.stroke(); }
    ctx.restore();
    if (sn > 0 && sn < 1) glowAt(mx, ay + 40, 220, 0.8 * (1 - sn));
    tag('वादा', 540, 560, popIn(T, VA - 0.05, 0.4), t, -0.02, 70);
    tag('दोस्त', 230, 760, popIn(T, DST - 0.05, 0.4), t, -0.05, 60);
    tag('दुश्मन', 860, 780, popIn(T, DSH - 0.05, 0.4), t, 0.05, 60, '#E8B8A8');
  } });
  cue(VA, 'chimes', { gain: 0.4 }); cue(TO, 'zip', { gain: 0.6 }); cue(TO + 0.05, 'thud', { gain: 0.5 });

  // S09 · उद्धरेदात्मनात्मानं — his gold self lifts him out of the pit
  const UD = W2('उद्धरेदात्मनात्मानं', 8), KH = W2('खुद', 8, 0), UT = W2('उठाना', 8);
  add({ id: 'S09', at: 34.75, note: 'man sunk in a dark pit; gold self above pulls him up by the hand; Sanskrit word glows', draw(lt, d, t) {
    const T = 34.75 + lt, up = ease(T, KH - 0.2, UT + 0.6); screen(t, { lamps: 0.6 + 0.4 * up, heat: 0.3 * up });
    puppet(humanP(GOLD, { armF: [0.9, 0.2] }), { x: 330, y: 1250, s: 0.7, glow: 1, blur: 2 });
    puppet(man({ armF: [-2.2, 0.3] }), { x: 690, y: lerp(1950, 1530, up), s: 0.7, glow: 0.4 + 0.4 * up, flip: true });
    ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = '#3A2414'; ctx.beginPath(); ctx.moveTo(0, 1560); ctx.lineTo(300, 1560); ctx.lineTo(330, 1620); ctx.lineTo(760, 1620); ctx.lineTo(790, 1560); ctx.lineTo(W, 1560); ctx.lineTo(W, H); ctx.lineTo(0, H); ctx.fill(); ctx.restore();
    leatherText('उद्धरेदात्मनात्मानं', 540, 470, appear(T, UD - 0.1, 0.4), 92);
    glowAt(540, 470, 520, 0.35 * appear(T, UD, 0.3));
    tag('खुद को · खुद ही', 540, 660, popIn(T, KH - 0.05, 0.4), t, 0.03, 56);
  } });
  cue(UD, 'chimes', { gain: 0.5 }); cue(KH, 'riser', { gain: 0.4 }); cue(UT, 'shimmer', { gain: 0.6 });

  // S10 · nobody else will lift you: lamps go down to one
  const KO = W2('कोई', 9);
  add({ id: 'S10', at: 40.15, note: 'empty screen, single lamp, man alone; tag कोई और नहीं', draw(lt, d, t) {
    const T = 40.15 + lt; screen(t, { lamps: lerp(0.9, 0.3, ease(T, 40.2, 40.9)) });
    puppet(man({}), { x: 540, y: 1380 + bob(t, 4), s: 0.68, glow: 0.4 });
    tag('कोई और नहीं', 540, 520, popIn(T, KO - 0.05, 0.4), t, -0.03, 72);
  } });
  cue(KO, 'tock', { gain: 0.6 });

  // S11 · CTA: बंधु या रिपु?
  const AJ = W2('आज', 10), CM = W2('कमेंट', 10), BN = W2('बंधु', 10), RP = W2('रिपु', 10);
  add({ id: 'S11', at: 42.2, note: 'trio; tag "आज आप अपने क्या थे?"; answer tags बंधु / रिपु', draw(lt, d, t) {
    const T = 42.2 + lt; screen(t, { lamps: 1 }); redWash(0.4 * appear(T, RP - 0.1, 0.3));
    trio(t, 540, 1560, 0.62, 1, 1);
    tag('आज आप अपने क्या थे?', 540, 380, popIn(T, AJ - 0.05, 0.4), t, -0.02, 56);
    tag('कमेंट करें 👇', 540, 560, popIn(T, CM - 0.05, 0.4), t, 0.02, 44);
    answerTags('बंधु', 'रिपु', T, BN, RP, t, 860);
  } });
  cue(CM, 'pop', { gain: 0.5 }); cue(BN, 'shimmer', { gain: 0.5 }); cue(RP, 'thud', { gain: 0.5 });

  outro(add, cue, 11, 12, 'भगवद्गीता · हर श्लोक, अर्थ के साथ');
  return { shots: S, cues: CUES };
}
