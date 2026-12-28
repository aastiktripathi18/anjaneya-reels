# the necklace that had no Ram in it
def haar(c, x, y, s=1, t=0, n=17, sparkle=1):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(n): u = i / (n - 1); a = math.pi * (1.08 - 1.16 * u); ell(c, 190 * math.cos(a), 170 * math.sin(a), 19, 19); fs(c, '#FFF9EC', 4); ell(c, 190 * math.cos(a) - 5, 170 * math.sin(a) - 6, 5, 5); c.set_source_rgba(1, 1, 1, 1); c.fill()
    ell(c, 0, 210, 34, 40); fs(c, '#D2343E', 6); ell(c, 0, 210, 18, 22); fs(c, '#F2C23C', 3); c.restore()
    if sparkle: stars_(c, t, x - 240 * s, y - 60 * s, 480 * s, 330 * s, 7)
def moti(c, x, y, r_=20): ell(c, x, y, r_, r_); fs(c, '#FFF9EC', 4); ell(c, x - r_ * .3, y - r_ * .3, r_ * .28, r_ * .28); c.set_source_rgba(1, 1, 1, 1); c.fill()
def darbar(c, t): palace(c, t)
def rajya(c, t, k, t0): throne(c, 540, 1500)
def floorm(c, t, k, t0):
    for i, (a, b, d) in enumerate(RND[80:98]): x, y = 60 + a * 960, 1590 + b * 160; c.save(); c.translate(x, y); [(c.new_path(), c.arc(sd * 6, 0, 15, 0 if sd > 0 else math.pi, math.pi if sd > 0 else math.tau), c.close_path(), fs(c, '#FFF9EC', 3.5)) for sd in (-1, 1)]; c.restore()
def todna(c, t, k, t0): 
    floorm(c, t, k, t0); moti(c, 540, 1264, 26)
    u = (t * .8) % 1; x, y = 640 + 330 * u, 1300 - 420 * u * (1 - u) * 2 + 330 * u; moti(c, x, y, 18)
def bigmoti(c, t, k, t0):
    c.save(); c.identity_matrix(); void(c, t, 1); glow(c, 540, 1100, 640, '#FFF3D0', .6); g_ = 60 + 60 * sm(k * 2)
    for sd in (-1, 1): c.save(); c.translate(sd * g_, 0); c.rectangle(540 if sd > 0 else 0, 500, 540, 1300); c.clip(); ell(c, 540, 1100, 330, 330); fs(c, '#FFF9EC', 12); ell(c, 420, 960, 70, 60); c.set_source_rgba(1, 1, 1, 1); c.fill(); c.restore(); line(c, [(540 + sd * g_, 772), (540 + sd * g_ - 16, 940), (540 + sd * g_ + 12, 1100), (540 + sd * g_ - 14, 1270), (540 + sd * g_, 1428)], '#8A6A4A', 12)
    c.restore()
