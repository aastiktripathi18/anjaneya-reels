FLOOR = 1560
rng = np.random.default_rng(5)
RND = rng.uniform(0, 1, (300, 3))
def lin(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for p, col, a in stops: g.add_color_stop_rgba(p, *rgb(col, a))
    c.set_source(g)
def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 2, x, y, r); g.add_color_stop_rgba(0, *rgb(col, a)); g.add_color_stop_rgba(1, *rgb(col, 0)); c.rectangle(x - r, y - r, 2 * r, 2 * r); c.set_source(g); c.fill()

# ---------- characters ----------
J = dict(skin='#D99E70', shade='#B87B4E', hair='#241815', robe='#B3243C', robeS='#861A30', gold='#F2C23C', goldD='#C9922A', rag='#8A7660', ragS='#66543F')
def bigarm(c, sx, sy, ang, col, hand, L=92, w=26): return arm(c, sx, sy, ang, L, col, hand, w)
def janak(c, t, e, pose=None, beggar=False):
    p = dict(armL=.25, armR=-.25, roti=0, shiver=0, lean=0); p.update(pose or {})
    br = math.sin(t * 2.2) * 3; body, sh = (J['rag'], J['ragS']) if beggar else (J['robe'], J['robeS'])
    c.save(); c.translate(math.sin(t * 55) * 2.5 * p['shiver'], 0); c.rotate(p['lean'])
    ell(c, 0, 4, 86, 14); c.set_source_rgba(0, 0, 0, .22); c.fill()
    for sd in (-1, 1):
        if beggar: rrect(c, sd * 28 - 13, -60, 26, 52, 10); fs(c, J['skin']); ell(c, sd * 31, -8, 25, 12); fs(c, J['skin'], 4)
        else: ell(c, sd * 32, -10, 32, 15); fs(c, J['gold'], 5)
    c.translate(0, br)
    if beggar:   # torn wrap
        pts = [(-60, -224), (60, -224), (74, -140), (78, -58), (58, -74), (42, -46), (20, -72), (0, -42), (-22, -70), (-44, -48), (-58, -74), (-78, -56), (-74, -140)]
        c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); fs(c, body)
        c.save(); rrect(c, -48, -150, 34, 32, 4); fs(c, '#A8937A', 3); c.restore()
        c.move_to(-58, -218); c.line_to(66, -110); c.set_source_rgba(*rgb(sh)); c.set_line_width(9); c.stroke()
    else:        # long royal robe, sash, borders
        spath(c, [(-62, -226), (62, -226), (80, -140), (92, -20), (0, -12), (-92, -20), (-80, -140)]); fs(c, body)
        c.move_to(-88, -34); c.curve_to(-30, -20, 30, -20, 88, -34); c.set_source_rgba(*rgb(J['gold'])); c.set_line_width(13); c.stroke()
        c.move_to(0, -218); c.line_to(0, -28); c.set_line_width(12); c.stroke()
        for y in range(-190, -40, 28): ell(c, 0, y, 4, 4); c.set_source_rgba(*rgb('#8E1E30')); c.fill()
        rrect(c, -78, -146, 156, 24, 10); fs(c, J['goldD'], 4); ell(c, 0, -134, 13, 13); fs(c, '#2EA06A', 4)
    lx, ly = bigarm(c, -60, -208, -p['armL'], body if not beggar else J['skin'], J['skin'])
    rx, ry = bigarm(c, 60, -208, -p['armR'], body if not beggar else J['skin'], J['skin'])
    if not beggar:
        for x, y in ((lx, ly), (rx, ry)): ell(c, x, y - 15, 16, 6); c.set_source_rgba(*rgb(J['gold'])); c.fill()
        for r, col in ((64, '#FBF4E4'), (44, J['gold'])):
            for k in range(13):
                u = k / 12; ell(c, lerp(-46, 46, u), -226 + math.sin(u * math.pi) * r, 5.5, 5.5); fs(c, col, 2)
    if p['roti'] > 0: ell(c, rx + 6, ry - 14, 40 * p['roti'], 34 * p['roti']); fs(c, '#D9A860', 4); [(ell(c, rx + 6 + dx, ry - 14 + dy, 6, 4), c.set_source_rgba(*rgb('#8E5F2C')), c.fill()) for dx, dy in ((-14, -6), (10, 8), (12, -12))]
    c.save(); c.rotate(e.get('tilt', 0))
    if beggar:
        spath(c, [(-128, HEAD_Y), (-140, HEAD_Y + 70), (-112, HEAD_Y + 112), (112, HEAD_Y + 112), (140, HEAD_Y + 70), (128, HEAD_Y)]); fs(c, J['hair'])
    for sd in (-1, 1): ell(c, sd * 118, HEAD_Y + 8, 18, 22); fs(c, J['skin'], 4)
    head_shape(c); fs(c, J['skin'], 5.5)
    c.save(); head_shape(c); c.clip(); ell(c, 165, HEAD_Y + 20, 90, 160); c.set_source_rgba(*rgb(J['shade'], .35)); c.fill()
    if beggar:   # stubble + mud
        ell(c, 0, HEAD_Y + 106, 96, 42); c.set_source_rgba(*rgb('#3A2A22', .28)); c.fill()
        for x, y, r in ((-78, 20, 12), (70, 58, 15), (-50, 78, 9)): ell(c, x, HEAD_Y + y, r, r * .6); c.set_source_rgba(*rgb('#5E4632', .6)); c.fill()
    c.restore()
    face(c, e, J['skin'], J['shade'], t)
    # moustache — the same on king and beggar, so viewers read "same man"
    my = HEAD_Y + 14 + 45
    for sd in (-1, 1):
        c.move_to(0, my - 4); c.curve_to(sd * 16, my - 14, sd * 34, my - 4, sd * 48, my - (16 if not beggar else -8)); c.curve_to(sd * 36, my + 9, sd * 14, my + 7, 0, my + 3); c.close_path()
        c.set_source_rgba(*rgb(J['hair'])); c.fill()
    if beggar:
        spath(c, [(-128, HEAD_Y + 6), (-136, HEAD_Y - 66), (-100, HEAD_Y - 126), (-50, HEAD_Y - 134), (-30, HEAD_Y - 158), (6, HEAD_Y - 138), (44, HEAD_Y - 160), (62, HEAD_Y - 130), (112, HEAD_Y - 118), (138, HEAD_Y - 62), (126, HEAD_Y + 8), (108, HEAD_Y - 44), (72, HEAD_Y - 34), (44, HEAD_Y - 66), (12, HEAD_Y - 30), (-20, HEAD_Y - 64), (-56, HEAD_Y - 32), (-92, HEAD_Y - 58)]); fs(c, J['hair'])
    else:
        for sd in (-1, 1): spath(c, [(sd * 126, HEAD_Y + 20), (sd * 128, HEAD_Y - 60), (sd * 84, HEAD_Y - 104), (sd * 82, HEAD_Y - 66), (sd * 106, HEAD_Y - 24)]); fs(c, J['hair'], 4); ell(c, sd * 120, HEAD_Y + 42, 9, 11); fs(c, J['gold'], 4)
        # five-point crown
        pts = [(-104, -84), (-116, -168), (-72, -130), (-52, -200), (-22, -142), (0, -226), (22, -142), (52, -200), (72, -130), (116, -168), (104, -84)]
        c.move_to(pts[0][0], HEAD_Y + pts[0][1]); [c.line_to(x, HEAD_Y + y) for x, y in pts[1:]]; c.curve_to(50, HEAD_Y - 106, -50, HEAD_Y - 106, -104, HEAD_Y - 84); fs(c, J['gold'])
        for x, y in ((-116, -168), (-52, -200), (0, -226), (52, -200), (116, -168)): ell(c, x, HEAD_Y + y, 9, 9); fs(c, '#FBF4E4', 3)
        ell(c, 0, HEAD_Y - 134, 15, 18); fs(c, '#D2343E', 4)
        for sd in (-1, 1): ell(c, sd * 52, HEAD_Y - 122, 9, 10); fs(c, '#2E8ACB', 3)
    c.restore(); c.restore()

