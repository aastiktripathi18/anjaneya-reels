# ---------- week 5-11 Jan (lesser-known stories): creatures, cast, sets ----------
def eyes_(c, e, ey, dx, r=1.0, col='#2A1610'):
    es = e.get('eyes'); lx, ly = e.get('look', (0, 0))
    for sd in (-1, 1):
        x_, y_ = sd * dx, ey
        if es in ('closed', 'happy'): u = -20 if es == 'happy' else 13; c.move_to(x_ - 20 * r, y_); c.curve_to(x_ - 8 * r, y_ + u * r, x_ + 8 * r, y_ + u * r, x_ + 20 * r, y_); c.set_source_rgba(*rgb(INK)); c.set_line_width(7 * r); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        else:
            ell(c, x_ + lx * 4 * r, y_ + ly * 4 * r, 21 * r, (28 if es != 'half' else 17) * r); c.set_source_rgba(*rgb(col)); c.fill(); ell(c, x_ + lx * 4 * r - 6 * r, y_ + ly * 4 * r - 10 * r, 8 * r, 9 * r); c.set_source_rgba(1, 1, 1, 1); c.fill()
        b = e.get('brow', 0)
        if abs(b) > .4: line(c, [(x_ - sd * 22 * r, y_ - (42 + 8 * (b > 0) - 2 * (b < 0)) * r + (10 if b > 0 else 8) * r * (1 if b > 0 else -1) * -1 * 0), (x_ + sd * 24 * r, y_ - (42 + (14 if b > 0 else -14)) * r)] if b > 0 else [(x_ - sd * 24 * r, y_ - 52 * r), (x_ + sd * 22 * r, y_ - 38 * r)], INK, 6 * r)
        if e.get('tears'): ell(c, x_ + sd * 10 * r, y_ + 38 * r, 7 * r, 11 * r); c.set_source_rgba(*rgb('#BFE6FF', .95)); c.fill()
def tota(c, t, e, pose=None):
    """chibi parrot, front view; pose: wing 0..1 (spread), dry 0..1 (withered)"""
    p = dict(wing=0, dry=0); p.update(pose or {}); d = p['dry']; mix = lambda a, b: '#%02X%02X%02X' % tuple(int(lerp(int(a[i:i + 2], 16), int(b[i:i + 2], 16), d)) for i in (1, 3, 5))
    G1, G2, G3 = mix('#5EC24A', '#A9B07A'), mix('#3C9A34', '#87905E'), mix('#B8E88A', '#D2D2A8'); c.save(); c.translate(0, math.sin(t * 2.6) * 3)
    [(spath(c, [(dx - 13, -40), (dx + 13, -40), (dx + 9, 78 - abs(dx)), (dx - 9, 78 - abs(dx))]), fs(c, cc, 4)) for dx, cc in ((-18, G2), (18, G2), (0, mix('#3A8EC8', '#7E8E8A')))]
    spath(c, [(0, -210), (74, -176), (92, -100), (64, -34), (0, -14), (-64, -34), (-92, -100), (-74, -176)]); fs(c, G1, 5.5); ell(c, 0, -92, 48, 62); c.set_source_rgba(*rgb(G3)); c.fill()
    fl = p['wing'] * (.9 + .35 * math.sin(t * 16))
    for sd in (-1, 1): c.save(); c.translate(sd * 74, -156); c.rotate(-sd * fl * 1.5); spath(c, [(0, -14), (sd * 40, 14), (sd * 44, 84), (sd * 16, 128), (sd * -10, 70)]); fs(c, G2, 5); line(c, [(sd * 24, 40), (sd * 24, 92)], G1, 5); c.restore()
    [line(c, [(sd * 24 + k, -18), (sd * 24 + k * 1.7, 6)], '#E89A3A', 7) for sd in (-1, 1) for k in (-7, 0, 7)]
    c.rotate(e.get('tilt', 0)); y = -262; ell(c, 0, y, 112, 100); fs(c, G1, 5.5); spath(c, [(-14, y - 92), (-30, y - 140), (2, y - 118), (22, y - 146), (22, y - 92)]); fs(c, G2, 5)
    c.move_to(-86, y + 62); c.curve_to(-50, y + 104, 50, y + 104, 86, y + 62); c.set_source_rgba(*rgb(mix('#E0405A', '#A8705E'))); c.set_line_width(15); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    [(ell(c, sd * 50, y - 6, 34, 40), c.set_source_rgba(1, 1, 1, .92), c.fill()) for sd in (-1, 1)]; eyes_(c, e, y - 4, 50, .92); [(ell(c, sd * 78, y + 34, 15, 9), c.set_source_rgba(*rgb('#F08A7A', .5 * (1 - d))), c.fill()) for sd in (-1, 1)]
    op = 12 * (e.get('talk', 0) > .1) * (.5 + .5 * math.sin(t * 20)) + (9 if e.get('mouth') == 'o' else 0); spath(c, [(-15, y + 42), (15, y + 42), (4, y + 70 + op), (-6, y + 68 + op)]); fs(c, '#8A2A2A', 4)
    spath(c, [(0, y + 6), (30, y + 22), (26, y + 46), (4, y + 72), (-8, y + 62), (-26, y + 46), (-30, y + 22)]); fs(c, mix('#E8432E', '#B8604A'), 5); c.restore()
