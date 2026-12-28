J = dict(skin='#CB8A5A', shade='#A4683E', hair='#1A1210', robe='#5A2A8C', robeS='#3E1A66', gold='#F2C23C', goldD='#C9922A', rag='#8A7660', ragS='#66543F')
M.update(shirt='#35607E', shirtS='#264A64', tie='#E9B44C', pant='#2E3448')
VID = dict(col='#F3E9D6', cs='#D8C49E')
def txt(c, s, x, y, sz, col):
    c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(sz); e = c.text_extents(s); c.move_to(x - e[2] / 2, y); c.set_source_rgba(*rgb(col)); c.show_text(s)
# ---------- props ----------
def bowl(c, x, y, s=1, fill=1, t=0, steam=1):
    c.save(); c.translate(x, y); c.scale(s, s)
    if steam and fill > .3: wisp(c, 0, -30, 130, t, .22, 6, .8)
    ell(c, 0, 0, 62, 17); fs(c, '#AEB8C4', 4)
    if fill > .05:
        c.save(); c.rectangle(-70, -80, 140, 90); c.clip(); ell(c, 0, 0, 55 * (.6 + .4 * fill), 34 * fill + 6); fs(c, '#D9791F', 3.5); c.restore()
        for dx, dy in ((-22, -14), (8, -24), (26, -10), (-4, -8)): ell(c, dx, dy * fill, 9, 5, dx * .05); fs(c, '#F6E3B4', 2)
    c.move_to(-62, 0); c.curve_to(-58, 52, -34, 62, 0, 62); c.curve_to(34, 62, 58, 52, 62, 0); c.curve_to(40, 20, -40, 20, -62, 0); c.close_path(); fs(c, '#D3DBE4', 4)
    c.move_to(-44, 22); c.curve_to(-38, 44, -26, 50, -14, 52); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(6); c.stroke(); c.restore()
def spoon(c, x, y, rot, full=1):
    c.save(); c.translate(x, y); c.rotate(rot); rrect(c, -3, 0, 6, 62, 3); fs(c, '#C2CCD8', 3); ell(c, 0, -8, 14, 17); fs(c, '#D8E0E8', 3)
    if full: ell(c, 0, -13, 11, 10); fs(c, '#D9791F', 2.5)
    c.restore()
def gift(c, x, y, s=1):
    c.save(); c.translate(x, y); c.scale(s, s); rrect(c, -62, -84, 124, 84, 8); fs(c, '#C22F46'); rrect(c, -70, -108, 140, 30, 8); fs(c, '#D8445A'); c.rectangle(-12, -108, 24, 108); c.set_source_rgba(*rgb('#F5CF62')); c.fill()
    for sd in (-1, 1): c.move_to(0, -108); c.curve_to(sd * 20, -160, sd * 66, -152, sd * 52, -122); c.curve_to(sd * 40, -106, sd * 16, -108, 0, -108); c.close_path(); fs(c, '#F5CF62', 4)
    c.restore()
def banana(c, x, y, rot=0, s=1, kind='whole'):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if kind == 'peel':
        for a in (-1.0, -.35, .35, 1.0): c.save(); c.rotate(a); c.move_to(-9, 0); c.curve_to(-20, 26, -16, 58, 2, 80); c.curve_to(18, 56, 20, 26, 9, 0); c.close_path(); fs(c, '#F4CE3E' if abs(a) > .5 else '#FBE9A8', 4); c.restore()
        rrect(c, -7, -24, 14, 28, 5); fs(c, '#8A6A1E', 3.5)
    else:
        c.move_to(-62, -20); c.curve_to(-40, 34, 30, 40, 64, -14); c.curve_to(34, 8, -26, 2, -48, -30); c.close_path(); fs(c, '#F6CF3A' if kind == 'whole' else '#FFF4CF', 4)
        if kind == 'whole': ell(c, -56, -26, 8, 8); fs(c, '#6E5218', 3); ell(c, 63, -15, 6, 6); fs(c, '#6E5218', 3)
    c.restore()
def table(c, x0, x1, y, col='#A8683A', dk='#7A4524'): rrect(c, x0, y, x1 - x0, 40, 10); fs(c, col); c.rectangle(x0 + 30, y + 40, x1 - x0 - 60, 60); fs(c, dk); [(rrect(c, x, y + 40, 40, 170, 8), fs(c, dk)) for x in (x0 + 30, x1 - 70)]
def thali(c, x, y, s=1):
    c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 230, 62); fs(c, '#F2C23C', 6); ell(c, 0, -5, 206, 50); fs(c, '#FBDD7C', 3)
    for i, (dx, dy, col) in enumerate(((-150, -8, '#D9791F'), (-92, -34, '#7FA83A'), (-20, -42, '#F6EBD0'), (56, -38, '#C23A2A'), (124, -20, '#E8A93A'), (-90, 14, '#8E4A2A'), (-10, 18, '#FFF7E6'), (72, 16, '#E27A9A'))): c.save(); c.rectangle(dx - 50, dy - 60, 100, 62); c.clip(); ell(c, dx, dy, 28, 27); fs(c, col, 3); c.restore(); c.move_to(dx - 34, dy); c.curve_to(dx - 28, dy + 28, dx + 28, dy + 28, dx + 34, dy); c.close_path(); fs(c, '#E3A92C', 3.5)
    c.restore()
def feed(c, k, sleeve, skin, item=None, full=1):
    ex_, ey = 108, -136; hx, hy = lerp(66, 44, k), lerp(-92, -226, k)
    c.move_to(ex_, ey); c.line_to(hx, hy); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(INK)); c.set_line_width(36); c.stroke(); c.move_to(ex_, ey); c.line_to(hx, hy); c.set_source_rgba(*rgb(sleeve)); c.set_line_width(26); c.stroke()
    if item == 'spoon': spoon(c, hx - 20, hy - 24, -.7, full)
    elif item: banana(c, hx - 14, hy - 16, -.5 if item == 'peel' else -.9, .62, item)
    ell(c, hx, hy, 17, 17); fs(c, skin, 4)
# ---------- women ----------
WO = dict(maa=dict(skin='#D9A074', shade='#B47C54', hair='#B9B4B4', sari='#A8324A', sariS='#7E2036', bor='#F2D08A', bl='#F2D08A'), young=dict(skin='#DDA57A', shade='#B87F57', hair='#221614', sari='#A8324A', sariS='#7E2036', bor='#F2D08A', bl='#F2D08A'),
          vid=dict(skin='#CF9464', shade='#A66E44', hair='#1E1412', sari='#3E8E62', sariS='#2A6A48', bor='#F0A83C', bl='#E0703A'))
