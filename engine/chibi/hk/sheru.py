def gend(c, t, k, t0):
    u = out3(at_(t, .28, .75)); put(c, lerp(560, 700, u), dogy, t, ex(eyes='wide', brow=-1, mouth='sad', look=(-.8, -.6), tears=.6), dict(wag=0), s=1.0, y=1610); a = 1 - at_(t, 2.0, 2.4)
    for sd in (-1, 1):
        pass
def rok(c, t, k, t0):
    v = at_(t, .3, .55)
    if v > 0: c.save(); c.translate(745, 1240); c.scale(2 - out3(v), 2 - out3(v)); ell(c, 0, 0, 150, 150); c.set_source_rgba(1, 1, 1, .72); c.fill(); ell(c, 0, 0, 150, 150); c.set_source_rgba(*rgb('#D2243E')); c.set_line_width(34); c.stroke(); ln(c, [(-104, -104), (104, 104)], '#D2243E', 34); c.restore()
def naa(c, t, k, t0): gend(c, t, k, t0)
def nishan(c, t, k, t0):
    v = at_(t, .3, .55); s_ = 1.9 - .9 * out3(v); ell_ = 1
    if v <= 0: return
    c.save(); c.translate(770, 1110); c.scale(s_, s_); rrect(c, -170, -78, 340, 156, 26); fs(c, '#FFF8E8', 9); txt(c, 'KUTTA', 0, 0, 62, '#3A2218'); txt(c, 'MANA HAI', 0, 56, 46, '#D2243E'); c.restore()
S(0, 'swarg', 1230, 1.22, [A('yudhiv', 330, 'shock', look=(.8, .2), s=1.15, y=1600)], post=lambda c, t, k, t0: (shake_(c, t, .52, 12, .3), put(c, 745, dogy, t, ex(eyes='wide', brow=-1, mouth='sad', look=(-.7, -.5), tears=.7), None, s=1.0, y=1620), nishan(c, t, k, t0)), pill=P_('Swarg ya kutta?', 80), still=1)
def sath(c, t, k, t0): u = out3(at_(t, t0 + .1, t0 + .7)); put(c, lerp(820, 690, u), dogy, t, ex(eyes='open', brow=-.7, mouth='smile', look=(-.7, -.6), tears=.5), dict(wag=10), s=1.0, y=1620)
S(w(0, 6), 'swarg', 1195, 1.35, [A('yudhiv', 400, 'flat', brow=.6, look=(.2, 0), s=1.25, y=1610, pose=dict(armR=-1.0, armL=1.5))], post=sath, pill=P_('Swarg ya kutta?', 80), still=1)
KEEP = w(0, 14); FX_ += [(.45, 'slam', -11), (w(0, 6) + .1, 'whoosh', -20)]
