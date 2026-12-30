def girte(c, t, k, t0):
    put(c, 250, bhaib, t, ex(eyes='wide', mouth='o', look=(.7, -.1 + .6 * at_(t, .5, 1.5))), dict(armR=-1.9, armL=1.9) if t > .45 else dict(armR=-1.0), s=1.2, y=1600)
    for i, (a, b, d) in enumerate(RND[90:112]):
        ts = .45 + .05 * i; 
        if t < ts: continue
        v = t - ts; x0, y0 = 660 + 170 * a, 1010 + 430 * b; x1 = x0 - 90 - 330 * d; yf = 1650 - 26 * (i % 4); y = y0 + 1500 * v * v; land_ = math.sqrt(max(.01, (yf - y0) / 1500)); u = clamp(v / land_); chocb(c, lerp(x0, x1, u), min(y, yf), .62, (a - .5) * 5 * u + .2)
def khul(c, t, k, t0): fridge(c, 745, 1570, 1.0, t > .38, 1)
S(0, 'gharn', 1200, 1.12, [], pre=khul, post=lambda c, t, k, t0: (shake_(c, t, .45, 7, .6), girte(c, t, k, t0)), pill=[('40 chocolate?!', 88, 330)], still=1)
KEEP = w(0, 5) + .3; FX_ += [(.3, 'whoosh', -16), (.5, 'tumble', -10, dict(n=16, d=1.3))]
