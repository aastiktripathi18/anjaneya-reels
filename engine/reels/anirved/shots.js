// ANIRVED — the night Hanuman nearly lost heart (Valmiki, Sundara Kanda 12). CHHAYA shadow-puppet style.
// The lamps carry the emotion: they dim as he despairs and relight word by word with "अनिर्वेदः श्रियो मूलम्".
import { ctx, W, H, clamp, lerp, eo, eio, eob, rnd, TAU } from './core/lib.js';
import { Wd, lineWords } from './core/timing.js';
import { IMG } from './core/brand.js';
import { screen, puppet, rod, hanumanP, waves, moonP } from './puppet.js';
import { bearHead, vanaraHead, armyRow, sitaP, ashokaTree, palaceP, diyaP, roots, cloudP } from './puppet2.js';
import { P, piece, holeRow } from './puppet.js';
const rampartP = () => (holes) => { piece(() => { ctx.beginPath(); ctx.moveTo(-760, 0); for (let x = -760; x < 760; x += 80) { ctx.lineTo(x, -40); ctx.lineTo(x + 40, -40); ctx.lineTo(x + 40, 0); ctx.lineTo(x + 80, 0); } ctx.lineTo(760, 400); ctx.lineTo(-760, 400); ctx.closePath(); }, '#5A3A55'); holeRow(holes, [[-720, 60], [720, 60]], 60, 7); holeRow(holes, [[-700, 160], [700, 160]], 90, 5); };
const wall = (y, t) => puppet(rampartP(), { x: 540, y, s: 1, glow: 0.35 });
import { txt, appear, popIn } from './kit2.js';

const ease = (t, a, b) => eio(clamp((t - a) / (b - a)));
const bob = (t, a = 6, f = 1.3, p = 0) => Math.sin(t * f + p) * a;
function tag(s, x, y, k, t, rot = -0.04, size = 46) {
  if (k <= 0) return; ctx.save(); ctx.translate(x, y + bob(t, 3, 2)); ctx.rotate(rot + Math.sin(t * 1.7) * 0.02); ctx.scale(k, k);
  ctx.strokeStyle = 'rgba(40,15,5,0.7)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(0, -size * 1.6); ctx.lineTo(0, -size * 0.8); ctx.stroke();
  ctx.font = `700 ${size}px NotoDeva`; const w = ctx.measureText(s).width + size;
  ctx.fillStyle = '#F3E2BE'; ctx.beginPath(); ctx.moveTo(-w / 2, -size * 0.8); ctx.lineTo(w / 2, -size * 0.8); ctx.lineTo(w / 2 - 6, size * 0.75); ctx.lineTo(-w / 2 + 4, size * 0.78); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = '#3B1A08'; ctx.lineWidth = 3; ctx.stroke(); ctx.fillStyle = '#3B1A08'; ctx.beginPath(); ctx.arc(0, -size * 0.55, 4, 0, TAU); ctx.fill();
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#2A0E00'; ctx.fillText(s, 0, size * 0.1); ctx.restore();
}
// leather-cut text: dark ink multiplied into the screen + a thin glow edge
function leatherText(s, x, y, k, size = 120, col = '#4A1408') {
  if (k <= 0) return; ctx.save(); ctx.globalCompositeOperation = 'multiply'; txt(s, x, y, { size, font: 'NotoDeva', weight: 700, color: col, alpha: clamp(k) }); ctx.restore();
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; txt(s, x, y, { size, font: 'NotoDeva', weight: 700, color: 'rgba(0,0,0,0)', stroke: `rgba(255,200,110,${0.5 * clamp(k)})`, sw: 3 }); ctx.restore();
}
// glowing verse word (hope): golden light words
function lightWords(words, ws, y, T, size = 110) {
  ctx.save(); ctx.font = `700 ${size}px NotoDeva`; const sp = size * 0.3, wid = words.map((w) => ctx.measureText(w).width); const tot = wid.reduce((a, b) => a + b, 0) + sp * (words.length - 1), sc = Math.min(1, 980 / tot); ctx.restore();
  let x = 540 - tot * sc / 2;
  words.forEach((w, i) => { const on = appear(T, ws[Math.min(i, ws.length - 1)].s - 0.05, 0.25), cx = x + wid[i] * sc / 2;
    ctx.save(); ctx.translate(cx, y); ctx.scale(sc, sc); ctx.globalCompositeOperation = 'multiply'; txt(w, 0, 0, { size, font: 'NotoDeva', weight: 700, color: '#4A1408', alpha: 0.35 + 0.65 * on }); ctx.restore();
    if (on > 0) { ctx.save(); ctx.translate(cx, y); ctx.scale(sc, sc); ctx.globalCompositeOperation = 'lighter'; ctx.shadowColor = 'rgba(255,190,90,0.9)'; ctx.shadowBlur = 30 * on; txt(w, 0, 0, { size, font: 'NotoDeva', weight: 700, color: `rgba(255,214,120,${0.85 * on})` }); ctx.restore(); }
    x += (wid[i] + sp) * sc; });
}
function sea(t, y0 = 1460, k = 1) {
  puppet(waves(0, '#25507A'), { x: 540 + bob(t, 40, 0.9), y: y0, s: 1, glow: 0.35 * k });
  puppet(waves(35, '#1E4468'), { x: 540 + bob(t, 50, 0.8, 2), y: y0 + 90, s: 1.05, glow: 0.3 * k });
  puppet(waves(0, '#173554'), { x: 540 + bob(t, 60, 0.7, 4), y: y0 + 190, s: 1.1, glow: 0.25 * k });
}
// a strip of palaces that scrolls (pan) — p = pan offset in px
function palaces(t, pan, litFn, y = 1500, s = 1) {
  for (let i = 0; i < 9; i++) { const x = 120 + i * 330 - pan; if (x < -300 || x > W + 300) continue;
    puppet(palaceP({ seed: i + 1, lit: litFn(i), w: 280 + 60 * rnd(i), h: 520 + 180 * rnd(i + 3) }), { x, y: y + bob(t, 3, 0.8, i), s, glow: 0.7 }); }
}

