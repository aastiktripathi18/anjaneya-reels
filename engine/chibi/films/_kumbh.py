# one slipped word
def sleepk(c, t, x=540, y=1500, s=1.5): put(c, x + 300, kumbhk, t, ex(eyes='closed', mouth='o' if math.sin(t * 1.8) > 0 else 'smile'), dict(shadow=0), s=s, y=y, rot=-1.5)
def bedk(c, t, k, t0): rrect(c, -20, 1500, 1120, 130, 26); fs(c, '#7A4524', 8); rrect(c, 10, 1450, 1060, 90, 34); fs(c, '#C8505A', 6); rrect(c, 40, 1360, 330, 120, 50); fs(c, '#FBF0D8', 6); sleepk(c, t, 640, 1430, 1.4); rrect(c, 580, 1350, 490, 200, 60); fs(c, '#5A6EB8', 7); [(ell(c, 630 + i * 95, 1420 + 46 * (i % 2), 15, 15), c.set_source_rgba(*rgb('#F2C23C')), c.fill()) for i in range(5)]; zzz(c, 430, 1150, t)
def tongue(c, t, k, t0):
    c.save(); c.identity_matrix(); c.rectangle(0, 0, W, H); c.set_source_rgba(*rgb(tone('#8A9A6A', .95))); c.fill(); ell(c, 540, 1130, 480, 560); fs(c, '#4A141C', 14); c.save(); ell(c, 540, 1130, 473, 553); c.clip()
    for i in range(-3, 4): rrect(c, 540 + i * 138 - 64, 500, 128, 190, 26); fs(c, '#FFFDF0', 7)
    for sd in (-1, 1): c.move_to(540 + sd * 250, 640); c.line_to(540 + sd * 300, 860); c.line_to(540 + sd * 350, 640); c.close_path(); fs(c, '#FFFDF0', 7)
    ell(c, 540, 1640, 400, 330); fs(c, '#E8707A', 9); line(c, [(540, 1400), (540, 1690)], '#C8505A', 10); glow(c, 540, 1180, 420, '#FFFFFF', .75); c.restore(); put(c, 540, saras, t, ex(eyes='happy', mouth='smile'), {}, s=1.05, y=1440); c.restore()
def gaddi(c, t, k, t0): glow(c, 540, 1200, 520, '#FFE08A', .7); throne(c, 540, 1560); stars_(c, t, 240, 900, 600, 600, 9)
def bed2(c, t, k, t0): rrect(c, 130, 1430, 820, 130, 26); fs(c, '#7A4524', 8); rrect(c, 160, 1370, 760, 100, 34); fs(c, '#5A6EB8', 6); rrect(c, 190, 1280, 280, 120, 50); fs(c, '#FBF0D8', 6); zzz(c, 560, 1200, t)
def laddu(c, t, k, t0): table(c, 40, 1040, 1500); [(ell(c, 190 + i * 100 + (j % 2) * 50, 1470 - j * 62, 46, 42), fs(c, '#F2A83A', 6)) for j in range(3) for i in range(8 - j) if not 300 < 190 + i * 100 + (j % 2) * 50 < 800 or j == 0]
def firework(c, t):
    night(c, t)
    for i, (a, b, d) in enumerate(RND[200:209]):
        u = ((t * .55 + a) % 1); x, y = 80 + b * 920, 380 + d * 480; col = ('#FF5A7A', '#FFD24A', '#5AD07A', '#5AB4FF', '#FF9A3A')[i % 5]
        for j in range(14): an = j * math.tau / 14; r_ = 170 * sm(u); line(c, [(x + math.cos(an) * r_ * .55, y + math.sin(an) * r_ * .55 + 40 * u * u), (x + math.cos(an) * r_, y + math.sin(an) * r_ + 60 * u * u)], col, 8 * (1 - u) + .5)
        glow(c, x, y, 200 * u + 20, col, .35 * (1 - u))
