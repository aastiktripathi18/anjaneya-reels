# Chibi characters (big round heads, small bodies, thick warm outlines, flat colour + one soft shadow tone).
# Origin = point between the feet on the ground. Unit size: ~560 px tall. Scale with the cairo context.
import cairocffi as cairo, math

def rgb(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)
def lerp(a, b, k): return a + (b - a) * k
def clamp(x, a=0, b=1): return max(a, min(b, x))
def sm(x): x = clamp(x); return x * x * (3 - 2 * x)
def ell(c, x, y, rx, ry, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(rx, 0.01), max(ry, 0.01)); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
def spath(c, pts, closed=True):
    n = len(pts); c.move_to(*pts[0])
    for i in (range(n) if closed else range(n - 1)):
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[i]; p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else p2
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
    if closed: c.close_path()
INK = '#3A2218'
def fs(c, fill, lw=5, line=INK):
    c.set_source_rgba(*rgb(fill)); c.fill_preserve(); c.set_source_rgba(*rgb(line)); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def rrect(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()

HEAD_Y, HR = -330, 122       # head centre, head radius

# ---------- shared face ----------
def face(c, e, skin, shade, t):
    """e: dict(eyes='open'|'happy'|'closed'|'half'|'wide', look=(x,y), brow=-1..1 (−1 worried, +1 determined),
           mouth='smile'|'grin'|'open'|'o'|'flat'|'sad'|'talk', talk=0..1, blush=0..1, tears=0..1, sweat=0..1)"""
    lx, ly = e.get('look', (0, 0))
    ey = HEAD_Y + 14
    for sd in (-1, 1):
        x = sd * 50
        kind = e.get('eyes', 'open')
        if kind in ('happy', 'closed'):
            c.move_to(x - 22, ey + (4 if kind == 'happy' else -2));
            if kind == 'happy': c.curve_to(x - 10, ey - 18, x + 10, ey - 18, x + 22, ey + 4)
            else: c.curve_to(x - 10, ey + 10, x + 10, ey + 10, x + 22, ey - 2)
            c.set_source_rgba(*rgb('#2A1610')); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            continue
        rx, ry = (24, 30) if kind != 'wide' else (27, 34)
        ell(c, x + lx * 5, ey + ly * 5, rx, ry); c.set_source_rgba(*rgb('#2A1610')); c.fill()
        ell(c, x + lx * 5 + 8, ey + ly * 5 - 11, 8, 9); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
        ell(c, x + lx * 5 - 8, ey + ly * 5 + 12, 4, 4); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
        if kind == 'wide':
            ell(c, x + lx * 5, ey + ly * 5, rx * 0.45, ry * 0.45); c.set_source_rgba(*rgb('#6A3A22')); c.fill()
            ell(c, x + lx * 5 + 6, ey + ly * 5 - 8, 6, 7); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
        if kind == 'half':   # sleepy / calm lid
            c.save(); ell(c, x + lx * 5, ey + ly * 5, rx + 2, ry + 2); c.clip()
            c.rectangle(x - 40, ey - 50, 80, 46); c.set_source_rgba(*rgb(skin)); c.fill(); c.restore()
            c.move_to(x - 25, ey - 4); c.line_to(x + 25, ey - 4); c.set_source_rgba(*rgb('#2A1610')); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    # brows
    b = e.get('brow', 0)
    for sd in (-1, 1):
        x = sd * 50; inner = ey - 44 + (b * 7 if b > 0 else b * 9)   # determined: inner down; worried: inner up
        outer = ey - 48 - (b * 3 if b > 0 else -b * 2)
        c.move_to(x - sd * 20, inner); c.line_to(x + sd * 18, outer)
        c.set_source_rgba(*rgb('#2A1610')); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    # blush
    bl = e.get('blush', 0.55)
    for sd in (-1, 1): ell(c, sd * 82, ey + 40, 20, 11); c.set_source_rgba(*rgb('#F07C7C', bl)); c.fill()
    # nose
    c.move_to(-4, ey + 30); c.curve_to(0, ey + 36, 6, ey + 34, 6, ey + 28); c.set_source_rgba(*rgb(shade)); c.set_line_width(4); c.stroke()
    # mouth
    m = e.get('mouth', 'smile'); my = ey + 58; tk = e.get('talk', 0)
    c.set_source_rgba(*rgb('#2A1610')); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if m == 'talk' and tk < 0.15: m = 'smile' if e.get('base', 'smile') == 'smile' else e.get('base', 'flat')
    if m == 'smile': c.move_to(-14, my - 2); c.curve_to(-6, my + 8, 6, my + 8, 14, my - 2); c.stroke()
    elif m == 'flat': c.move_to(-10, my + 2); c.line_to(10, my + 2); c.stroke()
    elif m == 'sad': c.move_to(-13, my + 6); c.curve_to(-5, my - 4, 5, my - 4, 13, my + 6); c.stroke()
    elif m in ('open', 'grin', 'talk', 'o'):
        if m == 'o': ell(c, 0, my + 4, 8, 10)
        else:
            h = 18 if m in ('open', 'grin') else 6 + 16 * tk; w = 16 if m != 'grin' else 22
            c.move_to(-w, my - 3); c.curve_to(-w * 0.6, my + h, w * 0.6, my + h, w, my - 3); c.close_path()
        c.set_source_rgba(*rgb('#6A1E24')); c.fill_preserve(); c.set_source_rgba(*rgb('#2A1610')); c.set_line_width(4); c.stroke()
        if m != 'o':
            c.save(); c.move_to(-16, my - 3); c.curve_to(-10, my + 22, 10, my + 22, 16, my - 3); c.clip()
            ell(c, 0, my + 14, 10, 6); c.set_source_rgba(*rgb('#E0707E')); c.fill(); c.restore()
    if e.get('tears', 0) > 0.01:
        k = e['tears']
        for sd in (-1, 1):
            y0 = ey + 26 + (t * 60 % 40) * k
            c.move_to(sd * 64, y0 - 10); c.curve_to(sd * 72, y0 + 4, sd * 70, y0 + 10, sd * 64, y0 + 10); c.curve_to(sd * 58, y0 + 10, sd * 56, y0 + 4, sd * 64, y0 - 10)
            c.set_source_rgba(*rgb('#8FD3FF', 0.9 * k)); c.fill()
    if e.get('sweat', 0) > 0.01:
        c.move_to(100, HEAD_Y - 40); c.curve_to(112, HEAD_Y - 20, 110, HEAD_Y - 8, 100, HEAD_Y - 8); c.curve_to(90, HEAD_Y - 8, 88, HEAD_Y - 20, 100, HEAD_Y - 40)
        c.set_source_rgba(*rgb('#8FD3FF', e['sweat'])); c.fill_preserve(); c.set_source_rgba(*rgb('#3A6A9A', e['sweat'])); c.set_line_width(3); c.stroke()

def head_shape(c):
    spath(c, [(-118, HEAD_Y - 20), (-112, HEAD_Y - 78), (-70, HEAD_Y - 112), (0, HEAD_Y - 122), (70, HEAD_Y - 112), (112, HEAD_Y - 78),
              (118, HEAD_Y - 20), (110, HEAD_Y + 40), (80, HEAD_Y + 88), (0, HEAD_Y + 108), (-80, HEAD_Y + 88), (-110, HEAD_Y + 40)])

def arm(c, sx, sy, ang, length, col, hand, sleeve_w=26, lw=5):
    """Capsule arm from shoulder (sx,sy) at angle ang (0 = straight down, + = outward/up for the right side)."""
    ex, ey = sx + math.sin(ang) * length, sy + math.cos(ang) * length
    c.move_to(sx, sy); c.line_to(ex, ey); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(*rgb(INK)); c.set_line_width(sleeve_w + lw * 2); c.stroke()
    c.move_to(sx, sy); c.line_to(ex, ey); c.set_source_rgba(*rgb(col)); c.set_line_width(sleeve_w); c.stroke()
    ell(c, ex, ey, 17, 17); fs(c, hand, 4)
    return ex, ey

# ---------- Arjun (modern boy) ----------
A = dict(skin='#F0BE93', shade='#D49870', hair='#2A1B18', hood='#EE7A3C', hoodS='#CC5E26', jeans='#3D5E9E', jeansS='#2E4A80', shoe='#FBF6EE', teal='#3FC1C9')
def arjun(c, t, e, pose=None):
    """pose: dict(armL=angle, armR=angle, phone=0..1, bob=0..1, lean=rad)"""
    p = dict(armL=0.25, armR=-0.25, phone=0.0, bob=1.0, lean=0.0, book=0.0); p.update(pose or {})
    br = math.sin(t * 2.4) * 3 * p['bob']
    c.save(); c.rotate(p['lean'])
    ell(c, 0, 4, 80, 14); c.set_source_rgba(0, 0, 0, 0.18); c.fill()
    for sd in (-1, 1):   # legs + sneakers
        rrect(c, sd * 30 - 21, -112, 42, 106, 16); fs(c, A['jeans'])
        ell(c, sd * 34, -10, 32, 16); fs(c, A['shoe'])
        c.move_to(sd * 34 - 18, -12); c.line_to(sd * 34 + 18, -12); c.set_source_rgba(*rgb(A['teal'])); c.set_line_width(5); c.stroke()
    c.translate(0, br)
    # torso (hoodie)
    spath(c, [(-62, -222), (62, -222), (76, -150), (74, -96), (-74, -96), (-76, -150)]); fs(c, A['hood'])
    c.save(); spath(c, [(-62, -222), (62, -222), (76, -150), (74, -96), (-74, -96), (-76, -150)]); c.clip()
    c.rectangle(20, -230, 80, 140); c.set_source_rgba(*rgb(A['hoodS'], 0.6)); c.fill(); c.restore()
    rrect(c, -40, -150, 80, 36, 12); c.set_source_rgba(*rgb(A['hoodS'])); c.fill()                    # pocket
    for sd in (-1, 1):
        c.move_to(sd * 14, -214); c.line_to(sd * 16, -176); c.set_source_rgba(*rgb('#FFF3E2')); c.set_line_width(5); c.stroke()
    # arms (left arm screen-left)
    lx, ly = arm(c, -60, -208, -p['armL'], 92, A['hood'], A['skin'])
    rx, ry = arm(c, 60, -208, -p['armR'], 92, A['hood'], A['skin'])
    # headphones around neck + neck
    rrect(c, -20, -238, 40, 22, 8); fs(c, A['skin'], 4)
    c.move_to(-58, -228); c.curve_to(-40, -200, 40, -200, 58, -228); c.set_source_rgba(*rgb('#22303A')); c.set_line_width(9); c.stroke()
    for sd in (-1, 1): ell(c, sd * 56, -228, 18, 22); fs(c, A['teal'], 4)
    # head
    c.save(); c.translate(0, 0); c.rotate(p.get('tilt', 0) if 'tilt' in p else e.get('tilt', 0))
    for sd in (-1, 1): ell(c, sd * 118, HEAD_Y + 8, 18, 22); fs(c, A['skin'], 4)
    head_shape(c); fs(c, A['skin'], 5.5)
    c.save(); head_shape(c); c.clip(); ell(c, 165, HEAD_Y + 20, 90, 160); c.set_source_rgba(*rgb(A['shade'], 0.35)); c.fill(); c.restore()
    face(c, e, A['skin'], A['shade'], t)
    # hair: cap + messy fringe + cowlick
    spath(c, [(-124, HEAD_Y - 6), (-128, HEAD_Y - 70), (-96, HEAD_Y - 120), (-30, HEAD_Y - 146), (40, HEAD_Y - 146), (100, HEAD_Y - 122),
              (130, HEAD_Y - 70), (126, HEAD_Y - 8), (112, HEAD_Y - 36), (96, HEAD_Y - 56), (70, HEAD_Y - 44), (50, HEAD_Y - 70),
              (20, HEAD_Y - 48), (-10, HEAD_Y - 72), (-40, HEAD_Y - 46), (-70, HEAD_Y - 66), (-96, HEAD_Y - 40), (-112, HEAD_Y - 52)])
    fs(c, A['hair'], 5.5)
    sw = math.sin(t * 3) * 4
    c.move_to(-6, HEAD_Y - 140); c.curve_to(-14, HEAD_Y - 180, 16 + sw, HEAD_Y - 192, 30 + sw, HEAD_Y - 172); c.curve_to(14, HEAD_Y - 170, 10, HEAD_Y - 156, 14, HEAD_Y - 142)
    c.close_path(); fs(c, A['hair'], 5)
    for x, y, a in [(-60, HEAD_Y - 112, -0.4), (10, HEAD_Y - 126, 0), (70, HEAD_Y - 108, 0.4)]:
        c.save(); c.translate(x, y); c.rotate(a); c.move_to(-16, 0); c.curve_to(-6, -5, 6, -5, 16, 0); c.restore()
        c.set_source_rgba(*rgb('#55403A')); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()
    # phone in the right hand
    if p['phone'] > 0.01:
        k = p['phone']; c.save(); c.translate(rx, ry - 26 * k); c.scale(k, k); c.rotate(-0.15)
        rrect(c, -22, -40, 44, 76, 8); fs(c, '#1E1C26', 4)
        g = cairo.LinearGradient(0, -34, 0, 30); g.add_color_stop_rgba(0, *rgb('#C8ECFF')); g.add_color_stop_rgba(1, *rgb('#5AA8FF'))
        rrect(c, -17, -34, 34, 64, 5); c.set_source(g); c.fill()
        ell(c, 0, 40, 17, 15); fs(c, A['skin'], 4)       # thumb over it
        c.restore()
    if p['book'] > 0.01:
        k = p['book']; c.save(); c.translate((lx + rx) / 2, min(ly, ry) - 20); c.scale(k, k)
        spath(c, [(-62, -40), (0, -30), (62, -40), (62, 30), (0, 40), (-62, 30)]); fs(c, '#FFF7E8', 4)
        c.move_to(0, -30); c.line_to(0, 40); c.set_source_rgba(*rgb(INK)); c.set_line_width(4); c.stroke()
        for k2 in range(3):
            for sd in (-1, 1): c.move_to(sd * 12, -16 + k2 * 16); c.line_to(sd * 50, -20 + k2 * 16); c.set_source_rgba(*rgb('#C9B9A0')); c.set_line_width(4); c.stroke()
        c.restore()
    c.restore()
    return dict(hand_r=(rx, ry), hand_l=(lx, ly))

# ---------- Krishna ----------
K = dict(skin='#4F86DA', shade='#3A6AB8', hair='#1A1426', gold='#F2C23C', goldD='#9A6A12', pit='#F4B52E', pitS='#D9921A', red='#D2343E', green='#2EA05A')
def peacock(c, t):
    c.save(); c.translate(52, HEAD_Y - 150); c.rotate(0.35 + math.sin(t * 1.5) * 0.05)
    c.move_to(0, 0); c.curve_to(4, -40, 6, -80, 2, -110); c.set_source_rgba(*rgb('#3A6A2A')); c.set_line_width(4); c.stroke()
    for i in range(14):
        y = -20 - i * 6; L = 10 + 16 * math.sin(i / 13 * math.pi)
        for sd in (-1, 1): c.move_to(2, y); c.line_to(sd * L, y - 10); c.set_source_rgba(*rgb('#4FAE5E', 0.8)); c.set_line_width(2.5); c.stroke()
    for rx, ry, col in [(26, 34, '#2E9A58'), (19, 26, '#F2C84A'), (13, 18, '#1FA2AE'), (8, 12, '#1F3FC2')]:
        ell(c, 2, -118, rx, ry); c.set_source_rgba(*rgb(col)); c.fill()
    ell(c, 2, -118, 26, 34); c.set_source_rgba(*rgb(INK)); c.set_line_width(3); c.stroke()
    c.restore()
def krishna(c, t, e, pose=None):
    p = dict(armL=0.3, armR=-0.3, flute=0.0, bob=1.0, glow=0.0); p.update(pose or {})
    br = math.sin(t * 2.0) * 3 * p['bob']
    c.save()
    if p['glow'] > 0:
        g = cairo.RadialGradient(0, -260, 20, 0, -260, 380); g.add_color_stop_rgba(0, 1, 0.9, 0.55, 0.55 * p['glow']); g.add_color_stop_rgba(1, 1, 0.85, 0.4, 0)
        c.rectangle(-400, -700, 800, 760); c.set_source(g); c.fill()
    ell(c, 0, 4, 84, 14); c.set_source_rgba(0, 0, 0, 0.18); c.fill()
    # dhoti (pitambar) + feet
    for sd in (-1, 1): ell(c, sd * 30, -8, 28, 13); fs(c, K['skin'], 4)
    spath(c, [(-70, -118), (70, -118), (78, -40), (56, -18), (6, -26), (-6, -26), (-56, -18), (-78, -40)]); fs(c, K['pit'])
    c.move_to(0, -110); c.line_to(0, -30); c.set_source_rgba(*rgb(K['pitS'])); c.set_line_width(5); c.stroke()
    c.move_to(-74, -44); c.curve_to(-30, -30, 30, -30, 74, -44); c.set_source_rgba(*rgb(K['red'])); c.set_line_width(7); c.stroke()
    c.translate(0, br)
    # long hair behind
    spath(c, [(-112, HEAD_Y), (-128, HEAD_Y + 80), (-120, HEAD_Y + 170), (-84, HEAD_Y + 196), (84, HEAD_Y + 196), (120, HEAD_Y + 170), (128, HEAD_Y + 80), (112, HEAD_Y)])
    fs(c, K['hair'], 5)
    # torso (bare, blue) + sash
    spath(c, [(-60, -224), (60, -224), (72, -150), (70, -112), (-70, -112), (-72, -150)]); fs(c, K['skin'])
    c.save(); spath(c, [(-60, -224), (60, -224), (72, -150), (70, -112), (-70, -112), (-72, -150)]); c.clip()
    c.rectangle(24, -230, 70, 130); c.set_source_rgba(*rgb(K['shade'], 0.6)); c.fill()
    c.move_to(-70, -218); c.line_to(-40, -224); c.line_to(76, -120); c.line_to(40, -112); c.close_path(); c.set_source_rgba(*rgb(K['pit'])); c.fill()
    c.restore()
    c.move_to(-50, -222); c.curve_to(-40, -150, 40, -150, 50, -222); c.set_source_rgba(*rgb(K['gold'])); c.set_line_width(8); c.stroke()   # gold necklace
    cols = [K['red'], '#FFFFFF', K['gold'], K['green']]
    for k in range(15):                                                                                               # vaijayanti mala
        u = k / 14; x = lerp(-56, 56, u); y = -222 + math.sin(u * math.pi) * 104
        ell(c, x, y, 7, 7); fs(c, cols[k % 4], 2.5)
    # arms
    lx, ly = arm(c, -58, -210, -p['armL'], 90, K['skin'], K['skin'], 24)
    rx, ry = arm(c, 58, -210, -p['armR'], 90, K['skin'], K['skin'], 24)
    for x, y in ((lx, ly), (rx, ry)): ell(c, x, y - 14, 15, 6); c.set_source_rgba(*rgb(K['gold'])); c.fill()   # bangles
    if p['flute'] > 0.01:
        c.save(); c.translate(lx, ly); c.rotate(-0.5); rrect(c, -8, -120 * p['flute'], 16, 150 * p['flute'], 7); fs(c, '#8A5A2C', 4); c.restore()
    rrect(c, -20, -242, 40, 24, 8); fs(c, K['skin'], 4)
    # head
    c.save(); c.rotate(e.get('tilt', 0))
    for sd in (-1, 1): ell(c, sd * 118, HEAD_Y + 8, 18, 22); fs(c, K['skin'], 4)
    head_shape(c); fs(c, K['skin'], 5.5)
    c.save(); head_shape(c); c.clip(); ell(c, 165, HEAD_Y + 20, 90, 160); c.set_source_rgba(*rgb(K['shade'], 0.35)); c.fill(); c.restore()
    face(c, e, K['skin'], K['shade'], t)
    # tilak
    ty = HEAD_Y - 40
    c.move_to(-8, ty - 34); c.curve_to(-8, ty - 4, -4, ty + 4, 0, ty + 4); c.curve_to(4, ty + 4, 8, ty - 4, 8, ty - 34)
    c.set_source_rgba(*rgb('#FFF3D6')); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.move_to(0, ty - 30); c.line_to(0, ty - 4); c.set_source_rgba(*rgb(K['red'])); c.set_line_width(5); c.stroke()
    # hair front (parted) + side curls
    spath(c, [(-124, HEAD_Y + 10), (-126, HEAD_Y - 60), (-96, HEAD_Y - 104), (-20, HEAD_Y - 110), (-30, HEAD_Y - 80), (-70, HEAD_Y - 60), (-100, HEAD_Y - 20)])
    fs(c, K['hair'], 5)
    spath(c, [(124, HEAD_Y + 10), (126, HEAD_Y - 60), (96, HEAD_Y - 104), (20, HEAD_Y - 110), (30, HEAD_Y - 80), (70, HEAD_Y - 60), (100, HEAD_Y - 20)])
    fs(c, K['hair'], 5)
    # earrings
    for sd in (-1, 1):
        ell(c, sd * 120, HEAD_Y + 44 + math.sin(t * 2.6 + sd) * 2, 10, 10); c.set_source_rgba(*rgb(K['gold'])); c.set_line_width(5); c.stroke()
    # crown (mukut)
    peacock(c, t)
    spath(c, [(-96, HEAD_Y - 92), (-84, HEAD_Y - 150), (-40, HEAD_Y - 190), (0, HEAD_Y - 222), (40, HEAD_Y - 190), (84, HEAD_Y - 150), (96, HEAD_Y - 92)], closed=False)
    c.close_path(); fs(c, K['gold'])
    c.move_to(-100, HEAD_Y - 96); c.curve_to(-40, HEAD_Y - 118, 40, HEAD_Y - 118, 100, HEAD_Y - 96); c.line_to(98, HEAD_Y - 74); c.curve_to(40, HEAD_Y - 96, -40, HEAD_Y - 96, -98, HEAD_Y - 74); c.close_path()
    fs(c, '#E0A62A')
    ell(c, 0, HEAD_Y - 150, 15, 17); fs(c, K['red'], 4)
    for x in (-60, -30, 30, 60): ell(c, x, HEAD_Y - 96 - (1 - (x / 100) ** 2) * 10, 6, 6); fs(c, K['green'], 2.5)
    c.restore(); c.restore()
    return dict(hand_r=(rx, ry), hand_l=(lx, ly))