S = dict(skin='#C98A5A', shade='#A66C40', hair='#2A1A14', cloth='#F08A24', clothS='#C9681A')
def ashta(c, t, e, pose=None):
    """The young sage: small, body bent, leaning on a staff — and the calmest face in the room."""
    p = dict(point=0, glow=.5); p.update(pose or {}); br = math.sin(t * 1.7) * 3
    c.save(); c.scale(.92, .92)
    if p['glow']: glow(c, 0, -250, 380, '#FFE08A', .5 * p['glow'])
    ell(c, 0, 4, 84, 13); c.set_source_rgba(0, 0, 0, .2); c.fill()
    for pts in ([(-30, -96), (-52, -52), (-26, -12)], [(28, -96), (52, -56), (40, -12)]):   # bent legs
        for col, w_ in ((INK, 36), (S['skin'], 26)):
            c.move_to(*pts[0]); c.line_to(*pts[1]); c.line_to(*pts[2]); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*rgb(col)); c.set_line_width(w_); c.stroke()
    for x in (-32, 46): ell(c, x, -8, 24, 11); fs(c, S['skin'], 4)
    c.translate(0, br)
    c.move_to(-104, 0 - br); c.curve_to(-112, -120, -96, -240, -108, -330); c.set_source_rgba(*rgb(INK)); c.set_line_width(20); c.stroke()   # staff
    c.move_to(-104, 0 - br); c.curve_to(-112, -120, -96, -240, -108, -330); c.set_source_rgba(*rgb('#8A5A32')); c.set_line_width(11); c.stroke()
    spath(c, [(-46, -222), (62, -212), (84, -160), (62, -84), (-60, -78), (-74, -130)]); fs(c, S['skin'])         # asymmetrical torso
    spath(c, [(-46, -224), (-10, -222), (78, -110), (64, -76), (10, -58), (-62, -72), (-70, -110), (0, -118)]); fs(c, S['cloth'])
    c.move_to(-24, -206); c.line_to(48, -104); c.set_source_rgba(*rgb(S['clothS'])); c.set_line_width(5); c.stroke()
    for k in range(11):
        u = k / 10; ell(c, lerp(-40, 48, u), -220 + math.sin(u * math.pi) * 62, 6, 6); fs(c, '#6E3A1E', 2)
    arm(c, -48, -200, -.62, 72, S['skin'], S['skin'], 23)
    arm(c, 62, -194, lerp(.3, 1.75, p['point']) , 84, S['skin'], S['skin'], 23)
    c.translate(10, 14); c.rotate(.06 + e.get('tilt', 0))
    for sd in (-1, 1): ell(c, sd * 118, HEAD_Y + 8, 18, 22); fs(c, S['skin'], 4)
    head_shape(c); fs(c, S['skin'], 5.5)
    c.save(); head_shape(c); c.clip(); ell(c, 165, HEAD_Y + 20, 90, 160); c.set_source_rgba(*rgb(S['shade'], .35)); c.fill(); c.restore()
    face(c, e, S['skin'], S['shade'], t)
    for k in range(3): c.move_to(-34, HEAD_Y - 50 + k * 11); c.curve_to(-12, HEAD_Y - 54 + k * 11, 12, HEAD_Y - 54 + k * 11, 34, HEAD_Y - 50 + k * 11); c.set_source_rgba(*rgb('#FBF1DC')); c.set_line_width(5); c.stroke()
    spath(c, [(-124, HEAD_Y + 4), (-126, HEAD_Y - 66), (-84, HEAD_Y - 122), (0, HEAD_Y - 138), (84, HEAD_Y - 122), (126, HEAD_Y - 66), (124, HEAD_Y + 4), (104, HEAD_Y - 48), (56, HEAD_Y - 74), (0, HEAD_Y - 80), (-56, HEAD_Y - 74), (-104, HEAD_Y - 48)]); fs(c, S['hair'])
    ell(c, 0, HEAD_Y - 162, 40, 36); fs(c, S['hair']); rrect(c, -30, HEAD_Y - 142, 60, 13, 6); fs(c, S['cloth'], 3)
    c.restore()