export function buildShots() {
  const S = [], CUES = [];
  const add = (o) => S.push({ zoom: 0, punch: 0, cam: [540, 960], ...o });
  const cue = (t, type, o = {}) => CUES.push({ t: +t.toFixed(3), type, ...o });
  const W2 = (w, l, n = 0) => { const ws = lineWords(l).filter((x) => x.w.replace(/[।,.…"]/g, '') === w); return (ws[n] || ws[0]).s; };

  // S1 · 0–8.1 · HOOK: a close puppet head, bowed, its eye-hole guttering like a failing lamp
  add({ id: 'S01', at: 0, note: 'dim screen; bowed head close; eye flickers; tags सुंदरकांड / वाल्मीकि रामायण', draw(lt, d, t) {
    screen(t, { lamps: 0.42 + 0.06 * Math.sin(t * 3) });
    const fl = 0.35 + 0.25 * Math.max(0, Math.sin(t * 9) * Math.sin(t * 3.1));
    puppet(hanumanP({ t, eye: 1, bow: 0.55, gada: false, armF: [1.4, -1.9] }), { x: 470, y: 2520 + bob(t, 6), s: lerp(2.7, 2.95, ease(lt, 0, d)), glow: fl });
    tag('सुंदरकांड', 540, 260, popIn(lt, 0.1, 0.45), t, -0.04, 50);
    tag('तुलसीदास नहीं — वाल्मीकि', 540, 1680, popIn(lt, W2('वाल्मीकि', 0) - 0.1, 0.45), t, 0.03, 44);
  } });
  cue(0.05, 'heartbeat', { gain: 0.6 }); cue(W2('वाल्मीकि', 0), 'ghanta', { gain: 0.45 });

  // S2 · 8.1–15.85 · the leap over the sea, then searching palace after palace (small form, on the rooftops)
  const LK = W2('लंका', 1), AP = W2('अंतःपुर', 1);
  add({ id: 'S02', at: 8.1, note: 'leap across the waves; pan across Lanka palaces, small Hanuman walking the rooftops; tags', draw(lt, d, t) {
    const T = 8.1 + lt; screen(t, { lamps: 0.85 });
    puppet(moonP(), { x: 840, y: 330 + bob(t, 5, 0.6), s: 0.7, rot: t * 0.05, glow: 0.6 }); rod(840, 410, 880);
    const pan = ease(T, 10.0, 15.8) * 1500;
    palaces(t, pan, () => 1, 1500, 0.9);
    sea(t, 1560, 1);
    const lj = clamp((T - 8.2) / 1.6);
    if (lj < 1) { const x = lerp(-150, 640, lj), y = 1150 - Math.sin(lj * Math.PI) * 700;
      for (let e = 3; e >= 0; e--) { const u = lj - e * 0.05; if (u < 0) continue; const xx = lerp(-150, 640, u), yy = 1150 - Math.sin(u * Math.PI) * 700; puppet(hanumanP({ t, armF: [-0.9, -0.2], armB: [2.8, 0.3], gada: false }), { x: xx, y: yy, s: 0.42, rot: 0.35, alpha: e ? 0.25 : 1, blur: e * 2.5, glow: e ? 0 : 0.5 }); } }
    else { const hx = 560, hy = 1060 + bob(t, 4, 6) ; puppet(hanumanP({ t, walk: t * 7, gada: false, armF: [1.0 + 0.4 * Math.sin(t * 7), -1.2], armB: [2.0 - 0.4 * Math.sin(t * 7), -0.6] }), { x: hx, y: hy, s: 0.32, glow: 0.5 }); rod(hx + 20, hy - 90, hx + 60); }
    tag('लंका', 300, 420, popIn(T, LK - 0.1, 0.4), t, -0.05);
    tag('रावण का अंतःपुर', 760, 640, popIn(T, AP - 0.1, 0.4), t, 0.04, 42);
  } });
  cue(8.15, 'whoosh', { gain: 0.8 }); cue(9.8, 'thud', { gain: 0.5 }); for (let k = 0; k < 9; k++) cue(10.6 + k * 0.6, 'tick', { gain: 0.18 });

  // S3 · 15.85–18.45 · window after window goes dark — no Sita
  const KN = W2('कहीं', 2);
  add({ id: 'S03', at: 15.85, note: 'palace windows go dark one by one; Hanuman still; lamps dim', draw(lt, d, t) {
    const T = 15.85 + lt, dk = ease(T, 16.0, 18.3);
    screen(t, { lamps: lerp(0.85, 0.55, dk) });
    puppet(moonP(), { x: 840, y: 330, s: 0.7, rot: t * 0.05, glow: 0.4 });
    palaces(t, 1500, (i) => 1 - clamp(dk * 1.4 - (i % 4) * 0.12), 1500, 0.9);
    sea(t, 1560, 0.6);
    puppet(hanumanP({ t, gada: false, armF: [1.3, -1.7] }), { x: 560, y: 1060, s: 0.32, glow: 0.4 }); rod(580, 970, 620);
    tag('सीता माता… कहीं नहीं', 540, 330, popIn(T, KN - 0.15, 0.4), t, -0.03, 46);
  } });
  cue(16.1, 'wind', { gain: 0.4 });

  // S4 · 18.45–22.3 · he sits down; his head drops
  const TT = W2('टूटने', 3);
  add({ id: 'S04', at: 18.45, note: 'Hanuman sits on the wall; head bows on "टूटने"; lamps dim further', draw(lt, d, t) {
    const T = 18.45 + lt, bw = ease(T, TT - 0.3, TT + 0.8);
    screen(t, { lamps: lerp(0.55, 0.38, bw) });
    puppet(moonP(), { x: 820, y: 420, s: 0.9, rot: t * 0.03, glow: 0.35 });
    palaces(t, 1300, () => 0, 1700, 0.7);
    wall(1490, t);
    puppet(hanumanP({ t, sit: 1, bow: bw, gada: false, armF: [1.6, -0.9], armB: [1.8, -0.4], eye: 1 - 0.5 * bw }), { x: 430, y: 1330 + bob(t, 3, 0.9), s: 0.7, glow: 0.45 - 0.2 * bw });
    rod(470, 1100, 560); rod(520, 1150 + 40 * bw, 640);
    tag('वाल्मीकि लिखते हैं', 540, 300, popIn(T, W2('वाल्मीकि', 3) - 0.1, 0.4), t, 0.03, 42);
  } });
  cue(TT, 'heartbeat', { gain: 0.6 });

  // S5 · 22.3–31.3 · the thoughts: Jambavan, Angad, the whole army — blurred, far from the screen
  const JB = W2('जाम्बवान', 4), AG = W2('अंगद', 4), VS = W2('वानर', 4);
  add({ id: 'S05', at: 22.3, note: 'bowed Hanuman small; ghost puppets (blurred) of Jambavan, Angad, the army appear above', draw(lt, d, t) {
    const T = 22.3 + lt; screen(t, { lamps: 0.38 });
    const g1 = appear(T, JB - 0.2, 0.6), g2 = appear(T, AG - 0.2, 0.6), g3 = appear(T, VS - 0.2, 0.8);
    if (g1 > 0) puppet(bearHead(), { x: 300, y: 560 + bob(t, 10, 0.7), s: 1.5 + 0.1 * g1, blur: 12, alpha: 0.6 * g1, glow: 0.3, flip: false });
    if (g2 > 0) puppet(vanaraHead(80), { x: 790, y: 640 + bob(t, 10, 0.8, 2), s: 1.6, blur: 12, alpha: 0.6 * g2, glow: 0.3, flip: true });
    if (g3 > 0) puppet(armyRow(9), { x: 540, y: 1060 + bob(t, 6, 0.9), s: 0.9, blur: 9, alpha: 0.55 * g3, glow: 0.25 });
    wall(1700, t);
    puppet(hanumanP({ t, sit: 1, bow: 1, gada: false, armF: [1.6, -0.9], armB: [1.8, -0.4], eye: 0.4 }), { x: 430, y: 1560 + bob(t, 3, 0.9), s: 0.62, glow: 0.25 });
    rod(470, 1360, 560);
    tag('"लौटकर क्या कहूँगा?"', 540, 1880 - 40, popIn(T, W2('लौटकर', 4) - 0.1, 0.4), t, 0, 40);
    tag('जाम्बवान', 300, 300, popIn(T, JB, 0.4) * 0.9, t, -0.05, 38); tag('अंगद', 790, 380, popIn(T, AG, 0.4) * 0.9, t, 0.05, 38); tag('वानर सेना', 540, 860, popIn(T, VS, 0.4) * 0.9, t, 0, 38);
  } });
  cue(JB, 'chimes', { gain: 0.35 }); cue(AG, 'chimes', { gain: 0.35 }); cue(VS, 'wind', { gain: 0.5 });

  // S6 · 31.3–38.35 · even the Sankatmochan: alone under the moon; a dark cloud covers it on "निराशा"
  const SM = W2('संकटमोचन', 5), NR = W2('निराशा', 5);
  add({ id: 'S06', at: 31.3, note: 'tiny seated Hanuman under a huge moon; "संकटमोचन" cut text; despair cloud covers the moon', draw(lt, d, t) {
    const T = 31.3 + lt, cl = ease(T, NR - 0.4, NR + 1.0);
    screen(t, { lamps: lerp(0.45, 0.28, cl) });
    puppet(moonP(), { x: 540, y: 720, s: 2.6, rot: t * 0.02, glow: 0.5 * (1 - cl) });
    puppet(cloudP(4), { x: lerp(-400, 560, cl), y: 720, s: 1.6, blur: 18, alpha: 0.85 * cl, glow: 0 });
    wall(1715, t);
    puppet(hanumanP({ t, sit: 1, bow: 1, gada: false, armF: [1.6, -0.9], armB: [1.8, -0.4], eye: 0.4 }), { x: 520, y: 1620, s: 0.42, glow: 0.2 });
    leatherText('संकटमोचन', 540, 1260, appear(T, SM - 0.05, 0.35) * (1 - appear(T, NR - 0.2, 0.4)), 130);
    leatherText('को भी निराशा', 540, 1260, appear(T, NR - 0.05, 0.35), 110, '#2A0A18');
  } });
  cue(SM, 'ghanta', { gain: 0.45 }); cue(NR, 'boom', { gain: 0.35 });

  // S7 · 38.35–45.7 · he lifts his head; one lamp brightens; the eye-hole relights
  const BK = W2('बात', 6), SR = W2('श्लोक', 6);
  add({ id: 'S07', at: 38.35, note: 'head lifts on "फिर"; eye glows on "बात कही"; lamps 0.3 → 0.6; tag सुंदरकांड सर्ग 12', draw(lt, d, t) {
    const T = 38.35 + lt, up = ease(T, W2('फिर', 6), W2('फिर', 6) + 1.2), ey = appear(T, BK - 0.1, 0.5);
    screen(t, { lamps: lerp(0.3, 0.62, ease(T, 39.0, 44.5)) });
    wall(1712, t);
    puppet(hanumanP({ t, sit: 1, bow: 1 - up, gada: false, armF: [1.6, -0.9], armB: [1.8, -0.4], eye: 0.5 + 0.5 * ey }), { x: 420, y: 1500 + bob(t, 3, 0.9), s: 0.95, glow: 0.3 + 0.9 * ey });
    rod(470, 1180, 560); rod(540, 1250, 660);
    tag('वाल्मीकि रामायण · सुंदरकांड · सर्ग 12', 540, 330, popIn(T, SR - 0.1, 0.45), t, -0.02, 40);
  } });
  cue(BK, 'shimmer', { gain: 0.6 });

  // S8 · 45.7–50.0 · verse line 1 — each word lights a lamp
  add({ id: 'S08', at: 45.7, note: 'अनिर्वेदः श्रियो मूलम् / अनिर्वेदः परं सुखम् — light-words; lamps light word by word', draw(lt, d, t) {
    const T = 45.7 + lt, ws = lineWords(7), nOn = ws.filter((w) => T >= w.s).length;
    screen(t, { lamps: 0.45 + 0.55 * nOn / ws.length, heat: 0.15 * nOn / ws.length });
    wall(1835, t);
    puppet(hanumanP({ t, sit: 1, bow: 0, gada: false, armF: [-0.6, -1.3], armB: [1.8, -0.4], eye: 1 }), { x: 540, y: 1700, s: 0.6, glow: 0.8 });
    lightWords(['अनिर्वेदः', 'श्रियो', 'मूलम्'], ws.slice(0, 3), 760, T, 120);
    lightWords(['अनिर्वेदः', 'परं', 'सुखम्'], ws.slice(3), 940, T, 120);
  } });
  lineWords(7).forEach((w) => cue(w.s, 'bead', { gain: 0.5 })); cue(45.75, 'ghanta', { gain: 0.6 });

  // S9 · 50.0–56.2 · meaning: roots grow ("जड़"), a flower opens ("सुख")
  const JD = W2('जड़', 8), SK = W2('सुख', 8);
  add({ id: 'S09', at: 50.0, note: 'sapling: roots grow & glow on "जड़"; flower blooms on "सुख"; tags', draw(lt, d, t) {
    const T = 50.0 + lt; screen(t, { lamps: 1 });
    puppet(roots(ease(T, 50.3, JD + 0.6), ease(T, SK - 0.2, SK + 0.6)), { x: 540, y: 1150, s: 1.4, glow: 0.9 });
    tag('निराश न होना = सफलता की जड़', 540, 380, popIn(T, W2('सफलता', 8) - 0.1, 0.4), t, -0.02, 40);
    tag('= सबसे बड़ा सुख', 540, 1700, popIn(T, SK - 0.1, 0.4), t, 0.03, 46);
  } });
  cue(JD, 'chimes', { gain: 0.5 }); cue(SK, 'shimmer', { gain: 0.6 });

  // S10 · 56.2–60.3 · verse line 2
  add({ id: 'S10', at: 56.2, note: 'अनिर्वेदो हि सततं / सर्वार्थेषु प्रवर्तकः', draw(lt, d, t) {
    const T = 56.2 + lt, ws = lineWords(9); screen(t, { lamps: 1, heat: 0.2 });
    wall(1835, t);
    puppet(hanumanP({ t, sit: 1, gada: false, armF: [-0.6, -1.3], armB: [1.8, -0.4] }), { x: 540, y: 1700, s: 0.6, glow: 0.8 });
    lightWords(['अनिर्वेदो', 'हि', 'सततं'], ws.slice(0, 3), 760, T, 120);
    lightWords(['सर्वार्थेषु', 'प्रवर्तकः'], ws.slice(3), 940, T, 120);
  } });
  lineWords(9).forEach((w) => cue(w.s, 'bead', { gain: 0.5 }));

  // S11 · 60.3–64.9 · he stands; the mace rises on "शक्ति"; he grows (pulled back from the screen)
  const SH = W2('शक्ति', 10);
  add({ id: 'S11', at: 60.3, note: 'stands up; mace raised on "शक्ति"; grows with blur then snaps sharp', draw(lt, d, t) {
    const T = 60.3 + lt, st = T > 60.9, g = ease(T, SH - 0.6, SH + 0.3), sn = appear(T, SH + 0.35, 0.15);
    screen(t, { lamps: 1, heat: 0.7 * g * (1 - 0.5 * sn) });
    const s = lerp(0.62, 1.25, g) * lerp(1, 0.92, sn), blur = 12 * g * (1 - sn);
    puppet(rampartP(), { x: 540, y: 1790, s: 1, glow: 0.35, alpha: 1 - g });
    puppet(hanumanP({ t, sit: st ? 0 : 1, gadaUp: g, armF: [lerp(1.2, -0.4, g), lerp(-1.6, -0.6, g)] }), { x: lerp(500, 520, g), y: lerp(1650, 1900, g), s, blur, glow: 0.6 + 0.6 * sn });
    rod(560, 1700 - 600 * s, 680, 2100, blur);
    tag('हमेशा आगे बढ़ाने वाली शक्ति', 540, 300, popIn(T, W2('आगे', 10) - 0.1, 0.4), t, -0.03, 40);
  } });
  cue(60.9, 'thud', { gain: 0.5 }); cue(SH - 0.6, 'riser', { gain: 0.6 }); cue(SH + 0.35, 'boom', { gain: 0.7 });

  // S12 · 64.9–71.65 · searching again — running across the same rooftops
  const PD = W2('पहले', 12);
  add({ id: 'S12', at: 64.9, note: 'running across the rooftops again; tag "उन्हीं जगहों पर फिर से"', draw(lt, d, t) {
    const T = 64.9 + lt; screen(t, { lamps: 1 });
    puppet(moonP(), { x: 840, y: 330, s: 0.7, rot: t * 0.05, glow: 0.6 });
    palaces(t, 1500 - ease(T, 65.0, 71.6) * 1500, (i) => 0.6, 1500, 0.9);
    sea(t, 1560, 1);
    const hx = 560, hy = 1050 + Math.abs(Math.sin(t * 10)) * -20; puppet(hanumanP({ t, walk: t * 11, gada: false, armF: [0.6 + 0.6 * Math.sin(t * 11), -1.0], armB: [2.2 - 0.6 * Math.sin(t * 11), -0.5] }), { x: hx, y: hy, s: 0.34, rot: 0.12, glow: 0.6 });
    puppet(hanumanP({ t, walk: t * 11 - 0.6, gada: false }), { x: hx - 70, y: hy, s: 0.34, rot: 0.12, alpha: 0.25, blur: 4, glow: 0 });
    rod(hx + 20, hy - 90, hx + 60);
    tag('फिर से', 300, 420, popIn(T, W2('फिर', 11) - 0.1, 0.4), t, -0.05, 50);
    tag('उन्हीं जगहों पर भी', 760, 560, popIn(T, PD - 0.3, 0.4), t, 0.04, 42);
  } });
  for (let k = 0; k < 10; k++) cue(65.2 + k * 0.6, 'tick', { gain: 0.2 });

  // S13 · 71.65–77.5 · the Ashoka grove: Sita beneath the tree; Hanuman in the branches
  const AS = W2('अशोक', 13), ST = W2('सीता', 13);
  add({ id: 'S13', at: 71.65, note: 'Ashoka tree; Sita seated beneath; small Hanuman hidden in the branches; tags', draw(lt, d, t) {
    const T = 71.65 + lt, rv = appear(T, ST - 0.2, 0.6);
    screen(t, { lamps: 1, heat: 0.25 * rv });
    puppet(moonP(), { x: 880, y: 300, s: 0.6, rot: t * 0.05, glow: 0.6 });
    puppet(ashokaTree({ t }), { x: 480, y: 1500 + bob(t, 4, 0.7), s: 1.15, glow: 0.7 });
    puppet(sitaP({ bow: 0.5, t }), { x: 760, y: 1700 + bob(t, 3, 0.8), s: 0.95, glow: 0.4 + 0.6 * rv, flip: true });
    puppet(hanumanP({ t, sit: 1, gada: false, armF: [0.2, -1.4], eye: 1 }), { x: 300, y: 1060 + bob(t, 4, 1.2), s: 0.3, glow: 0.6 });
    rod(320, 1000, 380); rod(760, 1500, 820);
    tag('अशोक वाटिका', 300, 340, popIn(T, AS - 0.1, 0.4), t, -0.04, 46);
    tag('सीता माता', 790, 1180, popIn(T, ST - 0.1, 0.4), t, 0.03, 46);
  } });
  cue(AS, 'chimes', { gain: 0.5 }); cue(ST, 'ghanta', { gain: 0.6 }); cue(ST + 0.1, 'shimmer', { gain: 0.5 });

  // S14 · 77.5–85.95 · greatness: despair came — and could not stop him
  const N1 = W2('निराशा', 14), RK = W2('रोक', 15);
  add({ id: 'S14', at: 77.5, note: 'despair cloud drifts in on "निराशा"; Hanuman walks straight through it on "रोक नहीं पाई"', draw(lt, d, t) {
    const T = 77.5 + lt, ci = ease(T, N1 - 0.5, N1 + 0.8), wk = ease(T, RK - 0.9, RK + 0.9);
    screen(t, { lamps: lerp(1, 0.7, ci * (1 - wk)) });
    puppet(cloudP(7), { x: lerp(1400, 620, ci) - 1400 * wk * 0, y: 1150, s: 1.8, blur: 14, alpha: 0.85 * ci * (1 - 0.8 * wk), glow: 0 });
    const hx = lerp(300, 820, wk);
    puppet(hanumanP({ t, walk: wk > 0 && wk < 1 ? t * 7 : 0, gadaUp: 0.4 }), { x: hx, y: 1560, s: 0.72, glow: 0.7 });
    rod(hx + 40, 1300, hx + 120);
    leatherText('महानता', 540, 360, appear(T, W2('महानता', 14) - 0.1, 0.35), 110);
    tag('निराशा आई…', 300, 620, popIn(T, N1 - 0.05, 0.4), t, -0.04, 46);
    tag('…पर रोक नहीं पाई', 760, 760, popIn(T, RK - 0.1, 0.4), t, 0.04, 46);
  } });
  cue(N1, 'wind', { gain: 0.6 }); cue(RK, 'whoosh', { gain: 0.7 }); cue(RK + 0.6, 'ghanta', { gain: 0.5 });

  // S15 · 85.95–94.4 · you: a diya, guttering on "थक गए", bright on "एक बार और देखिए"; the line again
  const TH = W2('थक', 16), EB = W2('एक', 17), AN = W2('अनिर्वेदः', 17);
  add({ id: 'S15', at: 85.95, note: 'diya: flame shrinks on "थक गए", flares on "एक बार और देखिए"; title अनिर्वेदः श्रियो मूलम्', draw(lt, d, t) {
    const T = 85.95 + lt, dim = ease(T, TH - 0.3, TH + 0.6), up = ease(T, EB - 0.1, EB + 0.6);
    const f = lerp(lerp(0.8, 0.25, dim), 1.3, up);
    screen(t, { lamps: lerp(lerp(0.75, 0.3, dim), 1, up), heat: 0.4 * up });
    puppet(diyaP(f, t), { x: 540, y: 1300, s: 1.6, glow: 1 });
    rod(540, 1420, 560);
    tag('थक गए हैं?', 540, 520, popIn(T, TH - 0.1, 0.4) * (1 - appear(T, EB - 0.1, 0.3)), t, -0.03, 50);
    tag('एक बार और देखिए', 540, 520, popIn(T, EB - 0.05, 0.4) * (1 - appear(T, AN - 0.2, 0.3)), t, 0.03, 50);
    if (T > AN - 0.2) lightWords(['अनिर्वेदः', 'श्रियो', 'मूलम्'], lineWords(17).slice(4), 560, T, 120);
  } });
  cue(TH, 'wind', { gain: 0.35 }); cue(EB, 'fire', { gain: 0.4 }); cue(EB, 'shimmer', { gain: 0.6 }); lineWords(17).slice(4).forEach((w) => cue(w.s, 'bead', { gain: 0.45 }));

  // S16 · 94.4–98.2 · share it
  const HR = W2('हार', 18);
  add({ id: 'S16', at: 94.4, note: 'Hanuman standing with mace raised; tag "उसे भेजिए जो आज हार मानने वाला है"', draw(lt, d, t) {
    const T = 94.4 + lt; screen(t, { lamps: 1 });
    puppet(hanumanP({ t, gadaUp: 1, armF: [-0.4, -0.6], eye: 1 }), { x: 520, y: 1800 + bob(t, 6, 1.3), s: 0.95, glow: 0.8 });
    rod(600, 1300, 720);
    tag('इसे भेजिए उसे…', 540, 330, popIn(T, W2('भेजिए', 18) - 0.2, 0.4), t, -0.03, 48);
    tag('जो आज हार मानने वाला है', 540, 520, popIn(T, HR - 0.15, 0.4), t, 0.03, 44);
  } });
  cue(HR, 'pop', { gain: 0.5 });

  // S17 · 98.2–101.85 · the app (in leather) ; S18 · end
  const AJ = W2('अंजनेय', 19);
  add({ id: 'S17', at: 98.2, note: 'app icon on the screen + leather title + tag', draw(lt, d, t) {
    const T = 98.2 + lt; screen(t, { lamps: 1 });
    const p = popIn(T, 98.35, 0.5); if (p > 0) { ctx.save(); ctx.translate(540, 760); ctx.scale(p, p); ctx.globalCompositeOperation = 'multiply'; ctx.beginPath(); ctx.roundRect(-170, -170, 340, 340, 80); ctx.clip(); ctx.drawImage(IMG.icon, -170, -170, 340, 340); ctx.restore(); }
    leatherText('अंजनेय', 540, 1080, appear(T, AJ - 0.2, 0.35), 140);
    tag('सुंदरकांड · पूरी रामकथा', 540, 1300, popIn(T, 98.4, 0.4), t, -0.02, 44);
  } });
  cue(AJ, 'shimmer', { gain: 0.5 });
  const APs = W2('App', 20), PL = W2('Play', 20);
  add({ id: 'S18', at: 101.85, note: 'App Store / Play Store tags', draw(lt, d, t) {
    const T = 101.85 + lt; screen(t, { lamps: 1 });
    ctx.save(); ctx.translate(540, 700); ctx.globalCompositeOperation = 'multiply'; ctx.beginPath(); ctx.roundRect(-140, -140, 280, 280, 64); ctx.clip(); ctx.drawImage(IMG.icon, -140, -140, 280, 280); ctx.restore();
    leatherText('अंजनेय', 540, 960, 1, 120);
    tag('App Store पर उपलब्ध', 540, 1200, popIn(T, APs - 0.1, 0.4), t, -0.02, 50);
    tag('Play Store · जल्द', 540, 1400, popIn(T, PL - 0.1, 0.4), t, 0.03, 44);
  } });
  cue(APs, 'pop', { gain: 0.6 }); cue(PL, 'pop', { gain: 0.5 }); cue(PL + 0.4, 'bell', { gain: 0.6 });
  return { shots: S, cues: CUES };
}
