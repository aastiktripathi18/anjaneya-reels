def gaali(c, t, k, t0):
    for i in range(7):
        u = (t * .9 + i / 7) % 1; x = lerp(400, 640, u); y = 1230 - 70 * math.sin(i * 2.1) - 40 * math.sin(u * math.pi); s_ = (.55 + .5 * u) * (1 if u < .86 else 1 - (u - .86) / .14); c.save(); c.translate(x, y); c.rotate(math.sin(i * 3) * .4); c.scale(max(.01, s_), max(.01, s_)); spath(c, [(-42, -26), (0, -36), (42, -26), (48, 0), (42, 26), (0, 34), (-42, 26), (-48, 0)]); fs(c, '#D2343E' if i % 2 else '#8E2EA0', 5); [line(c, pts, '#FFFFFF', 7) for pts in ([(-20, -12), (-4, 10)], [(-4, -12), (-20, 10)], [(10, -12), (10, 4)])]; ell(c, 10, 14, 4, 4); c.set_source_rgba(1, 1, 1, 1); c.fill(); c.restore()
S(0, 'palace', 1180, 1.3, [A('shishu', 285, 'angry', mouth='o', look=(.7, 0), pose=dict(armR=-1.5), s=1.2), A('krishna', 800, 'half', look=(-.4, 0), s=1.2)], pre=lambda c, t, k, t0: glow(c, 800, 1200, 360, '#FFE9B0', .6), post=gaali, ov=cc(1, 24, 0, 4.3), still=1)
KEEP = w(0, 11) - .1; FX_ += [(.27 + .24 * i, 'pop', -17) for i in range(5)]
