// MILAN puppets: human figures in profile (Ram, Lakshman, the brahmin disguise), Mount Rishyamuka.
// Same leather language as puppet.js: dyed fills, ink outline, punched holes that let the lamp through.
import { ctx, TAU, lerp, rnd } from './core/lib.js';
import { L, P, piece, hole, holeRow, rosette, stripe, absHoles, limbP } from './puppet.js';
import { bearHead } from './puppet2.js';

export const RAM = { skin: '#3F6FB0', dhoti: '#E8B33A', border: '#B3231C', crown: 'tall', bow: true, scarf: '#C2452A' };
export const LAX = { skin: '#E0A048', dhoti: '#D8432A', border: '#E6B03A', crown: 'short', bow: true, scarf: '#2F7A4C' };
export const MANAV = { skin: '#D99A5C', dhoti: '#3F7FA0', border: '#E6B03A', crown: 'pagdi', pagdi: '#C2452A', scarf: '#E6B03A' };
export const KRISHNA = { skin: '#2F63B0', dhoti: '#F0C030', border: '#B3231C', crown: 'mor', scarf: '#2F7A4C' };
export const ARJUNA = { skin: '#D9A060', dhoti: '#F2F0E6', border: '#B3231C', crown: 'short', bow: true, scarf: '#9A1C18' };
export const RISHI = { skin: '#E8B482', dhoti: '#E88A2A', border: '#9A1C18', crown: 'none', shikha: true, scarf: '#F1C062', jata: true };
export const BRAHMIN = { skin: '#E8B482', dhoti: '#E88A2A', border: '#9A1C18', crown: 'none', shikha: true, staff: true, scarf: '#F1C062' };

