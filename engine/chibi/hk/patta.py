def gira(c, t, k, t0):
    a = lerp(-.85, .95, out3(at_(t, .62, .9))) + (.12 * math.sin((t - .9) * 14) * math.exp(-(t - .9) * 3) if t > .9 else 0); land_ = t >= .6; TZ(a, 'sona', 'patta' if land_ else None)(c, t, k, t0)
    if not land_: u = at_(t, .1, .6); tulsi(c, 812 + 60 * math.sin(u * 5), lerp(640, 1290, u), 1.1, t)
    if t > .66:
        v = t - .66
        for i, (p_, q, d) in enumerate(RND[150:176]): x = 270 + (p_ - .5) * 560 * v * 1.4; y = 1330 - (900 + 420 * q) * v + 1250 * v * v; (ell(c, x, y, 25, 16 + 8 * abs(math.sin(t * 9 + i))), fs(c, '#F2C23C' if i % 3 else '#FBE08A', 4)) if y < 1690 else None
S(0, 'palace', 1190, 1.0, [], post=lambda c, t, k, t0: (shake_(c, t, .72, 16, .35), gira(c, t, k, t0)), pill=[('1 patta = poora khazaana?!', 68, 330)], still=1)
S(w(0, 5) - .1, 'palace', 1190, .98, [], post=TZ(lambda t, t0: lerp(-.85, -.7, .5 + .5 * math.sin(t * 2))), pill=[('Sona ya ek patta?', 80, 330)], still=1)
KEEP = w(0, 9) - .1; FX_ += [(.7, 'slam', -11), (.78, 'jingle', -18)]