# ---------- sets ----------
def dream(c, t, flash=0):
    c.rectangle(-900, -600, 2900, 3000); lin(c, 0, 0, 0, 1500, [(0, '#0C1526', 1), (.6, '#24405A', 1), (1, '#3B5A6B', 1)]); c.fill()
    glow(c, 860, 420, 420, '#B8D4E8', .35)
    ell(c, 860, 420, 74, 74); c.set_source_rgba(*rgb('#D5E4EC', .75)); c.fill()
    for i in range(9):    # drifting cloud bank
        x = -500 + i * 260 + (t * 22) % 260; ell(c, x, 250 + RND[i, 0] * 160, 230, 74); c.set_source_rgba(*rgb('#101C2E', .8)); c.fill()
    for depth, col, off in ((0, '#1D3345', 0), (1, '#122231', 130)):   # bare trees
        for i in range(8):
            x = -420 + i * 270 + off; h = 640 + RND[i + 20 * depth, 1] * 340; b = 1420 + depth * 30; sw = math.sin(t * 1.1 + i) * 8; c.set_source_rgba(*rgb(col)); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.set_line_width(30 + depth * 12); c.move_to(x, b); c.curve_to(x - 14, b - h * .4, x + 18, b - h * .7, x + sw, b - h); c.stroke()
            for k in range(5):
                y = b - h * (.42 + k * .12); sd = 1 if (k + i) % 2 else -1; c.set_line_width(13 - k * 1.6); c.move_to(x, y); c.curve_to(x + sd * 50, y - 30, x + sd * 84, y - 60, x + sd * (118 - k * 10) + sw, y - 128 + k * 10); c.stroke()
    c.rectangle(-900, 1400, 2900, 1200); lin(c, 0, 1400, 0, 2000, [(0, '#2C3B3C', 1), (1, '#121A1E', 1)]); c.fill()
    for i in range(7):
        x, y = -300 + i * 260, 1500 + RND[i + 50, 0] * 330; ell(c, x, y, 110, 17); c.set_source_rgba(*rgb('#6E93A6', .35)); c.fill()
        u = (t * 1.5 + RND[i, 2]) % 1; ell(c, x, y, 80 * u, 12 * u); c.set_source_rgba(1, 1, 1, .5 * (1 - u)); c.set_line_width(2.5); c.stroke()
    if flash > 0: c.rectangle(-900, -600, 2900, 3000); c.set_source_rgba(.85, .93, 1, .55 * flash); c.fill()
