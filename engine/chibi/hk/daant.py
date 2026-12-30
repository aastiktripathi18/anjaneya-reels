def toda(c, t, k, t0):
    if t < .5: put(c, 540, ganesh, t, ex(eyes='closed', brow=.9, mouth='flat', tilt=-.05 * math.sin(t * 60)), dict(tusk=1, armR=-2.5, armL=.4), s=1.2, y=1600)
    else:
        put(c, 540, ganesh, t, ex(eyes='wide' if t < 1.3 else 'open', brow=-.5 if t < 1.3 else .5, mouth='o' if t < 1.3 else 'smile', look=(.6, .1), tilt=-.06 * clamp((1.2 - t) * 2)), dict(tusk=0, armR=-1.9, armL=.4), s=1.2, y=1600); u = out3(at_(t, .5, .8)); tusk(c, lerp(610, 745, u), lerp(1330, 1290, u), 1.25, .3 + .5 * (1 - u)); burst(c, 610, 1270, at_(t, .5, .95), '#FFF3B0', 90, 330, 14, 18)
S(0, 'forest', 1185, 1.6, [], post=lambda c, t, k, t0: (shake_(c, t, .5, 18, .35), toda(c, t, k, t0)), pill=[('Apna hi daant tod diya?!', 72, 330)], still=1)
KEEP = w(0, 8) - .1; FX_ += [(.48, 'snap', -8), (.95, 'shimmer', -24)]