def chid(c, x, y, s, t, col='#6AA8D8', rot=0):   # small flying bird
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); f_ = math.sin(t * 20 + x * .05); spath(c, [(-10, 0), (-40, -60 * f_ - 6), (14, -8)]); fs(c, tone(col, .8), 4); ell(c, 0, 0, 34, 22); fs(c, col, 4.5); spath(c, [(-30, -4), (-60, -14), (-58, 10)]); fs(c, tone(col, .8), 4); ell(c, 26, -14, 18, 17); fs(c, col, 4); spath(c, [(42, -18), (58, -12), (42, -7)]); fs(c, '#F2A83A', 3); ell(c, 31, -17, 4, 5); c.set_source_rgba(*rgb(INK)); c.fill(); c.restore()
LEAF = [(a, b, d) for a, b, d in RND[:70]]
def ped(c, x, y, s=1, g=1.0, t=0, fruit=1, fall=0):
    """tree: g=1 lush .. 0 dead"""
    mix = lambda a, b, u: '#%02X%02X%02X' % tuple(int(lerp(int(a[i:i + 2], 16), int(b[i:i + 2], 16), u)) for i in (1, 3, 5)); tk = mix('#8A7466', '#8A5430', g); c.save(); c.translate(x, y); c.scale(s, s)
    ell(c, 0, 6, 190, 20); c.set_source_rgba(0, 0, 0, .22); c.fill(); BR = [((0, -300), (-150, -470), 34), ((0, -330), (160, -500), 34), ((0, -360), (-40, -590), 30), ((-90, -400), (-240, -430), 20), ((100, -432), (252, -440), 20), ((-150, -470), (-190, -580), 16), ((160, -500), (190, -610), 16), ((-40, -590), (40, -680), 14), ((-40, -590), (-110, -690), 13)]
    [line(c, [a, b], INK, w_ + 11) for a, b, w_ in BR]; spath(c, [(-62, 4), (-46, -160), (-40, -390), (40, -390), (46, -160), (66, 4), (20, -12), (-20, -12)]); fs(c, tk, 6); [line(c, [a, b], tk, w_) for a, b, w_ in BR]; [line(c, [(dx, -40 - i * 60), (dx + 8, -84 - i * 60)], tone(tk, .78), 5) for i, dx in enumerate((-20, 18, -12, 14))]
    ell(c, 0, -236, 30, 38); fs(c, '#3A2218', 5)
    if g > .02:
        bl_ = [(-150, -470, 120), (150, -490, 124), (0, -600, 140), (-230, -440, 84), (240, -450, 86), (-110, -640, 104), (120, -640, 104), (0, -480, 116)]; sw = 4 * math.sin(t * 1.4); sc = clamp(g * 1.15)
        for k, (a, b, r_) in enumerate(bl_): ell(c, a + sw, b, r_ * sc, r_ * .84 * sc); fs(c, mix('#C89A3E', '#4E9A44', g), 6)
        for k, (a, b, r_) in enumerate(bl_): ell(c, a + sw, b - 4, r_ * .93 * sc, r_ * .77 * sc); c.set_source_rgba(*rgb(mix('#D8AE52', '#62B054', g))); c.fill()
        for k, (a, b, r_) in enumerate(bl_): ell(c, a - r_ * .25 + sw, b - r_ * .3, r_ * .42 * sc, r_ * .3 * sc); c.set_source_rgba(*rgb(mix('#E8C878', '#8CD070', g), .8)); c.fill()
        if fruit and g > .75: [(ell(c, a + sw, b, 19, 21), fs(c, '#E8502E', 4)) for a, b in ((-180, -420), (-60, -530), (90, -470), (190, -520), (30, -640), (-130, -600))]
    if fall: [(c.save(), c.translate(-260 + 520 * a + 30 * math.sin(t * 2 + i), -560 + ((b + t * .22 * (1 + d)) % 1) * 560), c.rotate(t * 2 + i), ell(c, 0, 0, 15, 8), fs(c, '#C8923A' if i % 2 else '#A87A34', 3), c.restore()) for i, (a, b, d) in enumerate(LEAF[:18])]
    c.restore()
