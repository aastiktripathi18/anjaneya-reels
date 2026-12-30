def fit(x, d): n = int(d * SR); return np.pad(x, (0, max(0, n - len(x))))[:n]
def rip(d=.95, **_):
    n = bp(noise(d), 700, 4200); g = np.repeat(rng.random(int(d * 90) + 2), SR // 90)[:len(n)]; g = lp(g, 400); e = np.linspace(.35, 1, len(n)) * np.minimum(1, np.linspace(0, 20, len(n))) * np.minimum(1, np.linspace(12, 0, len(n)))
    return n * (.25 + g) * e
def crunch(**_):
    x = np.zeros(int(.4 * SR))
    for t0, v in ((0, 1), (.045, .6), (.1, .75), (.17, .35), (.24, .25)): n = bp(noise(.05), 900, 5200) * env(int(.05 * SR), .001, 7) * v; i = int(t0 * SR); x[i:i + len(n)] += n
    return x + fit(thud() * .35, .4)
def snap(**_): x = fit(bp(noise(.06), 1200, 6000) * env(int(.06 * SR), .0005, 8), .5); return x + fit(sweep(900, 160, .09) * env(int(.09 * SR), .001, 6) * .8, .5) + fit(thud() * .5, .5)
def jingle(**_):
    x = np.zeros(int(.8 * SR))
    for k, (t0, f) in enumerate(((0, 2100), (.06, 2650), (.11, 1850), (.2, 2400), (.29, 2900), (.4, 2150))): t = tt(.3); y = sum(np.sin(2 * np.pi * f * r * t) / (j + 1) for j, r in enumerate((1, 1.51, 2.32))) * env(len(t), .001, 9) * (1 - .1 * k); i = int(t0 * SR); x[i:i + len(y)] += y
    return lp(x, 6500)
def ring(d=1.6, **_):
    t = tt(d); g = (np.sin(2 * np.pi * 1.6 * t) > -.3).astype(float); g = lp(g, 60); return (np.sin(2 * np.pi * 880 * t) + .7 * np.sin(2 * np.pi * 1109 * t)) * (.6 + .4 * np.sin(2 * np.pi * 22 * t)) * g
def tumble(n=11, d=1.5, **_):
    x = np.zeros(int((d + .3) * SR))
    for i in range(n): y = (thud() if i % 3 == 0 else plop()) * (.5 + .5 * rng.random()); j = int(sorted(rng.random(1))[0] * d * SR); x[j:j + len(y)] += y[:len(x) - j]
    return x
def ratchet(n=9, d=.95, **_):
    x = np.zeros(int((d + .2) * SR))
    for i in range(n): y = tock() * 1; j = int(i / n * d * SR); x[j:j + len(y)] += y
    return x
def thunder(**_): d = 2.2; return lp(noise(d), 260, 3) * env(int(d * SR), .02, 4) + .5 * lp(noise(d), 90, 3) * env(int(d * SR), .3, 3) * 3
def nope(**_): x = np.zeros(int(.34 * SR)); y = lp(sweep(300, 210, .15), 1500) * env(int(.15 * SR), .004, 3); x[:len(y)] += y; i = int(.17 * SR); x[i:i + len(y)] += y * .9; return x
