# ---------- shared mythic cast, animals, props, places ----------
def tone(col, k): r, g, b = [int(col[i:i + 2], 16) for i in (1, 3, 5)]; return '#%02X%02X%02X' % tuple(int(max(0, min(255, v * k))) for v in (r, g, b))
def line(c, pts, col, w_, cap=1): c.move_to(*pts[0]); [c.line_to(*p_) for p_ in pts[1:]]; c.set_source_rgba(*rgb(col)); c.set_line_width(w_); c.set_line_cap(cairo.LINE_CAP_ROUND if cap else cairo.LINE_CAP_BUTT); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def crown(c, col='#F2C23C', gem='#D2343E', s=1, style=0):
    if style == 0: spath(c, [(-88, HEAD_Y - 96), (-70, HEAD_Y - 150), (-34, HEAD_Y - 186), (0, HEAD_Y - 232 * s), (34, HEAD_Y - 186), (70, HEAD_Y - 150), (88, HEAD_Y - 96), (0, HEAD_Y - 112)]); fs(c, col, 5.5)
    else:
        pts = [(-100, -84), (-108, -160), (-66, -128), (-40, -186), (-20, -138), (0, -210), (20, -138), (40, -186), (66, -128), (108, -160), (100, -84)]; c.move_to(pts[0][0], HEAD_Y + pts[0][1]); [c.line_to(x, HEAD_Y + y) for x, y in pts[1:]]; c.curve_to(50, HEAD_Y - 104, -50, HEAD_Y - 104, -100, HEAD_Y - 84); fs(c, col, 5.5)
    ell(c, 0, HEAD_Y - 138, 14, 17); fs(c, gem, 4); [(ell(c, sd * 46, HEAD_Y - 120, 8, 9), fs(c, '#2E8ACB', 3)) for sd in (-1, 1)]
def inhead(c, t, e): c.save(); c.translate(0, math.sin(t * 2.1) * 3); c.rotate(e.get('tilt', 0))
def royal(col, cs, sk, cr=0, hair='#1E1412', gem='#D2343E', armor=None, tache=True):
    def fn(c, t, e, pose=None):
        hero(c, t, e, pose, col, cs, tache, hair, sk)
        if armor:
            c.save(); c.translate(0, math.sin(t * 2.1) * 3); spath(c, [(-60, -222), (-20, -206), (20, -206), (60, -222), (70, -150), (52, -112), (0, -100), (-52, -112), (-70, -150)]); fs(c, armor, 5); spath(c, [(-40, -196), (0, -184), (40, -196), (46, -150), (0, -124), (-46, -150)]); c.set_source_rgba(*rgb(tone(armor, .82))); c.set_line_width(5); c.stroke(); ell(c, 0, -160, 15, 15); fs(c, gem, 4); [(ell(c, sd * 66, -212, 30, 20, sd * .35), fs(c, armor, 5)) for sd in (-1, 1)]; c.restore()
        inhead(c, t, e)
        if cr is not None: crown(c, gem=gem, style=cr)
        for sd in (-1, 1): ell(c, sd * 121, HEAD_Y + 40, 13, 15); fs(c, '#F2C23C', 4)
        c.restore()
    return fn
SK1, SK2, SK3, SKB = ('#C98A5A', '#A66C40'), ('#B97C50', '#925C38'), ('#DDA57A', '#B87F57'), ('#5B93D6', '#3C6CAE')
karna_k = royal('#D9542E', '#A83A1C', SK1, 0, gem='#FF8A2A', armor='#F2C23C'); karna_n = royal('#D9542E', '#A83A1C', SK1, 0, gem='#FF8A2A'); karna_p = royal('#C8703A', '#96502A', SK1, None)
duryo = royal('#6A2E8E', '#4A1E68', SK2, 1, armor='#B8862E', gem='#2EA06A'); arjunw = royal('#F4EBD6', '#D6C8A8', ('#6FA0D8', '#4C7CB8'), 0, armor='#5AA0C8', tache=False); indra = royal('#3E9AB8', '#2A6E88', SK3, 1, gem='#8E5AB0'); yudhi = royal('#F4EBD6', '#CFC3A4', SK3, 0); yudhiv = lambda c, t, e, pose=None: hero(c, t, e, pose, '#EDE2C8', '#C4B490', True, '#3A2E2A', SK3)
lakshman = royal('#2E9A78', '#1E7258', SK3, 0, tache=False); bhima = royal('#C8443E', '#96282A', SK2, 0); lok = royal('#5AA05A', '#3A763C', SK3, None)
def beard_(c, t, e, col, L=1, mou=1):
    inhead(c, t, e); my = HEAD_Y + 60; op = 10 * (e.get('mouth') == 'talk') * abs(math.sin(t * 14)); spath(c, [(-104, HEAD_Y + 34), (-92, HEAD_Y + 100), (-54, HEAD_Y + 140 + 40 * L), (0, HEAD_Y + 158 + 74 * L), (54, HEAD_Y + 140 + 40 * L), (92, HEAD_Y + 100), (104, HEAD_Y + 34), (64, HEAD_Y + 74), (30, HEAD_Y + 82 + op), (0, HEAD_Y + 86 + op), (-30, HEAD_Y + 82 + op), (-64, HEAD_Y + 74)]); fs(c, col, 5)
    for u in (-.5, 0, .5): line(c, [(u * 90, HEAD_Y + 108), (u * 46, HEAD_Y + 140 + 50 * L)], tone(col, .86), 4)
    if mou: [(c.move_to(0, my - 11), c.curve_to(sd * 18, my - 22, sd * 46, my - 14, sd * 60, my + 8), c.curve_to(sd * 36, my + 8, sd * 14, my + 2, 0, my - 1), c.close_path(), fs(c, col, 3)) for sd in (-1, 1)]
    c.restore()