def hans(c, t, e, pose=None):
    """swan, side view facing right; pose fly=1, flip via negative scale"""
    p = dict(fly=1); p.update(pose or {}); c.save(); c.translate(0, 10 * math.sin(t * 3)); W1, W2 = '#FFFFFF', '#D8E2F0'; f_ = math.sin(t * 5) if p['fly'] else 0
    if p['fly']: c.save(); c.translate(-10, -120); c.rotate(-.25 - .5 * f_); spath(c, [(20, 10), (-20, -150), (-90, -210), (-110, -120), (-70, -10)]); fs(c, W2, 5.5); c.restore()
    spath(c, [(-150, -110), (-190, -150), (-120, -156), (0, -170), (100, -130), (96, -70), (20, -34), (-90, -44)]); fs(c, W1, 6)
    [line(c, [(60, -110), (130, -160), (116, -240), (130, -300)], col, w_) for col, w_ in ((INK, 60), (W1, 48))]
    if p['fly']: c.save(); c.translate(0, -120); c.rotate(-.15 - .6 * f_); spath(c, [(40, 10), (10, -160), (-60, -240), (-100, -140), (-70, 6)]); fs(c, W1, 6); [line(c, [(-10 - i * 24, -40), (-20 - i * 26, -120 - 8 * i)], W2, 5) for i in range(3)]; c.restore()
    else: spath(c, [(50, -130), (-40, -160), (-130, -130), (-100, -70), (0, -66)]); fs(c, W2, 5)
    c.translate(134, -330); c.rotate(e.get('tilt', 0)); ell(c, 0, 0, 62, 56); fs(c, W1, 6); op = 9 * (e.get('talk', 0) > .1) * (.5 + .5 * math.sin(t * 20)); spath(c, [(48, 10 + op), (96, 16 + op), (50, 28 + op)]); fs(c, '#D8742A', 4); spath(c, [(46, -14), (112, 8), (48, 18)]); fs(c, '#F2963A', 5); es = e.get('eyes'); ex_, ey_ = 16, -6
    if es in ('closed', 'happy'): c.move_to(ex_ - 14, ey_); c.curve_to(ex_ - 5, ey_ - 15, ex_ + 5, ey_ - 15, ex_ + 14, ey_); c.set_source_rgba(*rgb(INK)); c.set_line_width(6); c.stroke()
    else: ell(c, ex_, ey_, 14, 18 if es != 'half' else 11); c.set_source_rgba(*rgb('#2A1610')); c.fill(); ell(c, ex_ - 4, ey_ - 7, 5, 6); c.set_source_rgba(1, 1, 1, 1); c.fill()
    if e.get('brow', 0) > .4: line(c, [(ex_ - 18, ey_ - 34), (ex_ + 18, ey_ - 24)], INK, 5)
    ell(c, 2, 22, 13, 8); c.set_source_rgba(*rgb('#F0908A', .55)); c.fill(); c.restore()
