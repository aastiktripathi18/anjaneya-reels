"""Inside Out soundtrack: narration + soft procedural sound effects + a quiet music bed, all made here with numpy.
No samples, no AI audio, no downloads.

  python3 tools/mix.py [project=.]          → data/mix.wav (48 kHz stereo)

Reads data/cues.json (node tools/capture.mjs cues), data/narration.wav if it exists (voice.py or words.py --audio),
and script.json "music": "bed" (the procedural score, default) · "none" · "audio/your-track.mp3" (your own royalty-free
track, any format ffmpeg reads). The music ducks under the voice.

Sound rules (STYLE.md): every effect is soft and rounded, nothing above ~5 kHz, no ticks / hats / glitches / beeps.
Cue types: whoosh slide pop plop gulp boing bubbles sizzle sparkle thud slam tock zip alarm  (+ gain, dur)
"""
import json, os, subprocess, sys
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile

P = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
SND = Path(os.environ.get('SOUNDS') or Path.home() / 'faceless-shorts/_sounds')   # beds/ + fx/
SR = 48000
rng = np.random.default_rng(11)
cj = json.loads((P / 'data/cues.json').read_text())
script = json.loads((P / 'script.json').read_text())
DUR = float(cj['duration'])
N = int(DUR * SR) + SR // 10


def lp(x, f, o=2): b, a = signal.butter(o, min(f, SR / 2 - 100) / (SR / 2), 'low'); return signal.lfilter(b, a, x)
def hp(x, f, o=2): b, a = signal.butter(o, f / (SR / 2), 'high'); return signal.lfilter(b, a, x)
def bp(x, f0, f1, o=2): b, a = signal.butter(o, [f0 / (SR / 2), f1 / (SR / 2)], 'band'); return signal.lfilter(b, a, x)
def db(x): return 10 ** (x / 20)
def tt(d): return np.arange(int(d * SR)) / SR
def env(n, a=0.005, r=None):
    """attack a seconds then exponential release over the rest"""
    e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    rest = n - na; e[na:] = np.exp(-np.linspace(0, r or 5, rest)) if rest > 0 else 1; return e
def sweep(f0, f1, d, shape='exp'):
    t = tt(d); f = f0 * (f1 / f0) ** (t / d) if shape == 'exp' else f0 + (f1 - f0) * t / d
    return np.sin(2 * np.pi * np.cumsum(f) / SR)
def noise(d): return rng.standard_normal(int(d * SR))


# ---------- the effects ----------
def whoosh(d=0.38, **_):
    n = noise(d); lo, hi = lp(n, 500), lp(n, 2200)
    k = np.sin(np.pi * np.linspace(0, 1, len(n))); x = (lo * (1 - k) + hi * k) * k ** 1.5
    return x / (np.abs(x).max() + 1e-9) * 0.5
def slide(d=1.0, **_):
    n = lp(noise(d), 700); e = np.sin(np.pi * np.linspace(0, 1, len(n))) ** 2
    return n / (np.abs(n).max() + 1e-9) * e * 0.35 + sweep(260, 120, d) * e * 0.08
def pop(**_): x = sweep(560, 240, 0.11) * env(int(0.11 * SR), 0.002, 6); return lp(x, 3000) * 0.7
def plop(**_): x = sweep(700, 180, 0.14) * env(int(0.14 * SR), 0.002, 5); return lp(x, 2500) * 0.6
def gulp(**_):
    a = sweep(320, 140, 0.16) * env(int(0.16 * SR), 0.01, 4); b = sweep(240, 90, 0.2) * env(int(0.2 * SR), 0.01, 4)
    x = np.concatenate([a, np.zeros(int(0.04 * SR)), b]); return lp(x, 1800) * 0.8
def boing(**_):
    d = 0.42; t = tt(d); f = 200 * (1 + 0.6 * t / d) * (1 + 0.08 * np.sin(2 * np.pi * 18 * t))
    return lp(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.004, 4), 2000) * 0.55