def brahma(c, t, e, pose=None): glow(c, 0, HEAD_Y, 330, '#FFE08A', .6); hero(c, t, e, pose, '#D2343E', '#96202A', False, '#ECE8E4', SK3); beard_(c, t, e, '#F6F2EC'); inhead(c, t, e); crown(c); c.restore()
def parashu(c, t, e, pose=None): hero(c, t, e, pose, '#F08A2E', '#C4641A', False, '#8C8480', SK1); beard_(c, t, e, '#A8A09A', .7); inhead(c, t, e); ell(c, 0, HEAD_Y - 152, 48, 36); fs(c, '#8C8480', 5); [(ell(c, -52 + i * 26, HEAD_Y - 126 + abs(i - 2) * 4, 9, 9), fs(c, '#6E3A1E', 2.5)) for i in range(5)]; c.restore()
def brahman(c, t, e, pose=None): hero(c, t, e, pose, '#EDE2C8', '#C4B490', False, '#C8C0B8', SK3); beard_(c, t, e, '#D8D2CA', .35); inhead(c, t, e); ell(c, 0, HEAD_Y - 146, 24, 22); fs(c, '#C8C0B8', 4); c.restore()
def bhikhari(c, t, e, pose=None): hero(c, t, e, pose, '#A89A78', '#7E7254', False, '#C8C0B8', SK3); beard_(c, t, e, '#D8D2CA', .5); inhead(c, t, e); [line(c, [(-100 + i * 66, HEAD_Y - 90 - 18 * (i in (1, 2))), (-80 + i * 60, HEAD_Y - 104 - 18 * (i in (1, 2)))], '#A89A78', 8) for i in range(4)]; c.restore()
def adhirath(c, t, e, pose=None): hero(c, t, e, pose, '#8A6A3E', '#6A4E2A', True, '#5A4A42', SK2); inhead(c, t, e); spath(c, [(-124, HEAD_Y - 40), (-118, HEAD_Y - 118), (-40, HEAD_Y - 158), (50, HEAD_Y - 158), (120, HEAD_Y - 112), (124, HEAD_Y - 40), (0, HEAD_Y - 78)]); fs(c, '#E8D8B0', 5); [line(c, [(-110 + i * 20, HEAD_Y - 100 + 8 * i), (40 + i * 24, HEAD_Y - 146 + 10 * i)], '#C4B080', 4) for i in range(3)]; c.restore()
def kisaan(c, t, e, pose=None): hero(c, t, e, pose, '#F0E8D4', '#CFC3A4', True, '#2A201C', SK2); inhead(c, t, e); spath(c, [(-126, HEAD_Y - 34), (-122, HEAD_Y - 118), (-46, HEAD_Y - 166), (50, HEAD_Y - 164), (124, HEAD_Y - 114), (126, HEAD_Y - 34), (0, HEAD_Y - 76)]); fs(c, '#D8432E', 5); [line(c, [(-112 + i * 18, HEAD_Y - 96 + 8 * i), (44 + i * 24, HEAD_Y - 150 + 12 * i)], '#A82E1E', 5) for i in range(3)]; c.restore()
def veena(c, x, y, s=1, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rrect(c, -9, -230, 18, 260, 7); fs(c, '#A8642E', 4); ell(c, 0, 52, 46, 54); fs(c, '#D98A3E', 5); ell(c, 0, 44, 18, 20); fs(c, '#8A4E22', 3); [line(c, [(d_, -220), (d_, 80)], '#FFF0C0', 1.6) for d_ in (-4, 0, 4)]; [(ell(c, sd * 15, -214 + 18 * (sd > 0), 8, 6), fs(c, '#F2C23C', 3)) for sd in (-1, 1)]; c.restore()
def narad(c, t, e, pose=None):
    p_ = dict(pose or {}); nov = p_.pop('nov', 0)
    if not nov: veena(c, 96, -150, .95, .42)
    hero(c, t, e, p_, '#FBC94A', '#D9A02A', False, '#1E1412', SK3); inhead(c, t, e); spath(c, [(-46, HEAD_Y - 122), (-58, HEAD_Y - 168), (-24, HEAD_Y - 206), (20, HEAD_Y - 212), (30, HEAD_Y - 184), (52, HEAD_Y - 166), (44, HEAD_Y - 122)]); fs(c, '#1E1412', 5); [(ell(c, -44 + i * 22, HEAD_Y - 128 - 6 * (1 - abs(i - 2) / 2), 11, 11), fs(c, '#FFF6E6' if i % 2 else '#F59A2A', 3)) for i in range(5)]; c.restore()
def kumbhk(c, t, e, pose=None):
    hero(c, t, e, pose, '#7A3A2A', '#582618', True, '#1A1210', ('#8A9A6A', '#66764A')); inhead(c, t, e)
    for sd in (-1, 1): spath(c, [(sd * 62, HEAD_Y - 112), (sd * 96, HEAD_Y - 160), (sd * 150, HEAD_Y - 176), (sd * 128, HEAD_Y - 130), (sd * 98, HEAD_Y - 96)]); fs(c, '#F0E4C8', 5); c.move_to(sd * 24, HEAD_Y + 72); c.line_to(sd * 30, HEAD_Y + 98); c.line_to(sd * 38, HEAD_Y + 72); c.close_path(); fs(c, '#FFFDF0', 3)
    crown(c, gem='#2EA06A'); c.restore()
def hanuman(c, t, e, pose=None):
    p_ = dict(pose or {}); ch = p_.pop('chest', 0); gada = p_.pop('gada', 0); sk, sh, fu = '#F2B07A', '#CF7F48', '#D9782E'
    c.save(); c.translate(0, -90 + math.sin(t * 2.1) * 3); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w_, col in ((30, INK), (19, fu)): c.move_to(50, 20); c.curve_to(190, 40, 200, -90, 150 + 8 * math.sin(t * 2), -170); c.curve_to(130, -230, 190, -270, 214, -226); c.set_source_rgba(*rgb(col)); c.set_line_width(w_); c.stroke()
    ell(c, 214, -222, 20, 22); fs(c, '#F2C48A', 4); c.restore()
    if gada: c.save(); c.translate(-128, -120); c.rotate(-.3); rrect(c, -8, -60, 16, 150, 6); fs(c, '#C9922A', 4); ell(c, 0, -104, 52, 56); fs(c, '#F2C23C', 6); [line(c, [(x, -150), (x * 1.5, -104), (x, -58)], '#C9922A', 5) for x in (-18, 18)]; c.restore()
    hero(c, t, e, p_, '#D2343E', '#96202A', False, '#A8521E', (fu, tone(fu, .8)))
    c.save(); c.translate(0, math.sin(t * 2.1) * 3)
    if ch > 0: heartglow(c, t, ch)
    c.rotate(e.get('tilt', 0))
    for sd in (-1, 1): ell(c, sd * 124, HEAD_Y + 2, 30, 34); fs(c, fu, 5); ell(c, sd * 124, HEAD_Y + 4, 17, 21); fs(c, sk, 3); ell(c, sd * 128, HEAD_Y + 42, 12, 14); fs(c, '#F2C23C', 4)
    c.save(); head_shape(c); c.clip(); spath(c, [(0, HEAD_Y - 40), (44, HEAD_Y - 62), (92, HEAD_Y - 40), (102, HEAD_Y + 14), (80, HEAD_Y + 60), (74, HEAD_Y + 104), (0, HEAD_Y + 124), (-74, HEAD_Y + 104), (-80, HEAD_Y + 60), (-102, HEAD_Y + 14), (-92, HEAD_Y - 40), (-44, HEAD_Y - 62)]); fs(c, sk, 4, tone(fu, .72)); ell(c, 0, HEAD_Y + 72, 60, 42); c.set_source_rgba(*rgb('#F8C898')); c.fill(); c.restore()
    face(c, e, sk, sh, t); [(ell(c, sd * 9, HEAD_Y + 44, 4, 5), c.set_source_rgba(*rgb('#8A4420')), c.fill()) for sd in (-1, 1)]
    spath(c, [(-9, HEAD_Y - 78), (0, HEAD_Y - 40), (9, HEAD_Y - 78)]); fs(c, '#E8402E', 3); crown(c); c.restore()
def heartglow(c, t, k):
    c.save(); c.translate(0, -160); c.scale(k * 1.25, k * 1.25); glow(c, 0, 0, 230, '#FFE08A', .95)
    for i in range(16): a = i * math.pi / 8 + t * .3; line(c, [(math.cos(a) * 74, math.sin(a) * 74), (math.cos(a) * (120 + 20 * math.sin(t * 3 + i * 2)), math.sin(a) * (120 + 20 * math.sin(t * 3 + i * 2)))], '#FFE9A0', 5)
    c.move_to(0, 62); c.curve_to(-96, 2, -74, -78, 0, -40); c.curve_to(74, -78, 96, 2, 0, 62); c.close_path(); fs(c, '#FFF3C8', 6, '#E8402E'); c.save(); c.move_to(0, 62); c.curve_to(-96, 2, -74, -78, 0, -40); c.curve_to(74, -78, 96, 2, 0, 62); c.close_path(); c.clip()
    c.save(); c.translate(-26, 70); c.scale(.2, .2); hero(c, t, ex(eyes='happy', mouth='smile'), dict(shadow=0), '#F08A2E', '#C4641A', False, '#1C1620', SKB); crown(c); c.restore(); c.save(); c.translate(26, 72); c.scale(.2, .2); woman(c, t, ex(eyes='happy', mouth='smile'), None, 'sita'); c.restore(); c.restore(); c.restore()
WO.update(sita=dict(skin='#E0AC80', shade='#BC865C', hair='#1E1412', sari='#E0405A', sariS='#A82A42', bor='#F2C23C', bl='#F2C23C'), kunti=dict(skin='#DDA57A', shade='#B87F57', hair='#8C8480', sari='#F6F0E2', sariS='#CFC6B4', bor='#C9A45A', bl='#E8DEC4'), kuntiy=dict(skin='#DDA57A', shade='#B87F57', hair='#1E1412', sari='#E8A0B4', sariS='#C07A90', bor='#F2C23C', bl='#C8506E'), radha=dict(skin='#C98A5A', shade='#A66C40', hair='#2A1E1A', sari='#7A9A4E', sariS='#5A7638', bor='#E8C46A', bl='#C8702E'),
          saras=dict(skin='#F0D0B0', shade='#CCA684', hair='#1E1412', sari='#FFFFFF', sariS='#CFD6E6', bor='#F2C23C', bl='#F6E6C0'), biwi=dict(skin='#D9A074', shade='#B87E52', hair='#1E1412', sari='#5AA08A', sariS='#3E7A68', bor='#F2D08A', bl='#F2D08A'), drau=dict(skin='#B97C50', shade='#925C38', hair='#15101C', sari='#C2307A', sariS='#8E1E56', bor='#F2C23C', bl='#F2C23C'), bachi=dict(skin='#DDA57A', shade='#B87F57', hair='#1E1412', sari='#F2B84A', sariS='#C98E2A', bor='#E0703A', bl='#E0703A'))
def queen(kind):
    def fn(c, t, e, pose=None): woman(c, t, e, pose, kind); inhead(c, t, e); spath(c, [(-66, HEAD_Y - 112), (-44, HEAD_Y - 146), (0, HEAD_Y - 172), (44, HEAD_Y - 146), (66, HEAD_Y - 112), (0, HEAD_Y - 126)]); fs(c, '#F2C23C', 5); ell(c, 0, HEAD_Y - 142, 10, 12); fs(c, '#D2343E', 3); c.restore()
    return fn
sita, kuntiy = queen('sita'), queen('kuntiy')
def draup(c, t, e, pose=None): c.save(); c.translate(0, math.sin(t * 2) * 3); spath(c, [(-118, HEAD_Y), (-140, HEAD_Y + 90), (-128, HEAD_Y + 220), (-70, HEAD_Y + 250), (70, HEAD_Y + 250), (128, HEAD_Y + 220), (140, HEAD_Y + 90), (118, HEAD_Y)]); fs(c, '#15101C', 5); c.restore(); queen('drau')(c, t, e, pose)
def saras(c, t, e, pose=None): glow(c, 0, HEAD_Y + 60, 380, '#FFFFFF', .6); queen('saras')(c, t, e, pose); veena(c, 20, -150, .75, 1.0)
def girl2(c, t, e, pose=None):
    c.save(); c.translate(0, math.sin(t * 2) * 3); [(ell(c, sd * 138, HEAD_Y + 40, 30, 56, sd * -.25), fs(c, '#1E1412', 5), ell(c, sd * 128, HEAD_Y - 6, 15, 13), fs(c, '#E0344A', 3)) for sd in (-1, 1)]; c.restore(); woman(c, t, e, pose, 'bachi')
DOST = dict(skin='#C98A5A', shade='#A66C40', hair='#2A201C', shirt='#8FA08A', shirtS='#6E7E6A', tie='', pant='#5A4E44', beard=.45)
def dost(c, t, e, pose=None): M.update(DOST); r_ = man(c, t, dict(e, tired=.5), pose); inhead(c, t, e); my = HEAD_Y + 60; [(c.move_to(0, my - 11), c.curve_to(sd * 16, my - 20, sd * 34, my - 13, sd * 42, my - 3), c.curve_to(sd * 30, my + 3, sd * 12, my, 0, my - 3), c.close_path(), fs(c, '#2A201C', 2.5)) for sd in (-1, 1)]; c.restore(); return r_
def richm(col, hair='#2A1E1A', shade_=0):
    def fn(c, t, e, pose=None):
        M.update(dict(SON, shirt=col, shirtS=tone(col, .75), beard=0, hair=hair)); man(c, t, dict(e, tired=0), pose); inhead(c, t, e); line(c, [(-40, -226 + 0), (0, -188), (40, -226)], '#F2C23C', 7)
        if shade_: [(rrect(c, sd * 50 - 40, HEAD_Y - 12, 80, 44, 16), fs(c, '#22222A', 5)) for sd in (-1, 1)]; line(c, [(-12, HEAD_Y + 6), (12, HEAD_Y + 6)], '#22222A', 7)
        c.restore()
    return fn
def doctor(c, t, e, pose=None): M.update(dict(SON, shirt='#F4F8FA', shirtS='#CCD8DE', beard=0)); man(c, t, dict(e, tired=.2), pose); c.save(); c.translate(0, math.sin(t * 2.2) * 3); c.move_to(-34, -224); c.curve_to(-40, -150, 10, -140, 16, -168); c.move_to(34, -224); c.curve_to(36, -190, 24, -170, 16, -168); c.set_source_rgba(*rgb('#3A4A5A')); c.set_line_width(7); c.stroke(); ell(c, 16, -160, 11, 11); fs(c, '#B8C4CE', 3); c.restore()
def dog(c, t, e, pose=None, col='#D9A05A', dk='#A8703A'):
    """sit (default) / run / lie indie dog, facing camera three-quarter; scale like a person"""
    p = dict(run=0, lie=0, wag=6, old=0); p.update(pose or {}); ell(c, 0, 4, 130, 14); c.set_source_rgba(0, 0, 0, .25); c.fill(); tw = math.sin(t * p['wag']) * .35; bob = abs(math.sin(t * 9)) * 16 if p['run'] else 0; c.save(); c.translate(0, -bob)
    c.save(); c.translate(84, -70); c.rotate(tw + .3); c.move_to(-6, 0); c.curve_to(40, -10, 86, -40, 70, -110); c.curve_to(56, -76, 26, -56, -10, -44); c.close_path(); fs(c, col, 5); c.restore()
    if p['lie']: spath(c, [(-140, -10), (-130, -70), (-40, -100), (80, -90), (130, -40), (128, -4)]); fs(c, col, 5); hy = 60
    else:
        spath(c, [(-70, -170), (60, -176), (100, -90), (104, -14), (60, -4), (-66, -4), (-92, -70)]); fs(c, col, 5.5); spath(c, [(-40, -160), (32, -164), (40, -90), (0, -52), (-40, -92)]); c.set_source_rgba(*rgb('#FBEBD0')); c.fill(); hy = 0
        for sd in (-1, 1): sw = 18 * math.sin(t * 18 + sd) if p['run'] else 0; rrect(c, sd * 34 - 19 + sw, -84, 38, 82, 17); fs(c, col, 5); ell(c, sd * 34 + sw, -8, 26, 13); fs(c, '#FBEBD0', 4)
    c.translate(0, hy - 6 + math.sin(t * 2.4) * 3); c.rotate(e.get('tilt', 0)); y = -246
    for sd in (-1, 1): spath(c, [(sd * 64, y - 60), (sd * 118, y - 88), (sd * 146, y - 26), (sd * 128, y + 30), (sd * 96, y + 4)]); fs(c, dk, 5)
    spath(c, [(-98, y - 14), (-88, y - 70), (0, y - 98), (88, y - 70), (98, y - 14), (80, y + 50), (0, y + 82), (-80, y + 50)]); fs(c, col, 5.5); spath(c, [(-18, y - 90), (18, y - 90), (22, y - 10), (62, y + 26), (46, y + 64), (0, y + 74), (-46, y + 64), (-62, y + 26), (-22, y - 10)]); c.set_source_rgba(*rgb('#FBEBD0')); c.fill(); c.save(); c.translate(0, y - 14); c.scale(.82, .82); c.translate(0, -HEAD_Y - 6)
    es = e.get('eyes'); lx, ly = e.get('look', (0, 0))
    for sd in (-1, 1):
        x_ = sd * 54; y_ = HEAD_Y + 6
        if es in ('closed', 'happy'): c.move_to(x_ - 22, y_ + (6 if es == 'happy' else -4)); c.curve_to(x_ - 8, y_ + (-20 if es == 'happy' else 14), x_ + 8, y_ + (-20 if es == 'happy' else 14), x_ + 22, y_ + (6 if es == 'happy' else -4)); c.set_source_rgba(*rgb(INK)); c.set_line_width(7); c.stroke()
        else: ell(c, x_ + lx * 6, y_ + ly * 5, 22, 27); c.set_source_rgba(*rgb('#2A1610')); c.fill(); ell(c, x_ + lx * 6 - 7, y_ + ly * 5 - 10, 8, 9); c.set_source_rgba(1, 1, 1, 1); c.fill()
        if e.get('brow', 0) < -.5: line(c, [(x_ - sd * 26, y_ - 46), (x_ + sd * 22, y_ - 34)], dk, 7)
        if e.get('tears'): ell(c, x_ + sd * 12, y_ + 38, 7, 11); c.set_source_rgba(*rgb('#BFE6FF', .9)); c.fill()
    c.restore(); ell(c, 0, y + 18, 19, 14); fs(c, '#2A1610', 3); hap = e.get('mouth') in ('grin', 'smile', 'talk')
    for sd in (-1, 1): c.move_to(0, y + 32); c.curve_to(sd * 4, y + (52 if hap else 36), sd * 24, y + (52 if hap else 38), sd * 32, y + (38 if hap else 52)); c.set_source_rgba(*rgb(INK)); c.set_line_width(5); c.stroke()
    if e.get('mouth') == 'grin': spath(c, [(-13, y + 46), (13, y + 46), (14, y + 74), (0, y + 86), (-14, y + 74)]); fs(c, '#F0707A', 4)
    c.restore()
def dogcollar(c, t, e, pose=None): dog(c, t, e, pose); p = pose or {}; bob = abs(math.sin(t * 9)) * 16 if p.get('run') else 0; (None if p.get('lie') else (c.save(), c.translate(0, -bob + math.sin(t * 2.4) * 3), rrect(c, -66, -176, 132, 20, 10), fs(c, '#D2343E', 4), ell(c, 0, -146, 13, 13), fs(c, '#F2C23C', 3), c.restore()))
def dogy(c, t, e, pose=None): dog(c, t, e, pose, '#F2EEE6', '#B8B0A4')
CAST.update(karna=(karna_k, ()), karnan=(karna_n, ()), karnap=(karna_p, ()), duryo=(duryo, ()), arjunw=(arjunw, ()), indra=(indra, ()), yudhi=(yudhi, ()), yudhiv=(yudhiv, ()), lakshman=(lakshman, ()), bhima=(bhima, ()), lok=(lok, ()), brahma=(brahma, ()), parashu=(parashu, ()), brahman=(brahman, ()), bhikhari=(bhikhari, ()), adhirath=(adhirath, ()), kisaan=(kisaan, ()), narad=(narad, ()), kumbhk=(kumbhk, ()), hanuman=(hanuman, ()), sita=(sita, ()), kuntiy=(kuntiy, ()), drau=(draup, ()), saras=(saras, ()), girl=(girl2, ()), dost=(dost, ()), rich1=(richm('#4A3A6E'), ()), rich2=(richm('#22303E', shade_=1), ()), rich3=(richm('#8E2E3E', '#4A3A30'), ()), doctor=(doctor, ()), dog=(dogcollar, ()), dogy=(dogy, ()), wdog=(dogy, ()))
for k_ in WO: CAST.setdefault(k_, (woman, (k_,)))
def throne(c, x=540, y=1500):
    spath(c, [(x - 170, y - 160), (x - 180, y - 430), (x - 90, y - 540), (x, y - 590), (x + 90, y - 540), (x + 180, y - 430), (x + 170, y - 160)]); fs(c, '#C9922A', 8); spath(c, [(x - 130, y - 170), (x - 136, y - 410), (x, y - 520), (x + 136, y - 410), (x + 130, y - 170)]); fs(c, '#A8263E', 6); rrect(c, x - 200, y - 180, 400, 70, 18); fs(c, '#C8324A', 7); rrect(c, x - 210, y - 116, 420, 116, 12); fs(c, '#F2C23C', 7)
def dim(c, r_, g_, b_, a): c.save(); c.identity_matrix(); c.rectangle(0, 0, W, H); c.set_source_rgba(r_, g_, b_, a); c.fill(); c.restore()
def himalaya(c, t):
    c.rectangle(-900, -600, 2900, 3400); lin(c, 0, 200, 0, 1450, [(0, '#6E9ED8', 1), (1, '#F6E6D8', 1)]); c.fill()
    for i, (x, h_, w_) in enumerate(((60, 620, 620), (900, 700, 700), (480, 460, 560), (-420, 560, 640), (1500, 560, 640))):
        c.move_to(x - w_ / 2, 1450); c.line_to(x, 1450 - h_); c.line_to(x + w_ / 2, 1450); c.close_path(); fs(c, ['#8FA6CC', '#7E98C2', '#A2B6D8'][i % 3], 6); c.move_to(x - w_ * .17, 1450 - h_ * .66); c.line_to(x, 1450 - h_); c.line_to(x + w_ * .17, 1450 - h_ * .66); c.line_to(x + w_ * .06, 1450 - h_ * .72); c.line_to(x - w_ * .04, 1450 - h_ * .6); c.close_path(); fs(c, '#FFFFFF', 5)
    c.rectangle(-900, 1440, 2900, 1400); lin(c, 0, 1440, 0, 2000, [(0, '#FFFFFF', 1), (1, '#B8C8E4', 1)]); c.fill(); [(ell(c, x_, 1450, 300, 40), c.set_source_rgba(1, 1, 1, 1), c.fill()) for x_ in (-500, 0, 480, 980, 1500)]
    for i, (a, b, d) in enumerate(RND[60:110]): x = (a * 1700 - 300 + 40 * math.sin(t + i)) ; y = (b * 1500 + t * (50 + 40 * d)) % 1500 + 300; ell(c, x, y, 3 + 4 * d, 3 + 4 * d); c.set_source_rgba(1, 1, 1, .9); c.fill()
def clouds(c, y, t, col=(1, 1, 1), a=1, n=9, s=1): [(ell(c, -500 + i * 250 + 20 * math.sin(t * .4 + i * 2), y + 26 * ((i * 5) % 3), 190 * s, 74 * s), c.set_source_rgba(*col, a), c.fill()) for i in range(n)]
def swargbg(c, t):
    c.rectangle(-900, -600, 2900, 3400); lin(c, 0, 200, 0, 1700, [(0, '#F29A5E', 1), (.5, '#FFD98A', 1), (1, '#FFF3D8', 1)]); c.fill(); glow(c, 540, 980, 900, '#FFFFFF', .7)
    for sd in (-1, 1): x = 540 + sd * 300; rrect(c, x - 48, 640, 96, 900, 14); fs(c, '#F2C23C', 7); [line(c, [(x + d_, 700), (x + d_, 1480)], '#C9922A', 6) for d_ in (-18, 18)]; rrect(c, x - 66, 600, 132, 60, 12); fs(c, '#FBE08A', 6)
    c.move_to(200, 620); c.curve_to(240, 330, 840, 330, 880, 620); c.line_to(800, 620); c.curve_to(760, 430, 320, 430, 280, 620); c.close_path(); fs(c, '#F2C23C', 7); ell(c, 540, 420, 40, 44); fs(c, '#D2343E', 6); clouds(c, 1560, t); c.rectangle(-900, 1580, 2900, 1200); c.set_source_rgba(1, 1, 1, 1); c.fill(); clouds(c, 1640, t + 3, (.97, .9, .86))
def heaven(c, t):
    c.rectangle(-900, -600, 2900, 3400); lin(c, 0, 200, 0, 1700, [(0, '#3E5AA8', 1), (.6, '#F2A07A', 1), (1, '#FFE8C0', 1)]); c.fill(); glow(c, 540, 900, 800, '#FFE9B0', .7); clouds(c, 1050, t * .6, (1, .9, .84), .55, s=.8); clouds(c, 1530, t); c.rectangle(-900, 1550, 2900, 1200); c.set_source_rgba(1, 1, 1, 1); c.fill(); clouds(c, 1660, t + 2, (.96, .88, .86))
def khet(c, t):
    c.rectangle(-900, -600, 2900, 2300); lin(c, 0, 200, 0, 1300, [(0, '#8CCBEE', 1), (1, '#FDEBC4', 1)]); c.fill(); ell(c, 830, 720, 74, 74); c.set_source_rgba(1, .93, .62, 1); c.fill(); glow(c, 830, 720, 300, '#FFE9A0', .5); [(ell(c, x, 1330, 420, 160), fs(c, '#8FC06A', 5)) for x in (-200, 480, 1200)]; hutsmall(c, 150, 1330, .8)
    c.rectangle(-900, 1320, 2900, 1400); lin(c, 0, 1320, 0, 2000, [(0, '#B98A50', 1), (1, '#6E4A28', 1)]); c.fill()
    for r in range(4):
        y = 1360 + r * 62
        if r == 2: continue
        for i in range(-8, 24): x = i * 78 + (r % 2) * 36; sw = 6 * math.sin(t * 1.6 + i + r); [line(c, [(x, y), (x + d_ + sw, y - 58)], col, 7) for d_, col in ((-14, '#5E9E3A'), (0, '#7ABC4A'), (14, '#5E9E3A'))]
def hutsmall(c, x, y, s): c.save(); c.translate(x, y); c.scale(s, s); c.rectangle(-100, -120, 200, 130); fs(c, '#D9A878', 6); c.move_to(-140, -110); c.line_to(0, -230); c.line_to(140, -110); c.close_path(); fs(c, '#A87038', 6); rrect(c, -28, -76, 56, 86, 8); fs(c, '#6E4434', 5); c.restore()
def hospital(c, t, day=0, sign=0):
    c.rectangle(-900, -600, 2900, 2100); lin(c, 0, 200, 0, 1430, [(0, '#5A7E8E' if not day else '#A8D0D8', 1), (1, '#9CBEC4' if not day else '#E6F2EE', 1)]); c.fill(); c.rectangle(-900, 1120, 2900, 26); c.set_source_rgba(*rgb('#3E8E8A')); c.fill()
    for sd in (0, 1): rrect(c, 380 + sd * 162, 800, 158, 640, 6); fs(c, '#DDE8EA', 7); ell(c, 460 + sd * 160, 980, 46, 46); fs(c, '#8FB4C4' if not day else '#FFF0B8', 6); rrect(c, 516 + sd * 32, 1150, 14, 90, 6); fs(c, '#8A98A4', 3)
    if sign: rrect(c, 400, 680, 280, 84, 14); fs(c, '#C8202E' if not day else '#2E9A5E', 6); txt(c, 'OPERATION', 540, 738, 40, '#FFFFFF'); glow(c, 540, 720, 260, '#FF5A5A' if not day else '#7AF0A0', .5)
    rrect(c, 820, 880, 120, 120, 10); fs(c, '#FFFFFF', 6); [(rrect(c, 868 - (0 if i else 32), 900 + (0 if i else 28), 24 if i else 88, 80 if i else 24, 4), c.set_source_rgba(*rgb('#D2343E')), c.fill()) for i in (0, 1)]
    ell(c, 150, 800, 70, 70); fs(c, '#FFFFFF', 7); a = (2 if not day else 7) / 12 * math.tau; line(c, [(150, 800), (150 + 34 * math.sin(a), 800 - 34 * math.cos(a))], INK, 8); line(c, [(150, 800), (150, 750)], INK, 6); c.rectangle(-900, 1430, 2900, 1300); lin(c, 0, 1430, 0, 2050, [(0, '#C8D4D4' if day else '#8AA0A8', 1), (1, '#5E747E' if not day else '#A8BCC0', 1)]); c.fill(); [line(c, [(540 + d_ * 160, 1430), (540 + d_ * 420, 2100)], '#7A929A' if not day else '#B4C6C8', 4) for d_ in range(-5, 6)]
def bench(c, x0=120, x1=960, y=1400): [(rrect(c, x, y, 26, 120, 6), fs(c, '#4A5A66', 5)) for x in (x0 + 40, x1 - 66)]; rrect(c, x0, y - 24, x1 - x0, 44, 12); fs(c, '#3E8E8A', 6)
def kuru(c, t, dusk=0):
    A_, B_ = (('#D98A5A', '#F8DCA0') if not dusk else ('#4A2450', '#F0703A')); c.rectangle(-900, -600, 2900, 2300); lin(c, 0, 200, 0, 1400, [(0, A_, 1), (1, B_, 1)]); c.fill(); sy = 760 if not dusk else 1240; ell(c, 780, sy, 96, 96); c.set_source_rgba(1, .9, .6, 1); c.fill(); glow(c, 780, sy, 460, '#FFD88A', .6)
    for i in range(26): x = -760 + i * 96; h_ = 40 + 26 * ((i * 7) % 4); ell(c, x, 1410 - h_, 15, 17); c.rectangle(x - 17, 1424 - h_, 34, h_ + 20); c.set_source_rgba(*rgb('#8E5232' if not dusk else '#3A1A34')); c.fill(); line(c, [(x + 22, 1430), (x + 22, 1340 - h_)], '#8E5232' if not dusk else '#3A1A34', 5)
    for i in range(6): x = -640 + i * 420; fl = 10 * math.sin(t * 3 + i); line(c, [(x, 1430), (x, 1080)], '#7A4A2E' if not dusk else '#3A1A34', 9); c.move_to(x, 1084); c.line_to(x + 120, 1112 + fl); c.line_to(x, 1146); c.close_path(); fs(c, ['#D2343E', '#E8A22E', '#5A6EB8'][i % 3], 4)
    c.rectangle(-900, 1420, 2900, 1300); lin(c, 0, 1420, 0, 2050, [(0, '#C48A56' if not dusk else '#7A3E3A', 1), (1, '#7A4A2E' if not dusk else '#2E1428', 1)]); c.fill(); [(ell(c, a * 2400 - 700, 1480 + b * 420, 26 + 30 * d, 7 + 6 * d), c.set_source_rgba(*rgb('#9A6238' if not dusk else '#4A2234', .6)), c.fill()) for a, b, d in RND[120:160]]
def rath(c, x, y, s=1, t=0, stuck=0, col='#D9A93E', flip=1, spin=0, flag='#D2343E'):
    c.save(); c.translate(x, y); c.scale(s * flip, s); ell(c, 0, 8, 300, 20); c.set_source_rgba(0, 0, 0, .3); c.fill(); c.rotate(.09 * stuck); line(c, [(150, -470), (150, -170)], '#8A5A2E', 12); c.move_to(150, -470); c.line_to(264, -440 + 8 * math.sin(t * 3)); c.line_to(150, -396); c.close_path(); fs(c, flag, 5)
    for sd in (-1, 1): rrect(c, sd * 150 - 9, -330, 18, 200, 6); fs(c, '#C9922A', 5)
    spath(c, [(-190, -330), (-120, -400), (0, -440), (120, -400), (190, -330), (0, -350)]); fs(c, '#D2343E' if col == '#D9A93E' else '#F4EBD6', 6)
    spath(c, [(-220, -200), (-150, -150), (150, -150), (230, -230), (200, -70), (-190, -70)]); fs(c, col, 7); line(c, [(-190, -110), (195, -112)], tone(col, .7), 9); [(ell(c, dx, -112, 13, 13), fs(c, '#D2343E', 4)) for dx in (-120, 0, 120)]
    c.save(); c.translate(-10, -56 + 70 * stuck); 
    if stuck: c.rectangle(-300, -300, 600, 300 - 14); c.clip()
    wheel(c, 0, 0, 1, spin); c.restore(); c.restore()
def wheel(c, x, y, s=1, spin=0): c.save(); c.translate(x, y); c.scale(s, s); c.rotate(spin); ell(c, 0, 0, 92, 92); c.set_source_rgba(*rgb(INK)); c.set_line_width(34); c.stroke(); ell(c, 0, 0, 92, 92); c.set_source_rgba(*rgb('#A8642E')); c.set_line_width(22); c.stroke(); [line(c, [(0, 0), (math.cos(i * math.pi / 4) * 84, math.sin(i * math.pi / 4) * 84)], '#7A4524', 12) for i in range(8)]; ell(c, 0, 0, 24, 24); fs(c, '#F2C23C', 6); c.restore()
def cycle(c, x, y, s=1, spin=0, flip=1):
    c.save(); c.translate(x, y); c.scale(s * flip, s); ell(c, 0, 6, 210, 13); c.set_source_rgba(0, 0, 0, .28); c.fill()
    for wx in (-135, 135): ell(c, wx, -84, 80, 80); c.set_source_rgba(*rgb('#2A2730')); c.set_line_width(13); c.stroke(); [line(c, [(wx, -84), (wx + 74 * math.cos(spin + i * math.pi / 4), -84 + 74 * math.sin(spin + i * math.pi / 4))], '#9AA2AE', 2.6) for i in range(8)]; ell(c, wx, -84, 10, 10); fs(c, '#6A7080', 3)
    for pts in ([(-135, -84), (-10, -84), (90, -200), (-60, -200), (-10, -84)], [(-135, -84), (-60, -200), (-72, -236)], [(135, -84), (84, -250)]): line(c, pts, INK, 17); line(c, pts, '#3A6E5A', 9)
    rrect(c, -116, -256, 88, 24, 11); fs(c, '#3A2A2A', 4); line(c, [(84, -250), (60, -272), (30, -262)], INK, 14); line(c, [(84, -250), (60, -272), (30, -262)], '#B8C0CA', 7); rrect(c, 104, -236, 74, 54, 8); fs(c, '#B98A50', 4); ell(c, -10, -84, 20, 20); fs(c, '#9AA2AE', 4); c.restore()
def carside(c, x, y, s=1, spin=0, col='#C8443E'):
    c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 8, 360, 20); c.set_source_rgba(0, 0, 0, .3); c.fill(); spath(c, [(-340, -60), (-344, -150), (-250, -176), (-170, -290), (60, -296), (170, -186), (320, -164), (346, -90), (336, -56)]); fs(c, col, 7)
    for pts in ([(-222, -182), (-154, -270), (-50, -272), (-50, -182)], [(-26, -182), (-26, -272), (50, -272), (134, -182)]): c.move_to(*pts[0]); [c.line_to(*p_) for p_ in pts[1:]]; c.close_path(); fs(c, '#BFE4F0', 6)
    line(c, [(-38, -176), (-38, -70)], tone(col, .7), 5); rrect(c, 290, -150, 44, 30, 10); fs(c, '#FFF3C0', 4); rrect(c, -346, -140, 26, 36, 8); fs(c, '#F0586A', 4)
    for wx in (-200, 210): ell(c, wx, -50, 62, 62); fs(c, '#2A2730', 6); ell(c, wx, -50, 32, 32); fs(c, '#C8CDD6', 4); [line(c, [(wx, -50), (wx + 28 * math.cos(spin + i * math.pi / 2.5), -50 + 28 * math.sin(spin + i * math.pi / 2.5))], '#8A92A0', 5) for i in range(5)]
    c.restore()
