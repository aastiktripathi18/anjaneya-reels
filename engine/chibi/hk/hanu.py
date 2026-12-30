def tod2(c, t, k, t0):
    shake_(c, t, .42, 9, .25); floorm(c, t, k, t0)
    if t < .42: haar(c, 540, 1290, .42, t, sparkle=0)
    else:
        u = (t - .42)
        for i, (a, b, d) in enumerate(RND[40:58]): vx = (a - .5) * 1100; vy = -520 - 520 * b; x = 540 + vx * u; y = 1270 + vy * u + 1150 * u * u; (moti(c, x, y, 13 + 9 * d) if y < 1660 else None)
        burst(c, 540, 1262, u / .4, '#FFF9EC', 110, 330, 13, 15)
S(0, 'palace', 1165, 1.7, [A('hanuman', 540, 'angry', look=(0, .5), mouth='grin', pose=dict(armL=-1.7, armR=1.7))], post=tod2, pill=P_('Tod kyun diya?!', 80), still=1)
S(w(0, 3), 'palace', 1165, 1.65, [A('hanuman', 540, 'ok', look=(0, .6), pose=dict(armL=-.4, armR=.4))], post=lambda c, t, k, t0: haar(c, 540, 1345, .5, t), pill=P_('Sabse mehenga haar', 70), still=1)
KEEP = w(0, 9) - .1; FX_ += [(.4, 'crunch', -9), (.75, 'tumble', -20, dict(n=9, d=.7))]