def bubbles(d=2.0, **_):
    x = np.zeros(int(d * SR))
    for _ in range(int(d * 7)):
        st = rng.integers(0, max(1, len(x) - int(0.08 * SR))); f = rng.uniform(380, 900); b = sweep(f, f * 1.6, 0.06) * env(int(0.06 * SR), 0.003, 5)
        x[st:st + len(b)] += b * rng.uniform(0.2, 0.5)
    return lp(x, 2500) * 0.5
def sizzle(d=1.0, **_):
    n = bp(noise(d), 1800, 4500); crack = (rng.random(len(n)) < 0.002).astype(float); crack = lp(crack, 300) * 40
    e = np.minimum(1, np.linspace(0, 6, len(n))) * np.linspace(1, 0.2, len(n)); return n * (0.4 + crack) * e * 0.12
def sparkle(d=1.2, **_):
    notes = [784, 880, 1047, 1175, 1319, 1568]; x = np.zeros(int(d * SR) + SR // 2)
    for k, f in enumerate(notes):
        st = int(k * d / len(notes) * SR); n = int(0.4 * SR); t = tt(0.4)
        x[st:st + n] += (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * env(n, 0.004, 6) * 0.22
    return lp(x, 4500)
def thud(**_):
    d = 0.35; t = tt(d); x = np.sin(2 * np.pi * (70 + 40 * np.exp(-t * 30)) * t) * env(len(t), 0.002, 7)
    return x * 0.9 + lp(noise(d), 220) * env(len(t), 0.001, 12) * 0.3
def slam(**_):
    d = 0.5; t = tt(d); x = np.sin(2 * np.pi * (60 + 60 * np.exp(-t * 25)) * t) * env(len(t), 0.002, 6)
    return np.tanh(1.6 * (x + lp(noise(d), 1200) * env(len(t), 0.001, 10) * 0.6)) * 0.9
def tock(**_): d = 0.09; t = tt(d); return (np.sin(2 * np.pi * 420 * t) + 0.3 * np.sin(2 * np.pi * 840 * t)) * env(len(t), 0.001, 9) * 0.35
def zip_(**_):
    d = 0.32; n = bp(noise(d), 400, 3000); k = np.linspace(0, 1, len(n))
    return (n / (np.abs(n).max() + 1e-9) * 0.35 + sweep(300, 1100, d) * 0.12) * np.sin(np.pi * k) ** 1.2
def alarm(d=2.0, **_):
    x = np.zeros(int(d * SR)); one = np.sin(2 * np.pi * 150 * tt(0.22)) * env(int(0.22 * SR), 0.02, 5)
    for st in np.arange(0, d - 0.25, 0.5): i = int(st * SR); x[i:i + len(one)] += one
    return lp(x, 900) * 0.55

def inhale(d=1.0, **_):
    n = bp(noise(d), 300, 2600); k = np.linspace(0, 1, len(n)); e = np.sin(np.pi * np.minimum(1, k * 1.15)) ** 1.5 * (0.6 + 0.4 * k)
    return n / (np.abs(n).max() + 1e-9) * e * 0.5
def heartbeat(**_):
    one = lambda d, f: np.sin(2 * np.pi * f * tt(d)) * env(int(d * SR), 0.004, 7)
    x = np.concatenate([one(0.16, 58), np.zeros(int(0.09 * SR)), one(0.2, 52) * 0.75]); return lp(x, 300) * 1.0


# ---------- Anjaneya sounds: temple bell, soft bead clicks, shimmer, swell ----------
def bell(**_):
    d = 3.2; t = tt(d); f0 = 392.0
    parts = [(0.5, 1.0, 1.2), (1.0, 0.8, 1.8), (1.19, 0.45, 2.2), (1.56, 0.35, 2.6), (2.0, 0.3, 3.0), (2.74, 0.22, 3.6), (3.76, 0.12, 4.5)]
    x = sum(g * np.sin(2 * np.pi * f0 * r * t * (1 + 0.0015 * np.sin(2 * np.pi * 3 * t))) * np.exp(-t * k) for r, g, k in parts)
    x[:int(0.004 * SR)] *= np.linspace(0, 1, int(0.004 * SR)); return lp(x, 4200) * 0.6
def bead(**_):
    d = 0.16; t = tt(d); x = (np.sin(2 * np.pi * 1100 * t) * 0.5 + np.sin(2 * np.pi * 1650 * t) * 0.3) * np.exp(-t * 45) + lp(noise(d), 2500) * np.exp(-t * 90) * 0.4
    return lp(x, 4000) * 0.7
def tick(**_):
    d = 0.5; t = tt(d); x = np.sin(2 * np.pi * 1568 * t) * np.exp(-t * 9) * 0.4 + np.sin(2 * np.pi * 2093 * t) * np.exp(-t * 12) * 0.2
    return lp(x, 4500)
def tap(**_):
    d = 0.12; t = tt(d); return lp(np.sin(2 * np.pi * (300 + 500 * np.exp(-t * 60)) * t) * np.exp(-t * 40), 2500) * 0.8
def shimmer(d=1.2, **_):
    notes = [1047, 1319, 1568, 2093]; x = np.zeros(int(d * SR) + SR)
    for k, f in enumerate(notes):
        st = int(k * 0.07 * SR); n = int(1.0 * SR); tt_ = tt(1.0)
        x[st:st + n] += np.sin(2 * np.pi * f * tt_) * np.exp(-tt_ * 3.5) * 0.25
    return lp(x, 4500)
def swell(d=2.5, **_):
    t = tt(d); e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
    x = sum(np.sin(2 * np.pi * f * t) * g for f, g in [(138.6, 0.5), (207.7, 0.3), (277.2, 0.25), (415.3, 0.1)])
    return lp(x * e + lp(noise(d), 900) * e * 0.08, 2500) * 0.6
def swipe(**_):
    d = 0.3; n = bp(noise(d), 600, 3500); k = np.linspace(0, 1, len(n)); return n / (np.abs(n).max() + 1e-9) * np.sin(np.pi * k) ** 2 * 0.45

def music_tanpura():
    """tanpura drone (Pa-Sa-Sa-Sa' plucks, C# Sa) + a very soft sustained pad"""
    x = np.zeros(N); sa = 138.6
    cyc = [sa * 0.75, sa, sa, sa / 2]; step = 0.62
    def pluck(f, d=3.0):
        t = tt(d); y = np.zeros(len(t))
        for h in range(1, 14): y += np.sin(2 * np.pi * f * h * t * (1 + 0.0004 * h)) * (1 / h ** 0.9) * np.exp(-t * (0.6 + 0.25 * h))
        y *= 1 + 0.25 * np.sin(2 * np.pi * 0.7 * t); y[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR)); return y
    P = {f: pluck(f) for f in set(cyc)}
    k = 0; tpos = 0.2
    while tpos < DUR:
        y = P[cyc[k % 4]]; i = int(tpos * SR); n = min(len(y), N - i)
        if n > 0: x[i:i + n] += y[:n] * (0.8 if k % 4 else 1.0)
        k += 1; tpos += step * (2.0 if k % 4 == 0 else 1.0)
    t = np.arange(N) / SR
    x += (np.sin(2 * np.pi * sa * t) + 0.5 * np.sin(2 * np.pi * sa * 1.5 * t)) * 0.15 * (0.7 + 0.3 * np.sin(2 * np.pi * t / 9))
    x = lp(x, 3000); fade = np.ones(N); fo = int(1.8 * SR); fade[-fo:] = np.linspace(1, 0, fo); fi = int(0.6 * SR); fade[:fi] *= np.linspace(0, 1, fi)
    return x / (np.abs(x).max() + 1e-9) * fade

FX = dict(bell=bell, bead=bead, tick=tick, tap=tap, shimmer=shimmer, swell=swell, swipe=swipe, inhale=inhale, heartbeat=heartbeat, whoosh=whoosh, slide=slide, pop=pop, plop=plop, gulp=gulp, boing=boing, bubbles=bubbles, sizzle=sizzle,
          sparkle=sparkle, thud=thud, slam=slam, tock=tock, zip=zip_, alarm=alarm)
LEVEL = dict(bell=-14, bead=-20, tick=-24, tap=-20, shimmer=-24, swell=-22, swipe=-22, inhale=-15, heartbeat=-8, whoosh=-17, slide=-19, pop=-14, plop=-15, gulp=-11, boing=-15, bubbles=-21, sizzle=-18, sparkle=-17,
             thud=-11, slam=-9, tock=-18, zip=-14, alarm=-17)


# ---------- the music bed: soft pad + plucked arpeggio, 100 BPM, I–vi–IV–V ----------
def music_bed():
    bpm = 100; beat = 60 / bpm; bar = beat * 4
    chords = [[261.6, 329.6, 392.0], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6], [196.0, 246.9, 293.7]]
    x = np.zeros(N)
    nb = int(np.ceil(DUR / bar)) + 1
    for b in range(nb):
        ch = chords[b % 4]; st = int(b * bar * SR); n = int(bar * SR)
        if st >= N: break
        t = tt(bar); e = np.minimum(1, t / 0.4) * np.minimum(1, (bar - t) / 0.4)
        pad = sum(np.sin(2 * np.pi * f / 2 * t) + 0.25 * np.sin(2 * np.pi * f * t) for f in ch) * e * 0.10
        x[st:st + n] += pad[:max(0, min(n, N - st))]
        for k in range(8):                                                       # eighth-note pluck arpeggio
            f = ch[[0, 1, 2, 1, 2, 0, 1, 2][k]] * (2 if k % 4 == 2 else 1); ps = st + int(k * beat / 2 * SR); pn = int(0.5 * SR)
            if ps + pn >= N: continue
            pt = tt(0.5); pl = (np.sin(2 * np.pi * f * pt) + 0.35 * np.sin(4 * np.pi * f * pt)) * env(pn, 0.003, 7) * 0.12
            x[ps:ps + pn] += pl
    x = lp(x, 3200)
    fade = np.ones(N); fo = int(1.2 * SR); fade[-fo:] = np.linspace(1, 0, fo)
    return x / (np.abs(x).max() + 1e-9) * fade