def nevla(c, t, e, pose=None):
    """chibi mongoose, sitting; right half gold (pose gold 0/1)"""
    p = dict(gold=1, lie=0); p.update(pose or {}); B1, B2, CR = '#A8784A', '#7E5632', '#EBD2A8'; g1, g2, g3 = '#F2C23C', '#C98E1E', '#FFF0B0'; bob = 8 * abs(math.sin(t * 9)) if e.get('mouth') == 'grin' and e.get('eyes') == 'happy' else 0
    ell(c, 0, 4, 120, 14); c.set_source_rgba(0, 0, 0, .25); c.fill(); c.save(); c.translate(0, -bob + math.sin(t * 2.4) * 2)
    if p['gold']: glow(c, 70, -190, 260, '#FFE08A', .6)
    def body(a, b, cr):
        c.save(); c.translate(80, -40); c.rotate(.12 * math.sin(t * 4)); spath(c, [(-20, 20), (70, 10), (140, -60), (150, -150), (120, -160), (96, -80), (30, -40)]); fs(c, a, 5.5); c.restore()
        spath(c, [(-60, -180), (60, -180), (92, -90), (88, -10), (0, 2), (-88, -10), (-92, -90)]); fs(c, a, 5.5); ell(c, 0, -80, 48, 68); c.set_source_rgba(*rgb(cr)); c.fill(); [(ell(c, sd * 44, -6, 32, 15), fs(c, a, 5)) for sd in (-1, 1)]; [(line(c, [(sd * 66, -146), (sd * 34, -100)], INK, 34), line(c, [(sd * 66, -146), (sd * 34, -100)], a, 24)) for sd in (-1, 1)]
        c.save(); c.rotate(e.get('tilt', 0)); y = -262; [(ell(c, sd * 92, y - 62, 32, 32), fs(c, a, 5.5), ell(c, sd * 92, y - 60, 16, 17), c.set_source_rgba(*rgb(b)), c.fill()) for sd in (-1, 1)]; spath(c, [(0, y - 100), (86, y - 74), (116, y), (80, y + 66), (0, y + 92), (-80, y + 66), (-116, y), (-86, y - 74)]); fs(c, a, 5.5); spath(c, [(0, y + 4), (46, y + 26), (44, y + 70), (0, y + 86), (-44, y + 70), (-46, y + 26)]); c.set_source_rgba(*rgb(cr)); c.fill(); c.restore()
    body(B1, B2, CR)
    if p['gold']: c.save(); c.rectangle(0, -700, 400, 900); c.clip(); body(g1, g2, g3); [(ell(c, 40 + 100 * a, -330 + 300 * b, 3 + 6 * d * abs(math.sin(t * 3 + i)), 3 + 6 * d * abs(math.sin(t * 3 + i))), c.set_source_rgba(1, 1, .93, .95), c.fill()) for i, (a, b, d) in enumerate(RND[40:46])]; c.restore()
    c.rotate(e.get('tilt', 0)); y = -262; eyes_(c, e, y - 10, 52, 1.0); ell(c, 0, y + 28, 15, 11); fs(c, '#3A2018', 3); m_ = e.get('mouth'); [(ell(c, sd * 82, y + 26, 15, 9), c.set_source_rgba(*rgb('#F08A7A', .5)), c.fill()) for sd in (-1, 1)]
    if m_ in ('grin', 'o') or e.get('talk', 0) > .1: h_ = 26 + (10 * math.sin(t * 20) if m_ == 'talk' else 0); spath(c, [(-26, y + 44), (26, y + 44), (20, y + 44 + h_), (0, y + 52 + h_), (-20, y + 44 + h_)]); fs(c, '#8A2A2A', 4); FS(c, -9, y + 44, 18, 8, 2, '#FFFFFF', 2)
    else: [(c.move_to(0, y + 40), c.curve_to(sd * 4, y + 56, sd * 20, y + 56, sd * 26, y + 46), c.set_source_rgba(*rgb(INK)), c.set_line_width(5), c.stroke()) for sd in (-1, 1)]
    c.restore()