BG['fw'] = firework
def devs(c, t): heaven(c, t)
S(0, 'palace', 1160, 1.7, [A('kumbhk', 540, 'shock')], pill=[('Ek galat shabd', 76, 330)], still=1)
S(w(0, 3), 'palace', 1250, 1.05, [], post=bedk, pill=[('6 mahine ki neend', 72, 330)])
S(ST[1] - .2, 'forest', 1170, 1.45, [A('kumbhk', 540, 'shut', pose=dict(armL=-.35, armR=.35))], post=lambda c, t, k, t0: glow(c, 540, 1300, 460, '#FFE08A', .35), fade=.4)
S(w(1, 9), 'heaven', 1210, 1.2, [], post=gaddi, pill=[('Indra ki gaddi', 68, 330)], fade=.3)
S(ST[2] - .15, 'heaven', 1185, 1.0, [A('indra', 540, 'shock', s=1.1, y=1590, sweat=1), A('lakshman', 220, 'shock', s=.95, y=1590, look=(.6, 0)), A('yudhi', 860, 'shock', s=.95, y=1590, look=(-.6, 0))], fade=.3)
S(w(2, 7), 'void', 1130, 1.05, [A('saras', 540, 'soft', s=1.4, y=1700)], fade=.4, pill=[('Maa Saraswati', 66, 330)])
S(w(2, 9), 'none', 1000, 1.0, [], post=tongue, fade=.2)
S(ST[3] - .15, 'heaven', 1155, 1.7, [A('brahma', 540, 'happy', talk_='B', pose=dict(armR=-1.9))])
S(ST[4] - .1, 'forest', 1155, 1.85, [A('kumbhk', 540, 'proud', talk_='Q')], pill=[('Nidrasan?!', 84, 330, w(4, 1))])
S(ST[5] - .1, 'heaven', 1155, 1.7, [A('brahma', 540, 'shut', talk_='B', pose=dict(armR=-2.4))], post=lambda c, t, k, t0: glow(c, 610, 1000, 500 * sm(k * 2), '#FFF3C0', .7))
S(ST[6] - .15, 'heaven', 1210, 1.2, [], post=gaddi, pill=[('Indrasan ❌', 76, 330)])
S(w(6, 3), 'night', 1290, 1.2, [], post=bed2, pill=[('Nidrasan 😴', 76, 330)])
S(ST[7] - .2, 'palace', 1250, 1.05, [], post=bedk, pill=[('6 mahine', 80, 330)])
S(w(7, 7), 'palace', 1190, 1.1, [A('kumbhk', 540, 'happy', s=1.45, y=1640, pose=dict(armL=1.2, armR=-1.2))], post=laddu, pill=[('Bas 1 din', 80, 330)])
S(ST[8] - .3, 'fw', 1190, 1.1, [A('son', 260, 'happy', look=(.3, -.8)), A('biwi', 800, 'happy', look=(-.3, -.8)), A('girl', 535, 'happy', s=.75, look=(0, -.8), pose=dict(armL=2.3, armR=-2.3))], fade=.5, pill=[('Happy New Year 2027', 72, 330)])
S(w(8, 7), 'fw', 1160, 1.8, [A('son', 540, 'shut', pose=dict(armL=-.4, armR=.4))])
S(w(8, 11), 'fw', 1160, 1.8, [A('biwi', 540, 'soft', look=(0, -.6))])
def EN_(t, **o): S(t, 'fw', 1190, 1.1, [A('son', 260, 'happy', look=(.5, 0)), A('biwi', 800, 'happy', look=(-.5, 0)), A('girl', 535, 'happy', s=.75)], **o)
EN_(ST[9] - .3); EN_(w(9, 4), pill=[('Aapka 1 shabd?', 84, 340)]); EN_(EN[9] + .15, ov=lambda o, t, k, t0: cards(o, t, t0))
def cues():
    dump('Kumbhkaran ka ek galat shabd', [q(.3, 'thud', .5), q(w(0, 3), 'swell', .3), q(ST[1], 'wind', .3), q(w(1, 9), 'shimmer', .5), q(w(2, 7), 'chimes', .5), q(w(2, 9), 'pop', .5), q(w(4, 1), 'thud', .5), q(ST[5], 'ghanta', .5), q(ST[6], 'shimmer', .4), q(w(6, 3), 'pop', .5), q(w(7, 7), 'bell', .4), q(ST[8] - .2, 'chimes', .5), q(ST[8] + .7, 'shimmer', .4), q(w(9, 4), 'pop', .5), q(EN[9] + .2, 'chimes', .4)],
        [bed_('kumbh', 0, None, -30, .2, 1.5), bed_('om', w(2, 7) - .1, ST[4], -34), bed_('bansuri', w(2, 7), ST[4], -33, .5, .8)], ['Ramayana, Uttara Kanda 10', 'Indrasan / Nidrasan wordplay: lok katha'])
MUS = (84, 2, [(0, .6, .1, .3), (2, .55, .35, 0), (4, .65, .2, .4), (7, .6, .3, .3), (8, .75, .55, .55)])