def music_tension():
    """low drone + slow minor pulse, for mysterious / tense explainers (script.json "music": "tension")"""
    t = np.arange(N) / SR; x = np.zeros(N)
    for f, g in [(55, 0.5), (82.4, 0.3), (110, 0.2), (130.8, 0.12)]: x += np.sin(2 * np.pi * f * t + np.sin(t * 0.3) * 0.5) * g
    x *= 0.55 + 0.45 * np.sin(2 * np.pi * t / 8) ** 2
    beat = 60 / 84; ping = lambda f: (np.sin(2 * np.pi * f * tt(1.2)) + 0.3 * np.sin(4 * np.pi * f * tt(1.2))) * env(int(1.2 * SR), 0.01, 5)
    seq = [220.0, 261.6, 196.0, 174.6]
    for k in range(int(DUR / (beat * 2))):
        i = int(k * beat * 2 * SR); pg = ping(seq[(k // 2) % 4]) * 0.35
        if i + len(pg) < N: x[i:i + len(pg)] += pg
    x = lp(x, 2200); fade = np.ones(N); fo = int(1.5 * SR); fade[-fo:] = np.linspace(1, 0, fo); fi = int(0.8 * SR); fade[:fi] *= np.linspace(0, 1, fi)
    return x / (np.abs(x).max() + 1e-9) * fade

LIBFX = dict(shankh=-13, ghanta=-14, boom=-11, riser=-17, damru_roll=-15, fire=-19, wind=-20, chimes=-20, heartbeat=-10, ping=-15)


def load_audio(f):
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(out, dtype=np.float32).reshape(-1, 2).astype(np.float64); return a


mix = np.zeros((N, 2))
# voice
vf = P / 'data/narration.wav'
voice = None
if vf.exists():
    v = load_audio(vf)[:N]; voice = np.zeros((N, 2)); voice[:len(v)] = v
    rms = np.sqrt(np.mean(voice ** 2) + 1e-12); voice *= db(-19) / rms
    mix += voice
# music
_rj = P / 'reel.json'
_V2BED = _rj.exists() and json.loads(_rj.read_text()).get('style') != 'v1'
mus = script.get('music', 'bed')
if isinstance(mus, list):                              # sections: [{"bed": "damru", "start": 0, "end": 43}, ...]; gaps are silence
    for sec in mus:
        a = load_audio(SND / 'beds' / f"{sec['bed']}.wav")
        a *= db(sec.get('level', (-29 if _V2BED else -32) if voice is not None else -24)) / (np.sqrt(np.mean(a ** 2)) + 1e-12)
        i0, i1 = int(sec['start'] * SR), min(N, int(sec.get('end', DUR) * SR)); n = i1 - i0
        if n <= 0: continue
        seg_ = np.concatenate([a] * (int(np.ceil(n / len(a))) + 1))[:n].copy()
        fi, fo = int(sec.get('fade_in', 0.8) * SR), int(sec.get('fade_out', 0.8) * SR)
        if fi: seg_[:fi] *= np.linspace(0, 1, fi)[:, None]
        if fo: seg_[-fo:] *= np.linspace(1, 0, fo)[:, None]
        if voice is not None:
            lev = np.abs(voice.mean(1)); lev = signal.lfilter([1 - 0.9995], [1, -0.9995], lev); lev /= lev.max() + 1e-9
            seg_ *= (1 - 0.45 * np.clip(lev[i0:i1] * 3, 0, 1))[:, None]
        mix[i0:i1] += seg_
    mus = 'sections'
if mus and mus not in ('none', 'sections'):
    LIB = SND / 'beds' / f'{mus}.wav'
    if LIB.exists():                                   # library bed (dawn, om, damru, bansuri, santoor, rain): stereo, looped
        a = load_audio(LIB); reps = int(np.ceil(N / len(a))) + 1; a = np.concatenate([a] * reps)[:N]
        fo = int(1.8 * SR); a[-fo:] *= np.linspace(1, 0, fo)[:, None]
        a *= db(-32 if voice is not None else -24) / (np.sqrt(np.mean(a ** 2)) + 1e-12)
        if voice is not None:
            lev = np.abs(voice.mean(1)); lev = signal.lfilter([1 - 0.9995], [1, -0.9995], lev); lev /= lev.max() + 1e-9
            a *= (1 - 0.45 * np.clip(lev * 3, 0, 1))[:, None]
        mix += a; mus_done = True
    else:
        mus_done = False
    m = None if mus_done else music_bed() if mus == 'bed' else music_tension() if mus == 'tension' else music_tanpura() if mus == 'tanpura' else None
    if m is None and not mus_done:
        a = load_audio(P / mus)[:N]; m = np.zeros(N); m[:len(a)] = a.mean(1); m /= np.abs(m).max() + 1e-9
    if not mus_done:
        m = np.stack([m, m], 1) * db(-22 if voice is not None else -20)
        if voice is not None:                                                        # duck under the voice
            lev = np.abs(voice.mean(1)); lev = signal.lfilter([1 - 0.9995], [1, -0.9995], lev); lev /= lev.max() + 1e-9
            m *= (1 - 0.55 * np.clip(lev * 3, 0, 1))[:, None]
        mix += m

# ---------- sound v2 (Dec 2026): dholak groove under the story, drop to tanpura for the verse, groove back for the lesson ----------
def dholak(dur, bpm=84, seed=3):
    r = np.random.default_rng(seed); x = np.zeros(int(dur * SR) + SR); m = 60 / bpm / 2
    def bass(v):
        d = 0.42; t = tt(d); f = 85 + 60 * np.exp(-t * 28)
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7) + lp(noise(d), 600) * np.exp(-t * 60) * 0.35) * v
    def treb(v, bright=1.0):
        d = 0.16; t = tt(d); ring = (np.sin(2 * np.pi * 520 * t) + 0.6 * np.sin(2 * np.pi * 790 * t) + 0.3 * np.sin(2 * np.pi * 1240 * t)) * np.exp(-t * 26)
        return (ring * 0.5 + bp(noise(d), 1800, 6500) * np.exp(-t * 55) * 0.6 * bright) * v
    def slap(v): d = 0.08; t = tt(d); return bp(noise(d), 900, 5000) * np.exp(-t * 70) * v * 0.7
    def manjira(v):
        d = 0.9; t = tt(d); y = sum(np.sin(2 * np.pi * f * t) * g for f, g in [(2210, 0.5), (3390, 0.35), (4870, 0.25), (6230, 0.15)])
        return y * np.exp(-t * 5.5) * v * 0.35
    pat = ['dha', 'ge', 'na', 'ti', 'na', 'ka', 'dhi', 'na']
    k = 0; tpos = 0.0
    while tpos < dur:
        b = pat[k % 8]; v = 0.75 + 0.25 * r.random(); j = int((tpos + r.normal(0, 0.006)) * SR)
        hits = {'dha': [bass(v), treb(v * 0.7)], 'dhi': [bass(v * 0.8), treb(v * 0.8)], 'ge': [bass(v * 0.65)], 'na': [treb(v)], 'ti': [treb(v * 0.5, 0.6)], 'ka': [slap(v)]}[b]
        if k % 8 in (0, 4): hits.append(manjira(0.8 if k % 8 == 0 else 0.5))
        for h in hits:
            if j >= 0 and j + len(h) < len(x): x[j:j + len(h)] += h
        k += 1; tpos += m
    return x[:int(dur * SR)]

def tanpura_seg(dur):
    sa = 138.6; x = np.zeros(int(dur * SR) + 4 * SR); cyc = [sa * 0.75, sa, sa, sa / 2]
    def pluck(f, d=3.0):
        t = tt(d); y = sum(np.sin(2 * np.pi * f * h * t * (1 + 0.0004 * h)) * (1 / h ** 0.9) * np.exp(-t * (0.6 + 0.25 * h)) for h in range(1, 16))
        y = y * (1 + 0.25 * np.sin(2 * np.pi * 0.7 * t)); y[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR)); return y
    Pl = {f: pluck(f) for f in set(cyc)}; k = 0; tpos = 0.0
    while tpos < dur:
        y = Pl[cyc[k % 4]]; i = int(tpos * SR); x[i:i + len(y)] += y * (0.8 if k % 4 else 1.0); k += 1; tpos += 0.62 * (2.0 if k % 4 == 0 else 1.0)
    return lp(x[:int(dur * SR)], 6000)