def rain(c, t):     # screen space
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(150):
        a, b, d = RND[i]; L = 46 + 50 * d; y = (b * 2100 + t * (1500 + 900 * d)) % 2100 - 100; x = (a * 1300 - y * .16) % 1300 - 100
        c.move_to(x, y); c.line_to(x - L * .16, y + L); c.set_source_rgba(.8, .9, 1, .2 + .3 * d); c.set_line_width(2 + 2 * d); c.stroke()
def palace(c, t, dim=0):
    c.rectangle(-900, -600, 2900, 2200); lin(c, 0, 100, 0, 1400, [(0, '#7A2B22', 1), (.55, '#C96A2C', 1), (1, '#EDB355', 1)]); c.fill()
    for i in range(-3, 5):     # deep arches with morning sky
        x = 540 + i * 380
        for m, col in ((26, '#F4CB62'), (12, '#A5461F')):
            c.move_to(x - 120 - m, 1390); c.line_to(x - 120 - m, 690); c.curve_to(x - 110 - m, 560, x - 50, 540 - m, x, 440 - m * 1.6); c.curve_to(x + 50, 540 - m, x + 110 + m, 560, x + 120 + m, 690); c.line_to(x + 120 + m, 1390); c.close_path(); c.set_source_rgba(*rgb(col)); c.fill()
        c.move_to(x - 120, 1390); c.line_to(x - 120, 690); c.curve_to(x - 110, 560, x - 50, 540, x, 440); c.curve_to(x + 50, 540, x + 110, 560, x + 120, 690); c.line_to(x + 120, 1390); c.close_path()
        lin(c, 0, 440, 0, 1390, [(0, '#7FB6DA', 1), (.6, '#FCE2B0', 1), (1, '#F7B26A', 1)]); c.fill()
        ell(c, x - 40, 1300, 74, 62); c.set_source_rgba(*rgb('#D98A54', .7)); c.fill(); c.rectangle(x + 24, 1130, 40, 260); c.fill(); ell(c, x + 44, 1130, 26, 28); c.fill()
        # hanging lamp between arches
        lx = x + 190; sw = math.sin(t * 1.3 + i) * 5
        c.move_to(lx, 200); c.line_to(lx + sw, 560); c.set_source_rgba(*rgb('#7A4A14')); c.set_line_width(4); c.stroke(); glow(c, lx + sw, 590, 130, '#FFD878', .6)
        ell(c, lx + sw, 590, 30, 18); fs(c, '#F2C23C', 4)
        c.rectangle(lx - 34, 700, 68, 700); lin(c, lx - 34, 0, lx + 34, 0, [(0, '#C8861F', 1), (.4, '#FBE08A', 1), (1, '#B06F18', 1)]); c.fill_preserve(); c.set_source_rgba(*rgb('#7A4214')); c.set_line_width(4); c.stroke()
        for yy in (690, 1356): rrect(c, lx - 50, yy, 100, 34, 8); fs(c, '#F2C23C', 4)
    c.rectangle(-900, 180, 2900, 60); c.set_source_rgba(*rgb('#F2C23C')); c.fill()
    for i in range(48): ell(c, -880 + i * 60, 240, 30, 40); fs(c, '#B3243C' if i % 2 else '#D8492E', 3)
    c.rectangle(-900, 1390, 2900, 1200); lin(c, 0, 1390, 0, 2000, [(0, '#D98B45', 1), (1, '#8A3E22', 1)]); c.fill()
    c.set_source_rgba(*rgb('#F6CE84', .5)); c.set_line_width(3)
    for k in range(-14, 15): c.move_to(540 + k * 70, 1390); c.line_to(540 + k * 280, 2300); c.stroke()
    for y in (1450, 1560, 1720, 1930): c.move_to(-900, y); c.line_to(2000, y); c.stroke()
    c.rectangle(-900, 1384, 2900, 12); c.set_source_rgba(*rgb('#F2C23C')); c.fill()
    if dim: c.rectangle(-900, -600, 2900, 3000); c.set_source_rgba(.07, .02, .08, dim); c.fill()
