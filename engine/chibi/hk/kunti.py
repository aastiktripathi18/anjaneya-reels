def badal(c, x, y, t, s=1):
    c.save(); c.translate(x, y + 6 * math.sin(t * 2)); c.scale(s, s)
    for i, (a, b, d) in enumerate(RND[60:90]): yy = (b + t * 1.9) % 1; X = -230 + 460 * a; ln(c, [(X, 50 + yy * 520), (X - 9, 92 + yy * 520)], '#9CC4EE', 7)
    for dx, dy, r_ in ((-170, 10, 92), (-60, -46, 118), (80, -36, 112), (180, 16, 86), (0, 26, 110)): ell(c, dx, dy, r_, r_ * .8); fs(c, '#4A4E66', 7)
    for dx, dy, r_ in ((-170, 10, 84), (-60, -46, 110), (80, -36, 104), (180, 16, 78), (0, 26, 102)): ell(c, dx, dy, r_, r_ * .8); c.set_source_rgba(*rgb('#5E6280')); c.fill()
    if .3 < t < .62 or 5.0 < t < 5.3: spath(c, [(10, 60), (-60, 190), (-8, 190), (-44, 320), (76, 150), (18, 150), (60, 60)]); fs(c, '#FFE24A', 6)
    c.restore()
def andhera(c, t, k, t0): dim(c, .05, .06, .18, .5 if not .3 < t < .42 else .05)
S(0, 'palace', 1150, 1.35, [A('kunti', 540, 'joycry', look=(0, -.6), s=1.2, y=1580, pose=dict(clasp=1, armL=-.4, armR=.4))], pre=andhera, post=lambda c, t, k, t0: badal(c, 540, 905, t, .95), pill=P_('"Mujhe dukh do"?!', 80), still=1)
S(w(0, 3), 'palace', 1185, 1.35, [A('krishna', 330, 'shock', look=(.6, 0), pose=dict(armR=-1.2)), A('kunti', 760, 'soft', look=(-.6, 0))], pill=P_('"Mujhe dukh do"?!', 80), still=1)
S(w(0, 9) - .1, 'palace', 1150, 1.45, [A('kunti', 540, 'joycry', look=(-.2, -.3), s=1.2, y=1580, pose=dict(clasp=1, armL=-.4, armR=.4))], pre=andhera, post=lambda c, t, k, t0: badal(c, 540, 925, t, .9), pill=P_('"Mujhe dukh do"?!', 80), still=1)
KEEP = ST[1] - .2; FX_ += [(.26, 'thunder', -11), (w(0, 9), 'thunder', -19)]
