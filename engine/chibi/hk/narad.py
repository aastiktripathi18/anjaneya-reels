def podium(c, t, k, t0):
    for x, h_, n_, col in ((250, 110, '2', '#C8CED8'), (830, 80, '3', '#D8A070'), (540, 210, '1', '#F2C23C')): rrect(c, x - 150, 1660 - h_, 300, h_ + 60, 14); fs(c, col, 8); txt(c, n_, x, 1660 - h_ + 92, 92, '#3A2218')
def chadh(c, t, k, t0):
    podium(c, t, k, t0); u = at_(t, .3, .8); x = lerp(250, 540, u); y = lerp(1550, 1450, u) - 150 * math.sin(u * math.pi); put(c, x, narad, t, bl(ex(brow=.6, mouth='grin', eyes='happy' if u >= 1 else 'open', blush=.6), t), dict(armR=-2.3 if u >= 1 else -.8), s=1.15, y=y); burst(c, 540, 1080, at_(t, .8, 1.3), '#FFE08A', 260, 430, 14, 15)
S(0, 'heaven', 1200, 1.12, [A('krishna', 880, 'half', look=(-.7, -.2), s=.98, y=1620)], pre=lambda c, t, k, t0: None, post=chadh, pill=P_('Sabse bada bhakt kaun?', 66), still=1)
SH[-1] = SH[-1][:4] + ([],) + SH[-1][5:]
S(w(0, 3) - .05, 'heaven', 1185, 1.25, [A('krishna', 540, 'half', look=(-.5, 0), s=1.25, y=1610)], pill=P_('Sabse bada bhakt kaun?', 66), still=1)
KEEP = w(0, 10); FX_ += [(.28, 'whoosh', -19), (.78, 'thud', -13), (.82, 'sparkle', -24)]
