// KAAL — Oppenheimer and the word "काल" (Gita 11.32–33). Flat-vector character style.
// No running captions: small name tags + one big word/verse at the key moments (learned from the 1M-like reference).
import { ctx, W, H, clamp, lerp, eo, eio, eob, rnd, TAU } from './core/lib.js';
import { Wd, lineWords } from './core/timing.js';
import { B, IMG, saffronBg, phone, rise } from './core/brand.js';
import { verseLine } from './reelkit.js';
import { bloom, pill, txt, appear, popIn } from './kit2.js';
import { person, humanHead, KRISHNA, ARJUNA, hatMan, seatedMan } from './chars.js';
import { grad, stars, vignette, shakeXY, desert, explosion, sunIcon, study, tv, battlefield, chariot, cosmos, kaalChakra, hourglass, morph, globe, withOffscreen } from './scenes.js';

const ease = (t, a, b) => eio(clamp((t - a) / (b - a)));
const tagS = (s, x, y, k, col = '#FFD65B', size = 44) => { if (k > 0) pill(s, x, y, { font: 'NotoDeva', size, h: size * 2, padX: size * 0.8, bg: 'rgba(18,10,24,0.78)', fg: col, border: 'rgba(255,214,91,0.45)', sc: k }); };
const bigWord = (s, x, y, k, { size = 150, color = '#FFE08A', font = 'NotoDeva', stroke = '#1A0A04' } = {}) => { if (k > 0) { ctx.save(); ctx.translate(x, y); const sc = 0.85 + 0.15 * eob(clamp(k)); ctx.scale(sc, sc); txt(s, 0, 0, { size, font, weight: 700, color, alpha: clamp(k), stroke, sw: size * 0.09 }); ctx.restore(); } };
function strike(x0, x1, y, k, col = '#E05A47') { if (k <= 0) return; ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = 14; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(lerp(x0, x1, eo(clamp(k))), y - 10 * k); ctx.stroke(); ctx.restore(); }
// Vishwaroop: Krishna with many arms, body filled with the cosmos, sun & moon eyes
const ARMS = [[-2.55, 0.25, 'chakra'], [-0.6, -0.25, 'shankh'], [-2.95, 0.55, 'lotus'], [-0.2, -0.55, 'gada'], [2.75, -0.35, 'chakra'], [0.4, 0.35, 'lotus'], [-2.2, -0.2, null], [-0.95, 0.2, null], [3.05, 0.2, 'shankh'], [0.1, -0.2, 'gada']];
function vishwaroop(x, y, s, t, { arms = 1, cosmic = 1, eyes = 1 } = {}) {
  const n = Math.round(ARMS.length * clamp(arms));
  const hx = x, hy = y + (-1080) * s; bloom(hx, hy, 900 * s, 0.75); ctx.save(); ctx.translate(hx, hy); ctx.rotate(t * 0.15); ctx.strokeStyle = 'rgba(255,214,91,0.55)'; ctx.lineWidth = 6; for (let i = 0; i < 36; i++) { const q = i * TAU / 36; ctx.beginPath(); ctx.moveTo(Math.cos(q) * 260 * s, Math.sin(q) * 260 * s); ctx.lineTo(Math.cos(q) * (i % 2 ? 520 : 700) * s, Math.sin(q) * (i % 2 ? 520 : 700) * s); ctx.stroke(); } ctx.restore();
  ctx.save(); ctx.globalAlpha = 0.9; ctx.fillStyle = '#FFE9A8'; ctx.beginPath(); ctx.arc(hx, hy, 250 * s, 0, TAU); ctx.fill(); ctx.restore();
  withOffscreen(() => { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); person({ t, extraArms: ARMS.slice(0, n), head: { sunMoon: eyes, smile: 0.35 }, armL: [2.3, -0.9], armR: [0.85, 0.9], wind: 0.6 }, KRISHNA); ctx.restore(); },
    () => { if (cosmic <= 0) return; ctx.save(); ctx.globalCompositeOperation = 'source-atop'; ctx.globalAlpha = 0.62 * cosmic; const g = ctx.createRadialGradient(x, y - 700 * s, 50, x, y - 700 * s, 900 * s); g.addColorStop(0, '#3A1E7A'); g.addColorStop(1, '#070418'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
      for (let i = 0; i < 260; i++) { ctx.fillStyle = `rgba(255,245,220,${0.4 + 0.6 * rnd(i)})`; ctx.beginPath(); ctx.arc(rnd(i * 3) * W, rnd(i * 5) * H, 1 + 2.5 * rnd(i + 1), 0, TAU); ctx.fill(); }
      for (let k = 0; k < 3; k++) { const gx = x + (k - 1) * 200 * s, gy = y - (500 + k * 160) * s; ctx.save(); ctx.translate(gx, gy); ctx.rotate(t * 0.3 + k); ctx.strokeStyle = 'rgba(200,170,255,0.5)'; ctx.lineWidth = 3; for (let a = 0; a < 2; a++) { ctx.beginPath(); for (let u = 0; u < 60; u++) { const r = u * 3.2 * s, q = u * 0.18 + a * Math.PI; u ? ctx.lineTo(Math.cos(q) * r, Math.sin(q) * r * 0.5) : ctx.moveTo(0, 0); } ctx.stroke(); } ctx.restore(); }
      ctx.restore();
      ctx.save(); ctx.translate(x, y + (-920 - 160) * s); ctx.scale(s * 1.02, s * 1.02); humanHead({ sunMoon: eyes, smile: 0.35, t, noHairBack: true }, KRISHNA); ctx.restore(); });
}