function headH(holes, o, look, eye = 1) {
  const { skin, crown } = o;
  // long hair behind (not for the shaven brahmin)
  if (crown !== 'none') piece(() => { ctx.beginPath(); ctx.moveTo(-50, -60); ctx.bezierCurveTo(-120, -10, -110, 90, -70, 130); ctx.lineTo(-20, 110); ctx.bezierCurveTo(-40, 40, -30, 0, -10, -40); ctx.closePath(); }, '#1E120C');
  // face in profile
  piece(() => { ctx.beginPath(); ctx.moveTo(-55, 30); ctx.bezierCurveTo(-75, -40, -50, -100, 10, -102); ctx.bezierCurveTo(50, -102, 66, -80, 66, -56); ctx.lineTo(72, -32); ctx.lineTo(96, -2); ctx.lineTo(76, 6); ctx.lineTo(82, 18); ctx.lineTo(74, 26); ctx.lineTo(76, 40); ctx.bezierCurveTo(70, 58, 40, 70, 10, 66); ctx.bezierCurveTo(-20, 62, -45, 50, -55, 30); ctx.closePath(); }, skin);
  // ear + earring
  piece(() => { ctx.beginPath(); ctx.ellipse(-12, -6, 16, 24, 0, 0, TAU); }, skin, 4); hole(holes, -12, -6, 5);
  piece(() => { ctx.beginPath(); ctx.arc(-12, 30, 12, 0, TAU); }, L.gold, 4); hole(holes, -12, 30, 4);
  // eye = almond hole
  ctx.fillStyle = L.ink; ctx.beginPath(); ctx.ellipse(40, -34, 22, 11 * Math.max(0.2, eye), -0.1, 0, TAU); ctx.fill();
  ctx.fillStyle = L.hole; ctx.beginPath(); ctx.ellipse(40, -34, 15, 6 * Math.max(0.1, eye), -0.1, 0, TAU); ctx.fill(); holes.push([40, -34, 11, 1.6 * eye, ctx.getTransform()]);
  ctx.strokeStyle = L.ink; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(18, -56); ctx.quadraticCurveTo(42, -66, 66, -54); ctx.stroke();
  ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(60, 30); ctx.quadraticCurveTo(68, 34, 76, 30); ctx.stroke();
  // tilak
  ctx.strokeStyle = '#D72A1E'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(56, -92); ctx.lineTo(60, -66); ctx.stroke();
  if (crown === 'tall' || crown === 'short') {
    const h = crown === 'tall' ? 230 : 160;
    piece(() => P([[-52, -86], [70, -96], [74, -128], [-48, -118]]), L.gold); holeRow(holes, [[-40, -104], [64, -112]], 18, 4.5);
    piece(() => P([[-44, -118], [70, -128], [40, -128 - h * 0.5], [14, -128 - h], [-6, -128 - h * 0.5], [-30, -128 - h * 0.3]]), L.gold);
    rosette(holes, 16, -128 - h * 0.35, 14); rosette(holes, 14, -128 - h * 0.7, 10); hole(holes, 14, -128 - h + 14, 5);
    stripe(() => P([[-34, -150], [58, -158], [54, -172], [-30, -164]]), L.red, 5);
    piece(() => { ctx.beginPath(); ctx.arc(14, -128 - h - 12, 12, 0, TAU); }, L.red, 4);
  } else if (crown === 'pagdi') {
    piece(() => { ctx.beginPath(); ctx.moveTo(-58, -60); ctx.bezierCurveTo(-80, -150, 40, -175, 78, -110); ctx.lineTo(70, -70); ctx.bezierCurveTo(30, -95, -20, -90, -58, -60); ctx.closePath(); }, o.pagdi || '#C2452A');
    stripe(() => { ctx.beginPath(); ctx.moveTo(-50, -100); ctx.quadraticCurveTo(10, -140, 72, -100); }, L.gold, 8); holeRow(holes, [[-40, -118], [56, -128]], 22, 4);
    piece(() => { ctx.beginPath(); ctx.moveTo(-60, -90); ctx.quadraticCurveTo(-110, -60, -90, 10); ctx.lineTo(-70, 0); ctx.quadraticCurveTo(-80, -50, -50, -80); ctx.closePath(); }, o.pagdi || '#C2452A', 4);
  } else if (crown === 'mor') {
    piece(() => P([[-52, -86], [70, -96], [74, -128], [-48, -118]]), L.gold); holeRow(holes, [[-40, -104], [64, -112]], 18, 4.5);
    piece(() => P([[-44, -118], [70, -128], [50, -190], [-30, -180]]), L.gold); rosette(holes, 12, -158, 12);
    ctx.save(); ctx.translate(-20, -180); ctx.rotate(-0.5);
    piece(() => { ctx.beginPath(); ctx.ellipse(0, -80, 34, 90, 0, 0, TAU); }, '#2F7A4C', 4);
    piece(() => { ctx.beginPath(); ctx.ellipse(0, -110, 22, 32, 0, 0, TAU); }, '#2C5DA8', 4); hole(holes, 0, -112, 9);
    ctx.restore();
  } else if (o.shikha) {
    ctx.strokeStyle = L.ink; ctx.lineWidth = 14; ctx.beginPath(); ctx.moveTo(-30, -96); ctx.quadraticCurveTo(-70, -130, -60, -80); ctx.stroke();
    ctx.strokeStyle = '#1E120C'; ctx.lineWidth = 8; ctx.stroke();
    ctx.strokeStyle = '#FFF4D8'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(30, -88); ctx.lineTo(60, -88); ctx.moveTo(30, -78); ctx.lineTo(60, -78); ctx.stroke(); // tripundra
  }
}