def woman(c, t, e, pose=None, kind='maa'):
    p = dict(armL=.2, armR=-.2, shake=0, bowl=None, hold=None, sway=0, clasp=0); p.update(pose or {}); w = WO[kind]; br = math.sin(t * 2) * 3; sk = p['shake'] * math.sin(t * 34) * .05; c.save(); c.rotate(p['sway'])
    ell(c, 0, 4, 90, 13); c.set_source_rgba(0, 0, 0, .25); c.fill()
    for sd in (-1, 1): ell(c, sd * 28, -7, 24, 11); fs(c, w['skin'], 4)
    c.translate(0, br); back = [(-122, HEAD_Y + 10), (-140, HEAD_Y - 60), (-96, HEAD_Y - 140), (0, HEAD_Y - 164), (96, HEAD_Y - 140), (140, HEAD_Y - 60), (134, HEAD_Y + 60), (116, HEAD_Y + 150), (-116, HEAD_Y + 150), (-134, HEAD_Y + 60)]
    if kind == 'vid': spath(c, back); fs(c, w['sari'])
    else: ell(c, 74, HEAD_Y - 118, 50, 46); fs(c, w['hair'])
    spath(c, [(-58, -224), (58, -224), (74, -140), (86, -20), (0, -12), (-86, -20), (-74, -140)]); fs(c, w['sari'])
    c.move_to(-82, -32); c.curve_to(-30, -20, 30, -20, 82, -32); c.set_source_rgba(*rgb(w['bor'])); c.set_line_width(12); c.stroke()
    for x in (-22, 0, 22): c.move_to(x * .6, -130); c.line_to(x, -36); c.set_source_rgba(*rgb(w['sariS'])); c.set_line_width(4); c.stroke()
    lx, ly = arm(c, -58, -206, -(p['armL'] + sk), 90, w['bl'], w['skin'], 25); rx, ry = arm(c, 58, -206, -(p['armR'] - sk), 90, w['bl'], w['skin'], 25)
    spath(c, [(-60, -226), (-14, -228), (76, -120), (72, -86), (-30, -146), (-66, -186)]); fs(c, w['sari'], 4); c.move_to(-14, -224); c.line_to(76, -116); c.set_source_rgba(*rgb(w['bor'])); c.set_line_width(8); c.stroke()
    for x, y in ((lx, ly), (rx, ry)):
        for d_ in (15, 22): ell(c, x, y - d_, 15, 5); c.set_source_rgba(*rgb('#F2C23C' if d_ == 15 else '#C8323E')); c.fill()
    c.save(); c.rotate(e.get('tilt', 0))
    for sd in (-1, 1): ell(c, sd * 118, HEAD_Y + 8, 18, 22); fs(c, w['skin'], 4); ell(c, sd * 120, HEAD_Y + 38, 8, 9); fs(c, '#F2C23C', 3)
    head_shape(c); fs(c, w['skin'], 5.5); c.save(); head_shape(c); c.clip(); ell(c, 165, HEAD_Y + 20, 90, 160); c.set_source_rgba(*rgb(w['shade'], .3)); c.fill(); c.restore(); face(c, e, w['skin'], w['shade'], t)
    for sd in (-1, 1): spath(c, [(sd * 124, HEAD_Y + 14), (sd * 128, HEAD_Y - 60), (sd * 88, HEAD_Y - 118), (0, HEAD_Y - 136), (0, HEAD_Y - 108), (sd * 60, HEAD_Y - 74), (sd * 104, HEAD_Y - 24)]); fs(c, w['hair'], 5)
    if kind == 'maa':
        for sd in (-1, 1):
            ell(c, sd * 50, HEAD_Y + 15, 41, 39); c.set_source_rgba(*rgb('#5A3426')); c.set_line_width(5.5); c.stroke()
            for d_ in (0, 9): c.move_to(sd * 97, HEAD_Y + 26 + d_); c.line_to(sd * 108, HEAD_Y + 23 + d_ * 1.6); c.set_source_rgba(*rgb(w['shade'])); c.set_line_width(3); c.stroke()
            c.move_to(sd * 30, HEAD_Y + 60); c.curve_to(sd * 36, HEAD_Y + 68, sd * 36, HEAD_Y + 76, sd * 32, HEAD_Y + 82); c.stroke()
        c.move_to(-10, HEAD_Y + 12); c.line_to(10, HEAD_Y + 12); c.set_source_rgba(*rgb('#5A3426')); c.set_line_width(5); c.stroke()
    ell(c, 0, HEAD_Y - 46, 10, 10); c.set_source_rgba(*rgb('#C8202E')); c.fill()
    if kind == 'vid':
        spath(c, [(-138, HEAD_Y + 40), (-142, HEAD_Y - 60), (-96, HEAD_Y - 142), (0, HEAD_Y - 166), (96, HEAD_Y - 142), (142, HEAD_Y - 60), (138, HEAD_Y + 40), (120, HEAD_Y - 30), (76, HEAD_Y - 104), (0, HEAD_Y - 122), (-76, HEAD_Y - 104), (-120, HEAD_Y - 30)]); fs(c, w['sari']); c.move_to(-122, HEAD_Y - 24); c.curve_to(-90, HEAD_Y - 126, 90, HEAD_Y - 126, 122, HEAD_Y - 24); c.set_source_rgba(*rgb(w['bor'])); c.set_line_width(9); c.stroke()
    c.restore()
    if p['bowl'] is not None: bowl(c, math.sin(t * 34) * 3 * p['shake'], -146 + math.cos(t * 29) * 2 * p['shake'], .82, p['bowl'], t); [(ell(c, sd * 48, -112 + math.cos(t * 31) * 2 * p['shake'], 17, 17), fs(c, w['skin'], 4)) for sd in (-1, 1)]
    if p['hold']: banana(c, 0 + math.sin(t * 34) * 4 * p['shake'], -150, .1, .85, p['hold']); [(ell(c, sd * 36, -138 + math.cos(t * 31) * 3 * p['shake'], 16, 16), fs(c, w['skin'], 4)) for sd in (-1, 1)]
    if p['clasp']:
        for sd in (-1, 1): c.save(); c.translate(sd * 9 + math.sin(t * 34) * 2 * p['shake'], -164); c.rotate(sd * -.12); ell(c, 0, 0, 13, 27); fs(c, w['skin'], 4); c.restore(); ell(c, sd * 20, -138, 14, 7, sd * -.5); fs(c, '#F2C23C', 3)
    c.restore()