def road(c, t, off=0, dusk=1): street(c, t, off, dusk)
BG.update(himalaya=himalaya, swarg=swargbg, heaven=heaven, khet=khet, hosp=hospital, hospw=lambda c, t: hospital(c, t, 0, 1), hospd=lambda c, t: hospital(c, t, 1), kuru=kuru, kurud=lambda c, t: kuru(c, t, 1))
def bed_(b, a, z, l, fi=.8, fo=.8): return dict(bed=b, start=round(a, 2), **({'end': round(z, 2)} if z else {}), fade_in=fi, fade_out=fo, level=l)
def zzz(c, x, y, t): [txt(c, 'z' if i else 'Z', x + i * 60 + 10 * math.sin(t * 2 + i), y - 80 * i - 30 * ((t * .6 + i * .3) % 1), 90 - 18 * i, '#FFFFFF') for i in range(3)]
def stars_(c, t, x, y, w_, h_, n=8, col='#FFF0A8', o=30): [star(c, x + w_ * a, y + h_ * b, 7 + 11 * d * abs(math.sin(t * 2.5 + i)), t, col) for i, (a, b, d) in enumerate(RND[o:o + n])]
def zlab(c, s_, x, y, sz=44, col='#FFFFFF'): txt(c, s_, x, y, sz, col)
def kuntiw(c, t, e, pose=None): woman(c, t, e, pose, 'kunti'); inhead(c, t, e); ell(c, 0, HEAD_Y - 46, 12, 12); c.set_source_rgba(*rgb('#DDA57A')); c.fill(); c.restore()
CAST['kunti'] = (kuntiw, ())
dharma_ = royal('#FFFFFF', '#E0D8C0', ('#F2D0A0', '#D0A878'), 0, gem='#FFFFFF')
def dharma(c, t, e, pose=None): glow(c, 0, -260, 520, '#FFE9A0', .9); dharma_(c, t, e, pose)
CAST['dharma'] = (dharma, ())
def soldiers(c, t, x0=60, x1=1020, rows=4, y0=1300, col='#B8862E', s0=.34):
    for r in range(rows):
        y = y0 + r * 92; s = s0 + r * .05; n = 9 - r
        for i in range(n):
            x = lerp(x0, x1, (i + .5) / n); c.save(); c.translate(x, y + 5 * abs(math.sin(t * 4 + i + r))); c.scale(s, s); line(c, [(110, 0), (110, -470)], '#7A4A2E', 14); c.move_to(110, -520); c.line_to(132, -460); c.line_to(88, -460); c.close_path(); fs(c, '#C8CDD6', 5); rrect(c, -64, -224, 128, 200, 30); fs(c, col, 7); ell(c, 0, -300, 100, 98); fs(c, SK2[0], 7); spath(c, [(-108, -310), (-90, -390), (0, -430), (90, -390), (108, -310), (0, -340)]); fs(c, '#9A6A2A', 7); [(ell(c, sd * 38, -288, 13, 17), c.set_source_rgba(*rgb('#2A1610')), c.fill()) for sd in (-1, 1)]; c.restore()
