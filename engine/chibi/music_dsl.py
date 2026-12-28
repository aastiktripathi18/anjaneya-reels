# original score: felt-piano arpeggios + soft strings, following the story beats
import sys, numpy as np, json, scipy.io.wavfile as w
from scipy.signal import butter, sosfilt, fftconvolve
from pathlib import Path
SR = 48000; T = json.load(open(f'/home/claude/anime/{sys.argv[1]}/data/timing.json')); S, E = T['starts'], T['ends']; D = E[-1] + 4; N = int(D * SR); L = np.zeros(N + 8 * SR); R = L.copy(); st = np.zeros(N + 8 * SR); rng = np.random.default_rng(4)
f = lambda n: 440 * 2 ** ((n - 69) / 12); C = {}
def piano(n):
    if n not in C:
        t = np.arange(int(4.5 * SR)) / SR; y = sum(np.sin(2 * np.pi * f(n) * h * (1 + .00035 * h * h) ** .5 * t + h) * h ** -1.7 * np.exp(-t * (.75 + .38 * h) * (f(n) / 260) ** .35) for h in range(1, 9)); y[:240] *= np.linspace(0, 1, 240); C[n] = y
    return C[n]
def note(n, t, v):
    i = int((t + rng.normal(0, .012)) * SR); y = piano(n) * v
    if i < 0: i = 0
    p = np.clip((n - 62) / 40, -.4, .4); L[i:i + len(y)] += y * (1 - p); R[i:i + len(y)] += y * (1 + p)
def strings(ns, t, d, v):
    x = np.arange(int(d * SR)) / SR; y = sum(np.sin(2 * np.pi * f(n) * dt * h * x + 5 * dt * h + .12 * np.sin(2 * np.pi * 5 * x)) / h ** 1.5 for n in ns for dt in (.997, 1.003) for h in range(1, 6)); en = np.minimum(1, x / 1.2) * np.minimum(1, (d - x) / 1.4); i = int(t * SR); st[i:i + len(y)] += y * en * v
# D major: Bm G D A | Bm G A D
CH = [(47, 62, 66, 71), (43, 59, 62, 67), (50, 62, 66, 69), (45, 61, 64, 69), (47, 62, 66, 71), (43, 62, 67, 71), (45, 61, 64, 69), (50, 62, 66, 74)]
MEL = [78, 74, 76, 73, 74, 71, 73, 74]
PR = sys.argv[1]
import re
src = open(f'/home/claude/anime/chibi/_{PR}.py').read(); CFG = eval(re.search(r'^MUS = (.*)$', src, re.M).group(1))
CH = [tuple(n + CFG[1] for n in c) for c in CH]; MEL = [n + CFG[1] for n in MEL]
def level(t):
    r = CFG[2][0][1:]
    for l, *v in CFG[2]:
        if t >= S[l] - .4: r = v
    return r
bar = 60 / CFG[0] * 4; t = .1; k = 0
while t < D - 5:
    p, s, m = level(t); ch = CH[k % 8]
    for i, j in enumerate((0, 1, 2, 3, 2, 1, 2, 3)):
        pp = level(t + i * bar / 8)[0]
        if pp and (pp > .6 or i % 2 == 0): note(ch[j], t + i * bar / 8, pp * (.5 if i else .7))
    if m: note(MEL[k % 8], t, m * .55); note(MEL[k % 8] - (2 if k % 2 else 3), t + bar * .62, m * .38)
    if s: strings([ch[0] + 12, ch[1], ch[2], ch[3]], t, bar + 1.2, .05 * s)
    t += bar; k += 1
note(38, t, .8); [note(n, t + .15 * i, .5) for i, n in enumerate((62, 66, 69, 74))]; strings([50, 62, 66, 69], t, 5, .05)
lp = lambda x, c: sosfilt(butter(2, c, 'low', fs=SR, output='sos'), x); irs = [np.random.default_rng(s).standard_normal(int(2.6 * SR)) * np.exp(-np.linspace(0, 7, int(2.6 * SR))) for s in (1, 2)]; st = lp(st, 1900); out = []
for x, ir in ((L, irs[0]), (R, irs[1])): x = lp(x, 3600) + st * 1.6; ir = lp(ir, 2600); ir /= np.sqrt((ir ** 2).sum()); out.append((x + .35 * fftconvolve(x, ir)[:len(x)])[:N])
o = np.stack(out, 1); o /= np.abs(o).max() * 1.1; w.write(Path.home() / f'faceless-shorts/_sounds/beds/{PR}.wav', SR, (o * 32767).astype(np.int16)); print('music ok')