export function buildShots() {
  const S = [], CUES = [];
  const add = (o) => S.push({ zoom: 0, punch: 0, cam: [540, 960], ...o });
  const cue = (t, type, o = {}) => CUES.push({ t: +t.toFixed(3), type, ...o });
  const at = (w, l, n = 0) => { const ws = lineWords(l).filter((x) => x.w.replace(/[।,.…"]/g, '') === w); return (ws[n] || ws[0] || lineWords(l)[0]).s; };

  // ===== S1 · 0–3.0 · HOOK: goggles reflecting a growing point of light
  add({ id: 'S01', at: 0, note: 'ECU silhouette with goggles; light grows in the lenses; date tag', draw(lt, d, t) {
    grad('#05040C', '#120A1A');
    const k = ease(lt, 0, 3.0), sc = lerp(2.6, 3.0, k), hy = 880;
    ctx.save(); ctx.translate(540, hy + 600 * sc); ctx.scale(sc, sc); hatMan({ t, rim: 0.2 + 0.6 * k, pipe: false, rimCol: '255,200,120' }); ctx.restore();
    [-1, 1].forEach((s) => { const gx = 540 + s * 24 * sc, gy = hy - 6 * sc; ctx.save(); ctx.fillStyle = '#0A0A10'; ctx.strokeStyle = '#5A5A60'; ctx.lineWidth = 9; ctx.beginPath(); ctx.arc(gx, gy, 19 * sc, 0, TAU); ctx.fill(); ctx.stroke(); ctx.clip();
      const r = 10 + 110 * k * k; const g = ctx.createRadialGradient(gx - 8, gy - 8, 0, gx - 8, gy - 8, r); g.addColorStop(0, '#FFFFFF'); g.addColorStop(0.35, '#FFD27A'); g.addColorStop(1, 'rgba(255,120,30,0)'); ctx.fillStyle = g; ctx.fillRect(gx - 90, gy - 90, 180, 180); ctx.restore(); });
    ctx.save(); ctx.strokeStyle = '#5A5A60'; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(540 - 6 * sc, hy - 6 * sc); ctx.lineTo(540 + 6 * sc, hy - 6 * sc); ctx.stroke(); ctx.restore();
    bloom(540, hy, 300 * k, 0.4 * k);
    tagS('16 जुलाई 1945', 540, 420, popIn(lt, Wd('जुलाई', 0) - 0.2, 0.4), '#F6E7C8', 50);
  } });
  cue(0.05, 'heartbeat', { gain: 0.7 }); cue(1.2, 'heartbeat', { gain: 0.6 });

  // ===== S2 · 3.0–5.05 · the desert, the tower
  add({ id: 'S02', at: 3.0, note: 'desert night, test tower; tag ट्रिनिटी टेस्ट', draw(lt, d, t) {
    ctx.save(); const z = 1 + 0.05 * ease(lt, 0, d); ctx.translate(540, 1300); ctx.scale(z, z); ctx.translate(-540, -1300); desert(t); ctx.restore();
    bloom(540, 990, 40, 0.5 + 0.3 * Math.sin(t * 8));
    tagS('ट्रिनिटी टेस्ट · न्यू मेक्सिको', 540, 1560, popIn(lt, 0.25, 0.4), '#F6E7C8', 42);
  } });
  cue(3.0, 'wind', { gain: 0.5 });

  // ===== S3 · 5.05–8.35 · countdown → flash → fireball
  const BANG = Wd('फोड़ा', 0) - 0.05;
  add({ id: 'S03', at: 5.05, note: 'countdown 3-2-1, white flash on "फोड़ा", fireball rises, shock ring, shake', draw(lt, d, t) {
    const T = 5.05 + lt, k = clamp((T - BANG) / 1.8), fl = T > BANG ? Math.max(0, 1 - (T - BANG) / 0.5) : 0;
    const [sx, sy] = shakeXY(t, T > BANG ? 14 * Math.max(0, 1 - (T - BANG) / 1.2) : 0);
    ctx.save(); ctx.translate(sx, sy); desert(t, { flash: Math.max(fl, 0.55 * k), tower: T < BANG }); explosion(540, 1310, k, t, 1.1); ctx.restore();
    if (T < BANG && T > 5.3) { const n = Math.max(1, 3 - Math.floor((T - 5.3) / 0.65)); bigWord(String(n), 540, 600, 1, { size: 200, color: '#F6E7C8', font: 'Literata' }); }
    if (fl > 0) { ctx.fillStyle = `rgba(255,255,255,${fl})`; ctx.fillRect(0, 0, W, H); }
  } });
  cue(5.3, 'tick', { gain: 0.5 }); cue(5.95, 'tick', { gain: 0.5 }); cue(6.6, 'tick', { gain: 0.5 }); cue(5.6, 'riser', { gain: 0.6 }); cue(BANG, 'boom', { gain: 1.0 }); cue(BANG + 0.05, 'boom', { gain: 0.7 }); cue(BANG + 0.2, 'wind', { gain: 0.8 });

  // ===== S4 · 8.35–11.65 · "हज़ार सूरज"
  const HZ = Wd('हज़ार', 1);
  add({ id: 'S04', at: 8.35, note: 'the sky fills with suns on "हज़ार"', draw(lt, d, t) {
    const T = 8.35 + lt, k = clamp((T - HZ + 0.2) / 1.4);
    desert(t, { flash: 0.5 + 0.3 * k, tower: false }); explosion(540, 1310, 1, t, 1.1);
    for (let i = 0; i < 380; i++) { const a = clamp(k * 1.2 - rnd(i) * 0.8) * 1.4; if (a <= 0) continue; sunIcon(rnd(i * 3) * W, rnd(i * 7) * 1150, 6 + 18 * rnd(i + 1), Math.min(1, a), t, i); }
    bloom(540, 700, 900 * k, 0.5 * k);
    bigWord('१००० सूरज', 540, 1600, appear(T, HZ, 0.35), { size: 110 });
  } });
  cue(HZ, 'shimmer', { gain: 0.8 }); cue(HZ + 0.3, 'chimes', { gain: 0.6 });

  // ===== S5 · 11.65–16.9 · the man in the hat; a Sanskrit verse echoes
  const RB = Wd('रॉबर्ट', 1), SK = Wd('संस्कृत', 1);
  add({ id: 'S05', at: 11.65, note: 'silhouette before the cloud; name tag; Devanagari letters drift into his head', draw(lt, d, t) {
    const T = 11.65 + lt;
    desert(t, { flash: 0.45, tower: false }); explosion(700, 1250, 1, t, 0.8);
    ctx.save(); ctx.translate(360, 1950); ctx.scale(1.25, 1.25); hatMan({ t, rim: 0.9, rimCol: '255,170,90' }); ctx.restore();
    tagS('रॉबर्ट ओपेनहाइमर', 360, 1020, popIn(T, RB - 0.1, 0.4), '#FFD65B', 46);
    const k = clamp((T - SK) / 1.6);
    if (k > 0) { const L = ['का', 'लो', 'ऽ', 'स्मि', 'लो', 'क', 'क्ष', 'य']; L.forEach((c, i) => { const u = clamp(k * 1.4 - i * 0.07); if (u <= 0) return; const x = lerp(700 + (i - 4) * 50, 360, eio(u)), y = lerp(700 - (i % 3) * 60, 1200, eio(u)) - Math.sin(u * Math.PI) * 120;
      txt(c, x, y, { size: 70, font: 'NotoDeva', weight: 700, color: '#FFE08A', alpha: 1 - u * 0.7, stroke: '#2A0E00', sw: 6 }); }); bloom(360, 1200, 200 * k, 0.4 * k); }
  } });
  cue(SK, 'chimes', { gain: 0.6 });

  // ===== S6 · 16.9–26.45 · Berkeley, winter evenings with Ryder
  const BK = Wd('बर्कले', 2), AR = Wd('आर्थर', 2), BG = Wd('भगवद्गीता', 2), ML = Wd('मूल', 2);
  add({ id: 'S06', at: 16.9, note: 'study: rain window, lamp, two seated silhouettes, glowing book; tags', draw(lt, d, t) {
    const T = 16.9 + lt, z = 1 + 0.06 * ease(lt, 0, d);
    ctx.save(); ctx.translate(540, 1300); ctx.scale(z, z); ctx.translate(-540, -1300);
    study(t, appear(T, BG, 0.5));
    ctx.save(); ctx.translate(250, 1330); seatedMan({ rim: 0.55 }); ctx.restore();
    ctx.save(); ctx.translate(830, 1330); ctx.scale(-0.62, 0.62); hatMan({ t, rim: 0.5, pipe: true }); ctx.restore();
    ctx.restore();
    tagS('बर्कले · 1933', 540, 1700, popIn(T, BK - 0.1, 0.4), '#F6E7C8', 46);
    tagS('आर्थर राइडर — संस्कृत विद्वान', 300, 830, popIn(T, AR - 0.1, 0.4), '#FFD65B', 36);
    bigWord('भगवद्गीता', 540, 1180, appear(T, BG, 0.4) * (1 - appear(T, ML + 0.9, 0.3)), { size: 92 });
    if (T > ML + 0.9) txt('मूल संस्कृत में', 540, 1180, { size: 80, font: 'NotoDeva', weight: 700, color: '#FFE08A', alpha: appear(T, ML + 0.9, 0.3), stroke: '#2A0E00', sw: 8 });
  } });
  cue(16.95, 'tock', { gain: 0.4 }); cue(BG, 'shimmer', { gain: 0.6 });

  // ===== S7 · 26.45–30.6 · twenty years later, a TV documentary
  const TVt = Wd('टीवी', 3);
  add({ id: 'S07', at: 26.45, note: 'old CRT TV, grey silhouette inside; tag 1965; push in', draw(lt, d, t) {
    const T = 26.45 + lt; grad('#1A1410', '#080604');
    bloom(540, 1000, 600, 0.25);
    const z = lerp(1.0, 1.35, ease(T, Wd('याद', 3) - 0.3, 30.6));
    tv(540, 1000, z, t, () => { ctx.fillStyle = '#9A9A92'; ctx.fillRect(-300, -240, 520, 440); ctx.save(); ctx.translate(-45, 260); ctx.scale(0.55, 0.55); hatMan({ t, rim: 0, pipe: true, fill: '#2A2A28' }); ctx.restore(); });
    tagS('1965 · टीवी डॉक्यूमेंट्री', 540, 1520, popIn(T, TVt - 0.1, 0.4), '#F6E7C8', 44);
    bigWord('20 साल बाद', 540, 520, appear(T, 26.6, 0.3), { size: 100, color: '#F6E7C8' });
  } });
  cue(TVt, 'tock', { gain: 0.5 });

  // ===== S8 · 30.6–34.25 · "Now I am become Death, the destroyer of worlds."
  add({ id: 'S08', at: 30.6, note: 'black & white; English words typed in sync; "Death" in red', draw(lt, d, t) {
    const T = 30.6 + lt; grad('#121212', '#050505');
    ctx.fillStyle = 'rgba(255,255,255,0.04)'; for (let y = 0; y < H; y += 6) ctx.fillRect(0, y, W, 2);
    ctx.save(); ctx.globalAlpha = 0.25; ctx.translate(540, 1850); ctx.scale(1.4, 1.4); hatMan({ t, rim: 0.2, rimCol: '200,200,200', fill: '#1E1E1E' }); ctx.restore();
    const ws = lineWords(4); const rows = [ws.slice(0, 5), ws.slice(5)];
    rows.forEach((row, ri) => { ctx.save(); ctx.font = '600 92px Literata'; const widths = row.map((w) => ctx.measureText(w.w + ' ').width); ctx.restore(); let x = 540 - widths.reduce((a, b) => a + b, 0) / 2;
      row.forEach((w, i) => { const a = appear(T, w.s - 0.05, 0.12); const red = w.w.startsWith('Death'); txt(w.w, x + widths[i] / 2, 760 + ri * 130, { size: red ? 108 : 92, font: 'Literata', weight: 600, color: red ? '#E0463A' : '#EDEDE6', alpha: a }); x += widths[i]; }); });
  } });
  lineWords(4).forEach((w) => cue(w.s, 'tick', { gain: 0.35 })); cue(Wd('Death', 4), 'thud', { gain: 0.7 });

  // ===== S9 · 34.25–38.35 · Hindi translation; मृत्यु in red
  add({ id: 'S09', at: 34.25, note: 'Hindi translation; मृत्यु red; faint cloud behind', draw(lt, d, t) {
    const T = 34.25 + lt; grad('#1A0A0A', '#060303');
    ctx.save(); ctx.globalAlpha = 0.35; explosion(540, 1700, 1, t, 0.9); ctx.restore(); vignette(0.7);
    txt('अब मैं', 540, 720, { size: 96, font: 'NotoDeva', weight: 700, color: '#F6E7C8', alpha: appear(T, Wd('अब', 5), 0.3) });
    bigWord('मृत्यु', 540, 900, appear(T, Wd('मृत्यु', 5), 0.25), { size: 190, color: '#E0463A' });
    txt('बन गया हूँ', 540, 1080, { size: 96, font: 'NotoDeva', weight: 700, color: '#F6E7C8', alpha: appear(T, Wd('बन', 5), 0.3) });
    txt('लोकों का नाश करने वाला', 540, 1240, { size: 70, font: 'NotoDeva', weight: 700, color: '#C9B8A8', alpha: appear(T, Wd('लोकों', 5), 0.3) });
  } });
  cue(Wd('मृत्यु', 5), 'boom', { gain: 0.45 });

  // ===== S10 · 38.35–45.05 · Kurukshetra: Krishna and Arjuna; Hanuman on the flag
  const GY = Wd('ग्यारहवें', 6), KR = Wd('कृष्ण', 6), VR = Wd('विराट', 6);
  add({ id: 'S10', at: 38.35, note: 'battlefield at golden hour; chariot; kapidhwaja; tags; light builds on "विराट"', draw(lt, d, t) {
    const T = 38.35 + lt, z = 1 + 0.08 * ease(lt, 0, d);
    ctx.save(); ctx.translate(540, 1500); ctx.scale(z, z); ctx.translate(-540, -1500);
    battlefield(t); chariot(540, 1640, 1, t, true);
    ctx.save(); ctx.translate(380, 1600); ctx.scale(0.5, 0.5); person({ t, head: { smile: 0.6, look: [0.6, 0] }, armR: [0.9, -1.6], wind: 0.6 }, KRISHNA); ctx.restore();
    ctx.save(); ctx.translate(700, 1600); ctx.scale(0.52, 0.52); person({ t, bow: { ang: -0.15 }, armL: [2.4, -0.9], namaste: T > VR, head: { smile: 0.1, brow: 0.5, look: [-0.6, 0] } }, ARJUNA); ctx.restore();
    chariot(540, 1640, 1, t, false);
    ctx.restore();
    tagS('भगवद्गीता · 11.32', 540, 420, popIn(T, GY - 0.1, 0.4), '#FFE08A', 50);
    tagS('कृष्ण', 380, 1830, popIn(T, KR - 0.1, 0.35), '#FFE08A', 40); tagS('अर्जुन', 700, 1830, popIn(T, Wd('अर्जुन', 6) - 0.1, 0.35), '#FFE08A', 40);
    tagS('ध्वज पर हनुमान जी', 830, 560, popIn(T, 39.8, 0.4), '#F6E7C8', 34);
    const L1 = appear(T, VR - 0.2, 0.9); if (L1 > 0) { bloom(380, 1100, 1200 * L1, 0.8 * L1); ctx.fillStyle = `rgba(255,245,220,${0.6 * L1 * L1})`; ctx.fillRect(0, 0, W, H); }
  } });
  cue(38.4, 'ghanta', { gain: 0.6 }); cue(VR, 'shankh', { gain: 0.9 }); cue(VR, 'riser', { gain: 0.5 });

  // ===== S11 · 45.05–50.25 · the Vishwaroop rises; "कालोऽस्मि…"
  const KA = Wd('कालोऽस्मि', 8);
  add({ id: 'S11', at: 45.05, note: 'cosmic many-armed Krishna rising behind tiny Arjuna; verse 11.32', draw(lt, d, t) {
    const T = 45.05 + lt; cosmos(t);
    const r = ease(lt, 0, 2.2);
    vishwaroop(540, lerp(2550, 2080, r), lerp(1.2, 1.32, ease(lt, 0, d)), t, { arms: ease(lt, 0.2, 1.8) });
    ctx.save(); ctx.translate(540, 1900); ctx.scale(0.16, 0.16); person({ t, namaste: true }, ARJUNA); ctx.restore();
    if (T > KA - 0.4) { ctx.fillStyle = 'rgba(5,3,15,0.7)'; ctx.fillRect(0, 1390, W, 330); const ws = lineWords(8); verseLine(['कालोऽस्मि'], ws.slice(0, 1), 1480, T, { size: 110 }); verseLine(['लोकक्षयकृत्प्रवृद्धो'], ws.slice(1), 1620, T, { size: 96 }); }
  } });
  cue(45.1, 'boom', { gain: 0.5 }); cue(KA, 'ghanta', { gain: 0.8 });

  // ===== S12 · 50.25–57.3 · काल = समय; the wheel of time; worlds crumble on "क्षय"
  const KL = Wd('काल', 9), SM = Wd('समय', 9), KS = Wd('क्षय', 9);
  add({ id: 'S12', at: 50.25, note: 'kaal-chakra; "काल" → "= समय"; planets crumble on "क्षय"', draw(lt, d, t) {
    const T = 50.25 + lt; cosmos(t);
    kaalChakra(540, 980, 420, t, appear(T, KL - 0.1, 0.5), 1 + 4 * appear(T, KS - 0.5, 0.5));
    bigWord('काल', 540, 760, appear(T, KL, 0.3), { size: 170 });
    bigWord('= समय', 540, 1220, appear(T, SM, 0.3), { size: 120, color: '#F6E7C8' });
    const ck = clamp((T - KS) / 1.2);
    [[180, 1580, 60, '#4F8FD8'], [900, 1560, 48, '#D86A4F'], [540, 1690, 40, '#7AC86A']].forEach(([x, y, r, c], i) => { if (ck <= 0) { ctx.fillStyle = c; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill(); return; }
      for (let j = 0; j < 30; j++) { const a = rnd(j + i * 40) * TAU, dd = ck * (40 + 160 * rnd(j)); ctx.fillStyle = c; ctx.globalAlpha = 1 - ck; ctx.fillRect(x + Math.cos(a) * dd, y + Math.sin(a) * dd + ck * ck * 200, r * 0.3, r * 0.3); } ctx.globalAlpha = 1; });
  } });
  cue(KL, 'ghanta', { gain: 0.5 }); for (let k = 0; k < 10; k++) cue(SM + 0.3 + k * 0.5, 'tick', { gain: 0.25 }); cue(KS, 'boom', { gain: 0.45 });

  // ===== S13 · 57.3–62.0 · Death → sand → Time
  const NH = Wd('नहीं', 10), SM2 = Wd('समय', 10);
  add({ id: 'S13', at: 57.3, note: '"Death" crumbles to sand on "नहीं", re-forms as "Time" on "समय"', draw(lt, d, t) {
    const T = 57.3 + lt; grad('#140A06', '#050302'); vignette(0.5);
    const k = clamp((T - NH) / ((SM2 + 0.6 - NH) || 1));
    morph('Death', 'Time', 540, 840, k, t);
    txt('मृत्यु', 330, 1260, { size: 90, font: 'NotoDeva', weight: 700, color: '#E0463A', alpha: appear(T, 57.4, 0.3) }); strike(240, 420, 1262, clamp((T - NH) / 0.3));
    txt('समय', 750, 1260, { size: 90, font: 'NotoDeva', weight: 700, color: '#FFD65B', alpha: appear(T, SM2, 0.3) });
    bigWord('फ़र्क़ छोटा नहीं', 540, 1520, appear(T, Wd('फ़र्क़', 10), 0.3), { size: 80, color: '#F6E7C8' });
  } });
  cue(NH, 'wind', { gain: 0.6 }); cue(SM2, 'shimmer', { gain: 0.7 });

  // ===== S14 · 62.0–68.3 · the warriors are already gone — the hourglass
  const LD = Wd('लड़ो', 11), NL = at('लड़ो', 11, 1);
  add({ id: 'S14', at: 62.0, note: 'hourglass; warriors in the top bulb turn to sand; लड़ो / न लड़ो', draw(lt, d, t) {
    const T = 62.0 + lt; battlefield(t, { warm: 0.4 }); ctx.fillStyle = 'rgba(10,5,15,0.55)'; ctx.fillRect(0, 0, W, H);
    hourglass(540, 980, 1.05, ease(T, 63.6, 67.6), t);
    tagS('समय के हाथों', 540, 330, popIn(T, Wd('हाथों', 11) - 0.2, 0.4), '#FFD65B', 46);
    if (T > LD - 0.2) pill('लड़ो', 300, 1700, { font: 'NotoDeva', size: 60, h: 120, padX: 50, bg: 'rgba(60,20,20,0.9)', fg: '#F6E7C8', sc: popIn(T, LD - 0.1, 0.35) });
    if (T > NL - 0.2) pill('न लड़ो', 780, 1700, { font: 'NotoDeva', size: 60, h: 120, padX: 50, bg: 'rgba(60,20,20,0.9)', fg: '#F6E7C8', sc: popIn(T, NL - 0.1, 0.35) });
  } });
  cue(63.6, 'wind', { gain: 0.45 }); cue(LD, 'pop', { gain: 0.5 }); cue(NL, 'pop', { gain: 0.5 });

  // ===== S15 · 68.3–71.85 · the very next verse: 11.32 → 11.33
  add({ id: 'S15', at: 68.3, note: 'verse number flips 11.32 → 11.33', draw(lt, d, t) {
    const T = 68.3 + lt; saffronBg(t, { dark: 0.55 });
    const f = ease(T, Wd('अगला', 12), Wd('अगला', 12) + 0.5);
    txt('भगवद्गीता', 540, 720, { size: 70, font: 'NotoDeva', weight: 700, color: '#F6E7C8', alpha: appear(lt, 0, 0.3) });
    ctx.save(); ctx.translate(540, 960); ctx.scale(1, Math.max(0.02, Math.abs(Math.cos(f * Math.PI))));
    txt(f < 0.5 ? '11.32' : '11.33', 0, 0, { size: 230, font: 'Literata', weight: 700, color: '#FFE08A', stroke: '#2A0E00', sw: 14 }); ctx.restore();
    tagS('असली बात', 540, 1300, popIn(T, Wd('असली', 12) - 0.1, 0.4), '#FFE08A', 54);
  } });
  cue(Wd('अगला', 12), 'swipe', { gain: 0.6 });

  // ===== S16 · 71.85–75.2 · निमित्तमात्रं भव सव्यसाचिन्
  add({ id: 'S16', at: 71.85, note: 'verse 11.33 karaoke; Arjuna with Gandiva; सव्यसाची tag', draw(lt, d, t) {
    const T = 71.85 + lt; battlefield(t, { warm: 0.8 }); ctx.fillStyle = 'rgba(20,8,10,0.45)'; ctx.fillRect(0, 0, W, H);
    ctx.save(); ctx.translate(540, 1980); ctx.scale(0.62, 0.62); person({ t, bow: { ang: 0, glow: 0.5 }, armL: [2.9, -0.2], armR: [0.4, -1.8], head: { brow: 0.4, smile: 0.2 } }, ARJUNA); ctx.restore();
    const ws = lineWords(13); ctx.fillStyle = 'rgba(10,5,10,0.55)'; ctx.fillRect(0, 520, W, 330);
    verseLine(['निमित्तमात्रं', 'भव'], ws.slice(0, 2), 620, T, { size: 104 }); verseLine(['सव्यसाचिन्'], ws.slice(2), 760, T, { size: 104 });
    tagS('सव्यसाची = दोनों हाथों से धनुर्धर (अर्जुन)', 540, 940, popIn(T, Wd('सव्यसाचिन्', 13) + 0.3, 0.4), '#F6E7C8', 34);
  } });
  cue(71.9, 'ghanta', { gain: 0.6 });

  // ===== S17 · 75.2–78.75 · be the instrument
  const NI = Wd('निमित्त', 14), MD = Wd('माध्यम', 14);
  add({ id: 'S17', at: 75.2, note: 'Krishna behind; golden light passes through Arjuna and out through the bow', draw(lt, d, t) {
    const T = 75.2 + lt; battlefield(t, { warm: 1 });
    ctx.save(); ctx.translate(330, 1700); ctx.scale(0.55, 0.55); person({ t, head: { smile: 0.7, look: [0.5, 0] }, armR: [-0.2, -0.3], wind: 0.5 }, KRISHNA); ctx.restore();
    ctx.save(); ctx.translate(690, 1760); ctx.scale(0.6, 0.6); person({ t, bow: { ang: 0, draw: 0.6, glow: appear(T, NI, 0.4) }, armL: [3.0, -0.15], armR: [0.2, -2.6], head: { brow: 0.2, smile: 0.3, look: [-0.4, 0] } }, ARJUNA); ctx.restore();
    const k = clamp((T - NI + 0.2) / 1.2);
    if (k > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
      for (let j = 0; j < 3; j++) { ctx.strokeStyle = `rgba(255,${210 - j * 40},110,${0.5 - j * 0.12})`; ctx.lineWidth = 26 - j * 7; ctx.beginPath(); ctx.moveTo(330, 1150); ctx.quadraticCurveTo(640, 1000, lerp(330, 1100, k), lerp(1150, 1240, k)); ctx.stroke(); }
      ctx.restore(); bloom(690, 1240, 200 * k, 0.5 * k); }
    tagS('निमित्त = माध्यम', 540, 520, popIn(T, MD - 0.1, 0.4), '#FFE08A', 56);
  } });
  cue(NI, 'shimmer', { gain: 0.7 }); cue(MD, 'whoosh', { gain: 0.5 });

  // ===== S18 · 78.75–82.3 · the message was never "I am destruction"
  const NH2 = Wd('नहीं', 15);
  add({ id: 'S18', at: 78.75, note: '"मैं विनाश हूँ" struck through on "नहीं"', draw(lt, d, t) {
    const T = 78.75 + lt; grad('#1A0A0A', '#060303'); ctx.save(); ctx.globalAlpha = 0.25; explosion(540, 1700, 1, t, 0.8); ctx.restore(); vignette(0.6);
    txt('गीता का संदेश', 540, 700, { size: 70, font: 'NotoDeva', weight: 700, color: '#C9B8A8', alpha: appear(T, Wd('संदेश', 15), 0.3) });
    bigWord('"मैं विनाश हूँ"', 540, 960, appear(T, Wd('मैं', 15) - 0.05, 0.3), { size: 120, color: '#F6E7C8' });
    strike(170, 910, 975, clamp((T - NH2) / 0.3));
  } });
  cue(NH2, 'thud', { gain: 0.8 });

  // ===== S19 · 82.3–89.45 · you are not the doer — the shadow "मैं" dissolves
  const KT = Wd('कर्ता', 16), NH3 = Wd('नहीं', 16), MD2 = Wd('माध्यम', 16), AH = Wd('अहंकार', 16), MT = Wd('मिटाने', 16);
  add({ id: 'S19', at: 82.3, note: 'Arjuna with long shadow labelled मैं; Krishna beside; shadow dissolves on "मिटाने"', draw(lt, d, t) {
    const T = 82.3 + lt; battlefield(t, { warm: 0.9 });
    const sh = 1 - ease(T, MT - 0.3, MT + 0.9);
    if (sh > 0.02) { ctx.save(); ctx.globalAlpha = 0.5 * sh; ctx.filter = 'brightness(0)'; ctx.translate(700, 1760); ctx.transform(1, 0, -0.45, -0.26, 0, 0); ctx.scale(0.6, 0.6); person({ t }, ARJUNA); ctx.restore(); ctx.filter = 'none';
      txt('मैं', 940, 1880, { size: 110, font: 'NotoDeva', weight: 700, color: '#1A0A04', alpha: 0.85 * sh * appear(T, AH, 0.3) }); }
    ctx.save(); ctx.translate(380, 1760); ctx.scale(0.58, 0.58); person({ t, head: { smile: 0.7 }, armR: [-0.25, 0.25], wind: 0.4 }, KRISHNA); ctx.restore();
    ctx.save(); ctx.translate(680, 1760); ctx.scale(0.6, 0.6); person({ t, namaste: T > MD2, head: { open: T > MT ? 0.05 : 1, smile: T > MT ? 0.8 : 0.2 } }, ARJUNA); ctx.restore();
    if (T > KT - 0.2) pill('कर्ता', 300, 560, { font: 'NotoDeva', size: 64, h: 128, padX: 50, bg: 'rgba(60,20,20,0.9)', fg: '#F6E7C8', sc: popIn(T, KT - 0.1, 0.35) }); strike(200, 400, 560, clamp((T - NH3) / 0.3));
    if (T > MD2 - 0.2) pill('माध्यम', 780, 560, { font: 'NotoDeva', size: 64, h: 128, padX: 50, bg: 'rgba(80,60,10,0.92)', fg: '#FFE08A', sc: popIn(T, MD2 - 0.1, 0.35) });
  } });
  cue(NH3, 'thud', { gain: 0.6 }); cue(MD2, 'pop', { gain: 0.6 }); cue(MT, 'chimes', { gain: 0.7 });

  // ===== S20 · 89.45–97.1 · the world remembered a bomb; the meaning is deeper
  const BM = Wd('बम', 17), AS = Wd('असली', 17), GH = Wd('गहरा', 17);
  add({ id: 'S20', at: 89.45, note: 'mushroom cloud dissolves into the wheel of time; Krishna & Arjuna below', draw(lt, d, t) {
    const T = 89.45 + lt, k = ease(T, AS - 0.2, AS + 1.6);
    if (k < 1) { ctx.save(); ctx.globalAlpha = 1 - k; desert(t, { flash: 0.4, tower: false }); explosion(540, 1310, 1, t, 1.1); ctx.restore(); }
    if (k > 0) { ctx.save(); ctx.globalAlpha = k; cosmos(t); kaalChakra(540, 860, 380, t, 1); ctx.restore();
      ctx.save(); ctx.globalAlpha = k; ctx.translate(410, 1880); ctx.scale(0.42, 0.42); person({ t, head: { smile: 0.7 } }, KRISHNA); ctx.restore();
      ctx.save(); ctx.globalAlpha = k; ctx.translate(670, 1880); ctx.scale(0.44, 0.44); person({ t, namaste: true }, ARJUNA); ctx.restore(); }
    tagS('दुनिया ने याद रखा: एक बम', 540, 520, popIn(T, BM - 0.2, 0.4) * (1 - k), '#F6E7C8', 44);
    bigWord('कहीं गहरा', 540, 330, appear(T, GH - 0.1, 0.3), { size: 110 });
  } });
  cue(BM, 'boom', { gain: 0.4 }); cue(AS, 'shimmer', { gain: 0.6 }); cue(GH, 'ghanta', { gain: 0.5 });

  // ===== S21 · 97.1–102.45 · one word's translation, the whole world
  const SB = Wd('शब्द', 18), DN = Wd('दुनिया', 18), AN = Wd('अनुवाद', 18);
  add({ id: 'S21', at: 97.1, note: '"काल" → Time / Death; globe with "Death" bubbles', draw(lt, d, t) {
    const T = 97.1 + lt; grad('#0E0A1E', '#05030C'); stars(t, 80, 0, H, 0.6);
    bigWord('काल', 540, 520, appear(T, SB - 0.1, 0.3), { size: 150 });
    const br = ease(T, AN, AN + 0.6);
    if (br > 0) { ctx.save(); ctx.strokeStyle = 'rgba(255,224,138,0.8)'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(540, 600); ctx.lineTo(lerp(540, 290, br), lerp(600, 760, br)); ctx.moveTo(540, 600); ctx.lineTo(lerp(540, 790, br), lerp(600, 760, br)); ctx.stroke(); ctx.restore();
      txt('Time · समय', 290, 820, { size: 58, font: 'Literata', weight: 600, color: '#FFD65B', alpha: br }); txt('Death · मृत्यु', 790, 820, { size: 58, font: 'Literata', weight: 600, color: '#E0463A', alpha: br }); }
    globe(540, 1350, 300, t);
    const bb = clamp((T - DN) / 2.2); for (let i = 0; i < 10; i++) { const u = clamp(bb * 1.6 - i * 0.07); if (u <= 0) continue; const a = rnd(i) * TAU, x = 540 + Math.cos(a) * 330, y = 1350 + Math.sin(a) * 330;
      pill('Death', x, y, { font: 'Literata', size: 34, h: 64, padX: 22, bg: 'rgba(40,10,10,0.9)', fg: '#E0463A', sc: eob(u) }); }
  } });
  for (let i = 0; i < 6; i++) cue(DN + i * 0.25, 'pop', { gain: 0.3 });

  // ===== S22 · 102.45–105.7 · comment prompt
  add({ id: 'S22', at: 102.45, note: 'Krishna & Arjuna on the chariot at sunset; comment bubble', draw(lt, d, t) {
    const T = 102.45 + lt; battlefield(t); chariot(540, 1640, 1, t, true);
    ctx.save(); ctx.translate(380, 1600); ctx.scale(0.5, 0.5); person({ t, head: { smile: 0.8, look: [0.5, -0.2] }, armR: [0.9, -1.6] }, KRISHNA); ctx.restore();
    ctx.save(); ctx.translate(700, 1600); ctx.scale(0.52, 0.52); person({ t, namaste: true, head: { smile: 0.6 } }, ARJUNA); ctx.restore();
    chariot(540, 1640, 1, t, false);
    const b = popIn(T, Wd('कमेंट', 19) - 0.15, 0.45);
    if (b > 0) { ctx.save(); ctx.translate(540, 560); ctx.scale(b, b); ctx.fillStyle = '#F6E7C8'; ctx.beginPath(); ctx.roundRect(-360, -100, 720, 200, 70); ctx.fill(); ctx.beginPath(); ctx.moveTo(-160, 95); ctx.lineTo(-230, 175); ctx.lineTo(-80, 95); ctx.fill();
      txt('पहले सुना था?', 0, -24, { size: 58, font: 'NotoDeva', weight: 700, color: '#2A0E00' }); txt('जय श्री कृष्ण', 0, 48, { size: 50, font: 'NotoDeva', weight: 700, color: '#B3231C' }); ctx.restore(); }
  } });
  cue(Wd('कमेंट', 19), 'pop', { gain: 0.7 });

  // ===== S23 · 105.7–110.75 · the app
  const SN = Wd('संस्कृत', 20), AT = Wd('अर्थ', 20), AJ = Wd('अंजनेय', 20);
  add({ id: 'S23', at: 105.7, note: 'iPhone Gita reader; chips मूल संस्कृत / अर्थ; app icon', draw(lt, d, t) {
    const T = 105.7 + lt; saffronBg(t, { dark: 0.15 });
    phone(IMG.iosGita, { cx: 540, top: 640 + rise(lt, 0.55, 900), s: 0.8 }, { fadeFrom: 0.86 });
    [['मूल संस्कृत', SN, -1], ['अर्थ', AT, 1]].forEach(([c, a2, k]) => { const p = popIn(T, a2 - 0.05, 0.4); if (p > 0) { ctx.save(); ctx.translate(540 + k * 395, 1050 + (k < 0 ? -140 : 0)); ctx.scale(p, p); ctx.rotate(k * 0.06); pill(c, 0, 0, { font: 'NotoDeva', size: 44, h: 100, padX: 34, bg: B.goldLight, fg: B.deep }); ctx.restore(); } });
    const q = popIn(T, AJ - 0.08, 0.45); if (q > 0) { ctx.save(); ctx.translate(880, 640); ctx.scale(q, q); ctx.rotate(0.08); ctx.beginPath(); ctx.roundRect(-90, -90, 180, 180, 44); ctx.fillStyle = B.saffron; ctx.fill(); ctx.clip(); ctx.drawImage(IMG.icon, -90, -90, 180, 180); ctx.restore(); }
  } });
  cue(105.75, 'whoosh', { gain: 0.6 }); cue(SN, 'pop', { gain: 0.5 }); cue(AT, 'pop', { gain: 0.5 }); cue(AJ, 'shimmer', { gain: 0.5 });

  // ===== S24 · 110.75–end · end card
  const AP = Wd('App', 21), PL = Wd('Play', 21);
  add({ id: 'S24', at: 110.75, note: 'end card', draw(lt, d, t) {
    const T = 110.75 + lt; saffronBg(t, { cy: 760 });
    const p = popIn(lt, -0.1, 0.5), r = 170; if (p > 0) { ctx.save(); ctx.translate(540, 720); ctx.scale(p, p); ctx.beginPath(); ctx.roundRect(-r, -r, 2 * r, 2 * r, 80); ctx.fillStyle = B.saffron; ctx.fill(); ctx.clip(); ctx.drawImage(IMG.icon, -r, -r, 2 * r, 2 * r); ctx.restore(); }
    txt('अंजनेय', 540, 1010, { size: 130, font: 'NotoDeva', weight: 700, color: B.cream, alpha: appear(lt, 0.05, 0.4) });
    txt('भगवद्गीता · उपनिषद · अष्टावक्र गीता', 540, 1135, { size: 40, font: 'NotoDeva', weight: 700, color: B.goldPale, alpha: appear(lt, 0.3, 0.4) });
    const s1 = popIn(T, AP - 0.1, 0.45); if (s1 > 0) { ctx.save(); ctx.translate(540, 1310); ctx.scale(s1, s1); pill('App Store पर उपलब्ध', 0, 0, { font: 'NotoDeva', size: 54, h: 124, padX: 60, bg: '#111111', fg: B.white, border: 'rgba(255,255,255,0.35)' }); ctx.restore(); }
    const s2 = popIn(T, PL - 0.1, 0.45); if (s2 > 0) { ctx.save(); ctx.translate(540, 1470); ctx.scale(s2, s2); pill('Play Store · जल्द आ रहा है', 0, 0, { font: 'NotoDeva', size: 44, h: 104, padX: 48, bg: 'rgba(28,13,6,0.6)', fg: B.goldLight, border: 'rgba(255,224,136,0.6)' }); ctx.restore(); }
  } });
  cue(AP, 'pop', { gain: 0.7 }); cue(PL, 'pop', { gain: 0.6 }); cue(PL + 0.4, 'bell', { gain: 0.6 });
  return { shots: S, cues: CUES };
}
