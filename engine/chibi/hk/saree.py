def saadi(c, x, y, u, s=1, skin='#DDA57A'):
    c.save(); c.translate(x, y); c.scale(s, s); tip = -150 + 330 * u
    for sd in (-1, 1):
        c.save(); c.translate(sd * 46 * u, 8 * u); c.rotate(sd * .16 * u); N = 11; ys = [-150 + 330 * i / N for i in range(N + 1)]; inn = [(sd * (max(0, (tip - y_) * .13) + (13 if i % 2 else 0) * (y_ < tip)), y_) for i, y_ in enumerate(ys)]
        c.move_to(*inn[0]); [c.line_to(*q) for q in inn[1:]]; c.line_to(sd * 215, 172); c.curve_to(sd * 232, 60, sd * 205, -40, sd * 218, -150); c.close_path(); fs(c, '#C8202E', 6)
        for y_, h_ in ((-138, 24), (136, 34)): c.move_to(sd * 34, y_); c.line_to(sd * 208, y_); c.line_to(sd * 210, y_ + h_); c.line_to(sd * 34, y_ + h_); c.close_path(); c.set_source_rgba(*rgb('#F2C23C')); c.fill()
        for i in range(6): ell(c, sd * (78 + 88 * (i % 2)), -76 + 36 * i, 9, 9); c.set_source_rgba(*rgb('#F2C23C')); c.fill()
        for i in range(1, N):
            if ys[i] < tip: ln(c, [inn[i], (inn[i][0] - sd * 16, inn[i][1] + 7)], '#F27A84', 3)
        ell(c, sd * 206, -128, 27, 25); fs(c, skin, 5); ell(c, sd * 176, -120, 13, 19); fs(c, skin, 4); c.restore()
    c.restore()
def ripu(t): return .1 + .9 * out3(at_(t, .3, 1.25))
S(0, 'home', 1185, 1.55, [A('maay', 540, 'cry', look=(0, .7), brow=-.7, pose=dict(armL=1.25, armR=-1.25))], post=lambda c, t, k, t0: (shake_(c, t, .35, 5, .8), saadi(c, 540, 1400, ripu(t), .78)), pill=P_('Apni hi saree phaad di?!', 70), still=1)
S(2.55, 'nhome', 1160, 1.85, [A('maay', 540, 'joycry', look=(.2, -.3))], pill=P_('Apni hi saree phaad di?!', 70), still=1)
S(w(0, 8), 'home', 1190, 1.3, [A('maa', 540, 'soft', look=(0, .8), pose=dict(armL=-.4, armR=.4))], post=lambda c, t, k, t0: (table(c, 160, 920, 1480), cloth(c, 540, 1470, 380, 170, 1)), pill=P_('20 saal chhupaya', 70), still=1)
KEEP = ST[1] - .2; FX_ += [(.28, 'rip', -11)]
