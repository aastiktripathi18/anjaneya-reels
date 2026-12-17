// ANJANEYA REEL ENGINE v1 — builds the shot list of a CHHAYA (leather shadow-puppet) reel from reel.json.
// A reel is data: shots made of scene templates + a cast of puppets/props + hanging tags, all timed to the voice's words.
// See engine/ENGINE.md for the reel.json reference. Old reels keep their hand-written shots.js and never load this file.
import { ctx, W, H, clamp, lerp, eo, eio, eob, TAU } from './core/lib.js';
import { T as TM, lineWords } from './core/timing.js';
import { screen, puppet, rod, hanumanP, moonP, waves, lankaP, rockP } from './puppet.js';
import { humanP, mountainP, RAM, LAX, MANAV, KRISHNA, ARJUNA, RISHI, BRAHMIN } from './puppet3.js';
import { bearHead, armyRow, sitaP, ashokaTree, palaceP, diyaP, cloudP } from './puppet2.js';
import { appear, popIn, txt } from './kit2.js';
import { IMG } from './core/brand.js';
import { bob, tag, leatherText, lightWords, ground, glowAt, redWash, strike, phoneP, cotP, blanketP, sunP, chainP, potP, treeP, birdP, stairsP, keyP, windStreaks, outro } from './chh.js';
import { fireP, balanceP, panAt, newsP, plateP, bagP, bubbleP, ropeP, trophyP, pathP, clockP, heartP, yogiP, surasaP, boatP } from './props.js';