def bed(c, x):
    rrect(c, x - 270, 1150, 540, 250, 60); fs(c, '#F2C23C', 6); rrect(c, x - 236, 1184, 472, 200, 44); fs(c, '#B3243C', 5)
    for k in range(3): ell(c, x - 140 + k * 140, 1262, 20, 24); fs(c, '#F2C23C', 4)
    rrect(c, x - 330, 1440, 660, 116, 26); fs(c, '#D9A02E', 6)
    for sd in (-1, 1): rrect(c, x + sd * 290 - 22, 1540, 44, 60, 10); fs(c, '#C08420', 5)
    rrect(c, x - 312, 1392, 624, 76, 34); fs(c, '#FFF3DC', 5)
def blanket(c, x):
    spath(c, [(x - 290, 1424), (x - 150, 1396), (x, 1388), (x + 150, 1396), (x + 290, 1424), (x + 306, 1520), (x + 150, 1540), (x, 1530), (x - 150, 1542), (x - 306, 1520)]); fs(c, '#6E2A78', 6)
    for k in range(7): ell(c, x - 240 + k * 80, 1470 + (k % 2) * 20, 9, 9); c.set_source_rgba(*rgb('#F2C23C')); c.fill()
def void(c, t, warm=0):    # screen space
    c.rectangle(0, 0, W, H); lin(c, 0, 0, 0, H, [(0, '#0B0720', 1), (.5, '#23114A', 1), (1, '#0B0720', 1)]); c.fill()
    for i in range(130): a, b, d = RND[i]; ell(c, a * W, (b * H - t * 14 * d) % H, 1 + 2.4 * d, 1 + 2.4 * d); c.set_source_rgba(1, .95, .85, .35 + .5 * abs(math.sin(t * 1.5 + i))); c.fill()
    if warm: glow(c, 540, 1010, 1000, '#F6B443', .55 * warm)
