TC = lambda i: (.35, w(0, 3) + .15, w(0, 6) + .2)[i]
def kaata(c, t, k, t0):
    for i in range(3):
        x = 210 + i * 330; u = out3(at_(t, TC(i) - .22, TC(i))); 
        if t < TC(i) - .22: continue
        c.save(); c.translate(x, 925 + 60 * (1 - u)); c.scale(.6 + .4 * u, .6 + .4 * u); rrect(c, -140, -130, 280, 260, 34); fs(c, '#FFF8E8', 8); ell(c, 0, -38, 58, 58); fs(c, ('#5A7EA8', '#A85A6E', '#5A8E6A')[i], 6); ell(c, 0, -52, 21, 22); c.set_source_rgba(1, 1, 1, .9); c.fill(); c.arc(0, 4, 34, math.pi, math.tau); c.fill(); txt(c, f'Dost {i + 1}', 0, 92, 44, '#3A2218')
        if t > TC(i) + .12: v = out3(at_(t, TC(i) + .12, TC(i) + .26)); c.scale(2 - v, 2 - v); [ln(c, [(-92 * d_, -96), (92 * d_, 88)], col, w_) for col, w_ in ((INK, 44), ('#E0243E', 28)) for d_ in (1, -1)]
        c.restore()
S(0, 'hosp', 1175, 1.02, [A('son', 540, 'cry', look=(.2, -.7), s=1.4, y=1775, pose=dict(armR=-.7))], post=lambda c, t, k, t0: (shake_(c, t, max([TC(i) + .14 for i in range(3) if t >= TC(i) + .14] or [99]), 7, .2), kaata(c, t, k, t0)), pill=P_('Phir aaya kaun?', 72), still=1)
def shadow2(c, t, k, t0): cycle(c, lerp(250, 640, out3(k * 1.3)), 1610, 1, t * 5 * (1 - k)); put(c, lerp(20, 400, out3(k * 1.3)), dost, t, ex(sweat=1), dict(shadow=0), s=1.1); dim(c, .03, .02, .1, .5); c.save(); c.identity_matrix(); glow(c, 480, 1050, 620, '#FFD88A', .3); c.restore()
S(w(0, 9), 'dusk', 1210, 1.15, [], post=shadow2, pill=P_('Phir aaya kaun?', 72), still=1, fade=.15)
KEEP = ST[1] - .2; FX_ += [(TC(i) + .12, 'nope', -14) for i in range(3)]