// a standing figure in profile facing right. origin = pelvis, feet at +420.
// o: { armF:[a1,a2], armB:[a1,a2], namaste, bless, eye, lookBack, walk, bowDown }
export function humanP(look, o = {}) {
  return (holes) => {
    const base = ctx.getTransform();
    const { armF = [1.35, -0.9], armB = [1.9, -0.5], eye = 1, walk = 0, bowDown = 0 } = o;
    const ws = Math.sin(walk) * 40;
    // bow + quiver behind
    if (look.bow) { ctx.save(); ctx.lineCap = 'round'; const bow = () => { ctx.beginPath(); ctx.moveTo(-120, -520); ctx.bezierCurveTo(-10, -360, -10, 60, -120, 200); }; bow(); ctx.strokeStyle = L.ink; ctx.lineWidth = 26; ctx.stroke(); bow(); ctx.strokeStyle = '#8A4A1C'; ctx.lineWidth = 16; ctx.stroke();
      ctx.strokeStyle = '#F4EBD8'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-120, -520); ctx.lineTo(-120, 200); ctx.stroke(); ctx.restore();
      piece(() => P([[-90, -360], [-40, -380], [-20, -120], [-70, -100]]), '#7A4A22'); holeRow(holes, [[-60, -340], [-45, -140]], 26, 4.5);
      for (let i = 0; i < 4; i++) piece(() => P([[-80 + i * 12, -380], [-74 + i * 12, -420], [-66 + i * 12, -380]]), '#F4EBD8', 3); }
    if (look.staff) { ctx.save(); ctx.strokeStyle = L.ink; ctx.lineWidth = 18; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(150, -520); ctx.lineTo(160, 430); ctx.stroke(); ctx.strokeStyle = '#8A5A2A'; ctx.lineWidth = 10; ctx.stroke(); ctx.restore(); }
    // back arm
    limbP(holes, -30, -320, armB, look.skin);
    // dhoti to the ankles + feet
    piece(() => P([[-85, -20], [85, -20], [120 + ws * 0.4, 390], [-110 + ws * 0.4, 400]]), look.dhoti);
    stripe(() => P([[-108, 388], [118, 380], [118, 358], [-106, 366]]), look.border, 8);
    holeRow(holes, [[-70, 40], [-95, 330]], 28, 4.5); rosette(holes, 20, 150, 18); rosette(holes, 10, 290, 12);
    piece(() => { ctx.beginPath(); ctx.ellipse(-30 - ws, 418, 46, 16, 0, 0, TAU); }, look.skin, 5);
    piece(() => { ctx.beginPath(); ctx.ellipse(70 + ws, 418, 46, 16, 0, 0, TAU); }, look.skin, 5);
    // torso
    ctx.save(); ctx.translate(0, -20); ctx.rotate(bowDown * 0.35); ctx.translate(0, 20);
    piece(() => P([[-70, -15], [-85, -200], [-55, -330], [-5, -360], [75, -310], [82, -230], [55, -120], [70, -15]]), look.skin);
    piece(() => P([[-75, -30], [75, -30], [75, 0], [-75, 0]]), L.gold, 5); holeRow(holes, [[-65, -15], [65, -15]], 20, 4);
    holeRow(holes, [[-45, -330], [10, -200], [55, -60]], 24, 4.5); // janeu
    stripe(() => { ctx.beginPath(); ctx.moveTo(-60, -320); ctx.quadraticCurveTo(10, -270, 80, -300); }, look.scarf, 18);
    rosette(holes, 20, -250, 14);
    // look.heads = n: Ravan's extra heads fan out behind the main one; look.head = 'bear': Jambavan
    if (look.heads > 1) for (let i = look.heads - 1; i >= 1; i--) { const sd = i % 2 ? -1 : 1, k = Math.ceil(i / 2);
      ctx.save(); ctx.translate(10 + sd * k * 70, -455 - k * 26); ctx.scale(0.82, 0.82); headH(holes, look, o, eye); ctx.restore(); }
    if (look.head === 'bear') { ctx.save(); ctx.translate(30, -470); ctx.scale(0.72, 0.72); bearHead()(holes); ctx.restore(); }
    else { ctx.save(); ctx.translate(10, -455); headH(holes, look, o, eye); ctx.restore(); }
    // front arm
    if (o.namaste) limbP(holes, 20, -320, [0.9, -2.2], look.skin);
    else if (o.bless) limbP(holes, 20, -320, [-0.1, -1.4], look.skin);
    else limbP(holes, 20, -320, armF, look.skin);
    ctx.restore();
    absHoles(holes, base);
  };
}
export function mountainP() {
  return (holes) => {
    piece(() => P([[-420, 400], [-360, 80], [-260, -40], [-180, -260], [-80, -380], [20, -300], [110, -160], [220, -60], [330, 120], [420, 400]]), '#5A4A3A');
    piece(() => P([[-180, -260], [-80, -380], [20, -300], [-40, -280], [-100, -300]]), '#7A6A55', 4);
    for (let i = 0; i < 26; i++) hole(holes, (rnd(i) - 0.5) * 600, -200 + rnd(i + 5) * 500, 4 + 4 * rnd(i + 2));
    // a few trees
    [[-300, 60], [260, 40], [-120, -150]].forEach(([x, y]) => { piece(() => P([[x - 6, y], [x + 6, y], [x + 4, y - 60], [x - 4, y - 60]]), '#5A3418', 3); piece(() => { ctx.beginPath(); ctx.ellipse(x, y - 90, 50, 40, 0, 0, TAU); }, L.green, 4); hole(holes, x, y - 90, 8); });
  };
}
