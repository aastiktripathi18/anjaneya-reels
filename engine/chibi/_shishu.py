# Krishna counts
def cnt(o, n_, col=(255, 220, 90, 255), y=285, sz=220): return place(o, num(n_, sz, col), y)
def abuse(c, t, x0=300, n=7):
    for i in range(n): u = (t * .9 + i / n) % 1; x = lerp(x0, x0 + 420, u); y = 1230 - 60 * math.sin(i * 2.1) - 40 * math.sin(u * math.pi); c.save(); c.translate(x, y); c.rotate(math.sin(i * 3) * .4); c.scale(.6 + .5 * u, .6 + .5 * u); spath(c, [(-42, -26), (0, -36), (42, -26), (48, 0), (42, 26), (0, 34), (-42, 26), (-48, 0)]); fs(c, '#D2343E' if i % 2 else '#8E2EA0', 5); [line(c, pts, '#FFFFFF', 7) for pts in ([(-20, -12), (-4, 10)], [(-4, -12), (-20, 10)], [(10, -12), (10, 4)])]; ell(c, 10, 14, 4, 4); c.set_source_rgba(1, 1, 1, 1); c.fill(); c.restore()
def cc(a, b, t0_, t1_): return lambda o, t, k, t0: cnt(o, int(lerp(a, b, clamp((t - t0_) / (t1_ - t0_)))))
S(0, 'palace', 1200, 1.25, [A('shishu', 260, 'angry', mouth='o', look=(.7, 0), pose=dict(armR=-1.4)), A('krishna', 800, 'half', look=(-.4, 0), s=1.12)], post=lambda c, t, k, t0: abuse(c, t, 380), ov=cc(1, 24, 0, 4.3), still=1)
S(w(0, 11) - .1, 'palace', 1125, 1.6, [A('krishna', 540, 'half', look=(-.4, 0))], ov=cc(25, 38, w(0, 11), w(0, 16) + .3))
S(ST[1] - .15, 'palace', 1125, 1.6, [A('shishu', 540, 'angry', look=(.4, 0))], ov=cc(39, 45, ST[1], EN[1]), pill=[('Bua ka beta', 58, -700)])
SH[-1][5]['pill'] = []
S(ST[2] - .2, 'palace', 1190, 1.35, [A('krishna', 340, 'soft', look=(.6, 0), pose=dict(armR=-1.0)), A('kaush', 750, 'cry', look=(-.6, 0), pose=dict(clasp=1, armL=-.4, armR=.4))], pre=lambda c, t, k, t0: glow(c, 540, 1200, 700, '#FFE9B0', .5), fade=.4, pill=[('Vachan: 100 apraadh maaf', 64, 330, w(2, 11))])
S(ST[3] - .1, 'palace', 1125, 1.6, [A('shishu', 540, 'angry', mouth='o', look=(.4, 0))], ov=lambda o, t, k, t0: cnt(o, 61 if t < w(3, 1) else 62 if t < w(3, 2) else 63), fade=.2)
S(w(3, 3) - .1, 'palace', 1190, 1.35, [A('bhima', 330, 'angry', look=(-.6, 0), pose=dict(armL=1.3)), A('krishna', 760, 'soft', look=(-.7, 0), pose=dict(armL=.3))], post=lambda c, t, k, t0: (c.save(), c.translate(196, 1330), c.rotate(-.25), FS(c, -9, -40, 18, 200, 6, '#C9922A', 5), ell(c, 0, -88, 56, 60), fs(c, '#F2C23C', 7), c.restore()))
S(w(3, 9) - .1, 'palace', 1190, 1.35, [A('bhima', 330, 'flat', look=(.6, 0), pose=dict(armL=.3)), A('krishna', 760, 'half', look=(-.7, 0), pose=dict(armL=1.4))])
S(ST[4] - .1, 'palace', 1125, 1.6, [A('krishna', 540, 'flat', look=(-.4, 0))], ov=lambda o, t, k, t0: cnt(o, 98 if t < w(4, 1) else 99 if t < w(4, 2) else 100, (255, 220, 90, 255) if t < w(4, 2) else (255, 120, 90, 255)))
S(ST[5] - .15, 'palace', 1170, 1.8, [A('shishu', 540, 'proud', talk_='D', look=(.4, 0))])
S(ST[6] - .35, 'void', 1110, 1.55, [A('krishna', 540, 'flat', talk_='K', brow=.5, look=(0, 0))], fade=.2, ov=lambda o, t, k, t0: cnt(o, 101, (255, 80, 80, 255), 270, 250) if t > w(6, 0) else o)
def fire(c, t, k, t0): put(c, 540, krishna, t, ex(brow=.7, mouth='flat'), dict(armR=-2.5), s=1.2, y=1640); chakra_(c, 800, 1010, .8, t)
S(ST[7] - .3, 'void', 1200, 1.2, [], post=fire, fade=.25)
def fly(c, t, k, t0): u = sm(k * 1.1); glow(c, 540, 1200, 900 * u + 100, '#FFF3C0', .7 * u); chakra_(c, lerp(800, 540, u), lerp(1010, 1180, u), 1 + 2.4 * u, t)
S(w(7, 2) - .1, 'palace', 1200, 1.2, [], post=fly, ov=lambda o, t, k, t0: cv2.addWeighted(o, 1 - .9 * sm((k - .7) / .3), np.full_like(o, 255), .9 * sm((k - .7) / .3), 0))
S(ST[8] - .4, 'palace', 1175, 1.75, [A('krishna', 540, 'soft', look=(0, 0))], fade=.5, pill=[('Maafi kamzori nahi', 72, 330, w(8, 2))])
S(w(8, 5) - .1, 'palace', 1190, 1.35, [A('krishna', 540, 'half', s=1.2)], pill=[('Par ginti rakhiye ☝️', 78, 330)])
def EN_(t, **o): S(t, 'street', 1200, 1.3, [A('son', 340, 'sad', look=(.4, .4)), A('krishna', 760, 'half', look=(-.7, 0), pose=dict(armL=1.1))], **o)
EN_(ST[9] - .3, fade=.4, pill=[('Us dost ko bhejiye 😅', 72, 340)]); EN_(w(9, 8) - .1, pill=[('110vi baar maaf?!', 80, 340)]); EN_(EN[9] + .15, ov=lambda o, t, k, t0: cards(o, t, t0))
def cues():
    dump('Krishna gin rahe the', [*[q(.4 + i * .55, 'tock', .4) for i in range(8)], q(ST[2], 'chimes', .4), q(w(3, 0), 'tock', .5), q(w(3, 1), 'tock', .5), q(w(3, 2), 'tock', .5), q(w(3, 9), 'thud', .4), q(w(4, 0), 'heartbeat', .5), q(w(4, 1), 'heartbeat', .5), q(w(4, 2), 'thud', .6), q(w(6, 0), 'ghanta', .6), q(ST[7], 'swell', .5), q(w(7, 2), 'swipe', .6), q(w(7, 3), 'boom', .5), q(w(8, 5), 'pop', .4), q(w(9, 8), 'pop', .5), q(EN[9] + .2, 'chimes', .4)],
        [bed_('shishu', 0, None, -30, .2, 1.5), bed_('om', ST[6] - .3, ST[8], -32), bed_('bansuri', ST[8] - .2, None, -34, .8, 1.5)], ['Mahabharata, Sabha Parva (Shishupala-vadha)'])
MUS = (90, -2, [(0, .6, .3, 0), (2, .55, .4, .2), (3, .6, .4, 0), (4, .4, .6, 0), (6, .3, .7, 0), (8, .65, .5, .4), (9, .7, .55, .55)])