C2 = ['lok', 'yudhi', 'bhima']
S(0, 'palace', 1165, 1.65, [A('hanuman', 540, 'ok', look=(0, .6), pose=dict(armL=-.4, armR=.4))], post=lambda c, t, k, t0: haar(c, 540, 1345, .5, t), pill=[('Sabse mehenga haar', 70, 330)], still=1)
S(w(0, 9) - .1, 'palace', 1165, 1.75, [A('hanuman', 540, 'angry', look=(0, .5), mouth='grin', pose=dict(armL=-1.7, armR=1.7))], post=lambda c, t, k, t0: (moti(c, 540, 1264, 26), floorm(c, t, k, t0)), pill=[('Tod kyun diya?!', 78, 330)])
S(ST[1] - .2, 'palace', 1180, 1.05, [A('ram', 390, 'soft', s=1.1, y=1510), A('sita', 690, 'soft', s=1.05, y=1510), A('hanuman', 920, 'shut', s=.75, y=1640, look=(-.6, -.6), pose=dict(armL=-.4, armR=.4)), A('lakshman', 160, 'soft', s=.85, y=1560)], pre=rajya, fade=.4, pill=[('Rajyabhishek', 62, -330)])
S(w(1, 6), 'palace', 1165, 1.7, [A('sita', 540, 'happy', pose=dict(armL=-.4, armR=.4))], post=lambda c, t, k, t0: haar(c, 540, 1345, .5, t))
S(w(1, 13), 'palace', 1180, 1.35, [A('sita', 320, 'soft', look=(.7, .1), pose=dict(armR=-1.1)), A('hanuman', 750, 'joycry', look=(-.7, .1), pose=dict(armL=1.1))], post=lambda c, t, k, t0: haar(c, 525, 1290, .5, t))
S(ST[2] - .2, 'palace', 1200, 1.4, [A('hanuman', 540, 'ok', look=(0, .5), pose=dict(armL=-.5, armR=.5))], post=todna)
S(w(2, 5), 'none', 1000, 1.0, [], post=bigmoti, fade=.2, pill=[('Andar kya hai?', 72, 330)])
S(w(2, 7), 'palace', 1200, 1.4, [A('hanuman', 540, 'sad', look=(.6, .5), pose=dict(armL=-.4, armR=-1.4))], post=todna)
S(ST[3] - .15, 'palace', 1190, 1.15, [A('lok', 540, 'shock', talk_='L', s=1.2, pose=dict(armL=1.2, armR=-1.2)), A('yudhi', 190, 'shock', s=.9, look=(.7, 0), y=1540), A('bhima', 890, 'shock', s=.9, look=(-.7, 0), y=1540)])
S(ST[4] - .2, 'palace', 1155, 1.75, [A('hanuman', 540, 'soft', talk_='H', look=(-.3, .2))])
S(w(4, 8), 'palace', 1155, 1.95, [A('hanuman', 540, 'soft', talk_='H', brow=-.6, tears=.3)], pill=[('Jismein Ram nahi...', 66, 330)])
S(ST[5] - .2, 'palace', 1165, 1.7, [A('lok', 540, 'proud', talk_='L', pose=dict(armR=-1.3))])
S(ST[6] - .3, 'palace', 1165, 1.65, [A('hanuman', 540, 'shut', pose=dict(armL=-.9, armR=.9))])
S(w(6, 4), 'void', 1170, 1.35, [], post=lambda c, t, k, t0: put(c, 540, hanuman, t, ex(eyes='closed', mouth='smile', tears=.7, blush=.7), dict(chest=.12 + .95 * sm((t - t0) / 1.6), armL=1.15, armR=-1.15), s=1.25, y=1640), fade=.5)
S(ST[7] - .4, 'palace', 1190, 1.1, [A('lok', 540, 'joycry', s=1.1, look=(0, -.2), pose=dict(armL=-.4, armR=.4)), A('yudhi', 200, 'joycry', s=.95, look=(.5, 0), pose=dict(armL=-.4, armR=.4)), A('bhima', 880, 'joycry', s=.95, look=(-.5, 0), pose=dict(armL=-.4, armR=.4))], fade=.4)
S(w(7, 5), 'palace', 1190, 1.35, [], pre=lambda c, t, k, t0: (glow(c, 540, 1200, 500, '#FFE08A', .5), haar(c, 540, 1150, 1.35, t)), pill=[('Keemat?', 76, 330)])
S(w(7, 12) - .1, 'void', 1160, 1.7, [], post=lambda c, t, k, t0: put(c, 540, hanuman, t, ex(eyes='happy', mouth='smile', tears=.5, blush=.7), dict(chest=1.05, armL=1.15, armR=-1.15), s=1.15, y=1600), fade=.3)
S(ST[8] - .4, 'palace', 1180, 1.05, [A('ram', 390, 'happy', s=1.1, y=1510), A('sita', 690, 'happy', s=1.05, y=1510), A('hanuman', 910, 'joycry', s=.8, y=1640, look=(-.6, -.6), pose=dict(armL=-.4, armR=.4)), A('lakshman', 160, 'soft', s=.85, y=1560)], pre=rajya, fade=.4)
S(w(8, 7), 'palace', 1180, 1.05, [A('ram', 390, 'happy', s=1.1, y=1510), A('sita', 690, 'happy', s=1.05, y=1510), A('hanuman', 910, 'happy', s=.8, y=1640, look=(-.6, -.6), pose=dict(armL=-.4, armR=.4)), A('lakshman', 160, 'soft', s=.85, y=1560)], pre=rajya, pill=[('Likhiye: Jai Shri Ram 🙏', 68, 340)])
S(EN[8] + .15, 'palace', 1180, 1.05, [A('ram', 390, 'happy', s=1.1, y=1510), A('sita', 690, 'happy', s=1.05, y=1510), A('hanuman', 910, 'happy', s=.8, y=1640, look=(-.6, -.6), pose=dict(armL=-.4, armR=.4)), A('lakshman', 160, 'soft', s=.85, y=1560)], pre=rajya, ov=lambda o, t, k, t0: cards(o, t, t0))
def cues():
    dump('Hanuman ne haar tod diya', [q(.3, 'shimmer', .5), q(w(0, 10), 'thud', .5), q(w(0, 10) + .4, 'tock', .4), q(ST[1] - .2, 'ghanta', .45), q(w(1, 13), 'chimes', .4), *[q(ST[2] + .2 + i * .6, 'tock', .4) for i in range(3)], q(w(2, 5), 'pop', .4), q(w(2, 8), 'tock', .4), q(ST[5], 'thud', .3), q(w(6, 4), 'swell', .4), q(w(6, 6), 'ghanta', .6), q(w(6, 6) + .3, 'shimmer', .6), q(w(7, 12), 'shimmer', .4), q(w(8, 7), 'pop', .4), q(EN[8] + .2, 'chimes', .4)],
        [bed_('hanu', 0, None, -30, .2, 1.5), bed_('om', w(6, 4), ST[8], -31), bed_('bansuri', w(6, 6), ST[8], -31, .8, 1.2)], ['Valmiki Ramayana, Yuddha Kanda 128 (Sita ka haar)', 'Moti todna: lok-parampara'])
MUS = (74, 2, [(0, .6, .15, .3), (2, .55, .3, 0), (4, .55, .4, .2), (5, .35, .35, 0), (6, .3, .6, 0), (7, .6, .6, .4), (8, .75, .65, .6)])
