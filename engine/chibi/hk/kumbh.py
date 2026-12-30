def bol(c, t, k, t0):
    v = t > .95; x, y = 540, 760; j = 8 * math.sin(t * 60) * (.95 < t < 1.25); rrect(c, 250 + j, 770, 580, 170, 60); fs(c, '#FFF8E8' if not v else '#FFD9D4', 8); c.move_to(500, 936); c.line_to(530, 1000); c.line_to(580, 936); c.close_path(); fs(c, '#FFF8E8' if not v else '#FFD9D4', 5); txt(c, 'NIDRASAN' if v else 'INDRASAN', x + j, 878, 74, '#D2243E' if v else '#3A2218')
def gir(c, t, k, t0):
    u = at_(t, t0 + .05, t0 + .5); r_ = -1.5 * u * u; shake_(c, t, t0 + .5, 22, .4); up = u >= 1; rrect(c, -20, 1540, 1120, 120, 26); fs(c, '#7A4524', 8); rrect(c, 10, 1490, 1060, 90, 34); fs(c, '#C8505A', 6); put(c, lerp(560, 850, u), kumbhk, t, ex(eyes='closed' if up else 'half', mouth='o' if math.sin(t * 1.8) > 0 else 'smile'), dict(shadow=0), s=1.4, y=1490, rot=r_)
    if up: zzz(c, 430, 1180, t); burst(c, 540, 1500, (t - t0 - .5) / .4, '#FFF3C0', 200, 460, 14, 16)
S(0, 'palace', 1090, 1.35, [A('kumbhk', 540, 'proud', s=1.2, y=1665, pose=dict(clasp=1))], post=bol, pill=P_('Ek galat shabd!', 80), still=1)
S(w(0, 3), 'palace', 1250, 1.05, [], post=gir, pill=P_('6 mahine ki neend', 76), still=1)
KEEP = ST[1] - .2; FX_ += [(.92, 'boing', -17), (w(0, 3) + .1, 'whoosh', -17), (w(0, 3) + .5, 'slam', -10)]
