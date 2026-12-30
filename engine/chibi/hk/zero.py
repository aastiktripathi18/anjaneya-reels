def badapaper(c, t, k, t0):
    u = out3(at_(t, .22, .45)); c.save(); c.translate(540, lerp(1050, 1470, u)); c.rotate(-.06); s_ = 2.0 - .1 * u; c.scale(s_, s_); FS(c, -150, -108, 300, 216, 10, '#FFFDF4', 5); [ln(c, [(-125, -30 + i * 30), (20, -30 + i * 30)], '#8A9AC0', 4) for i in range(4)]; txt(c, '92', 80, 10, 92, '#D2243E'); ell(c, 80, -22, 66, 58); c.set_source_rgba(*rgb('#D2243E')); c.set_line_width(7); c.stroke()
    [(ell(c, sd * 152, 30, 26, 24), fs(c, '#CF9468', 4)) for sd in (-1, 1)]; c.restore(); burst(c, 540, 1480, at_(t, .42, .8), '#FFF3B0', 330, 520, 14, 14)
def naana(t): return .16 * math.sin((t - .5) * 9) * (t > .5) * clamp((2.0 - t) * 2)
S(0, 'staff', 1185, 1.42, [], post=lambda c, t, k, t0: (shake_(c, t, .43, 12, .3), put(c, 540, CAST['boyk'][0], t, ex(brow=-1, mouth='sad', tears=.9, look=(.8 * math.sin((t - .5) * 9) * (t > .5), -.1), tilt=naana(t)), dict(armL=-.2, armR=.2), *CAST['boyk'][1], s=1.4, y=1640), badapaper(c, t, k, t0)), pill=[('Mujhe ZERO de dijiye?!', 78, 330)], still=1)
S(w(0, 5) - .05, 'staff', 1175, 1.4, [A('boyk', 330, 'cry', look=(.7, -.2), s=1.05, pose=dict(armR=-.9)), A('master', 760, 'shock', look=(-.7, .1), s=1.15, pose=dict(armL=1.0))], post=lambda c, t, k, t0: paper(c, 520, 1370, .95), pill=[('Mujhe ZERO de dijiye?!', 78, 330)], still=1)
KEEP = w(0, 10) - .1; FX_ += [(.4, 'slam', -10), (.6, 'nope', -20)]
