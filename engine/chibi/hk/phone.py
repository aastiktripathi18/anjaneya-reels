def lehar(c, x, y, t, s=1):
    for i in range(3):
        u = (t * 1.6 + i / 3) % 1; [(c.arc(x, y, (60 + 90 * u) * s, a - .55, a + .55), c.set_source_rgba(.55, .82, 1, 1 - u), c.set_line_width(12 * s), c.stroke()) for a in (-.6, math.pi + .6)]
def H_(c, t, k, t0): j = .1 * math.sin(t * 55); phonep(c, 330, 1326, .72, .1, 1, t); phonep(c, 742, 1330, .78, -.1 + j, 1, t); lehar(c, 742, 1310, t)
SO(0, 'half', 'shock', H_, p1=H1, p2=H1, cy=1190, z=1.42, l1=(.7, -.2), l2=(-.2, .7), pill=[('Saamne baithkar phone?!', 72, 330)], still=1)
SH[-1][5]['ov'] = lambda o, t, k, t0: at(o, callcard('Beta', 'Calling...', sm((t - .3) / .2)), 540, 1560) if False else o
S(1.75, 'gharn', 1185, 1.95, [A('betak', 540, 'proud', look=(.7, -.2), s=1.1, y=1560, pose=dict(H1))], pre=sofaS, post=lambda c, t, k, t0: (phonep(c, 540, 1385, .8, .05, 1, t), lehar(c, 540, 1375, t, .8)), pill=[('Saamne baithkar phone?!', 72, 330)], still=1)
SO(w(0, 5) - .1, 'soft', 'shock', H_, p1=H1, p2=H1, cy=1185, z=1.4, l2=(-.7, .2), pill=[('Saamne baithkar phone?!', 72, 330)], still=1)
KEEP = ST[1] - .2; FX_ += [(.26, 'ring', -17, dict(d=1.7)), (w(0, 5), 'ring', -22, dict(d=1.1))]