V2 = False
RJ = P / 'reel.json'
if RJ.exists():
    reel = json.loads(RJ.read_text()); V2 = reel.get('style') != 'v1'
if V2:
    LJ = json.loads((P / 'data/lines.json').read_text())
    L = LJ['lines'] if isinstance(LJ, dict) else LJ
    def lspan(i): l = L[i]; return (l.get('s', l.get('start')), l.get('e', l.get('end')))
    vlines = [sh.get('line') for sh in reel['shots'] if sh.get('scene') == 'verse' and sh.get('line') is not None] + [x for sh in reel['shots'] if sh.get('scene') == 'verse' for x in sh.get('lines', [])]
    vs, ve = (lspan(min(vlines))[0], lspan(max(vlines))[1]) if vlines else (None, None)
    oi = next((i for i, l in enumerate(L) if 'अंजनेय' in l.get('text', '')), len(L) - 1); os_ = lspan(oi)[0]
    def put(y, t0, lev, fi=0.25, fo=0.6, duck=0.35):
        y = y / (np.sqrt(np.mean(y ** 2)) + 1e-12) * db(lev); n = len(y)
        if fi: y[:int(fi * SR)] *= np.linspace(0, 1, int(fi * SR))
        if fo: y[-int(fo * SR):] *= np.linspace(1, 0, int(fo * SR))
        i0 = int(t0 * SR); n = min(n, N - i0); y = y[:n]
        if voice is not None and duck:
            lev_ = np.abs(voice.mean(1)); lev_ = signal.lfilter([1 - 0.999], [1, -0.999], lev_); lev_ /= lev_.max() + 1e-9
            y = y * (1 - duck * np.clip(lev_[i0:i0 + n] * 3, 0, 1))
        mix[i0:i0 + n, 0] += y * 0.97; mix[i0:i0 + n, 1] += y
    g_end1 = (vs - 0.35) if vs else os_ + 1.5
    # dholak groove removed 18 Dec 2026 (owner asked for no dholak); bed is lifted instead (see _V2BED)
    if vs:
        put(tanpura_seg(ve - vs + 1.6), vs - 0.4, -27, fi=0.6, fo=1.0, duck=0.15)
        g2 = DUR - (ve + 0.15)
    # voice polish: low-cut, presence lift, gentle compression, short room
    if voice is not None:
        mix -= voice
        v = voice.mean(1); v = hp(v, 85); v = v + bp(v, 2500, 5500) * 0.45 - bp(v, 200, 320) * 0.2
        e = signal.lfilter([1 - 0.995], [1, -0.995], np.abs(v)); thr = np.percentile(e[e > 1e-6], 70) if np.any(e > 1e-6) else 1
        gain = np.where(e > thr, (thr / (e + 1e-12)) ** (1 - 1 / 2.5), 1.0); v = v * gain
        ir_n = int(0.35 * SR); ir = rng.standard_normal(ir_n) * np.exp(-np.linspace(0, 9, ir_n)); ir = lp(ir, 3500)
        wet = signal.fftconvolve(v, ir)[:len(v)]; wet *= 0.06 * np.abs(v).max() / (np.abs(wet).max() + 1e-9)
        v = v + wet; v *= db(-18.5) / (np.sqrt(np.mean(v ** 2)) + 1e-12)
        mix += np.stack([v, v], 1)