def bagula(c, x, y, s=1, t=0, burnt=0, rot=0):
    """crane, side"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); a, b = ('#FFFFFF', '#D4DEEA') if not burnt else ('#4A4148', '#2E282E'); [line(c, [(dx, -60), (dx + 6, 20), (dx + 20, 22)], '#E89A3A' if not burnt else '#2E282E', 7) for dx in (-14, 14)]; spath(c, [(-120, -90), (-50, -150), (50, -140), (70, -90), (20, -54), (-60, -58)]); fs(c, a, 5.5); spath(c, [(-130, -80), (-60, -126), (20, -112), (-10, -76), (-70, -70)]); fs(c, b, 5); [line(c, [(44, -120), (84, -170), (62, -230), (80, -280)], col, w_) for col, w_ in ((INK, 38), (a, 27))]; ell(c, 84, -296, 34, 30); fs(c, a, 5); spath(c, [(112, -306), (186, -290), (112, -284)]); fs(c, '#F2963A' if not burnt else '#2E282E', 4)
    if burnt: [line(c, [(84 + sd * 12 - 7, -310), (84 + sd * 12 + 7, -296)], '#F4F0E8', 4) or line(c, [(84 + sd * 12 + 7, -310), (84 + sd * 12 - 7, -296)], '#F4F0E8', 4) for sd in (0, 1)]
    else: ell(c, 92, -302, 7, 9); c.set_source_rgba(*rgb(INK)); c.fill()
    c.restore()
def saanp(c, x, y, s, t, up=1):
    c.save(); c.translate(x, y); c.scale(s, s); P_ = [(-160 + i * 20, -14 + 14 * math.sin(i * .9 + t * 5)) for i in range(12)]; [line(c, P_ + [(80, -30 - 60 * up), (70, -80 - 70 * up)], col, w_) for col, w_ in ((INK, 44), ('#5A8A4A', 32))]; ell(c, 78, -92 - 74 * up, 40, 32); fs(c, '#5A8A4A', 5); [(ell(c, 78 + d_, -98 - 74 * up, 7, 9), c.set_source_rgba(*rgb('#FFE24A')), c.fill(), ell(c, 78 + d_, -98 - 74 * up, 3, 8), c.set_source_rgba(*rgb(INK)), c.fill()) for d_ in (-14, 16)]; line(c, [(78, -66 - 74 * up), (78, -44 - 74 * up + 6 * math.sin(t * 14))], '#D2243E', 5); c.restore()
def vimaan(c, x, y, s=1, t=0):
    c.save(); c.translate(x, y + 10 * math.sin(t * 2)); c.scale(s, s); glow(c, 0, -170, 520, '#FFE9A0', .8); [line(c, [(sd * 130, -150), (sd * 130, -420)], '#C98E1E', 16) for sd in (-1, 1)]; spath(c, [(-200, -400), (-120, -500), (0, -570), (120, -500), (200, -400), (0, -430)]); fs(c, '#D2343E', 7); ell(c, 0, -580, 22, 26); fs(c, '#F2C23C', 5); [(ell(c, -170 + i * 48.5, -404 - 12 * math.sin(i * .45), 16, 16), fs(c, '#F2C23C', 4)) for i in range(8)]
    spath(c, [(-280, -190), (-220, -170), (220, -170), (280, -190), (220, -40), (0, -8), (-220, -40)]); fs(c, '#F2C23C', 8); [(ell(c, -150 + i * 75, -100, 21, 24), fs(c, ('#D2343E', '#2E8ACB', '#3AA05A')[i % 3], 4)) for i in range(5)]; line(c, [(-250, -168), (250, -168)], '#C98E1E', 12); c.restore()
def bailgaadi(c, x, y, s=1): c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 4, 380, 20); c.set_source_rgba(0, 0, 0, .25); c.fill(); line(c, [(200, -210), (470, -120)], INK, 32); line(c, [(200, -210), (470, -120)], '#8A5430', 20); FS(c, -330, -250, 600, 56, 10, '#A8683A', 7); [(FS(c, -320 + i * 116, -360, 22, 124, 5, '#8A5430', 5)) for i in range(6)]; FS(c, -334, -376, 610, 26, 8, '#A8683A', 6); [(wheel(c, wx, -112, 1.15, .3)) for wx in (-210, 160)]; c.restore()
def laptop(c, x, y, s=1, crack=1, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); FS(c, -130, -170, 260, 170, 12, '#3A3E4C', 7); FS(c, -114, -154, 228, 138, 5, '#8AC8F0' if not crack else '#5A7A92', 3); (([line(c, [(10, -90), q_], '#FFFFFF', 4) for q_ in ((-70, -140), (90, -130), (70, -30), (-50, -34), (-96, -80), (20, -150))]) if crack else None); spath(c, [(-130, 0), (130, 0), (168, 36), (-168, 36)]); fs(c, '#B8C0CC', 6); c.restore()
def lifafa(c, x, y, s=1, rot=0, col='#D2243E', tx=''): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); FS(c, -110, -64, 220, 128, 8, col, 6); spath(c, [(-110, -60), (0, 14), (110, -60)]); c.set_source_rgba(*rgb(tone(col, .8))); c.fill(); ell(c, 0, 2, 20, 20); fs(c, '#F2C23C', 4); (txt(c, tx, 0, 52, 44, '#FFF3C0') if tx else None); c.restore()
def note101(c, x, y, s=1, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); FS(c, -110, -54, 220, 108, 6, '#C8B0D8', 5); ell(c, 50, 0, 28, 32); c.set_source_rgba(*rgb('#A088B8')); c.fill(); txt(c, '100', -46, 18, 52, '#4A3A6A'); c.restore(); ell(c, x + 118 * s, y + 30 * s, 34 * s, 34 * s); fs(c, '#D8DEE6', 5); txt(c, '1', x + 118 * s, y + 46 * s, 44 * s, '#5A6270')
def calen(c, x, y, s=1, mark=0): c.save(); c.translate(x, y); c.scale(s, s); FS(c, -170, -190, 340, 400, 12, '#FFFDF4', 7); FS(c, -170, -190, 340, 80, 12, '#D2343E', 6); [(FS(c, -140 + i * 60, -86 + j * 62, 44, 44, 5, '#EDE4D0', 2)) for i in range(5) for j in range(4)]; (([(ell(c, 62, -2 + 62, 40, 38), c.set_source_rgba(*rgb('#D2243E')), c.set_line_width(9), c.stroke()), heart(c, 62, 66, .42)]) if mark > .5 else None); c.restore()
def gilaas(c, x, y, s=1): c.save(); c.translate(x, y); c.scale(s, s); spath_ = [(-30, -50), (30, -50), (24, 50), (-24, 50)]; c.move_to(*spath_[0]); [c.line_to(*q_) for q_ in spath_[1:]]; c.close_path(); fs(c, '#D8EEF8', 5); c.move_to(-27, -22); c.line_to(27, -22); c.line_to(22, 44); c.line_to(-22, 44); c.close_path(); c.set_source_rgba(*rgb('#7AC0E8', .85)); c.fill(); c.restore()
def genda(c, x0, x1, y, t, sag=70, n=16): [(ell(c, lerp(x0, x1, i / (n - 1)), y + sag * math.sin(math.pi * i / (n - 1)) + 2 * math.sin(t * 2 + i), 21, 19), fs(c, '#F2932E' if i % 2 else '#F6C23A', 4)) for i in range(n)]
def shaadi(c, t):
    c.rectangle(-900, -600, 2900, 2100); lin(c, 0, 200, 0, 1420, [(0, '#8A2440', 1), (1, '#D8643A', 1)]); c.fill(); [(c.rectangle(-900 + i * 180, -600, 90, 2020), c.set_source_rgba(1, .85, .5, .1), c.fill()) for i in range(17)]; genda(c, -120, 540, 610, t); genda(c, 540, 1200, 610, t); [genda(c, x, x + .1, 640, t, 0, 2) for x in ()]
    [(line(c, [(x, 600), (x, 1000)], '#C98E1E', 3), [(ell(c, x + 3 * math.sin(t * 2 + j), 640 + j * 40, 17, 16), fs(c, '#F2932E' if j % 2 else '#F6C23A', 3.5)) for j in range(9 - 2 * (i % 2))]) for i, x in enumerate((40, 150, 930, 1040))]; [glow(c, 80 + i * 130, 700 + 30 * (i % 2), 60, '#FFE9A0', .35 + .25 * math.sin(t * 3 + i)) for i in range(8)]
    c.rectangle(-900, 1420, 2900, 1300); lin(c, 0, 1420, 0, 2050, [(0, '#A8323E', 1), (1, '#5A1626', 1)]); c.fill(); c.rectangle(-900, 1414, 2900, 14); c.set_source_rgba(*rgb('#F2C23C')); c.fill()
def yagya(c, t):
    palace(c, t); [(FS(c, 540 - w_ / 2, 1600 - 44 * i, w_, 50, 6, '#B8643A' if i % 2 else '#A04E2A', 6)) for i, w_ in enumerate((420, 340, 260))]; flames(c, t, 440, 640, 1492, 230, 7); glow(c, 540, 1420, 460, '#FFB04A', .55)
def gate(c, t, dusk=1):
    street(c, t, 0, dusk); FS(c, 60, 860, 70, 620, 8, '#C8A078', 7); FS(c, 950, 860, 70, 620, 8, '#C8A078', 7); [FS(c, x - 12, 830, 94, 40, 8, '#8A5A3A', 6) for x in (60, 950)]; [line(c, [(x, 960), (x, 1470)], '#2E3446', 12) for x in range(160, 940, 54)]; [line(c, [(130, y_), (950, y_)], '#2E3446', 16) for y_ in (980, 1230, 1450)]; [(ell(c, 95 + sd * 890, 800, 30, 34), fs(c, '#FFF0B0', 5), glow(c, 95 + sd * 890, 800, 190, '#FFE08A', .6)) for sd in (0, 1)]
def aangan(c, t, g=0., dusk=0): gaon(c, t, dusk); ped(c, 300, 1500, 1.0, g, t, 0)
BG.update(shaadi=shaadi, yagya=yagya, gate=gate, gated=lambda c, t: gate(c, t, 0), aangan=lambda c, t: aangan(c, t), aangand=lambda c, t: aangan(c, t, 0, 1))
def jogi(col, cs, hair, L, sk, bun=46, red=0):
    def f(c, t, e, pose=None): hero(c, t, e, pose, col, cs, False, hair, sk); (beard_(c, t, e, tone(hair, 1.12), L) if L else None); inhead(c, t, e); ell(c, 0, HEAD_Y - 152, bun, bun * .78); fs(c, hair, 5); [(ell(c, -40 + i * 20, HEAD_Y - 128 + abs(i - 2) * 3, 8, 8), fs(c, '#6E3A1E', 2.5)) for i in range(5)]; c.restore()
    return f
kaushik = jogi('#E8752E', '#B85018', '#3A2820', .35, SK1); mudgal = jogi('#EAD8A8', '#BCA878', '#D8D2CA', .75, SK3, 36); mandav = jogi('#C8542E', '#963818', '#8C847C', .8, SK1, 50); ruru = jogi('#F6E2A8', '#C8B070', '#241A16', 0, SK3, 38); raikva_ = jogi('#8A7A5A', '#665840', '#4A3A30', .6, SK2, 30)
def raikva(c, t, e, pose=None): raikva_(c, t, e, pose); inhead(c, t, e); [line(c, [(sd * (70 + i * 16), HEAD_Y - 96 + i * 18), (sd * (104 + i * 16), HEAD_Y - 122 + i * 22)], '#4A3A30', 11) for sd in (-1, 1) for i in range(3)]; c.restore()
def yam(c, t, e, pose=None):
    glow(c, 0, HEAD_Y + 60, 330, '#8A6AE0', .45); yam_(c, t, e, pose); inhead(c, t, e); [(spath(c, [(sd * 84, HEAD_Y - 96), (sd * 150, HEAD_Y - 120), (sd * 172, HEAD_Y - 196), (sd * 140, HEAD_Y - 232), (sd * 142, HEAD_Y - 176), (sd * 96, HEAD_Y - 146)]), fs(c, '#E8DEC4', 5.5)) for sd in (-1, 1)]; c.restore()
yam_ = royal('#2E2A4E', '#1C1834', ('#7FA08E', '#5E7E6C'), 1, gem='#D2243E', armor='#6A5A2E'); doot = royal('#FDF6E0', '#DCD0A8', ('#F2D0A0', '#D0A878'), 0, gem='#5AC0E8', tache=False); janash = royal('#8E2E5A', '#661C3E', SK3, 1, gem='#2EA06A'); janash0 = royal('#8E2E5A', '#661C3E', SK3, None, gem='#2EA06A')
def doot_(c, t, e, pose=None): glow(c, 0, -260, 440, '#FFF0B8', .75); doot(c, t, e, pose)
def chauk(c, t, e, pose=None): M.update(dict(PAPA, hair='#B8B0A8', shirt='#B89A5E', shirtS='#8E7440', pant='#5A4E3A', skin='#B97C50')); man(c, t, dict(e, tired=.6), pose); mus(c, t, e, '#C8C0B8'); inhead(c, t, e); spath(c, [(-122, HEAD_Y - 58), (-112, HEAD_Y - 132), (0, HEAD_Y - 164), (112, HEAD_Y - 132), (122, HEAD_Y - 58), (0, HEAD_Y - 84)]); fs(c, '#8E7440', 5.5); spath(c, [(-124, HEAD_Y - 62), (0, HEAD_Y - 90), (124, HEAD_Y - 62), (90, HEAD_Y - 40), (0, HEAD_Y - 62), (-90, HEAD_Y - 40)]); fs(c, '#5A4A2A', 5); ell(c, 0, HEAD_Y - 116, 15, 15); fs(c, '#F2C23C', 4); c.restore()
WO.update(grihi=dict(skin='#CF9468', shade='#A87048', hair='#1E1412', sari='#D8542E', sariS='#A83A1C', bor='#F2C23C', bl='#3A7A4E'), pramad=dict(skin='#E6B48A', shade='#C08E62', hair='#1E1412', sari='#F2B8C8', sariS='#D08AA0', bor='#F2C23C', bl='#D2506E'), mausi=dict(skin='#B97C50', shade='#925C38', hair='#5A5250', sari='#6E8E9E', sariS='#4E6A78', bor='#D8C8A0', bl='#A8643A'), dulhan=dict(skin='#DDA57A', shade='#B87F57', hair='#1E1412', sari='#C81E3A', sariS='#8E1026', bor='#F6D05A', bl='#F6D05A'))
for k_ in ('grihi', 'pramad', 'mausi', 'dulhan'): CAST[k_] = (woman, (k_,))
CAST.update(tota=(tota, ()), hans=(hans, ()), nevla=(nevla, ()), kaushik=(kaushik, ()), mudgal=(mudgal, ()), mandav=(mandav, ()), ruru=(ruru, ()), raikva=(raikva, ()), yam=(yam, ()), doot=(doot_, ()), janash=(janash, ()), janash0=(janash0, ()), chauk=(chauk, ()))
def sheet_(c, t): pass
def ang(name, c, t, x, m='ok', talk_=None, pose=None, s=1.0, y=None, rot=0, flip=0, look=None, **e):
    d = ex(**dict(MO[m], **e))
    if look: d['look'] = look
    if talk_:
        v = talk(talk_, t); d['talk'] = v
        if v > 0: d['mouth'] = 'talk'
    fn, extra = CAST[name]; c.save()
    if flip: c.translate(2 * x, 0); c.scale(-1, 1)
    put(c, x, fn, t, bl(d, t, x * .01), dict(pose or {}), *extra, s=s, y=y, rot=rot); c.restore()
def u_(t, a, d=.4): return sm((t - a) / d)
def burst_(c, x, y, u, col='#FFF3B0', r0=70, r1=230, n=12, w_=14):
    if 0 < u < 1: [line(c, [(x + math.cos(i * math.tau / n + .3) * lerp(r0, r1, u) * .75, y + math.sin(i * math.tau / n + .3) * lerp(r0, r1, u) * .75), (x + math.cos(i * math.tau / n + .3) * lerp(r0, r1, u), y + math.sin(i * math.tau / n + .3) * lerp(r0, r1, u))], col, w_ * (1 - u) + .5) for i in range(n)]
def jhat(c, t, t1, amp=14, d=.35):
    if t1 <= t < t1 + d: v = 1 - (t - t1) / d; c.translate(amp * v * math.sin(t * 90), amp * v * math.cos(t * 77))
def orb(c, x, y, r_, gap=0, t=0, a=1):
    for sd in (-1, 1): c.save(); c.translate(x + sd * gap, y); glow(c, 0, 0, r_ * 2.3, '#FFE08A', .5 * a); c.arc(0, 0, r_, math.pi / 2 if sd < 0 else -math.pi / 2, math.pi * 1.5 if sd < 0 else math.pi / 2); c.close_path(); fs(c, '#FFD75A', 6); c.arc(sd * r_ * .1, 0, r_ * .66, math.pi / 2 if sd < 0 else -math.pi / 2, math.pi * 1.5 if sd < 0 else math.pi / 2); c.close_path(); c.set_source_rgba(1, .97, .8, .9); c.fill(); c.restore()
def adha(c, x, y, s=1, gap=0):   # roti in two halves
    for sd in (-1, 1): c.save(); c.translate(x + sd * gap, y); c.scale(s, s); c.save(); c.rectangle(0 if sd > 0 else -120, -120, 120, 240); c.clip(); c.scale(1, 2.1); rotic(c, 0, 0, 1); c.restore(); line(c, [(0, -66), (sd * 8, -30), (0, 0), (sd * 8, 34), (0, 66)], '#B07A42', 5); c.restore()
def P1(tx, sz=74): return [(tx, sz, 330)]