// ---------------------------------------------------------------- time anchors
// number · "L3" (line 3 start) · "L3e" (line 3 end) · "word@3" (word in line 3) · "word@3#1" (2nd match) · ">word@3" (word end)
// any anchor + offset: "word@3+0.4", "L5-0.2"
const clean = (s) => String(s).normalize('NFC').replace(/[^\p{L}\p{M}\p{N}]/gu, '');
const cache = new Map();
export function A(a) {
  if (a == null) return null;
  if (typeof a === 'number') return a;
  if (cache.has(a)) return cache.get(a);
  const m = String(a).trim().match(/^(.+?)\s*([+-]\s*\d*\.?\d+)?$/);
  if (!m) throw new Error(`bad anchor "${a}"`);
  let base = m[1].trim(), end = false, t;
  if (base.startsWith('>')) { end = true; base = base.slice(1); }
  const lm = base.match(/^L(\d+)(e?)$/);
  if (lm) { const l = TM.lines[+lm[1]]; if (!l) throw new Error(`anchor "${a}": no line ${lm[1]}`); t = lm[2] ? l.end : l.start; }
  else {
    const wm = base.match(/^(.+)@(\d+)(?:#(\d+))?$/);
    if (!wm) throw new Error(`bad anchor "${a}" (use L3, L3e, word@3, word@3#1, >word@3, +/-offset)`);
    const ws = lineWords(+wm[2]), c = clean(wm[1]), n = +(wm[3] || 0);
    let hits = ws.filter((w) => clean(w.w) === c); if (!hits.length) hits = ws.filter((w) => clean(w.w).startsWith(c));
    if (!hits.length) throw new Error(`anchor "${a}": "${wm[1]}" is not in line ${wm[2]} → ${ws.map((w) => w.w).join(' ')}`);
    const h = hits[Math.min(n, hits.length - 1)]; t = end ? h.e : h.s;
  }
  t += m[2] ? parseFloat(m[2].replace(/\s/g, '')) : 0;
  cache.set(a, t); return t;
}
// ---------------------------------------------------------------- animated values
// plain value · {from, to, at, dur=0.6} · keyframes [[anchor, value, dur?], …] (holds, then eases to each value at its anchor)
const lerpAny = (a, b, u) => (Array.isArray(a) ? a.map((v, i) => lerp(v, b[i], u)) : typeof a === 'number' ? lerp(a, b, u) : (u < 0.5 ? a : b));
export function V(v, T) {
  if (v == null || typeof v !== 'object') return v;
  if (Array.isArray(v)) {
    if (!Array.isArray(v[0])) return v;
    let cur = v[0][1];
    for (const k of v) { const a = A(k[0]); if (T < a) break; cur = lerpAny(cur, k[1], eio(clamp((T - a) / (k[2] ?? 0.6)))); }
    return cur;
  }
  if ('from' in v) return lerpAny(v.from, v.to, eio(clamp((T - A(v.at ?? 0)) / (v.dur ?? 0.6))));
  return v;
}
const on = (T, a, d = 0.4) => (a == null ? 1 : appear(T, A(a) - 0.12, d));
const ease = (T, a, b) => eio(clamp((T - a) / (b - a || 1e-6)));

// ---------------------------------------------------------------- cast
const GOLD = { ...MANAV, skin: '#F0C060', dhoti: '#E6B03A', pagdi: '#F6D98A', scarf: '#FFF0C0' };
const RED = { ...MANAV, skin: '#B8402A', dhoti: '#6A1A12', pagdi: '#3A0A06', scarf: '#9A1C18' };
export const LOOKS = {
  man: MANAV, krishna: KRISHNA, arjuna: ARJUNA, rishi: RISHI, tulsi: { ...RISHI, dhoti: '#F2F0E6', scarf: '#E88A2A' }, ram: RAM, lax: LAX, brahmin: BRAHMIN,
  gold: GOLD, red: RED, grey: { ...MANAV, skin: '#9A8A7A', dhoti: '#5A5048', pagdi: '#4A4038', scarf: '#6A6058' },
  s1: { ...MANAV, pagdi: '#2F7A4C', dhoti: '#7A4A22' }, s2: { ...MANAV, pagdi: '#2C5DA8', dhoti: '#9A6A3A' }, s3: { ...MANAV, pagdi: '#6A3FA0', dhoti: '#4A6A3A' },
  ravan: { skin: '#3A2A55', dhoti: '#6A1A12', border: '#E6B03A', crown: 'tall', scarf: '#9A1C18', heads: 10 },
  meghnad: { skin: '#4A3A65', dhoti: '#2A2A4A', border: '#B3231C', crown: 'tall', scarf: '#6A1A12', bow: true },
  rakshas: { skin: '#5A3A55', dhoti: '#3A2A2A', border: '#9A1C18', crown: 'short', scarf: '#6A1A12' },
  vibhishan: { skin: '#3F6FB0', dhoti: '#F2F0E6', border: '#E6B03A', crown: 'short', scarf: '#E6B03A' },
  jambavan: { skin: '#5A3A22', dhoti: '#C2452A', border: '#E6B03A', crown: 'none', scarf: '#E6B03A', head: 'bear' },
};
const tinted = (fn, hue) => (holes) => { ctx.save(); ctx.filter = `hue-rotate(${hue}deg)`; fn(holes); ctx.restore(); };
// pose values may be animated; "walk": true → stepping
function poseOf(it, T, t) { const p = {}; for (const [k, v] of Object.entries(it.pose || {})) p[k] = V(v, T); if (it.walk) p.walk = t * (it.walk === true ? 7 : it.walk); return p; }
export const PROPS = {
  hanuman: (it, T, t, p) => hanumanP({ t, gada: false, ...p }),
  vanara: (it, T, t, p) => tinted(hanumanP({ t, gada: false, ...p }), it.hue ?? 55),
  bear: () => bearHead(),
  yogi: (it, T, t, p) => yogiP(it.skin, it.cloth, p.eye ?? 1),
  phone: (it, T, t) => phoneP(V(it.lit ?? 1, T), t), cot: () => cotP(), blanket: (it) => blanketP(it.col), sun: () => sunP(), moon: () => moonP(),
  chain: (it, T) => chainP(it.n ?? 6, it.broken ?? -1, V(it.gap ?? 0, T)), pot: (it) => potP(it.col), tree: (it) => treeP(it.fruits ?? 1),
  bird: (it, T, t, p) => birdP(it.col, p), stairs: (it) => stairsP(it.n, it.w, it.h), key: (it) => keyP(it.col),
  waves: (it, T, t) => waves(Math.sin(t * 1.2) * 20, it.col), lanka: () => lankaP(), rock: () => rockP(), mountain: () => mountainP(),
  army: (it) => armyRow(it.n ?? 9), sita: (it, T, t) => sitaP({ t, bow: it.bowK ?? 0.4 }), ashoka: () => ashokaTree(),
  palace: (it, T) => palaceP({ seed: it.seed ?? 1, lit: V(it.lit ?? 1, T), w: it.w ?? 300, h: it.h ?? 520 }), diya: (it, T, t) => diyaP(V(it.flame ?? 1, T), t), cloud: (it) => cloudP(it.seed ?? 3),
  fire: (it, T, t) => fireP(t, { w: V(it.w ?? 600, T), h: V(it.h ?? 260, T), n: it.n ?? 9, k: V(it.k ?? 1, T) }),
  balance: (it, T, t) => balanceP(V(it.tilt ?? 0, T), it.left && make(it.left, T, t), it.right && make(it.right, T, t), it.left?.s ?? 0.5, it.right?.s ?? 0.5), news: () => newsP(), plate: (it) => plateP(it.full ?? 1), bag: () => bagP(), bubble: (it) => bubbleP(it.dots ?? 3),
  rope: (it, T) => ropeP(V(it.k ?? 1, T), it.w ?? 120), trophy: () => trophyP(), path: (it) => pathP(it.shiny ? 1 : 0, it), clock: (it, T, t) => clockP(t * (it.spin ?? 2)), heart: () => heartP(),
  surasa: (it, T) => surasaP(V(it.open ?? 0.6, T)), boat: () => boatP(),
};
function make(it, T, t) {
  const p = poseOf(it, T, t);
  if (PROPS[it.p]) return PROPS[it.p](it, T, t, p);
  const look = LOOKS[it.p]; if (!look) throw new Error(`unknown puppet "${it.p}" (looks: ${Object.keys(LOOKS)} · props: ${Object.keys(PROPS)})`);
  return humanP({ ...look, ...(it.look || {}) }, p);
}
let V2 = false;   // style v2 (Dec 2026): moving camera, kinetic hook, swaying puppets, atmosphere
// one cast member. it: {p, x, y, s, rot, flip, blur, alpha, glow, in, out, enter: fade|rise|pop|grow|none, arc, pose, walk, rod, bob, halo, shake}
function drawItem(it, T, t, cues) {
  const kin = it.in != null ? clamp((T - (A(it.in) - 0.12)) / (it.inDur ?? 0.5)) : 1, kout = it.out != null ? 1 - appear(T, A(it.out) - 0.1, it.outDur ?? 0.45) : 1;
  if (kin <= 0 || kout <= 0) return;
  let x = V(it.x ?? 540, T), y = V(it.y ?? 1360, T), s = V(it.s ?? 0.8, T), alpha = V(it.alpha ?? 1, T), blur = V(it.blur ?? 0, T);
  if (it.arc) { const { from, to, h = 600, at, dur = 1.2 } = it.arc, u = eio(clamp((T - A(at)) / dur)); x = lerp(from[0], to[0], u); y = lerp(from[1], to[1], u) - Math.sin(u * Math.PI) * h; }
  const en = it.enter || (it.in != null ? 'fade' : 'none'); let dy = 0, sc = 1;
  if (en === 'rise') { dy = (1 - eo(kin)) * 260; blur += 12 * (1 - kin); alpha *= kin; }
  else if (en === 'pop') sc = kin >= 1 ? 1 : Math.max(0, eob(kin));
  else if (en === 'grow') { sc = lerp(0.2, 1, eo(kin)); alpha *= kin; }
  else if (en === 'fade') alpha *= eo(kin);
  alpha *= kout; if (it.outBlur && kout < 1) blur += 14 * (1 - kout);
  const b = it.bob === 0 || it.bob === false ? 0 : bob(t, it.bob ?? 5, 1.3, x * 0.013);
  let sx = 0, sy = 0; for (const a of it.shake || []) { const d = T - A(a); if (d > 0 && d < 0.45) { sx += Math.sin(d * 70) * 14 * (1 - d / 0.45); sy += Math.cos(d * 53) * 8 * (1 - d / 0.45); } }
  if (it.halo) glowAt(x, y + (it.halo.dy ?? -300) * s, (it.halo.r ?? 420) * s, V(it.halo.a ?? 0.5, T) * alpha, it.halo.col);
  let rot = V(it.rot ?? 0, T);
  if (V2 && it.bob !== 0 && it.bob !== false && it.sway !== false) { rot += 0.016 * Math.sin(t * 0.85 + x * 0.011); s *= 1 + 0.012 * Math.sin(t * 0.6 + x * 0.007); }
  puppet(make(it, T, t), { x: x + sx, y: y + dy + b + sy, s: s * sc, rot, blur, alpha, glow: V(it.glow ?? 0.5, T), flip: !!V(it.flip ?? false, T) });
  if (it.rod) rod(x + 20 * s, y - 300 * s + dy, x + 60);
}

// ---------------------------------------------------------------- hanging tags + leather words
function drawTag(g, T, t, i) {
  const k = g.in === null ? 1 : popIn(T, A(g.at ?? 0) - 0.05, 0.42) * (g.out != null ? 1 - appear(T, A(g.out) - 0.1, 0.35) : 1);
  if (k <= 0) return;
  const size = g.size ?? 56, rot = g.rot ?? (i % 2 ? 0.03 : -0.03), col = g.col ?? (g.red ? '#E8B8A8' : g.green ? '#CFE0C0' : '#F3E2BE');
  tag(g.t, V(g.x ?? 540, T), V(g.y ?? 420, T), k, t, rot, size, col);
  if (g.strike != null) { ctx.save(); ctx.font = `700 ${size}px NotoDeva`; const w = ctx.measureText(g.t).width + size; ctx.restore(); strike(V(g.x ?? 540, T), V(g.y ?? 420, T), w, ease(T, A(g.strike), A(g.strike) + 0.35)); }
}
function drawText(x, T) {
  const k = x.at == null ? 1 : appear(T, A(x.at) - 0.15, 0.4) * (x.out != null ? 1 - appear(T, A(x.out) - 0.1, 0.35) : 1);
  if (k <= 0) return;
  leatherText(x.t, x.x ?? 540, x.y ?? 470, k, x.size ?? 110, x.col);
  if (x.glow !== false) glowAt(x.x ?? 540, x.y ?? 470, (x.size ?? 110) * 4, 0.3 * k);
}

// big hook banner: readable on mute in the first 2 s. h: {t: "line1\nline2", y, size, out, red}
function hookTimes(h) {
  const lines = String(h.t).split('\n'), t0 = h.at != null ? A(h.at) : 0.05, t1 = h.out != null ? A(h.out) : t0 + 2.4;
  const stg = Math.min(0.9, Math.max(0.35, (t1 - t0 - 0.4) / lines.length));
  return lines.map((_, i) => t0 + i * stg);
}
function drawHook(h, T, t, first) {
  if (V2) return drawHookV2(h, T, t);
  const k = (first && h.at == null ? 1 : popIn(T, A(h.at ?? 0) - 0.05, 0.4)) * (h.out != null ? 1 - appear(T, A(h.out) - 0.1, 0.35) : 1);
  if (k <= 0) return;
  const lines = String(h.t).split('\n'), size = h.size ?? 92, lh = size * 1.28, y = h.y ?? 420, pad = size * 0.55;
  ctx.save(); ctx.font = `800 ${size}px NotoDeva`; const w = Math.min(1020, Math.max(...lines.map((l) => ctx.measureText(l).width)) + pad * 2);
  const hgt = lines.length * lh + pad * 0.9, sc = Math.min(1, 1020 / w) * (0.94 + 0.06 * k);
  ctx.translate(540, y + Math.sin(t * 1.6) * 3); ctx.rotate(-0.012); ctx.scale(sc, sc); ctx.globalAlpha = clamp(k);
  ctx.fillStyle = 'rgba(20,8,2,0.35)'; ctx.beginPath(); ctx.roundRect(-w / 2 + 8, -hgt / 2 + 12, w, hgt, 26); ctx.fill();
  ctx.fillStyle = h.red ? '#F2C9B8' : '#F6E6C2'; ctx.strokeStyle = '#3B1A08'; ctx.lineWidth = 6; ctx.beginPath(); ctx.roundRect(-w / 2, -hgt / 2, w, hgt, 26); ctx.fill(); ctx.stroke();
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = h.red ? '#7A1408' : '#2A0E00';
  lines.forEach((l, i) => ctx.fillText(l, 0, (i - (lines.length - 1) / 2) * lh + size * 0.06));
  ctx.restore();
}
// v2 hook: no card. Each line slams in on its beat, big outlined words over the moving scene; the last line glows gold.
function drawHookV2(h, T, t) {
  const kout = h.out != null ? 1 - appear(T, A(h.out) - 0.1, 0.3) : 1; if (kout <= 0) return;
  const lines = String(h.t).split('\n'), times = hookTimes(h), size = (h.size ?? 92) * 1.08, lh = size * 1.22, y = h.y ?? 420;
  ctx.save(); ctx.font = `800 ${size}px NotoDeva`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  lines.forEach((l, i) => {
    const u = clamp((T - times[i]) / 0.28); if (u <= 0) return;
    const sc = lerp(1.7, 1, eo(u)) * Math.min(1, 1000 / ctx.measureText(l).width), last = i === lines.length - 1;
    ctx.save(); ctx.translate(540 + Math.sin(t * 1.3 + i) * 4, y + (i - (lines.length - 1) / 2) * lh); ctx.rotate((i % 2 ? 0.018 : -0.018) * (1 - eo(u) * 0.5)); ctx.scale(sc, sc);
    ctx.globalAlpha = clamp(u * 3) * kout;
    ctx.shadowColor = 'rgba(10,3,0,0.85)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 10;
    ctx.lineWidth = 22; ctx.strokeStyle = '#1A0802'; ctx.strokeText(l, 0, 0);
    ctx.shadowColor = last ? 'rgba(255,170,60,0.95)' : 'rgba(0,0,0,0)'; ctx.shadowBlur = last ? 34 : 0; ctx.shadowOffsetY = 0;
    ctx.fillStyle = last || h.red ? (h.red ? '#FFB49A' : '#FFD98A') : '#FFF3DA'; ctx.fillText(l, 0, 0);
    ctx.restore();
  });
  ctx.restore();
}

// one-line outro (v6): "<book>… अंजनेय ऐप में… App Store और Play Store पर।" — icon + name, then both store tags
function outroOne(add, cue, li, sub) {
  const a = TM.lines[li].start - 0.15, AJ = A(`अंजनेय@${li}`), AP = A(`App@${li}`), PL = (() => { try { return A(`Play@${li}`); } catch { return AP + 0.6; } })();
  add({ id: 'OUT', at: a, note: 'outro: icon + अंजनेय + App Store / Play Store', zoom: 0, punch: 0, cam: [540, 960], draw(lt, d, t) {
    const T = t; screen(t, { lamps: 1 });
    const p = popIn(T, a + 0.1, 0.45); if (p > 0) { ctx.save(); ctx.translate(540, 640); ctx.scale(p, p); ctx.globalCompositeOperation = 'multiply'; ctx.beginPath(); ctx.roundRect(-160, -160, 320, 320, 76); ctx.clip(); ctx.drawImage(IMG.icon, -160, -160, 320, 320); ctx.restore(); }
    tag(sub, 540, 360, popIn(T, a + 0.05, 0.4), t, -0.02, 48);
    leatherText('अंजनेय', 540, 940, appear(T, AJ - 0.2, 0.35), 130);
    tag('App Store', 330, 1180, popIn(T, AP - 0.1, 0.4), t, -0.04, 58);
    tag('Play Store', 750, 1210, popIn(T, PL - 0.1, 0.4), t, 0.04, 58);
    tag('फ़ॉलो करें 🙏 रोज़ एक नई रील', 540, 1440, popIn(T, PL + 0.25, 0.4), t, -0.02, 50);
  } });
  cue(AJ, 'shimmer', { gain: 0.5 }); cue(AP, 'pop', { gain: 0.6 }); cue(PL, 'pop', { gain: 0.6 }); cue(PL + 0.5, 'bell', { gain: 0.5 });
}

// ---------------------------------------------------------------- scene templates
// Each returns { pre: [items drawn first], post(T, t): extra drawing after the cast, cues: [[anchor, type, gain]] }
const SCENES = {
  stage: () => ({}),
  // the man and his two shadow-doubles (bandhu): gold friend left, red enemy right; merge into him
  doubles(sh) {
    const { x = 540, y = 1360, s = 0.78, gold, red, merge, mergeEnd, pose = {} } = sh;
    return { post: null, under(T, t) {
      const g = on(T, gold), r = on(T, red), m = merge != null ? ease(T, A(merge) - 0.1, A(mergeEnd ?? merge) + 0.5) : 0;
      redWash(0.7 * r * (1 - m));
      if (g > 0) puppet(humanP(GOLD, { armF: [0.2, -0.4] }), { x: lerp(x - 330, x, m), y: y + bob(t, 6, 1.1), s: s * 1.08, blur: 3 + 4 * (1 - g), alpha: 0.8 * g * (1 - 0.6 * m), glow: 0.9 * g });
      if (r > 0) puppet(humanP(RED, { armF: [0.2, -0.4] }), { x: lerp(x + 330, x, m), y: y + bob(t, 6, 1.1, 2), s: s * 1.08, blur: 3 + 4 * (1 - r), alpha: 0.8 * r * (1 - 0.6 * m), glow: 0.3 * r, flip: true });
      puppet(humanP(MANAV, pose), { x, y: y + bob(t, 5), s, glow: 0.5 + 0.4 * m }); rod(x + 20, y - 300 * s, x + 60);
    }, cues: [[gold, 'shimmer', 0.5], [red, 'thud', 0.6], [merge, 'whoosh', 0.5]] };
  },
  // a scripture's speaker rises in, tags name the book and the verse
  source(sh) {
    const { who = 'krishna', book, ref, bookAt, refAt, x = 600, y = 1400, s = 0.82 } = sh, t0 = A(sh.at);
    const it = who === 'hanuman' ? { p: 'hanuman', pose: { namaste: 1, armF: [0.9, -2.2] }, flip: false }
      : who === 'tulsi' ? { p: 'tulsi', pose: { bless: true }, flip: true } : { p: who, pose: { bless: true }, flip: true };
    return { pre: [{ ...it, x, y: { from: y + 220, to: y, at: t0, dur: 0.8 }, s, glow: 0.8, blur: { from: 10, to: 0, at: t0, dur: 0.8 }, rod: true, ...(sh.speaker || {}) }],
      tags: [{ t: book, at: bookAt ?? t0 + 0.2, y: 380, size: 70, sfx: 'ghanta', gain: 0.6 }, ref && { t: ref, at: refAt ?? t0 + 0.8, y: 560, size: 48 }].filter(Boolean),
      lamps: { from: 0.6, to: 1, at: t0, dur: 0.8 }, heat: 0.2, cues: [[t0 + 0.1, 'riser', 0.3]] };
  },
  // verse words light up with the voice. lines: [li, …] (rows split at "…" in the script) or rows: [[w, w], …] with line
  verse(sh) {
    const { y0 = 540, size = 100, gap = 165, who } = sh; const rows = [];
    for (const li of sh.lines || [sh.line]) {
      // skip = leave the first n words of the line dark (e.g. "तुलसीदास जी लिखते हैं…" before the chaupai); then give rows
      const ws = lineWords(li).slice(sh.skip || 0), chunks = (sh.rows && sh.lines == null) ? sh.rows.map((r) => r.length) : TM.lines[li].text.split(/…|।|,/).map((c) => c.split(/[\s\-]+/).filter((w) => clean(w)).length).filter((n) => n > 0);
      let k = 0; for (const n of chunks) { const part = ws.slice(k, k + n); if (part.length) rows.push(part); k += n; }
    }
    const cuesV = rows.map((r, i) => [r[0].s, i === 0 ? 'chimes' : 'shimmer', 0.4]);
    return { pre: who ? [{ p: who === 'tulsi' ? 'tulsi' : who, x: 600, y: 1520, s: 0.6, glow: 0.7, flip: who !== 'hanuman', pose: who === 'hanuman' ? { namaste: 1 } : { bless: true } }] : [],
      lamps: 1, heat: 0.25, cues: cuesV,
      post(T) { rows.forEach((r, i) => lightWords(r.map((w) => w.w), r, y0 + i * gap, T, size)); } };
  },
  // sukh strip: a leather band from शुरू to अंत whose colour runs from → to; a lamp-bead travels along it
  strip(sh) {
    const RGB = { poison: [46, 110, 60], nectar: [240, 190, 70], grey: [120, 110, 100], red: [170, 50, 30] };
    const col = (c) => (Array.isArray(c) ? c : RGB[c] || RGB.grey), mix = (a, b, k) => a.map((v, i) => Math.round(lerp(v, b[i], k)));
    return { post(T) {
      for (const st of sh.strips || [sh]) {
        const y = st.y ?? 1000, k = ease(T, A(st.at ?? sh.at), A(st.at ?? sh.at) + 0.8), from = col(st.from), to = col(st.to), x0 = 120, x1 = 960, w = (x1 - x0) * k; if (k <= 0) continue;
        ctx.save(); ctx.globalCompositeOperation = 'multiply'; const g = ctx.createLinearGradient(x0, 0, x1, 0); g.addColorStop(0, `rgb(${from})`); g.addColorStop(1, `rgb(${to})`);
        ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(x0, y - 34, w, 68, 20); ctx.fill(); ctx.strokeStyle = '#160803'; ctx.lineWidth = 6; ctx.stroke(); ctx.restore();
        if (k >= 1 && st.bead) { const m = ease(T, A(st.bead[0]), A(st.bead[1])), bx = lerp(x0 + 30, x1 - 30, m); glowAt(bx, y, 90, 0.9, '255,235,170'); ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgb(${mix(from, to, m)})`; ctx.beginPath(); ctx.arc(bx, y, 20, 0, TAU); ctx.fill(); ctx.restore(); }
        const lb = st.labels || ['शुरू', 'अंत']; leatherText(lb[0], x0 + 70, y + 90, k, 44); leatherText(lb[1], x1 - 70, y + 90, k, 44);
      } } };
  },
  // modern examples: props pop in one by one, each with a hanging label. items: [{p, t, at, s, col…}]
  list(sh) {
    const its = sh.items, n = its.length, y = sh.y ?? 1250, cols = sh.cols ?? (n <= 3 ? n : 2), rows = Math.ceil(n / cols);
    const pre = [], tags = [];
    its.forEach((o, i) => { const c = i % cols, r = Math.floor(i / cols), x = (c + 0.5) * (1080 / cols), yy = y + (r - (rows - 1) / 2) * (sh.rowGap ?? 470);
      pre.push({ x, y: yy, s: o.s ?? 0.75, enter: 'pop', in: o.at, glow: 0.7, ...o, t: undefined });
      tags.push({ t: o.t, at: o.at, out: o.out, x, y: yy + (o.labelDy ?? 120), size: o.size ?? 50, red: o.red, sfx: o.sfx ?? 'pop', gain: 0.45 }); });
    return { pre, tags };
  },
  // the one-word comment CTA: question tag, "कमेंट करें 👇", answer tags
  cta(sh) {
    const li = sh.line, ans = sh.answers || [], n = ans.length;
    const pos = n <= 2 ? [[290, 1180], [790, 1220]] : n === 3 ? [[200, 1180], [540, 1240], [880, 1180]] : [[290, 1100], [790, 1130], [290, 1340], [790, 1370]];
    const ct = (() => { try { return A(`कमेंट@${li}`); } catch { return A(`L${li}`) + 1; } })();
    const tags = [{ t: sh.q, at: sh.qAt ?? `L${li}`, y: 380, size: sh.qSize ?? 56, sfx: 'pop' }, { t: 'कमेंट करें 👇', at: ct, y: 560, size: 44, sfx: 'pop', gain: 0.4 }];
    ans.forEach((a, i) => tags.push({ t: a.t, at: a.at, x: a.x ?? pos[i][0], y: a.y ?? pos[i][1], size: a.size ?? (n > 2 ? 64 : 78), red: a.red, rot: i % 2 ? 0.06 : -0.06, sfx: a.sfx ?? (a.red ? 'thud' : 'shimmer'), gain: 0.5 }));
    return { tags };
  },
};

// ---------------------------------------------------------------- build
export function buildShots(reel, custom = {}) {
  if (!reel) throw new Error('no reel.json (and no hand-written shots.js)');
  const S = [], CUES = [];
  const cue = (t, type, o = {}) => { if (t == null || !type) return; CUES.push({ t: +Math.max(0, t).toFixed(3), type, ...o }); };
  const addCues = (list) => (list || []).forEach(([a, type, gain = 0.5, extra = {}]) => { if (a == null) return; cue(A(a), type, { gain, ...extra }); });
  V2 = reel.style !== 'v1';
  const add = (o) => S.push({ zoom: 0, punch: 0, cam: [540, 960], ...o });
  const num = (v) => (typeof v === 'number' ? v : Array.isArray(v) ? (Array.isArray(v[0]) ? v[0][1] : v[0]) : v && v.from != null ? v.from : null);
  const camOf = (cast) => {
    const pts = cast.filter((c) => (LOOKS[c.p] || ['hanuman', 'vanara', 'yogi', 'sita'].includes(c.p)) && num(c.x) != null).map((c) => [num(c.x), num(c.y ?? 1360) - 330 * (num(c.s ?? 0.8) || 0.8)]);
    if (!pts.length) return [540, 980];
    const mx = pts.reduce((a, p) => a + p[0], 0) / pts.length, my = pts.reduce((a, p) => a + p[1], 0) / pts.length;
    return [clamp(mx, 400, 680), clamp(my, 800, 1250)];
  };

  reel.shots.forEach((sh0, idx) => {
    const at = idx === 0 ? 0 : Math.max(0, sh0.at != null ? A(sh0.at) : A(`L${sh0.line}`) - 0.15);
    const sh = { ...sh0, at }, kind = sh.scene || 'stage';
    const tpl = custom[kind] ? custom[kind](sh, API) : SCENES[kind] ? SCENES[kind](sh) : null;
    if (!tpl) throw new Error(`shot ${idx + 1}: unknown scene "${kind}" (scenes: ${Object.keys(SCENES)}${Object.keys(custom).length ? ', custom: ' + Object.keys(custom) : ''})`);
    const cast = [...(tpl.pre || []), ...(sh.cast || [])], tags = [...(tpl.tags || []), ...(sh.tags || [])], texts = sh.texts || [], fx = sh.fx || [];
    const lamps = sh.lamps ?? tpl.lamps ?? 0.9, heat = sh.heat ?? tpl.heat ?? 0, tint = sh.tint ?? 0;
    const kicks = V2 ? [...tags.filter((g) => g.at != null && g.in !== null).map((g) => A(g.at)), ...(sh.hook ? hookTimes(sh.hook).slice(1) : [])] : [];
    add({ id: sh.id || `S${String(idx + 1).padStart(2, '0')}`, at, note: sh.note || kind,
      zoom: sh.zoom ?? (V2 ? (kind === 'verse' || kind === 'source' ? 0.05 : 0.09) : 0), punch: sh.punch ?? (V2 && idx > 0 ? 0.06 : 0),
      cam: sh.cam || (V2 ? camOf(cast) : [540, 960]), pan: sh.pan ?? (V2 ? (idx % 2 ? 46 : -46) : 0), kicks, reveal: V2 && idx === 0 ? (sh.reveal ?? 0.28) : 0,
      atmos: sh.atmos ?? (kind === 'verse' ? 0.6 : 1), overlay: sh.hook && V2 ? (t) => drawHookV2(sh.hook, t, t) : null, draw(lt, d, t) {
      const T = t;
      ctx.save();
      const sk = (sh.shake || []).map(A).reduce((acc, a) => { const d2 = T - a; return d2 > 0 && d2 < 0.45 ? acc + (1 - d2 / 0.45) : acc; }, 0);
      if (sk) ctx.translate(Math.sin(T * 70) * 16 * sk, Math.cos(T * 53) * 9 * sk);
      screen(t, { lamps: V(lamps, T), heat: V(heat, T), tint: V(tint, T) });
      if (sh.red != null) redWash(V(sh.red, T), sh.redSide ?? 1);
      tpl.under && tpl.under(T, t);
      for (const it of cast) { if (it.front) continue; drawItem(it, T, t); }
      if (sh.ground) ground(sh.ground === true ? 1640 : sh.ground, sh.groundCol);
      for (const it of cast) if (it.front) drawItem(it, T, t);
      for (const f of fx) {
        if (f.type === 'wind') windStreaks(t, V(f.a ?? 1, T), f.y0, f.y1);
        else if (f.type === 'glow') glowAt(V(f.x ?? 540, T), V(f.y ?? 960, T), V(f.r ?? 400, T), V(f.a ?? 0.5, T) * (f.at != null ? on(T, f.at) : 1) * (f.out != null ? 1 - appear(T, A(f.out), 0.5) : 1), f.col);
        else if (f.type === 'flash') { const d2 = T - A(f.at); if (d2 > 0 && d2 < 0.6) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = `rgba(255,220,150,${0.6 * (1 - d2 / 0.6)})`; ctx.fillRect(0, 0, W, H); ctx.restore(); } }
        else if (f.type === 'dark') { const a = V(f.a ?? 0.5, T); if (a > 0) { ctx.save(); ctx.fillStyle = `rgba(10,4,0,${a})`; ctx.fillRect(0, 0, W, H); ctx.restore(); } }
      }
      tpl.post && tpl.post(T, t);
      texts.forEach((x) => drawText(x, T));
      tags.forEach((g, i) => drawTag(g, T, t, i));
      if (sh.hook && !V2) drawHook(sh.hook, T, t, idx === 0);
      ctx.restore();
    } });
    if (V2) { if (idx === 0) { cue(0.0, 'boom', { gain: 0.55 }); cue(0.02, 'shimmer', { gain: 0.5 }); } else cue(Math.max(0, at - 0.12), 'swipe', { gain: 0.7 }); }
    addCues(tpl.cues); addCues(sh.cues);
    tags.forEach((g) => { if (g.sfx === false || g.at == null || g.in === null) return; cue(A(g.at), g.sfx || 'pop', { gain: g.gain ?? 0.4 }); });
  });
  addCues(reel.cues);
  // outro: line with "अंजनेय" + line with "App"
  const lines = TM.lines.map((l) => l.text), li1 = lines.findIndex((l) => l.includes('अंजनेय')), li2 = li1 < 0 ? -1 : lines.findIndex((l, i) => i > li1 && l.includes('App'));
  if (reel.outro !== false && li1 >= 0) {
    const sub = (reel.outro && reel.outro.sub) || 'हर श्लोक, अर्थ के साथ';
    if (li2 >= 0) outro(add, cue, li1, li2, sub); else if (lines[li1].includes('App')) outroOne(add, cue, li1, sub);
  }
  return { shots: S, cues: CUES };
}
const API = { A, V, ctx, screen, puppet, rod, tag, leatherText, glowAt, redWash, appear, popIn, ease, bob, PROPS, LOOKS, drawItem };
export { API };