# ---------- places ----------
def home(c, t, mem=0):
    c.rectangle(-900, -600, 2900, 2100); lin(c, 0, 100, 0, 1420, [(0, '#3A2438', 1), (.5, '#8E5148', 1), (1, '#D08C58', 1)]); c.fill(); c.set_source_rgba(1, .85, .6, .06)
    for i in range(-8, 26): c.rectangle(i * 80, -600, 36, 2100); c.fill()
    rrect(c, 90, 610, 270, 350, 12); fs(c, '#6E3F28', 7); c.rectangle(108, 628, 234, 314); lin(c, 0, 628, 0, 942, [(0, '#0E1A40', 1), (1, '#3C4E86', 1)]); c.fill(); ell(c, 280, 700, 30, 30); c.set_source_rgba(1, .97, .84, 1); c.fill()
    for i in range(18): a, b, d = RND[i]; ell(c, 112 + a * 226, 634 + b * 300, 1.5 + 2 * d, 1.5 + 2 * d); c.set_source_rgba(1, 1, 1, .4 + .4 * abs(math.sin(t * 1.4 + i))); c.fill()
    for i, h_ in enumerate((90, 150, 70, 120)): c.rectangle(112 + i * 58, 942 - h_, 50, h_); c.set_source_rgba(*rgb('#141B38')); c.fill(); [(c.rectangle(122 + i * 58 + dx, 952 - h_ + dy, 9, 12), c.set_source_rgba(1, .85, .45, .9), c.fill()) for dx, dy in ((0, 12), (20, 34)) if (i + dx) % 3]
    c.rectangle(219, 628, 12, 314); c.rectangle(108, 780, 234, 12); c.set_source_rgba(*rgb('#6E3F28')); c.fill()
    for sd in (-1, 1): q_ = lambda d_: 225 + sd * d_; spath(c, [(q_(170), 590), (q_(84), 590), (q_(104), 790), (q_(128), 985), (q_(172), 985), (q_(166), 800)]); fs(c, '#C7603A', 5)
    rrect(c, 40, 574, 370, 20, 9); fs(c, '#7A4524', 4)
    rrect(c, 700, 640, 170, 210, 8); fs(c, '#C9922A', 6); c.rectangle(718, 658, 134, 174); c.set_source_rgba(*rgb('#E9DCC0')); c.fill(); ell(c, 785, 735, 34, 38); fs(c, '#C98A5A', 3); ell(c, 785, 832, 56, 44); c.save(); c.rectangle(718, 780, 134, 52); c.clip(); fs(c, '#4C6A8A', 3); c.restore(); spath(c, [(750, 732), (756, 698), (785, 688), (814, 698), (820, 732), (806, 712), (785, 706), (764, 712)]); fs(c, '#8A8480', 2.5)
    for sd in (-1, 1): ell(c, 785 + sd * 13, 736, 4, 5); c.set_source_rgba(*rgb('#2A1610')); c.fill()
    c.move_to(768, 754); c.curve_to(776, 747, 794, 747, 802, 754); c.set_source_rgba(*rgb('#8A8480')); c.set_line_width(6); c.stroke(); c.move_to(777, 760); c.curve_to(782, 765, 788, 765, 793, 760); c.set_source_rgba(*rgb('#5A2A20')); c.set_line_width(3); c.stroke()
    for i in range(15): u = i / 14; ell(c, lerp(696, 874, u), 650 + math.sin(u * math.pi) * 150, 11, 11); fs(c, '#F59A2A' if i % 2 else '#FBC94A', 2)
    if not mem: rrect(c, 930, 670, 120, 150, 8); fs(c, '#FBF6EA', 4); c.rectangle(930, 670, 120, 40); c.set_source_rgba(*rgb('#C8323E')); c.fill(); txt(c, 'DEC', 990, 700, 26, '#FFFFFF'); txt(c, '25', 990, 785, 62, '#3A2218')
    rrect(c, 420, 880, 230, 18, 5); fs(c, '#7A4524', 4)
    for i, col in enumerate(('#C8D4DE', '#D98A3A', '#8FB04A')): rrect(c, 436 + i * 70, 820, 52, 60, 8); fs(c, col, 4); rrect(c, 440 + i * 70, 808, 44, 14, 4); fs(c, '#8A5A32', 3)
    c.move_to(560, -600); c.line_to(560, 400); c.set_source_rgba(*rgb('#2A1820')); c.set_line_width(5); c.stroke(); glow(c, 560, 450, 760, '#FFD27A', .5); c.move_to(500, 440); c.curve_to(505, 390, 615, 390, 620, 440); c.close_path(); fs(c, '#C8563A', 5); ell(c, 560, 446, 20, 16); c.set_source_rgba(1, .95, .7, 1); c.fill()
    c.rectangle(-900, 1420, 2900, 1300); lin(c, 0, 1420, 0, 2050, [(0, '#8A5238', 1), (1, '#3A1E26', 1)]); c.fill(); c.set_source_rgba(1, .8, .5, .12); c.set_line_width(3)
    for k in range(-14, 15): c.move_to(540 + k * 90, 1420); c.line_to(540 + k * 300, 2400); c.stroke()
    for y in (1490, 1610, 1780, 2000): c.move_to(-900, y); c.line_to(2000, y); c.stroke()
    c.rectangle(-900, 1400, 2900, 24); c.set_source_rgba(*rgb('#5A3020')); c.fill()
    if not mem: lights(c, -180, 1260, 930, t); xtree(c, 815, 1440, .95, t)
