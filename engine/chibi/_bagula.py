# kaushik, bagula aur grihini
def daal(c): line(c, [(1120, 1000), (760, 985), (560, 1010)], INK, 40); line(c, [(1120, 1000), (760, 985), (560, 1010)], '#8A5430', 28); [(ell(c, x, y, 40, 26), fs(c, '#4E9A44', 5)) for x, y in ((590, 990), (900, 960), (1000, 1030))]
def dhuan(c, x, y, t, a=1): [(ell(c, x + 26 * math.sin(t * 2 + i * 1.7), y - ((t * 130 + i * 70) % 420), 26 + 12 * d, 24 + 10 * d), c.set_source_rgba(.3, .28, .32, .4 * a * (1 - ((t * 130 + i * 70) % 420) / 420)), c.fill()) for i, (_, b, d) in enumerate(RND[:7])]
def aag(c, x, y, t, s=1): c.save(); c.translate(x, y); c.scale(s, s); [(spath(c, [(-60 + i * 30, 0), (-52 + i * 30 + 10 * math.sin(t * 14 + i), -90 - 40 * abs(math.sin(t * 9 + i * 2))), (-20 + i * 30, 0)]), c.set_source_rgba(*rgb('#FF8A2A' if i % 2 else '#FFC83A', .95)), c.fill()) for i in range(5)]; c.restore()
def H0(c, t, k, t0):
    daal(c); jhat(c, t, .32, 10); f_ = clamp((t - .55) / .45); y = 990 + 600 * f_ * f_; b_ = t > .38
    if .22 < t < .75: [(c.move_to(330 + sd * 58, 1270), c.line_to(650 + sd * 20, 900), c.set_source_rgba(1, .35, .15, .85), c.set_line_width(16 - 6 * abs(math.sin(t * 40))), c.stroke()) for sd in (-1, 1)]
    ang('kaushik', c, t, 330, 'angry', None, None, 1.2, 1600, look=(.8, -.9)); (dhuan(c, 690, min(y, 1590) - 80, t) if b_ else None); bagula(c, 660, min(y, 1610), 1.0, t, b_, 1.5 * f_ if f_ < 1 else 1.5); (aag(c, 640, min(y, 1600) - 20, t, 1.3) if .35 < t < 1.1 else None); burst_(c, 690, 850, (t - .34) / .35, '#FFD75A', 80, 300, 12, 18)
