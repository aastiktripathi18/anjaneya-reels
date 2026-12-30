def chori(c, t, k, t0):
    table(c, 60, 1020, 1500); n_ = 3 if t < .4 else 2; dabba(c, 440, 1455, 1.05, n_)
    if t >= .4: u = sm(at_(t, .4, 1.15)); x = lerp(440, 800, u); y = lerp(1400, 1440, u) - 200 * math.sin(u * math.pi); rotic(c, x, y, 1.05); (ell(c, x + 84, y + 6, 24, 22), fs(c, '#DDA57A', 5)) if u < .97 else None
S(0, 'rasoi', 1200, 1.5, [], post=lambda c, t, k, t0: (put(c, 540, CAST['patni'][0], t, ex(eyes='half' if t < 1.2 else 'happy', mouth='smile', brow=-.2, blush=.7, look=(-.8, 0) if .35 < t < 1.2 else (0, .6)), dict(armL=-.4, armR=-.9 if .35 < t < 1.2 else .4), *CAST['patni'][1], s=1.3, y=1600), chori(c, t, k, t0)), pill=[('Roz 1 roti kam?!', 84, 330)], still=1)
S(w(0, 3) - .1, 'office', 1330, 1.5, [], post=tif(2, 540, 1440, 1.3), pill=[('Roz 1 roti kam?!', 84, 330)], still=1)
S(w(0, 7) + .1, 'rasoi', 1180, 1.75, [A('patni', 540, 'soft', look=(-.5, .1), s=1.2)], pill=[('Roz 1 roti kam?!', 84, 330)], still=1)
KEEP = w(0, 11) - .1; FX_ += [(.36, 'swipe', -15), (1.1, 'plop', -15)]
