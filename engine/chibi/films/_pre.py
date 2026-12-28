# आज का अर्जुन — Janak's dream in the chibi storybook style (warm dusk palette, block-print walls, top captions).
import sys, json, math, subprocess, numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont
from chibi import *

P = '/home/claude/anime/aadat/'
W, H, FPS = 1080, 1920, 24
T = json.load(open(P + 'data/timing.json')); WORDS = json.load(open(P + 'data/words.json'))
ST, EN, SPK = T['starts'], T['ends'], T['spk']; DUR = T['dur'] + 0.5
def Wd(line, i): return [w for w in WORDS if w['line'] == line][i]['s']
import scipy.io.wavfile as wv
fs_, nar = wv.read(P + 'data/narration.wav'); mono = nar.astype(np.float32).mean(1) / 32768; hop = fs_ // FPS
ENV = np.array([np.sqrt(np.mean(mono[i:i + hop] ** 2)) for i in range(0, len(mono), hop)]); ENV = list(ENV / ENV.max())
def talk(who, t):
    for s, e, sp in zip(ST, EN, SPK):
        if sp == who and s - 0.04 <= t <= e + 0.04:
            v = ENV[min(int(t * FPS) // 2 * 2, len(ENV) - 1)]; return 0 if v < 0.1 else min(1, 0.15 + v * 1.2)
    return 0.0
def blinkf(t, period=3.3, off=0.0): return ((t + off) % period) < 0.1

FONT = '/home/claude/anime/fonts/mukta800.ttf'
def F(sz, f=FONT): return ImageFont.truetype(f, sz, layout_engine=ImageFont.Layout.RAQM)
def to_bgra(im):
    a = np.array(im); b = a[..., [2, 1, 0, 3]].astype(np.float32); b[..., :3] *= b[..., 3:4] / 255; return b.astype(np.uint8)
def over(dst, src):
    a = src[..., 3:4].astype(np.float32) / 255
    return (src.astype(np.float32) + dst.astype(np.float32) * (1 - a)).astype(np.uint8)
def place(out, img, y):
    if img is None: return out
    h = img.shape[0]; out[y:y + h] = over(out[y:y + h], img); return out

FLOOR = 1560
rng = np.random.default_rng(5)
RND = rng.uniform(0, 1, (300, 3))
def lin(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for p, col, a in stops: g.add_color_stop_rgba(p, *rgb(col, a))
    c.set_source(g)
def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 2, x, y, r); g.add_color_stop_rgba(0, *rgb(col, a)); g.add_color_stop_rgba(1, *rgb(col, 0)); c.rectangle(x - r, y - r, 2 * r, 2 * r); c.set_source(g); c.fill()

J = dict(gold='#F2C23C')
def void(c, t, warm=0):    # screen space
    c.rectangle(0, 0, W, H); lin(c, 0, 0, 0, H, [(0, '#0B0720', 1), (.5, '#23114A', 1), (1, '#0B0720', 1)]); c.fill()
    for i in range(130): a, b, d = RND[i]; ell(c, a * W, (b * H - t * 14 * d) % H, 1 + 2.4 * d, 1 + 2.4 * d); c.set_source_rgba(1, .95, .85, .35 + .5 * abs(math.sin(t * 1.5 + i))); c.fill()
    if warm: glow(c, 540, 1010, 1000, '#F6B443', .55 * warm)
def fallen_crown(c, x, y, r):
    c.save(); c.translate(x, y); c.rotate(r); c.move_to(-66, 26); c.line_to(-76, -36); c.line_to(-36, -8); c.line_to(0, -58); c.line_to(36, -8); c.line_to(76, -36); c.line_to(66, 26); c.close_path(); fs(c, J['gold'], 5); ell(c, 0, 4, 10, 11); fs(c, '#D2343E', 3); c.restore()
# ---------- the man ----------
M = dict(skin='#D9A074', shade='#B87E52', hair='#1E1614', shirt='#E9EEF4', shirtS='#C2CCDA', tie='#2F6FA8', pant='#39435C')
def cig(c, x, y, rot=0, lit=1, t=0, s=1, broken=False):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if broken:
        for sd in (-1, 1): c.save(); c.translate(sd * 22, 6); c.rotate(sd * .5); rrect(c, -18, -6, 36, 12, 3); fs(c, '#F0A24A' if sd < 0 else '#FBF6EC', 3); c.restore()
    else:
        rrect(c, 0, -6, 24, 12, 3); fs(c, '#F0A24A', 3); rrect(c, 22, -6, 40, 12, 3); fs(c, '#FBF6EC', 3)
        if lit: glow(c, 64, 0, 30, '#FF7A2E', .9); ell(c, 63, 0, 6, 6); c.set_source_rgba(1, .45, .15, 1); c.fill()
    c.restore()
def man(c, t, e, pose=None):
    p = dict(armL=.25, armR=-.25, cig=0, broken=0, shadow=1); p.update(pose or {}); br = math.sin(t * 2.2) * 3
    c.save()
    if p['shadow']: ell(c, 0, 4, 80, 13); c.set_source_rgba(0, 0, 0, .22); c.fill()
    for sd in (-1, 1): rrect(c, sd * 28 - 20, -112, 40, 104, 13); fs(c, M['pant']); ell(c, sd * 33, -9, 31, 14); fs(c, '#2A2024')
    c.translate(0, br)
    spath(c, [(-62, -224), (62, -224), (74, -150), (70, -94), (-70, -94), (-74, -150)]); fs(c, M['shirt'])
    c.save(); c.rectangle(24, -218, 44, 118); c.set_source_rgba(*rgb(M['shirtS'], .7)); c.fill(); c.restore()
    c.move_to(-9, -206); c.line_to(9, -206); c.line_to(16, -128); c.line_to(0, -110); c.line_to(-14, -128); c.close_path(); fs(c, M['tie'], 4); rrect(c, -12, -222, 24, 18, 5); fs(c, M['tie'], 4)
    arm(c, -60, -208, -p['armL'], 92, M['shirt'], M['skin']); rx, ry = arm(c, 60, -208, -p['armR'], 92, M['shirt'], M['skin'])
    if p['cig']: cig(c, rx + 2, ry - 12, -.5, p.get('lit', 1), t)
    if p['broken']: cig(c, rx + 2, ry - 22, 0, 0, t, 1, True)
    c.save(); c.rotate(e.get('tilt', 0))
    for sd in (-1, 1): ell(c, sd * 118, HEAD_Y + 8, 18, 22); fs(c, M['skin'], 4)
    head_shape(c); fs(c, M['skin'], 5.5)
    c.save(); head_shape(c); c.clip(); ell(c, 165, HEAD_Y + 20, 90, 160); c.set_source_rgba(*rgb(M['shade'], .35)); c.fill(); ell(c, 0, HEAD_Y + 104, 104, 48); c.set_source_rgba(*rgb('#3A2A26', .26)); c.fill()
    c.restore(); face(c, e, M['skin'], M['shade'], t)
    if e.get('eyes') in ('open', 'half', 'wide'):    # tired under-eyes
        for sd in (-1, 1): c.move_to(sd * 50 - 18, HEAD_Y + 53); c.curve_to(sd * 50 - 6, HEAD_Y + 60, sd * 50 + 6, HEAD_Y + 60, sd * 50 + 18, HEAD_Y + 53); c.set_source_rgba(*rgb('#8A5A48', .6 * e.get('tired', 1))); c.set_line_width(5); c.stroke()
    spath(c, [(-124, HEAD_Y), (-128, HEAD_Y - 66), (-92, HEAD_Y - 122), (-20, HEAD_Y - 146), (66, HEAD_Y - 138), (118, HEAD_Y - 96), (128, HEAD_Y - 48), (122, HEAD_Y), (108, HEAD_Y - 44), (84, HEAD_Y - 72), (20, HEAD_Y - 62), (-50, HEAD_Y - 84), (-92, HEAD_Y - 60), (-110, HEAD_Y - 36)]); fs(c, M['hair'])
    c.restore(); c.restore(); return rx, ry
# ---------- the craving: a thing made of smoke ----------
BL = [(0, -40, 200), (-130, 30, 140), (130, 30, 140), (-90, -160, 140), (90, -160, 140), (0, -230, 120), (-170, 150, 110), (170, 150, 110), (0, 130, 170), (-60, 250, 100), (70, 260, 96), (10, 350, 66), (30, 420, 38)]
def talab(c, x, y, s, t, mood='evil', talk_=0, a=1, look=(0, 0), wob=1):
    if a <= 0 or s <= 0: return
    c.push_group(); c.save(); c.translate(x, y); c.scale(s, s); q = [(bx + math.sin(t * 1.9 + i * 1.3) * 13 * wob, by + math.cos(t * 1.6 + i) * 11 * wob, r * (1 + .035 * math.sin(t * 2.5 + i * 2))) for i, (bx, by, r) in enumerate(BL)]
    for bx, by, r in q: ell(c, bx, by, r + 13, r + 13); c.set_source_rgba(*rgb('#1C1430')); c.fill()
    for bx, by, r in q: ell(c, bx, by, r, r); c.set_source_rgba(*rgb('#5B4C7C')); c.fill()
    for bx, by, r in q[:9]: ell(c, bx - r * .22, by - r * .28, r * .62, r * .55); c.set_source_rgba(*rgb('#8272A8', .5)); c.fill()
    for sd in (-1, 1):
        ex_, ey = sd * 84, -90; scared = mood == 'scared'
        glow(c, ex_, ey, 110, '#FF6A2A', .6)
        ell(c, ex_, ey, 52 if scared else 56, 62 if scared else 44); c.set_source_rgba(*rgb('#FFF3D8' if scared else '#FFB040')); c.fill()
        ell(c, ex_ + look[0] * 20, ey + look[1] * 14, 15 if scared else 13, 17 if scared else 34); c.set_source_rgba(*rgb('#2A0E10')); c.fill()
        c.move_to(ex_ - sd * 66, ey - (86 if scared else 22)); c.line_to(ex_ + sd * 62, ey - (58 if scared else 84)); c.set_source_rgba(*rgb('#1C1430')); c.set_line_width(24); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if mood == 'scared': ell(c, 0, 50, 26 + 12 * talk_, 20 + 34 * talk_); c.set_source_rgba(*rgb('#2A0E10')); c.fill()
    else:
        o = 24 + 66 * talk_; c.move_to(-108, 16); c.curve_to(-50, 48, 50, 48, 108, 16); c.curve_to(70, 50 + o, -70, 50 + o, -108, 16); c.close_path(); c.set_source_rgba(*rgb('#2A0E10')); c.fill_preserve(); c.save(); c.clip()
        for k in range(-3, 4): c.move_to(k * 30 - 13, 22); c.line_to(k * 30, 62); c.line_to(k * 30 + 13, 22); c.close_path(); c.set_source_rgba(*rgb('#F6E8CE')); c.fill()
        c.restore()
    c.restore(); c.pop_group_to_source(); c.paint_with_alpha(a)
def wisp(c, x, y, h, t, a=.5, n=7, sp=1):
    for i in range(n): u = (t * .35 * sp + i / n) % 1; ell(c, x + math.sin(u * 7 + i) * 34 * u, y - h * u, 9 + 44 * u, 8 + 36 * u); c.set_source_rgba(.82, .8, .9, a * (1 - u)); c.fill()
def finger(c, pts, w=62):
    for col, ww in (('#1C1430', w + 22), ('#6A5A8E', w)):
        c.move_to(*pts[0]); c.curve_to(*pts[1], *pts[2], *pts[3]); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(col)); c.set_line_width(ww); c.stroke()
# ---------- the king who walked away ----------
B = dict(skin='#CE9460', shade='#A87242', hair='#F3EEE6', cloth='#F2992E', clothS='#CF7418')
def rishi(c, t, e, pose=None):
    p = dict(armL=.35, armR=-.35); p.update(pose or {}); br = math.sin(t * 1.6) * 3; c.save()
    glow(c, 0, -240, 360, '#FFE08A', .4); ell(c, 0, 4, 90, 14); c.set_source_rgba(0, 0, 0, .2); c.fill()
    for sd in (-1, 1): ell(c, sd * 30, -7, 26, 12); fs(c, B['skin'], 4)
    c.translate(0, br)
    spath(c, [(-62, -224), (62, -224), (80, -130), (84, -22), (0, -14), (-84, -22), (-80, -130)]); fs(c, B['cloth'])
    for x0, x1 in ((-40, -56), (-8, -12), (30, 40)): c.move_to(x0, -190); c.line_to(x1, -30); c.set_source_rgba(*rgb(B['clothS'])); c.set_line_width(5); c.stroke()
    spath(c, [(-62, -224), (-20, -226), (-8, -190), (-40, -150), (-72, -168)]); fs(c, B['skin'], 4)
    for k in range(15): u = k / 14; ell(c, lerp(-46, 46, u), -222 + math.sin(u * math.pi) * 112, 7, 7); fs(c, '#6E3A1E', 2)
    arm(c, -60, -206, -p['armL'], 90, B['skin'], B['skin'], 24); arm(c, 60, -206, -p['armR'], 90, B['cloth'], B['skin'], 26)
    c.save(); c.rotate(e.get('tilt', 0))
    for sd in (-1, 1): spath(c, [(sd * 104, HEAD_Y - 40), (sd * 140, HEAD_Y + 30), (sd * 132, HEAD_Y + 130), (sd * 96, HEAD_Y + 146), (sd * 84, HEAD_Y + 60)]); fs(c, B['hair'], 5); ell(c, sd * 118, HEAD_Y + 8, 18, 22); fs(c, B['skin'], 4)
    head_shape(c); fs(c, B['skin'], 5.5); c.save(); head_shape(c); c.clip(); ell(c, 165, HEAD_Y + 20, 90, 160); c.set_source_rgba(*rgb(B['shade'], .35)); c.fill(); c.restore()
    spath(c, [(-108, HEAD_Y + 26), (-72, HEAD_Y + 62), (-30, HEAD_Y + 54), (0, HEAD_Y + 60), (30, HEAD_Y + 54), (72, HEAD_Y + 62), (108, HEAD_Y + 26), (98, HEAD_Y + 104), (50, HEAD_Y + 170), (0, HEAD_Y + 206), (-50, HEAD_Y + 170), (-98, HEAD_Y + 104)]); fs(c, B['hair'], 5)
    face(c, e, B['skin'], B['shade'], t)
    for sd in (-1, 1): c.move_to(sd * 30, HEAD_Y - 30); c.line_to(sd * 70, HEAD_Y - 33); c.set_source_rgba(*rgb(B['hair'])); c.set_line_width(10); c.stroke()
    c.move_to(0, HEAD_Y - 84); c.line_to(0, HEAD_Y - 44); c.set_source_rgba(*rgb('#D2343E')); c.set_line_width(9); c.stroke()
    spath(c, [(-122, HEAD_Y - 2), (-124, HEAD_Y - 66), (-82, HEAD_Y - 120), (0, HEAD_Y - 136), (82, HEAD_Y - 120), (124, HEAD_Y - 66), (122, HEAD_Y - 2), (100, HEAD_Y - 56), (50, HEAD_Y - 84), (0, HEAD_Y - 92), (-50, HEAD_Y - 84), (-100, HEAD_Y - 56)]); fs(c, B['hair'])
    ell(c, 0, HEAD_Y - 162, 44, 38); fs(c, B['hair']); rrect(c, -32, HEAD_Y - 140, 64, 13, 6); fs(c, '#6E3A1E', 3); c.restore(); c.restore()
# ---------- sets ----------
def balcony(c, t, dawn=0):
    mixc = lambda a, b: '#%02x%02x%02x' % tuple(int(255 * lerp(p, q, dawn)) for p, q in zip(rgb(a)[:3], rgb(b)[:3]))
    c.rectangle(-900, -600, 2900, 3000); lin(c, 0, 0, 0, 1400, [(0, mixc('#0A1030', '#5C8FC9'), 1), (.55, mixc('#1E2456', '#F7B98A'), 1), (1, mixc('#3A2C62', '#FFE3AE'), 1)]); c.fill()
    for i in range(70): a, b, d = RND[i]; ell(c, a * 1900 - 400, b * 800, 1.5 + 2 * d, 1.5 + 2 * d); c.set_source_rgba(1, 1, 1, (1 - dawn) * (.4 + .4 * math.sin(t * 2 + i))); c.fill()
    if dawn: glow(c, 760, 1120, 620, '#FFF0B8', .9 * dawn); ell(c, 760, 1120, 96, 96); c.set_source_rgba(1, .95, .74, dawn); c.fill()
    for lay, (col, dc, base) in enumerate((('#232A5C', '#D89A8C', 1300), ('#141A40', '#A86E78', 1390))):
        for i in range(14):
            w_, h_ = 120 + RND[i + 90 + 20 * lay, 0] * 80, 200 + RND[i + 90 + 20 * lay, 1] * (420 - 120 * lay); x = -620 + i * 170 + lay * 60; c.rectangle(x, base - h_, w_, h_ + 200); c.set_source_rgba(*rgb(mixc(col, dc))); c.fill()
            for k in range(8):
                if RND[(i * 8 + k) % 300, 2] > .45: c.rectangle(x + 16 + (k % 2) * 50, base - h_ + 24 + (k // 2) * 56, 24, 30); c.set_source_rgba(*rgb('#FFD07A', .85 * (1 - .85 * dawn))); c.fill()
    c.rectangle(-900, 1384, 2900, 1200); lin(c, 0, 1384, 0, 2000, [(0, mixc('#3A3358', '#C98E72'), 1), (1, mixc('#1A1530', '#7E4A48'), 1)]); c.fill()
    c.set_source_rgba(*rgb(mixc('#5A5284', '#E8B490'), .5)); c.set_line_width(3)
    for k in range(-14, 15): c.move_to(540 + k * 70, 1384); c.line_to(540 + k * 280, 2300); c.stroke()
    for y in (1450, 1560, 1720, 1930): c.move_to(-900, y); c.line_to(2000, y); c.stroke()
    for k in range(-14, 25): c.rectangle(k * 80, 1150, 12, 240); c.set_source_rgba(*rgb(mixc('#0C0F26', '#5E3640'))); c.fill()
    c.rectangle(-900, 1130, 2900, 26); c.fill()
    for x in (90, 1020): spath(c, [(x - 60, 1400), (x + 60, 1400), (x + 44, 1520), (x - 44, 1520)]); fs(c, '#B5562E', 5); [(ell(c, x + dx, 1360 + dy, 34, 60, r), fs(c, mixc('#1E5A44', '#4C9A58'), 4)) for dx, dy, r in ((-42, 0, -.6), (42, 0, .6), (0, -26, 0))]
def forest(c, t):
    c.rectangle(-900, -600, 2900, 3000); lin(c, 0, 0, 0, 1400, [(0, '#E8894A', 1), (.6, '#FBCB7A', 1), (1, '#FFF0C0', 1)]); c.fill(); glow(c, 400, 900, 760, '#FFF6CE', .95); ell(c, 400, 900, 120, 120); c.set_source_rgba(1, .97, .82, 1); c.fill()
    for col, y, r in (('#D98B5A', 1230, 250), ('#A5643E', 1330, 220)):
        for i in range(9): ell(c, -500 + i * 260 + r * .3, y + 160, r * 1.1, r + 60 * RND[i, 0]); c.set_source_rgba(*rgb(col)); c.fill()
    c.rectangle(-900, 1390, 2900, 1200); lin(c, 0, 1390, 0, 2000, [(0, '#8A9A48', 1), (1, '#3E5A30', 1)]); c.fill()
    # banyan, with his crown left hanging on a branch
    c.set_source_rgba(*rgb('#4A2C1E')); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(120); c.move_to(1010, 1480); c.curve_to(980, 1150, 1040, 900, 960, 520); c.stroke()
    c.set_line_width(46); c.move_to(985, 900); c.curve_to(860, 800, 700, 790, 560, 830); c.stroke()
    for i in range(6): x = 620 + i * 66; c.set_line_width(7); c.move_to(x, 820); c.line_to(x + math.sin(t + i) * 7, 960 + RND[i, 0] * 120); c.stroke()
    for i in range(18): ell(c, 520 + RND[i, 0] * 760, 420 + RND[i, 1] * 330, 120, 86); c.set_source_rgba(*rgb('#3E6A34' if i % 2 else '#56863E')); c.fill()
    fallen_crown(c, 600 + math.sin(t * 1.2) * 4, 890, .12 + math.sin(t * 1.2) * .05)
    for i in range(16): x = (RND[i, 0] * 1700 - 300 + t * 26) % 1700 - 300; y = (RND[i, 1] * 1900 + t * 44) % 1900; c.save(); c.translate(x, y); c.rotate(t + i); ell(c, 0, 0, 12, 6); c.set_source_rgba(*rgb('#F2B02E', .85)); c.fill(); c.restore()
# ---------------- overlays (screen space) ----------------
_cache = {}
CH = []
for ln in range(12):
    ws = [i for i, w in enumerate(WORDS) if w['line'] == ln]
    cur = []
    if ln == 3: ws = ws[:10]
    if ln == 9: ws = ws[:3]
    for i in ws:
        if cur and (len(cur) == 3 or WORDS[i]['s'] - WORDS[cur[-1]]['e'] > 0.35): CH.append(cur); cur = []
        cur.append(i)
    CH.append(cur)
def caption(t):   # top-centre, white, words fade in as they are said (the reference's look)
    for j, ch in enumerate(CH):
        s = WORDS[ch[0]]['s'] - 0.08; nxt = WORDS[CH[j + 1][0]]['s'] - 0.08 if j + 1 < len(CH) else 99
        e = min(WORDS[ch[-1]]['e'] + 0.35, nxt)
        if s <= t <= e:
            lv = tuple(min(1.0, max(0.25, round((t - WORDS[i]['s'] + 0.12) / 0.18, 1))) for i in ch)
            key = ('cap', j, lv)
            if key not in _cache:
                im = Image.new('RGBA', (W, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = F(68); sp = 20
                ws = [d.textlength(WORDS[i]['w'], font=f) for i in ch]; x = (W - sum(ws) - sp * (len(ws) - 1)) / 2
                sh = Image.new('RGBA', (W, 170), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); xs = x
                for i, wd, a in zip(ch, ws, lv): ds.text((xs + 3, 58), WORDS[i]['w'], font=f, fill=(40, 10, 30, int(170 * a))); xs += wd + sp
                from PIL import ImageFilter
                im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(5))); d = ImageDraw.Draw(im)
                for i, wd, a in zip(ch, ws, lv): d.text((x, 52), WORDS[i]['w'], font=f, fill=(255, 255, 255, int(255 * a))); x += wd + sp
                _cache[key] = to_bgra(im)
            return _cache[key]
    return None
def pill(text, k, size=60, bg=(255, 248, 236, 255), fg=(58, 34, 24, 255), border=(58, 34, 24, 255), h=150, wpad=60):
    if k <= 0: return None
    key = ('pill', text, round(min(k, 1), 2), size)
    if key not in _cache:
        im = Image.new('RGBA', (W, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = F(size); tw = d.textlength(text, font=f); s = 0.6 + 0.4 * (1 - (1 - min(1, k)) ** 3)
        w2, h2 = (tw / 2 + wpad + (size * 0.6 if any(ord(ch) > 0x2600 for ch in text) else 0)) * s, (size * 0.75) * s
        d.rounded_rectangle((W / 2 - w2 + 6, h / 2 - h2 + 8, W / 2 + w2 + 6, h / 2 + h2 + 8), radius=int(h2), fill=(40, 10, 30, 110))
        d.rounded_rectangle((W / 2 - w2, h / 2 - h2, W / 2 + w2, h / 2 + h2), radius=int(h2), fill=bg, outline=border, width=6)
        if s > 0.9: text_with_emoji(d, im, (W / 2, h / 2), text, f, fg)
        _cache[key] = to_bgra(im)
    return _cache[key]
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def emoji_img(ch, size):
    key = ('emo', ch, size)
    if key not in _cache:
        im = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10, 10), ch, font=EMO, embedded_color=True)
        bb = im.getbbox(); im = im.crop(bb) if bb else im; _cache[key] = im.resize((size, int(size * im.height / im.width)), Image.LANCZOS)
    return _cache[key]
def text_with_emoji(d, im, xy, text, font, fill, anchor='mm'):
    parts = text.split(' '); emo = [p for p in parts if p and ord(p[0]) > 0x2600]
    plain = ' '.join(p for p in parts if p not in emo)
    if not emo: d.text(xy, plain, font=font, fill=fill, anchor=anchor); return
    es = int(font.size * 1.1); tw = d.textlength(plain, font=font); tot = tw + 14 + es; x0 = xy[0] - tot / 2
    d.text((x0, xy[1]), plain, font=font, fill=fill, anchor='lm'); e = emoji_img(emo[0], es); im.alpha_composite(e, (int(x0 + tw + 14), int(xy[1] - e.height / 2)))
def choice_cards(k1, k2, t, A_=('घोड़ा', '🐎'), B_=('सारथी', '🏇')):
    if k1 <= 0 and k2 <= 0: return None
    key = ('cc', A_, B_, round(min(k1, 1), 2), round(min(k2, 1), 2))
    if key not in _cache:
        im = Image.new('RGBA', (W, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = F(62)
        for k, cx, txt, ch, bg in ((k1, 290, A_[0], A_[1], (255, 248, 236, 255)), (k2, 790, B_[0], B_[1], (255, 211, 78, 255))):
            if k <= 0: continue
            s_ = 0.6 + 0.4 * (1 - (1 - min(1, k)) ** 3); w2, h2 = 200 * s_, 140 * s_
            d.rounded_rectangle((cx - w2 + 6, 165 - h2 + 8, cx + w2 + 6, 165 + h2 + 8), radius=int(40 * s_), fill=(40, 10, 30, 110))
            d.rounded_rectangle((cx - w2, 165 - h2, cx + w2, 165 + h2), radius=int(40 * s_), fill=bg, outline=(58, 34, 24, 255), width=7)
            if s_ > 0.9:
                e = emoji_img(ch, 130); im.alpha_composite(e, (int(cx - e.width / 2), int(165 - 120)))
                d.text((cx, 165 + 82), txt, font=f, fill=(58, 34, 24, 255), anchor='mm')
        d.text((540, 165), 'या', font=F(56), fill=(255, 255, 255, 255), anchor='mm', stroke_width=6, stroke_fill=(58, 34, 24, 255))
        _cache[key] = to_bgra(im)
    return _cache[key]
def chips(n, labels):
    key = ('chips', n)
    if key not in _cache:
        im = Image.new('RGBA', (W, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = F(50)
        for i, txt in enumerate(labels[:n]):
            x = 230 + i * 310; d.rounded_rectangle((x - 125, 20, x + 125, 110), radius=45, fill=(255, 248, 236, 255), outline=(58, 34, 24, 255), width=6)
            d.text((x, 65), txt, font=f, fill=(58, 34, 24, 255), anchor='mm')
        _cache[key] = to_bgra(im)
    return _cache[key]
def app_card(k):
    if k <= 0: return None
    key = ('app', round(min(k, 1), 2))
    if key not in _cache:
        im = Image.new('RGBA', (W, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = 0.7 + 0.3 * (1 - (1 - min(1, k)) ** 3)
        cx, cy, w2, h2 = 540, 165, 420 * s, 130 * s
        d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), radius=int(48 * s), fill=(255, 248, 236, 255), outline=(58, 34, 24, 255), width=7)
        d.rounded_rectangle((cx - w2 + 30 * s, cy - 85 * s, cx - w2 + 200 * s, cy + 85 * s), radius=int(36 * s), fill=(226, 105, 58, 255))
        if s > 0.95:
            d.text((cx - w2 + 115, cy + 5), 'ॐ', font=F(110), fill=(255, 243, 214, 255), anchor='mm')
            d.text((cx - w2 + 230, cy - 50), 'अंजनेय', font=F(80), fill=(58, 34, 24, 255), anchor='lm')
            d.text((cx - w2 + 232, cy + 28), 'गीता का हर श्लोक, अर्थ के साथ', font=F(40, '/home/claude/anime/fonts/mukta700.ttf'), fill=(106, 78, 46, 255), anchor='lm')
            for x0, txt in ((232, 'App Store'), (450, 'Play Store')):
                d.rounded_rectangle((cx - w2 + x0, cy + 62, cx - w2 + x0 + 200, cy + 104), radius=21, fill=(74, 30, 82, 255))
                d.text((cx - w2 + x0 + 100, cy + 83), txt, font=F(30), fill=(255, 255, 255, 255), anchor='mm')
        _cache[key] = to_bgra(im)
    return _cache[key]
def watermark():
    if 'wm' not in _cache:
        im = Image.new('RGBA', (W, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.text((1040, 40), '@anjaneya.app', font=F(30), fill=(255, 255, 255, 170), anchor='rm'); _cache['wm'] = to_bgra(im)
    return _cache['wm']