def flames(c, t, x0, x1, y, h_=260, n=9):
    for lay, (col, k_) in enumerate((('#E8402E', 1), ('#F59A2A', .7), ('#FFE27A', .4))):
        for i in range(n): x = lerp(x0, x1, (i + .5) / n); w_ = (x1 - x0) / n * .9 * (1 - .15 * lay); hh = h_ * k_ * (.75 + .3 * math.sin(t * 7 + i * 1.9 + lay)); c.move_to(x - w_ / 2, y); c.curve_to(x - w_ / 2, y - hh * .5, x - 8, y - hh * .6, x + 14 * math.sin(t * 5 + i), y - hh); c.curve_to(x + 10, y - hh * .6, x + w_ / 2, y - hh * .5, x + w_ / 2, y); c.close_path(); c.set_source_rgba(*rgb(col)); c.fill()
def callcard(name, stat, k, red=0):
    if k <= 0: return None
    key = ('call', name, stat, round(k, 2))
    if key not in _cache:
        im = Image.new('RGBA', (560, 860), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((10, 10, 550, 850), radius=70, fill=(24, 26, 38, 255), outline=(10, 10, 16, 255), width=10); d.rounded_rectangle((34, 40, 526, 820), radius=48, fill=(44, 62, 84, 255)); d.ellipse((170, 130, 390, 350), fill=(232, 168, 92, 255)); d.text((280, 240), name[0], font=F(150), fill=(255, 255, 255, 255), anchor='mm'); d.text((280, 430), name, font=F(66), fill=(255, 255, 255, 255), anchor='mm'); d.text((280, 510), stat, font=F(50), fill=(255, 120, 120, 255) if red else (190, 214, 230, 255), anchor='mm'); d.ellipse((210, 630, 350, 770), fill=(226, 58, 66, 255)); d.rounded_rectangle((240, 688, 320, 714), radius=12, fill=(255, 255, 255, 255)); _cache[key] = (to_bgra(im).astype(np.float32) * k).astype(np.uint8)
    return _cache[key]
def note_(c, x, y, r_, s=1, col='#B8A0C8'): c.save(); c.translate(x, y); c.rotate(r_); c.scale(s, s); spath(c, [(-120, -52), (-60, -60), (0, -50), (60, -60), (120, -50), (124, 0), (116, 52), (50, 46), (0, 56), (-60, 46), (-118, 54), (-126, 0)]); fs(c, col, 5); ell(c, 60, -2, 26, 30); c.set_source_rgba(*rgb(tone(col, .78))); c.fill(); [line(c, pts, tone(col, .72), 4) for pts in ([(-96, -40), (-70, 38)], [(-30, -48), (-14, 44)], [(-110, 10), (-40, 0)])]; c.restore()
def chai(c, x, y, s, t): c.save(); c.translate(x, y); c.scale(s, s); wisp(c, 0, -40, 120, t, .35, 6, .8); c.move_to(-28, -36); c.line_to(28, -36); c.line_to(20, 36); c.line_to(-20, 36); c.close_path(); fs(c, '#C8783A', 5); c.move_to(-29, -36); c.line_to(29, -36); c.line_to(27, -22); c.line_to(-27, -22); c.close_path(); fs(c, '#EAF2F4', 4); c.restore()
def katora(c, x, y, s=1, t=0): c.save(); c.translate(x, y); c.scale(s, s); c.move_to(-110, 0); c.curve_to(-100, 90, 100, 90, 110, 0); c.close_path(); fs(c, '#D9A93E', 7); ell(c, 0, 0, 110, 28); fs(c, '#B98420', 6); ell(c, 3 * math.sin(t * 3), 2, 98, 21); fs(c, '#F2C04A', 3); ell(c, -34, -4, 26, 5); c.set_source_rgba(1, 1, 1, .7); c.fill(); c.restore()
def ghar_(c, x, y, s=1):      # a whole household to balance on a head
    c.save(); c.translate(x, y); c.scale(s, s); c.rectangle(-110, -130, 220, 130); fs(c, '#E8B07A', 6); c.move_to(-150, -122); c.line_to(0, -240); c.line_to(150, -122); c.close_path(); fs(c, '#C8503A', 6); rrect(c, -26, -84, 52, 84, 6); fs(c, '#6E4434', 5); [(rrect(c, x_, -92, 40, 40, 5), fs(c, '#FFE6A8', 4)) for x_ in (-88, 48)]; c.restore()
def globe(c, x, y, r_, t):
    ell(c, x, y, r_, r_); fs(c, '#4E9AD0', 9); c.save(); ell(c, x, y, r_ - 4, r_ - 4); c.clip()
    for i in range(6): a = i * 1.05 + t * .5; ell(c, x + math.cos(a) * r_ * .66, y + math.sin(a) * r_ * .66, r_ * (.2 + .07 * (i % 3)), r_ * (.16 + .05 * (i % 2)), a); fs(c, '#6EB45A', 5)
    ell(c, x + r_ * .5, y + r_ * .3, r_ * .9, r_ * 1.1); c.set_source_rgba(0, 0, .2, .13); c.fill(); c.restore()
