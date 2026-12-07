// Captions in the Anjaneya look: Plus Jakarta Sans Bold, cream with a deep-brown outline, ONE temple-gold word,
// in the upper band (y ≈ 430) so the phone screens below stay clear. "caps": "-" = no captions for that line.
import { ctx, clamp, lerp, seg, eob } from './lib.js';
import { T, lineWords } from './timing.js';
import { B } from './brand.js';

export const CAP = { y: 430, size: 100, maxW: 940 };
let caps = [];
const nm = (w) => String(w).normalize('NFD').toLowerCase().replace(/[^\p{L}\p{M}\p{N}']+/gu, '');

export function buildCaptions(script) {
  caps = [];
  script.lines.forEach((ln, i) => {
    if (ln.caps === '-') return;
    const chunks = ln.caps.split('|').map((s) => s.trim()).filter(Boolean);
    const ws = lineWords(i); if (!ws.length) return;
    let from = 0;
    chunks.forEach((c, j) => {
      const first = nm(c.split(/[\s-]+/)[0]);
      const idx = j === 0 ? 0 : ws.findIndex((w, k) => k > from && (nm(w.w) === first || (first.length > 2 && nm(w.w).startsWith(first))));
      if (idx < 0) throw new Error(`caption "${c}" not found in line ${i}`);
      from = idx + c.split(/[\s-]+/).length - 1;
      caps.push({ line: i, s: ws[idx].s - 0.06, words: c.split(/\s+/).map((w) => ({ txt: w.replace('*', ''), hi: w.startsWith('*') })) });
    });
  });
  caps.forEach((c, k) => {
    const next = caps[k + 1], lineEnd = T.lines[c.line].end;
    c.e = next ? (next.s - lineEnd > 0.6 && next.line !== c.line ? lineEnd + 0.3 : next.s) : lineEnd + 0.4;
  });
  return caps;
}
export const captionList = () => caps;

export function drawCaption(t) {
  const c = caps.find((c) => t >= c.s && t < c.e); if (!c) return;
  const lt = t - c.s, size = CAP.size;
  ctx.font = `700 ${size}px NotoDeva`; ctx.letterSpacing = '0px';
  const sp = size * 0.3;
  c.words.forEach((w) => (w.w = ctx.measureText(w.txt).width));
  const width = (ws) => ws.reduce((a, w) => a + w.w, 0) + sp * (ws.length - 1);
  let lines = [c.words];
  if (width(c.words) > CAP.maxW && c.words.length > 1) {
    let best = null;
    for (let i = 1; i < c.words.length; i++) { const a = c.words.slice(0, i), b = c.words.slice(i), m = Math.max(width(a), width(b)); if (!best || m < best.m) best = { m, l: [a, b] }; }
    lines = best.l;
  }
  const fit = Math.min(1, CAP.maxW / Math.max(...lines.map(width)));
  const sc = (lt < 0.18 ? lerp(0.8, 1, eob(seg(lt, 0, 0.18))) : 1) * fit;
  ctx.save(); ctx.translate(540, CAP.y); ctx.scale(sc, sc); ctx.globalAlpha = clamp(lt / 0.08);
  ctx.textBaseline = 'middle'; ctx.textAlign = 'left'; ctx.lineJoin = 'round';
  const lh = size * 1.3, y0 = -(lines.length - 1) * lh / 2;
  lines.forEach((ln, li) => {
    let x = -width(ln) / 2; const y = y0 + li * lh;
    for (const w of ln) {
      ctx.shadowColor = 'rgba(20,5,0,0.55)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 8;
      ctx.lineWidth = 20; ctx.strokeStyle = B.ink; ctx.strokeText(w.txt, x, y);
      ctx.shadowColor = 'transparent';
      ctx.fillStyle = w.hi ? B.goldLight : B.cream; ctx.fillText(w.txt, x, y); x += w.w + sp;
    }
  });
  ctx.letterSpacing = '0px'; ctx.restore();
}