def seer(c, x, y, s, k, t):      # the witness: a seated figure made of light
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(24):
        a = i * math.pi / 12 + t * .12; r = 330 + 50 * math.sin(t * 2 + i * 2); c.move_to(math.cos(a) * 170, -120 + math.sin(a) * 170); c.line_to(math.cos(a) * r, -120 + math.sin(a) * r); c.set_source_rgba(1, .86, .45, .4 * k); c.set_line_width(7 if i % 2 else 3); c.stroke()
    glow(c, 0, -120, 420, '#FFDC7A', .95 * k)
    c.push_group()
    ell(c, 0, -216, 60, 66); c.set_source_rgba(1, .98, .88, 1); c.fill()
    spath(c, [(-26, -160), (26, -160), (84, -122), (92, -40), (60, 6), (-60, 6), (-92, -40), (-84, -122)]); c.fill()
    spath(c, [(-150, 34), (-96, -8), (0, 6), (96, -8), (150, 34), (90, 60), (0, 48), (-90, 60)]); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(k); c.restore()
def orb(c, x, y, r, kind, t, gone, e, a=1):
    """a dream-bubble holding one of the two Janaks; gone 0..1 drains and cracks it"""
    if a <= 0: return
    c.push_group(); c.save(); ell(c, x, y, r, r); c.clip(); c.save(); c.translate(x, y + r * .93); s = r / 285
    c.save(); c.scale(s * .9, s * .9); c.translate(-540, -FLOOR); (dream if kind == 'b' else palace)(c, t); c.restore()
    c.scale(s, s); janak(c, t, e, dict(shiver=.4 if kind == 'b' else 0), beggar=kind == 'b'); c.restore()
    if gone: c.rectangle(x - r, y - r, 2 * r, 2 * r); c.set_source_rgba(.07, .04, .14, .74 * gone); c.fill()
    c.restore(); ell(c, x, y, r, r); c.set_source_rgba(*rgb('#9CC9E8' if kind == 'b' else '#F2C23C', 1 - .5 * gone)); c.set_line_width(9); c.stroke()
    if gone:
        c.set_source_rgba(1, .3, .32, gone); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND); q = r * .42 * gone
        for sd in (-1, 1): c.move_to(x - q, y - sd * q); c.line_to(x + q, y + sd * q); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a)
def kite(c, x, y, s, t, d=1, roti=False):
    c.save(); c.translate(x, y); c.scale(s * d, s); fl = math.sin(t * 17)
    for sd in (-1, 1):
        c.move_to(sd * 12, -6); c.curve_to(sd * 90, -70 * fl - 40, sd * 190, -110 * fl - 10, sd * 250, -60 * fl + 24); c.curve_to(sd * 180, -40 * fl + 34, sd * 100, 34, sd * 12, 28); c.close_path(); fs(c, '#6B4426', 5)
    c.move_to(70, 4); c.line_to(140, -20); c.line_to(128, 12); c.line_to(142, 40); c.close_path(); fs(c, '#5A371E', 4)
    ell(c, 0, 8, 84, 33); fs(c, '#7E5230', 5); ell(c, -84, -8, 32, 28); fs(c, '#A87446', 5)
    c.move_to(-110, -12); c.curve_to(-140, -10, -146, 4, -138, 18); c.curve_to(-128, 6, -118, 6, -108, 6); c.close_path(); fs(c, '#F0B62E', 4); ell(c, -92, -14, 6, 7); c.set_source_rgba(*rgb('#1A0E08')); c.fill()
    c.move_to(-112, -28); c.line_to(-82, -24); c.set_source_rgba(*rgb('#1A0E08')); c.set_line_width(5); c.stroke()
    if roti: ell(c, -14, 62, 42, 32); fs(c, '#D9A860', 4)
    c.restore()
def fallen_crown(c, x, y, r):
    c.save(); c.translate(x, y); c.rotate(r); c.move_to(-66, 26); c.line_to(-76, -36); c.line_to(-36, -8); c.line_to(0, -58); c.line_to(36, -8); c.line_to(76, -36); c.line_to(66, 26); c.close_path(); fs(c, J['gold'], 5); ell(c, 0, 4, 10, 11); fs(c, '#D2343E', 3); c.restore()