XC = ('#FF5A5A', '#FFD24A', '#5AD07A', '#5AB4FF', '#FF8AD0')
def lights(c, x0, x1, y, t, sag=46, span=240, r_=9):
    n = int((x1 - x0) / span); c.set_line_width(4); c.set_source_rgba(*rgb('#2E4A34'))
    for i in range(n): a = x0 + i * span; c.move_to(a, y); c.curve_to(a + span * .3, y + sag * 1.33, a + span * .7, y + sag * 1.33, a + span, y); c.stroke(); c.set_source_rgba(*rgb('#2E4A34'))
    for i in range(n * 5):
        u = (i % 5 + .5) / 5; x = x0 + (i // 5 + u) * span; yy_ = y + sag * 4 * u * (1 - u) + 10; col = XC[i % 5]; b = .55 + .45 * math.sin(t * 2.4 + i * 1.7); glow(c, x, yy_, 46, col, .55 * b); ell(c, x, yy_, r_, r_ * 1.35); c.set_source_rgba(*rgb(col, .7 + .3 * b)); c.fill()
def star(c, x, y, R_, t, col='#FFD24A'):
    glow(c, x, y, R_ * 3.4, col, .5 + .12 * math.sin(t * 2)); c.move_to(x, y - R_)
    for i in range(1, 10): a = i * math.pi / 5; q = R_ if i % 2 == 0 else R_ * .45; c.line_to(x + math.sin(a) * q, y - math.cos(a) * q)
    c.close_path(); fs(c, col, 4)
def xtree(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); rrect(c, -34, -44, 68, 48, 8); fs(c, '#B4582E', 4); rrect(c, -10, -74, 20, 34, 3); fs(c, '#7A4524', 4)
    for w_, a, b in ((128, -70, -210), (102, -150, -280), (72, -232, -346)): c.move_to(-w_, a); c.curve_to(-w_ * .5, a + 20, w_ * .5, a + 20, w_, a); c.line_to(0, b); c.close_path(); fs(c, '#2F7D4A')
    for i, (dx, dy) in enumerate(((-70, -92), (-14, -86), (52, -96), (-44, -146), (24, -150), (-20, -196), (40, -200), (-4, -250), (16, -290))): b_ = .6 + .4 * math.sin(t * 2.6 + i * 2); glow(c, dx, dy, 34, XC[i % 5], .5 * b_); ell(c, dx, dy, 9, 9); fs(c, XC[i % 5], 2)
    star(c, 0, -352, 26, t); c.restore()
def diya(c, x, y, t, s=1):
    c.save(); c.translate(x, y); c.scale(s, s); glow(c, 0, -30, 230, '#FFB84A', .6); fl = 1 + .13 * math.sin(t * 12 + x)
    for m, col in ((1, '#FF9A2E'), (.55, '#FFE69A')): c.move_to(0, -4); c.curve_to(-18 * m, -18, -8 * m, -36 * fl * m, 2, -56 * fl * m); c.curve_to(10 * m, -34 * m, 18 * m, -18, 0, -4); c.set_source_rgba(*rgb(col)); c.fill()
    c.move_to(-36, -6); c.curve_to(-28, 24, 28, 24, 36, -6); c.curve_to(14, 4, -14, 4, -36, -6); c.close_path(); fs(c, '#B4582E', 4); c.restore()
def hut(c, t):
    c.rectangle(-900, -600, 2900, 2100); lin(c, 0, 300, 0, 1430, [(0, '#4A2C1E', 1), (.6, '#A0683E', 1), (1, '#C08A56', 1)]); c.fill()
    for i in range(60): a, b, d = RND[i + 80]; x = a * 2600 - 760; c.move_to(x, 560 - 40 * b); c.line_to(x + 30 - 60 * d, 300); c.set_source_rgba(*rgb('#D8A552' if i % 2 else '#A87832')); c.set_line_width(14); c.stroke()
    c.rectangle(-900, -600, 2900, 960); c.set_source_rgba(*rgb('#6E4A22')); c.fill()
    for i in range(90): a, b, d = RND[i + 150]; x = a * 2700 - 800; y = b * 800 - 420; c.move_to(x, y); c.line_to(x + 16, y + 150); c.set_source_rgba(*rgb('#B98A40' if i % 3 else '#8A6428')); c.set_line_width(9); c.stroke()
    rrect(c, 440, 640, 190, 210, 90); fs(c, '#3A2216', 7); rrect(c, 454, 654, 162, 182, 78); lin(c, 0, 650, 0, 840, [(0, '#0C1838', 1), (1, '#2E4478', 1)]); c.fill(); ell(c, 566, 710, 24, 24); c.set_source_rgba(1, .97, .84, 1); c.fill()
    c.set_source_rgba(1, .95, .85, .55); c.set_line_width(5)
    for bx in (60, 160, 830, 930, 1030):
        y = 1020; c.move_to(bx - 20, y - 44); c.line_to(bx + 20, y - 44); c.line_to(bx, y - 14); c.close_path(); c.fill(); c.move_to(bx, y - 14); c.line_to(bx - 20, y + 20); c.line_to(bx + 20, y + 20); c.close_path(); c.fill(); ell(c, bx, y - 58, 10, 10); c.fill()
        for sd in (-1, 1): c.move_to(bx + sd * 18, y - 42); c.line_to(bx + sd * 36, y - 64); c.stroke(); c.move_to(bx + sd * 10, y + 18); c.line_to(bx + sd * 16, y + 48); c.stroke()
    for y in (930, 1096): c.move_to(-900, y); [c.line_to(-900 + k * 30, y + (12 if k % 2 else 0)) for k in range(98)]; c.stroke()
    diya(c, 250, 800, t); diya(c, 800, 800, t); [(rrect(c, x - 60, 806, 120, 16, 5), fs(c, '#6E3F24', 4)) for x in (250, 800)]
    c.rectangle(-900, 1430, 2900, 1300); lin(c, 0, 1430, 0, 2050, [(0, '#9A6A40', 1), (1, '#432818', 1)]); c.fill()
    for i in range(40): a, b, d = RND[i + 30]; ell(c, a * 2200 - 500, 1450 + b * 460, 10 + 26 * d, 3 + 3 * d); c.set_source_rgba(*rgb('#6E4626', .4)); c.fill()
def night(c, t):
    c.rectangle(-900, -600, 2900, 3200); lin(c, 0, 0, 0, 1400, [(0, '#070D28', 1), (1, '#2C3E74', 1)]); c.fill()
    for i in range(140): a, b, d = RND[i]; ell(c, a * 1500 - 200, b * 1150, 1.5 + 2.6 * d, 1.5 + 2.6 * d); c.set_source_rgba(1, .96, .86, .3 + .6 * abs(math.sin(t * 1.3 + i))); c.fill()
    ell(c, 200, 520, 74, 74); c.set_source_rgba(1, .97, .86, 1); c.fill(); glow(c, 200, 520, 300, '#FFF2C8', .4)
    for i in range(9): ell(c, -260 + i * 210, 1430, 190, 150 + 40 * (i % 3)); c.set_source_rgba(*rgb('#0F1C3A')); c.fill()
    c.rectangle(-900, 1420, 2900, 1300); lin(c, 0, 1420, 0, 2000, [(0, '#24405A', 1), (1, '#0C1826', 1)]); c.fill(); spath(c, [(700, 1470), (820, 1470), (700, 1650), (640, 1960), (200, 1960), (420, 1680)]); c.set_source_rgba(*rgb('#8A6E50', .6)); c.fill()
def hutx(c, t):
    glow(c, 760, 1250, 560, '#FFB24A', .5); c.rectangle(560, 1130, 400, 350); fs(c, '#9A6238', 6); c.move_to(490, 1160); c.line_to(660, 900); c.line_to(860, 900); c.line_to(1030, 1160); c.close_path(); fs(c, '#B98A40', 6)
    for i in range(16): c.move_to(515 + i * 33, 1156); c.line_to(664 + i * 13, 906); c.set_source_rgba(*rgb('#8A6428')); c.set_line_width(5); c.stroke()
    rrect(c, 690, 1210, 130, 272, 50); c.set_source_rgba(1, .84, .45, 1); c.fill_preserve(); c.set_source_rgba(*rgb('#4A2A18')); c.set_line_width(8); c.stroke(); diya(c, 610, 1470, t, .8); diya(c, 905, 1470, t, .8)
def heart(c, x, y, s, a=1): c.save(); c.translate(x, y); c.scale(s, s); c.move_to(0, 30); c.curve_to(-60, -10, -40, -56, 0, -28); c.curve_to(40, -56, 60, -10, 0, 30); c.close_path(); c.set_source_rgba(*rgb('#FF6A7E', a)); c.fill(); c.restore()
def vidur(c, t, e, pose=None): hero(c, t, e, pose, VID['col'], VID['cs'], True, '#8C8480')
# ---------- shots ----------
W_ = Wd
SHOTS = [(0, 'hook'), (W_(0, 10) - .1, 'hook2'), (ST[1] - .2, 'door'), (W_(1, 9) - .1, 'gift'), (W_(1, 14) - .1, 'ten'), (ST[2] - .15, 'aagaya'), (ST[3] - .15, 'spoon1'), (W_(3, 5) - .1, 'namak'), (W_(3, 11) - .1, 'hands'), (ST[4] - .2, 'yaad'), (W_(4, 7) - .1, 'bachpan'),
         (ST[5] - .3, 'mahal'), (W_(5, 7) - .1, 'bhog'), (ST[6] - .1, 'duryo'), (ST[7] - .15, 'knahi'), (ST[8] - .2, 'walk'), (W_(8, 10) - .1, 'akeli'), (ST[9] - .15, 'prabhu'), (W_(9, 4) - .1, 'kuchh'), (ST[10] - .15, 'bhookh'),
         (ST[11] - .2, 'kele'), (W_(11, 6) - .1, 'chheel'), (W_(11, 15) - .1, 'khoyi'), (W_(11, 18) - .1, 'phal'), (W_(11, 23) - .1, 'chhilka'), (ST[12] - .2, 'kmus'), (W_(12, 5) - .1, 'kkhaye'), (ST[13] - .1, 'vidur'), (W_(13, 5) - .1, 'teeno'), (ST[14] - .1, 'heybh'),
         (ST[15] - .25, 'kaanp'), (W_(15, 8) - .1, 'chakha'), (ST[16] - .3, 'meetha'), (ST[17] - .3, 'verse'), (W_(17, 8) - .15, 'char'), (W_(17, 14) - .15, 'cheez'), (ST[18] - .5, 'uthayi'), (W_(18, 4) - .1, 'khagaya'), (ST[19] - .15, 'maach'), (ST[20] - .1, 'heyram'), (W_(20, 6) - .1, 'bataya'),
         (ST[21] - .2, 'itna'), (ST[22] - .3, 'dibba'), (W_(22, 7) - .1, 'poocha'), (ST[24] - .15, 'haan'), (EN[24] + .15, 'hug'), (ST[25] - .5, 'ask'), (W_(25, 6) - .1, 'phone'), (W_(25, 13) - .1, 'comment'), (EN[25] + .15, 'app')]
FADE = dict(yaad=.5, bachpan=.6, mahal=.8, walk=.8, prabhu=.4, kele=.4, kmus=.4, kaanp=.5, meetha=.5, verse=.7, char=.4, cheez=.4, uthayi=.9, itna=.4, dibba=.7, poocha=.4, hug=.5, ask=.8)
MS, MK = M['shirt'], M['skin']
def two(c, t, ea, eb, vp=None, kp=None, fd=None, tb='whole', kx=770, vx=310):
    """Vidurani and Krishna sitting behind the low table"""
    hut(c, t); put(c, vx, woman, t, ea, dict(armL=-.45, armR=.45, **(vp or {})), 'vid', s=1.05, y=1560); put(c, kx, krishna, t, eb, dict(armR=-.6 if fd else -.25, glow=.7, **(kp or {})), s=1.05, y=1560)
    if fd: put(c, kx, lambda c_: feed(c_, fd[0], K['skin'], K['skin'], fd[1]), s=1.05, y=1560)
    table(c, 60, 1020, 1480)
def scene(kind, t, k, t0):
    s, c = new(); z = 1 + .03 * sm(k); mt = speak('M', t); st_ = speak('S', t, tired=.3) if False else speak('S', t)
    if kind == 'hook':
        cam(c, 540, 1190, 1.42 * z); home(c, t); put(c, 540, woman, t, ex(look=(.1, .9), mouth='smile', eyes='half'), dict(armL=.1, armR=.6 - 1.4), s=1.15); table(c, 180, 900, 1430); bowl(c, 540, 1392, 1.15, 1, t)
        jx, jy = 690 + math.sin(t * 34) * 3, 1290 + math.cos(t * 30) * 3; c.save(); c.translate(jx, jy); c.rotate(-2.0); rrect(c, -44, -70, 88, 120, 16); fs(c, '#EAF2F8', 5); rrect(c, -36, -92, 72, 26, 8); fs(c, '#3A72B8', 4); c.rectangle(-44, -36, 88, 46); c.set_source_rgba(*rgb('#3A72B8')); c.fill(); c.save(); c.translate(0, -13); c.rotate(math.pi); txt(c, 'NAMAK', 0, 8, 21, '#FFFFFF'); c.restore(); c.restore()
        ell(c, 735, 1262, 20, 20); fs(c, WO['maa']['skin'], 4)
        for i in range(46): a, b, d = RND[i]; u = (t * 1.5 + a) % 1; ell(c, lerp(612, 545 + 50 * (b - .5), u), lerp(1322, 1376, u * u), 3.4, 3.4); c.set_source_rgba(1, 1, 1, .95); c.fill()
    elif kind in ('hook2', 'spoon1', 'namak', 'uthayi', 'khagaya', 'bataya', 'itna', 'yaad'):
        cam(c, 540, 1180, dict(hook2=1.55, spoon1=1.5, namak=1.8, uthayi=1.5, khagaya=1.75, bataya=1.7, itna=2.0, yaad=1.85)[kind] * z); home(c, t); e, fk, full = st_, None, 1; cyc = (t * .85) % 1
        eat = sm(min(cyc, .45) / .3) * (1 - sm((cyc - .55) / .3))
        if kind in ('hook2', 'khagaya', 'uthayi'): e = ex(eyes='happy' if eat < .6 else 'closed', mouth='grin' if eat < .5 else 'o', tears=.9 if kind != 'uthayi' else .5, brow=-.4); fk = eat; full = 1 if cyc < .5 else 0
        if kind == 'spoon1': fk = sm((t - t0 - .3) / .8); e = ex(eyes='open' if fk < .9 else 'closed', mouth='o' if fk > .5 else 'smile', look=(.3, .7))
        if kind == 'namak': fk = 1 - .6 * sm((t - t0 - .7) / .5); e = ex(eyes='wide', mouth='flat' if t < W_(3, 6) else 'o', brow=-.9, look=(0, 0) if t < W_(3, 6) else (.8, -.1), sweat=.8); full = 0
        if kind == 'yaad': e = ex(eyes='open', mouth='smile', brow=-.8, look=(-.3, -.6), tears=.35)
        if kind == 'bataya': e = ex(eyes='happy', mouth='smile', brow=-.5, tears=.8)
        if kind == 'itna': e = speak('S', t, brow=-.7, tears=.9, blush=.6)
        put(c, 540, man, t, bl(e, t), dict(armR=-.6 if fk is not None else -.2, armL=-.3 if fk is not None else .2), s=1.15)
        if fk is not None: put(c, 540, lambda c_: feed(c_, fk, MS, MK, 'spoon', full), s=1.15)
        table(c, 120, 960, 1470); fl = 1 if kind in ('spoon1', 'namak', 'yaad') else lerp(.8, .1, k) if kind == 'khagaya' else .8 if kind == 'uthayi' else .45 if kind == 'hook2' else 0; bowl(c, 430, 1432, 1.1, fl, t)
        if kind == 'yaad': gift(c, 800, 1470, .8)
    elif kind in ('door', 'gift', 'ten'):
        if kind == 'door':
            night(c, t); c.rectangle(0, 700, 1080, 790); fs(c, '#7A4A44', 6); rrect(c, 560, 850, 330, 650, 8); fs(c, '#5A3020', 8); c.rectangle(584, 874, 282, 626); lin(c, 0, 870, 0, 1500, [(0, '#FFD88A', 1), (1, '#F0A050', 1)]); c.fill(); glow(c, 725, 1180, 520, '#FFC86A', .5)
            rrect(c, 120, 900, 250, 230, 8); fs(c, '#FFD88A', 8); c.rectangle(238, 900, 12, 230); c.set_source_rgba(*rgb('#3A2218')); c.fill(); diya(c, 500, 1500, t); diya(c, 950, 1500, t)
            for i in range(17): ell(c, 560 + i * 21, 862 + 16 * abs(math.sin(i * .8)), 12, 12); fs(c, '#F59A2A' if i % 2 else '#FBC94A', 2)
            star(c, 725, 790, 40, t); lights(c, 0, 1080, 720, t, 40, 216); put(c, lerp(200, 480, sm(k * 1.2)), man, t, ex(look=(.8, -.1)), dict(armR=-.3 + .12 * math.sin(t * 8)), s=1.12, y=1650 - abs(math.sin(t * 6)) * 8 * (1 - sm(k * 1.4 - .3)))
        else:
            cam(c, 540, 1190, (1.5 if kind == 'gift' else 1.75) * z); home(c, t); put(c, 540, man, t, bl(ex(mouth='grin', eyes='open') if kind == 'gift' else ex(mouth='flat', brow=.3, look=(-.8, .8), eyes='half'), t), dict(armL=-.4 if kind == 'gift' else 1.0, armR=.4), s=1.15)
            if kind == 'gift': gift(c, 540, 1470, 1.05); [(ell(c, 540 + sd * 72, 1430, 19, 19), fs(c, MK, 4)) for sd in (-1, 1)]
            else:
                wx, wy = 380, 1290; c.save(); c.translate(wx, wy); ell(c, 0, 0, 58, 58); fs(c, '#FBF6EA', 8, '#2A2A34'); [(c.move_to(math.sin(a) * 44, -math.cos(a) * 44), c.line_to(math.sin(a) * 50, -math.cos(a) * 50), c.set_source_rgba(*rgb('#2A2A34')), c.set_line_width(4), c.stroke()) for a in [i * math.pi / 6 for i in range(12)]]
                for a, L in ((4.7, 26), (t * 3, 42)): c.move_to(0, 0); c.line_to(math.sin(a) * L, -math.cos(a) * L); c.set_source_rgba(*rgb('#C8323E' if L > 30 else '#2A2A34')); c.set_line_width(5); c.stroke()
                c.restore()
    elif kind in ('aagaya', 'hands', 'maach', 'heyram', 'poocha'):
        cy, zz = dict(aagaya=(1200, 1.5), hands=(1475, 4.0), maach=(1190, 1.65), heyram=(1170, 1.9), poocha=(1165, 2.05))[kind]; cam(c, 540, cy, zz * z); home(c, t); e = bl(speak('M', t, blush=.5), t); p = dict(armL=-.35, armR=.35, shake=1, bowl=1)
        if kind == 'hands': e = ex(look=(0, .8)); p['shake'] = 1.8
        if kind == 'maach': fk = sm((k - .1) / .5); e = ex(eyes='open' if fk < .9 else 'closed', mouth='o' if fk > .6 else 'smile', look=(0, .6)); p = dict(armR=-.6, armL=-.3)
        if kind == 'heyram': e = speak('M', t, eyes='wide', brow=-1, base='o'); p = dict(armL=-1.0 + .1, armR=1.0 - .1)
        if kind == 'poocha': e = speak('M', t, brow=-1, base='smile', look=(-.2, -.2), tears=.35 if t > ST[23] else 0); p = dict(armL=-.4, armR=.4, shake=1, clasp=1)
        put(c, 540, woman, t, e, p, s=1.15)
        if kind == 'maach': put(c, 540, lambda c_: feed(c_, fk, WO['maa']['bl'], WO['maa']['skin'], 'spoon'), s=1.15); table(c, 120, 960, 1470); bowl(c, 430, 1432, 1.1, .6, t)
    elif kind == 'bachpan':
        cam(c, 540, 1220, 1.45 * z); home(c, t, 1); put(c, 460, woman, t, ex(eyes='half', look=(.6, .6), mouth='talk', talk=.5 + .5 * math.sin(t * 9)), dict(armR=-1.0, armL=.2), 'young', s=1.15); put(c, 700, arjun, t, ex(eyes='wide', look=(-.7, -.7), mouth='o' if k > .5 else 'smile', blush=.7), dict(armL=.5), s=.72, y=1575)
    elif kind in ('mahal', 'bhog', 'duryo', 'knahi'):
        if kind == 'bhog':
            cam(c, 540, 1240, 1.18 * z); palace(c, t); put(c, 540, janak, t, ex(brow=.7, mouth='grin'), dict(armL=1.3, armR=-1.3), s=1.1, y=1420)
            table(c, -60, 1140, 1440, '#C9922A', '#8A5A1A'); n = clamp((t - t0) / .7) * 5
            for i, (x, y) in enumerate(((540, 1410), (120, 1424), (960, 1424), (320, 1500), (770, 1500))):
                if n > i: thali(c, x, y, .85 * (.8 + .2 * sm(n - i)))
        elif kind == 'mahal': cam(c, 540, 1130, 1.08 * z); palace(c, t); put(c, 800, janak, t, ex(brow=.5, mouth='grin', look=(-.8, 0)), dict(armL=1.2), s=1.15); put(c, lerp(80, 330, sm(k * 1.3)), krishna, t, ex(look=(.5, 0)), dict(glow=.6), s=1.15)
        elif kind == 'duryo': cam(c, 560, 1170, 1.7 * z); palace(c, t); put(c, 540, janak, t, bl(speak('D', t, brow=.9, look=(-.4, 0), blush=.1), t), dict(armL=1.35), s=1.15); thali(c, 330, 1420, .8)
        else: cam(c, 540, 1160, 1.8 * z); palace(c, t, .12); put(c, 540, krishna, t, bl(speak('K', t, look=(.3, 0) if t < W_(7, 5) else (0, 0), brow=-.3), t), dict(glow=.6), s=1.15)
    elif kind == 'walk': cam(c, 540, 1130, 1.05 * z); night(c, t); hutx(c, t); put(c, lerp(120, 500, k), krishna, t, ex(look=(.7, 0)), dict(glow=1, armR=-.3 + .15 * math.sin(t * 6)), s=.85, y=1700 - 130 * k - abs(math.sin(t * 5)) * 7)
    elif kind == 'akeli': cam(c, 540, 1200, 1.4 * z); hut(c, t); put(c, 540, woman, t, bl(ex(look=(0, .6), mouth='flat', brow=-.3), t), dict(armL=-.4, armR=.4, clasp=1), 'vid', s=1.1); table(c, 260, 820, 1480); banana(c, 500, 1462, .1, .9); banana(c, 590, 1458, -.15, .9)
    elif kind in ('prabhu', 'kuchh', 'heybh', 'khoyi'):
        cam(c, 540, 1160, dict(prabhu=1.6, kuchh=1.85, heybh=2.0, khoyi=2.05)[kind] * z); hut(c, t); e = speak('V', t, eyes='wide', brow=-.8, look=(.3, -.2), blush=.6, tears=.3 if kind == 'prabhu' else .5, base='o'); p = dict(armL=-.4, armR=.4, clasp=1)
        if kind == 'kuchh': e.update(eyes='open', look=(.2, .7), base='sad', brow=-1); e['mouth'] = 'talk' if e['talk'] > 0 else 'sad'
        if kind == 'heybh': e.update(tears=1, brow=-1, look=(0, .7), base='sad'); p = dict(armL=-.45, armR=.45, hold='peel', shake=1)
        if kind == 'khoyi': e = ex(eyes='happy', mouth='smile', blush=.9, brow=-.4, tilt=.05, tears=.5); p = dict(armL=-.45, armR=.45, hold='whole')
        put(c, 540, woman, t, e, p, 'vid', s=1.15)
        if kind == 'khoyi': [heart(c, 540 + (-1 if i % 2 else 1) * (190 + 110 * a), 1330 - 420 * ((t * .35 + b) % 1), .3 + .3 * d, .8 * (1 - (t * .35 + b) % 1)) for i, (a, b, d) in enumerate(RND[20:30])]
    elif kind in ('bhookh', 'kmus', 'meetha', 'cheez'):
        cam(c, 540, 1140, dict(bhookh=1.6, kmus=1.9, meetha=2.0, cheez=1.9)[kind] * z)
        if kind == 'cheez': c.identity_matrix(); void(c, t, 1); glow(c, 540, 1000, 760, '#FFE08A', .5); cam(c, 540, 1140, 1.7 * z)
        else: hut(c, t)
        lv = kind == 'cheez' and t > W_(17, 18) - .05
        if lv: g_ = sm((t - W_(17, 18)) / .6); [heart(c, 540 + math.cos(i * math.pi / 5 + t * .3) * 360 * g_, 1180 + math.sin(i * math.pi / 5 + t * .3) * 330 * g_, .55, .9 * g_) for i in range(10)]
        put(c, 540, krishna, t, bl(speak('K', t, brow=-.4, blush=.5, eyes='half' if kind == 'meetha' and t < W_(16, 3) else 'open', tears=.25 if kind == 'meetha' else 0), t), dict(glow=0 if kind == 'cheez' else 1), s=1.15)
    elif kind == 'kele': cam(c, 540, 1230, 1.12 * z); two(c, t, ex(look=(.5, .6), blush=.6), bl(ex(look=(-.6, 0)), t)); [banana(c, 440 + i * 62, 1462 - 5 * (i % 2), .12 * (i - 1), .95) for i in range(4)]
    elif kind == 'chheel': cam(c, 540, 1230, 1.12 * z); two(c, t, ex(look=(.9, -.1), blush=.8, eyes='open', brow=-.4, tears=.3), bl(ex(look=(-.8, 0), blush=.5), t), dict(hold='whole' if (t - t0) % 1.4 < .7 else 'fruit')); [banana(c, 500 + i * 62, 1462, .1 * i, .9) for i in range(3)]
    elif kind == 'phal':
        hut(c, t); c.rectangle(0, 0, W, H); lin(c, 0, 0, 0, H, [(0, '#6E4626', 1), (1, '#9A6A40', 1)]); c.fill(); glow(c, 540, 1000, 800, '#FFC86A', .4)
        for i in range(30): a, b, d = RND[i]; ell(c, a * W, b * H, 20 + 40 * d, 6); c.set_source_rgba(*rgb('#5A3620', .35)); c.fill()
        for i, (x, y, r) in enumerate(((330, 1280, .3), (720, 1340, -.5), (520, 1180, .9))): banana(c, x, y, r, 1.7, 'fruit')
        for i in range(2): u = clamp((t - t0 - .15 - i * .85) / .45); bo = abs(math.sin(clamp((t - t0 - .6 - i * .85) / .5) * math.pi)) * 50 * (t > t0 + .6 + i * .85); (banana(c, (440, 660)[i], lerp(-150, (1020, 960)[i], u * u) - bo, (.2, 2.8)[i] + 2 * (1 - u), 1.8, 'fruit') if u > 0 else None)
    elif kind == 'chhilka':
        cam(c, 540, 1230, 1.12 * z); u = sm((t - t0 - .3) / 1.0); two(c, t, ex(eyes='happy', blush=.9, mouth='smile'), ex(look=(-.6, .6), blush=.6, mouth='smile'), None, dict(armL=.5)); banana(c, lerp(330, 690, u), 1390 - 90 * math.sin(u * math.pi), .2, 1.05, 'peel'); [banana(c, 800 + i * 70, 1452, 1.4, .6, 'peel') for i in range(2)]
    elif kind in ('kkhaye', 'chakha'):
        cyc = ((t - t0) * .8) % 1; f_ = sm(cyc / .4) if kind == 'kkhaye' else sm((t - t0) / .6); cam(c, 540, 1190, 1.6 * z); hut(c, t); pe = kind == 'kkhaye'; put(c, 540, krishna, t, ex(eyes='closed' if f_ > .8 else 'happy' if pe else 'open', mouth='smile' if f_ < .6 else 'grin' if pe else 'flat', blush=.8 if pe else .4), dict(armR=-.6, glow=1), s=1.15); put(c, 540, lambda c_: feed(c_, f_, K['skin'], K['skin'], 'peel' if pe else 'fruit'), s=1.15); table(c, 120, 960, 1470)
        if pe: [banana(c, 260 + i * 80, 1442, 1.4, .7, 'peel') for i in range(3)]
    elif kind == 'vidur': cam(c, 540, 1160, 1.7 * z); hut(c, t); put(c, 540, vidur, t, speak('U', t, eyes='wide', brow=-1, look=(-.6, .2), sweat=.8, base='o'), dict(armL=1.5, armR=-1.2), s=1.15)
    elif kind == 'teeno':
        cam(c, 540, 1190, 1.02 * z); hut(c, t); put(c, 880, vidur, t, speak('U', t, eyes='wide', brow=-1, look=(-.8, .3), base='o'), dict(armL=1.5), s=.95, y=1500); put(c, 200, woman, t, ex(eyes='wide', mouth='o', look=(.8, 0), brow=-.8), dict(armL=-.45, armR=.45, hold='peel'), 'vid', s=.95, y=1560); put(c, 530, krishna, t, ex(eyes='happy', mouth='grin', blush=.7), dict(armR=-.6, glow=1), s=.95, y=1560); put(c, 530, lambda c_: feed(c_, .8, K['skin'], K['skin'], 'peel'), s=.95, y=1560); table(c, 60, 760, 1480); [banana(c, 380 + i * 80, 1452, 1.4, .65, 'peel') for i in range(4)]
    elif kind == 'kaanp': cam(c, 540, 1230, 1.12 * z); two(c, t, ex(look=(.4, .6), brow=-1, mouth='sad', tears=.9), bl(ex(look=(-.7, .1), brow=-.4, blush=.5), t), dict(hold='fruit', shake=1.6))
    elif kind == 'verse': void(c, t, 1); glow(c, 540, 1320, 640, '#FFE08A', .5); put(c, 540, krishna, t, bl(speak('K', t, eyes='half'), t), dict(glow=0), s=1.3, y=1720)
    elif kind == 'char': void(c, t, 1); glow(c, 540, 1250, 640, '#FFE08A', .5); put(c, 540, krishna, t, bl(speak('K', t), t), dict(glow=0, armL=1.5, armR=-1.5), s=1.15, y=1600); out = arr(s); [out := em(out, ch, x, y + 8 * math.sin(t * 2 + i), 210 * sm((t - ta) / .25)) for i, (ch, x, y, ta) in enumerate((('🌿', 200, 960, W_(17, 8)), ('🌺', 390, 660, W_(17, 9)), ('🍌', 690, 660, W_(17, 10)), ('💧', 880, 960, W_(17, 13))))]; return out
    elif kind == 'dibba': cam(c, 540, 1270, 1.45 * z); home(c, t); put(c, 330, woman, t, ex(eyes='half', look=(.5, .3), mouth='smile', brow=-.5), dict(armL=-.4, armR=.4, shake=1, clasp=1), s=.95, y=1430); put(c, 730, man, t, ex(look=(-.6, .1), brow=-.5, tears=.4), s=.95, y=1430); table(c, 60, 1020, 1480); gift(c, 620, 1480, 1.35); bowl(c, 330, 1442, 1.0, 0, t)
    elif kind in ('haan', 'hug'):
        cam(c, 540, 1180, (1.45 if kind == 'haan' else 1.6) * z)
        home(c, t)
        if kind == 'haan': put(c, 390, woman, t, ex(look=(.7, -.1), brow=-.8, tears=.6, mouth='open' if t > W_(24, 2) else 'smile'), dict(armL=-.4, armR=.4, shake=1, clasp=1), s=1.0); put(c, 720, man, t, speak('S', t, look=(-.7, .1), brow=-.6, tears=.6, blush=.6), s=1.1)
        else: u = sm((t - t0) / .7); put(c, lerp(720, 655, u), man, t, ex(eyes='closed', mouth='smile', tears=.8, blush=.7, tilt=-.14 * u, brow=-.6), dict(armL=-.9, armR=.2), s=1.2); put(c, lerp(380, 430, u), woman, t, ex(eyes='closed', mouth='smile', tears=.9, blush=.8, tilt=.14 * u, brow=-.6), dict(armL=.1, armR=-1.1), s=.95, y=1575); arm(c, 720, 1318, -1.32, 250, MS, MK, 32)
    elif kind in ('ask', 'phone', 'comment', 'app'):
        z = 1.04; cam(c, 540, 1000, z); night(c, t); c.rectangle(170, 1010, 740, 480); fs(c, '#6E443E', 7); c.move_to(110, 1020); c.line_to(300, 830); c.line_to(780, 830); c.line_to(970, 1020); c.close_path(); fs(c, '#4A2A34', 7); star(c, 540, 800, 40, t); xtree(c, 985, 1530, .8, t); glow(c, 540, 1250, 620, '#FFC060', .45)
        rrect(c, 300, 1100, 480, 300, 14); fs(c, '#FFD88A', 9); c.save(); rrect(c, 306, 1106, 468, 288, 10); c.clip()
        for x, w_, s_ in ((470, woman, .62), (620, man, .66)): c.push_group(); put(c, x, w_, t, ex(eyes='happy', mouth='smile', blush=.7), s=s_, y=1510); c.pop_group_to_source(); c.paint()
        c.restore(); c.rectangle(534, 1100, 8, 300); c.set_source_rgba(*rgb('#3A2218', .55)); c.fill(); [diya(c, x, 1492, t, .8) for x in (210, 330, 750, 870)]
        for i in range(17): ell(c, 170 + i * 46, 1040 + 14 * abs(math.sin(i * .9)), 13, 13); fs(c, '#F59A2A' if i % 2 else '#FBC94A', 2)
    return arr(s)
def phone_img(k, t):
    if k <= 0: return None
    key = ('ph', round(k, 2), int(t * 3) % 3)
    if key not in _cache:
        im = Image.new('RGBA', (W, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((330, 10, 750, 630), radius=56, fill=(22, 24, 38, 255), outline=(255, 255, 255, 255), width=8); d.ellipse((455, 80, 625, 250), fill=(168, 50, 74, 255)); e = emoji_img('👵', 130); im.alpha_composite(e, (540 - e.width // 2, 165 - e.height // 2))
        d.text((540, 315), 'Maa', font=F(92), fill=(255, 255, 255, 255), anchor='mm'); d.text((540, 390), 'Calling' + '.' * (int(t * 3) % 3 + 1), font=F(42), fill=(170, 220, 180, 255), anchor='mm'); d.ellipse((480, 460, 600, 580), fill=(48, 200, 100, 255)); e = emoji_img('📞', 64); im.alpha_composite(e, (540 - e.width // 2, 520 - e.height // 2))
        _cache[key] = (to_bgra(im).astype(np.float32) * k).astype(np.uint8)
    return _cache[key]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); VIG = np.clip(1.06 - .42 * (((xx / W - .5) * 1.5) ** 2 + ((yy / H - .52) * 1.45) ** 2), .5, 1); VIG = np.repeat((VIG * 255).astype(np.uint8)[..., None], 4, 2)
def frame(t):
    kind, k, t0 = shot_at(t); out = scene(kind, t, k, t0); f_ = FADE.get(kind, 0)
    if f_ and t - t0 < f_:
        i = [s_[1] for s_ in SHOTS].index(kind) - 1; pk = SHOTS[i][1]; a = sm((t - t0) / f_); out = cv2.addWeighted(out, a, scene(pk, t0 - 1e-3 if pk in ('khagaya', 'mahal') else t, 1, SHOTS[i][0]), 1 - a, 0)
    out = cv2.multiply(out, VIG, scale=1 / 255); out[..., 3] = 255
    if kind in ('hook', 'hook2'): out = place(out, pill('Maine Maa ko bataya kyun nahi?', 1, 58, bg=YEL, h=160), 330)
    if kind == 'door': out = place(out, pill('25 December ki raat', sm((t - t0) / .25), 54), 330)
    if kind == 'ten': out = place(out, pill('Sirf 10 minute', sm((t - W_(1, 17) + .1) / .2), 66, bg=YEL, h=170), 1560)
    if kind == 'mahal': out = place(out, pill('Duryodhan ka mahal', sm((t - t0 - .3) / .25), 54), 330)
    if kind == 'bhog': out = place(out, pill('56 bhog', sm((t - t0) / .2), 84, bg=YEL, h=180), 1590)
    if kind == 'walk': out = place(out, pill('Vidur ki kutiya', sm((t - W_(8, 4)) / .25), 54), 330)
    if kind == 'verse': out = place(out, verse(t, 17, [['पत्रं', 'पुष्पं', 'फलं', 'तोयं'], ['यो', 'मे', 'भक्त्या', 'प्रयच्छति']], 'Bhagavad Gita 9.26', '', 999), 190)
    if kind == 'phone': out = place(out, phone_img(sm((t - W_(25, 8) + .25) / .3), t), 330)
    if kind == 'comment': out = place(out, pill('Comment mein likhiye: Maa ❤', sm((t - t0) / .25), 62, bg=YEL, h=170), 420)
    if kind == 'app': out = place(place(out, app_card(sm((t - t0) / .2)), 420), pill('Merry Christmas 🎄', sm((t - t0 - .3) / .25), 80, bg=YEL, h=180), 1610)
    if t > DUR - .5: out = cv2.convertScaleAbs(out, alpha=clamp((DUR - t) / .5))
    return finish(out, t, kind, ())
def cues():
    m = lambda b, a, z, l, fi=.8, fo=.8: dict(bed=b, start=round(a, 2), **({'end': round(z, 2)} if z else {}), fade_in=fi, fade_out=fo, level=l)
    dump('Namak waala halwa', [q(.3, 'shimmer', .25), q(W_(1, 17) - .1, 'tick', .5), q(W_(1, 18) + .3, 'tick', .5), q(W_(3, 5) - .05, 'thud', .5), q(ST[5] - .4, 'chimes', .5), q(W_(5, 7), 'sparkle', .4), q(ST[7] - .2, 'bell', .3), q(ST[8] - .3, 'wind', .3), q(ST[9] - .1, 'shimmer', .4), *[q(W_(11, 18) + .5 + i * .85, 'tock', .5) for i in range(2)], q(ST[12] - .1, 'shimmer', .5), q(ST[13] - .1, 'thud', .4), q(ST[14] - .1, 'heartbeat', .5), q(ST[17] - .3, 'ghanta', .6), *[q(W_(17, i), 'pop', .3) for i in (8, 9, 10, 13)], q(W_(17, 18), 'shimmer', .6), q(ST[20] - .1, 'tock', .4), q(EN[24] + .2, 'shimmer', .5), q(W_(25, 8), 'bell', .4), q(EN[25] + .2, 'chimes', .4)],
        [m('maa', 0, None, -29, .2, 1.5), m('santoor', ST[5] - .3, ST[7] + .3, -33), m('om', ST[17] - .4, ST[18] - .2, -32), m('bansuri', ST[17] - .4, ST[18] - .2, -31, .8, 1.2)], ['Bhagavad Gita 9.26', 'Vidurani banana-peel lok katha', 'Mahabharata Udyoga Parva: Krishna declines Duryodhana\'s feast'])