# effects
for c in cj['cues']:
    LF = SND / 'fx' / f"{c['type']}.wav"
    if c['type'] not in FX and LF.exists():           # library effect: shankh, ghanta, boom, riser, damru_roll, fire, wind, chimes, heartbeat
        x = load_audio(LF) * db(LIBFX.get(c['type'], -16)) * c.get('gain', 1.0)
        i = int(c['t'] * SR); n = min(len(x), N - i)
        if n > 0 and i >= 0: mix[i:i + n] += x[:n]
        continue
    fn = FX.get(c['type'])
    if not fn: print('unknown cue type, skipped:', c['type']); continue
    x = fn(**({'d': c['dur']} if c.get('dur') else {}))
    x = lp(x, 9000 if V2 else 5000) * db(LEVEL[c['type']]) * (1.0 if c['type'] != 'bell' else 1.0) * c.get('gain', 1.0) / (np.abs(x).max() + 1e-9) * 0.9
    i = int(c['t'] * SR); n = min(len(x), N - i)
    if n > 0 and i >= 0: pan = c.get('pan', 0.0); mix[i:i + n, 0] += x[:n] * (1 - max(0, pan)); mix[i:i + n, 1] += x[:n] * (1 + min(0, pan))
# master: gentle soft-clip, peak -1 dBFS
mix = np.tanh(mix * 1.2) / 1.2
mix *= db(-1) / (np.abs(mix).max() + 1e-9)
wavfile.write(P / 'data/mix.wav', SR, (mix * 32767).astype(np.int16))
print(f"data/mix.wav: {DUR:.2f} s · voice: {'yes' if voice is not None else 'NO (captions-only)'} · music: {mus} · {len(cj['cues'])} cues")