S(0, 'forest', 1105, 1.1, [], post=H0, pill=P1('Ek nazar mein jala diya?!', 70), still=1)
S(w(0, 5) - .1, 'forest', 1185, 1.75, [A('kaushik', 440, 'shock', look=(.8, .7))], post=lambda c, t, k, t0: (dhuan(c, 730, 1500, t), bagula(c, 720, 1560, .8, t, 1, 1.5)), pill=P1('Ek nazar mein jala diya?!', 70), still=1)
S(ST[1] - .2, 'forest', 1165, 1.75, [A('kaushik', 540, 'proud', look=(0, -.2))], pill=[('Kaushik', 66, 330)])
S(w(1, 4) - .1, 'himalaya', 1200, 1.3, [A('kaushik', 540, 'shut', pose=dict(clasp=1, armL=-.4, armR=.4), mouth='flat')], post=lambda c, t, k, t0: glow(c, 540, 1300, 500, '#FFE08A', .35), fade=.4)
S(w(1, 7) - .1, 'forest', 1155, 1.95, [A('kaushik', 540, 'proud', look=(.2, -.3))], pill=[('Mujhse bada koi nahi', 68, 330, w(1, 11))], fade=.3)
S(ST[2] - .2, 'gaon', 1200, 1.2, [A('kaushik', (260, 560), 'proud', s=1.1, walk=1, look=(.7, 0))], post=None or (lambda c, t, k, t0: None), cx=620, fade=.4)
S(w(2, 7) - .1, 'gaon', 1180, 1.5, [A('kaushik', 620, 'flat', look=(.7, 0), pose=dict(armR=-1.0))], post=lambda c, t, k, t0: bowl(c, 742, 1410, .55, 0, t, 0), cx=700, pill=[('"Rukiye, aati hoon"', 70, 330, w(2, 11))])
S(ST[3] - .2, 'hut', 1200, 1.3, [A('kisaan', 740, 'half', look=(-.4, .5), s=1.0), A('grihi', 340, 'soft', look=(.7, .3), pose=dict(armR=-1.1))], post=lambda c, t, k, t0: (table(c, 460, 1010, 1520), sthali(c, 730, 1504, .8, 1), spoon(c, 520, 1390, -.6 + .2 * math.sin(t * 4), 1)))
S(w(3, 11) - .1, 'gaon', 1180, 1.5, [A('kaushik', 640, 'angry', look=(.7, 0))], cx=680)
S(w(3, 14) - .1, 'gaon', 1155, 1.95, [A('kaushik', 640, 'angry', look=(.4, 0))], cx=640, post=lambda c, t, k, t0: (dim(c, .9, .1, .05, .1 + .16 * k), [dhuan(c, 640 + sd * 90, 1010, t + sd, .9) for sd in (-1, 1)]))
S(ST[4] - .15, 'gaon', 1155, 2.0, [A('kaushik', 640, 'angry', talk_='K', look=(.4, 0), pose=dict(armR=-2.0))], cx=640)
S(ST[5] - .15, 'hut', 1165, 1.8, [A('grihi', 540, 'soft', talk_='W', look=(-.4, 0), brow=0)])
S(w(5, 4) - .1, 'gaon', 1190, 1.35, [A('kaushik', 470, 'shock', look=(.7, 0)), A('grihi', 850, 'ok', talk_='W', look=(-.6, 0))], cx=660, pill=[('Main bagula nahi hoon', 70, 330, w(5, 6))])
S(ST[6] - .15, 'gaon', 1155, 1.95, [], cx=640, post=lambda c, t, k, t0: ang('kaushik', c, t, 640 + 5 * math.sin(t * 45), 'shock', None, None, 1.15, None, look=(.4, 0), sweat=1))
S(w(6, 5) - .1, 'forest', 1200, 1.3, [], post=lambda c, t, k, t0: (dhuan(c, 560, 1500, t), bagula(c, 540, 1580, 1.1, t, 1, 1.5), dim(c, .2, .2, .35, .45)), pill=[('Ise kaise pata?', 74, 330, w(6, 9))], fade=.2)
S(ST[7] - .3, 'void', 1130, 1.0, [A('grihi', 540, 'shut', talk_='W', s=1.35, y=1720)], fade=.4, ov=lambda o, t, k, t0: place(o, verse(t, 7, [['क्रोधः', 'शत्रुः'], ['शरीरस्थो', 'मनुष्याणाम्']], 'Mahabharat, Van Parva 206.32', '', 999), 190))
def krodh(c, t, k, t0): g = .5 + .5 * math.sin(t * 7); glow(c, 540, 1420, 260, '#FF4A2A', .5 + .35 * g); aag(c, 540, 1452, t, .8 + .1 * g)
S(w(7, 4) - .1, 'void', 1190, 1.6, [A('kaushik', 540, 'sad', look=(0, .7))], post=krodh, fade=.3, pill=[('Gussa', 92, 330, w(7, 13))])
S(ST[8] - .15, 'gaon', 1190, 1.4, [A('kaushik', 470, 'sad', look=(.6, .3)), A('grihi', 830, 'soft', talk_='W', look=(-.6, 0))], cx=650, fade=.3)
S(w(8, 5) - .1, 'hut', 1190, 1.45, [A('grihi', 480, 'soft', talk_='W', look=(.6, .4), pose=dict(armR=-1.0))], post=lambda c, t, k, t0: (glow(c, 500, 1250, 620, '#FFE08A', .5), rrect(c, 640, 1500, 230, 70, 12), fs(c, '#8A5A42', 6), aag(c, 755, 1506, t, .7), ell(c, 755, 1410, 84, 40), fs(c, '#5A5450', 6), rotic(c, 755, 1392, .75), wisp(c, 755, 1360, 160, t, .4, 7, .8)), fade=.3, pill=P1('Uska tap: ye rasoi', 70))
S(ST[9] - .3, 'ghar', 1185, 1.6, [A('bhaib', 540, 'flat', look=(0, .6), pose=dict(armL=-.5, armR=.5))], post=lambda c, t, k, t0: (kitaab(c, 540, 1420, .8, 1) if t < w(9, 5) else kitaab(c, 540, 1450, .8, 0)), fade=.6)
S(ST[10] - .2, 'rasoi', 1190, 1.35, [A('maa', 520, 'half', look=(.6, .5), pose=dict(armR=-.9), mouth='flat')], post=lambda c, t, k, t0: (wisp(c, 760, 1090, 180, t, .4, 7, .8)), fade=.3)
S(w(10, 4) - .1, 'rasoi', 1150, 1.3, [A('maa', 720, 'half', look=(-.5, .4), mouth='flat')], post=lambda c, t, k, t0: (vig_(c, .22), ghadip(c, 330, 900, 120, 5, 0, t)), pill=P1('Subah 5 baje se', 70))
S(w(10, 10) - .1, 'ghar', 1200, 1.35, [A('bhaib', 330, 'angry', look=(.7, .1), mouth='o', pose=dict(armR=-1.6)), A('maa', 760, 'sad', look=(-.4, .7))], post=lambda c, t, k, t0: sthali(c, 545, 1530, .6, 1), pill=[('"Namak kam hai!"', 78, 330, w(10, 14))], fade=.2)
S(ST[11] - .3, 'rasoi', 1190, 1.35, [A('bhaib', 330, 'cry', look=(.7, 0), pose=dict(armR=-1.05)), A('maa', 770, 'shock', look=(-.6, .1))], post=lambda c, t, k, t0: gilaas(c, 478, 1370, .9), fade=.4)
S(w(11, 8) - .1, 'rasoi', 1165, 1.8, [A('bhaib', 540, 'joycry', look=(.4, 0))], pill=[('Maa, baith jaao', 76, 330)])
S(ST[12] - .15, 'rasoi', 1165, 1.85, [A('maa', 540, 'joycry', talk_='M', look=(-.4, 0), eyes='happy')])
def EN_(t, **o): S(t, 'rasoi', 1185, 1.25, [A('maa', 720, 'happy', look=(-.6, 0), s=1.2), A('bhaib', 320, 'happy', look=(.6, 0), s=1.15)], pre=lambda c, t, k, t0: glow(c, 720, 1200, 520, '#FFE08A', .7), post=lambda c, t, k, t0: gilaas(c, 560, 1380, .8), **o)
EN_(ST[13] - .4, fade=.4, pill=[('Jiska tap koi dekhta nahi', 64, 340)]); EN_(w(13, 5) - .1, pill=[('Aaj unhe bitha dijiye ❤', 66, 340)]); EN_(EN[13] + .15, ov=lambda o, t, k, t0: cards(o, t, t0))
def cues():
    dump('Main bagula nahi hoon', [q(.22, 'whoosh', .6), q(.36, 'slam', .5), q(.98, 'thud', .5), q(ST[1], 'bell', .35), q(w(2, 11), 'tock', .35), q(w(3, 14), 'heartbeat', .5), q(ST[5], 'tock', .3), q(w(5, 6), 'thud', .4), q(w(6, 5), 'wind', .4), q(ST[7] - .2, 'ghanta', .55), q(w(7, 13), 'heartbeat', .5), q(w(8, 5), 'shimmer', .45), q(w(9, 5), 'thud', .4), q(w(10, 4), 'tock', .4), q(w(10, 14), 'slam', .3), q(w(11, 2), 'tock', .35), q(w(11, 8), 'chimes', .45), q(ST[13], 'pop', .4), q(EN[13] + .2, 'chimes', .4)],
        [bed_('bagula', 0, None, -30, .2, 1.5), bed_('om', ST[7] - .3, w(7, 4), -33), bed_('bansuri', ST[8], ST[9] - .3, -33, .8, 1.2), bed_('bansuri', ST[11], None, -34, .8, 1.5)], ['Mahabharat, Van Parva 206'])
MUS = (68, -2, [(0, .55, .45, .1), (1, .5, .4, .1), (3, .5, .4, .1), (4, .3, .55, 0), (5, .45, .45, .1), (6, .3, .55, 0), (7, .45, .55, .2), (8, .55, .5, .3), (9, .35, .45, 0), (11, .55, .5, .25), (12, .7, .5, .5), (13, .75, .6, .55)])
