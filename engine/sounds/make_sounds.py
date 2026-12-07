"""Anjaneya reel sound library: original devotional beds + effects, synthesized with numpy (no samples, no licences).

    ~/.faceless-shorts/venv/bin/python make_sounds.py            -> beds/*.wav, fx/*.wav, preview.mp3, preview.txt

Beds (60 s, stereo, 48 kHz, made to sit UNDER a voice):
  dawn     temple at sunrise: breeze, birds, far-off bells, a low warm hum
  om       a deep breathing "AUM" choir drone (formant-synthesized voices)
  damru    Shiva's pulse: damru double-strokes, low drone, big drum every 4 bars, a roll every 8
  bansuri  slow bansuri phrases in Raag Bhupali over a soft string pad
  santoor  hammered-santoor arpeggios with tremolo, gentle and emotional
  rain     soft rain, distant thunder, wind chimes
Effects: shankh, ghanta, boom, riser, damru_roll, fire, wind, chimes, heartbeat
"""
import subprocess
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
OUT = Path(__file__).resolve().parent
rng = np.random.default_rng(108)


# ---------- basics ----------
def tt(d): return np.arange(int(d * SR)) / SR
def noise(d): return rng.standard_normal(int(d * SR))
def lp(x, f, o=2): b, a = signal.butter(o, min(f, SR / 2 - 100) / (SR / 2), 'low'); return signal.lfilter(b, a, x)
def hp(x, f, o=2): b, a = signal.butter(o, f / (SR / 2), 'high'); return signal.lfilter(b, a, x)
def bp(x, f0, f1, o=2): b, a = signal.butter(o, [f0 / (SR / 2), min(f1, SR / 2 - 100) / (SR / 2)], 'band'); return signal.lfilter(b, a, x)
def db(v): return 10 ** (v / 20)
def adsr(n, a, r):
    e = np.ones(n); na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def pink(d):
    w = noise(d); b = [0.049922035, -0.095993537, 0.050612699, -0.004408786]; a = [1, -2.494956002, 2.017265875, -0.522189400]
    return signal.lfilter(b, a, w) * 4
def place(buf, x, t, pan=0.0, g=1.0):
    """add mono x into stereo buf at time t with constant-power pan (-1 left … +1 right)"""
    i = int(t * SR); n = min(len(x), buf.shape[0] - i)
    if n <= 0: return
    th = (pan + 1) * np.pi / 4
    buf[i:i + n, 0] += x[:n] * g * np.cos(th); buf[i:i + n, 1] += x[:n] * g * np.sin(th)
def reverb(st, decay=2.5, mix=0.3, tone=5000):
    """stereo convolution reverb with a synthetic decaying-noise impulse"""
    n = int(decay * SR); t = np.arange(n) / SR; out = st.copy()
    for ch in range(2):
        ir = lp(rng.standard_normal(n), tone) * np.exp(-t * 6.9 / decay); ir[:int(0.012 * SR)] *= np.linspace(0, 1, int(0.012 * SR))
        ir /= np.sqrt((ir ** 2).sum())
        wet = signal.fftconvolve(st[:, ch], ir)[:len(st)]
        out[:, ch] = st[:, ch] * (1 - mix) + wet * mix * 1.6
    return out
def stereo(x): return np.stack([x, x], 1)
def finish(st, peak=-1.0, fade_in=1.5, fade_out=2.5):
    st = st.copy(); n = len(st)
    fi, fo = int(fade_in * SR), int(fade_out * SR)
    if fi: st[:fi] *= np.linspace(0, 1, fi)[:, None]
    if fo: st[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return st / (np.abs(st).max() + 1e-9) * db(peak)
def save(st, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    wavfile.write(path, SR, (np.clip(st, -1, 1) * 32767).astype(np.int16)); print('wrote', path.relative_to(OUT))


# ---------- instruments ----------
def bell_tone(f0, d=4.0, bright=1.0):
    t = tt(d); parts = [(0.5, 0.9, 0.9), (1.0, 1.0, 1.3), (1.19, 0.5, 1.8), (1.56, 0.4, 2.2), (2.0, 0.35, 2.8), (2.66, 0.25 * bright, 3.6), (3.01, 0.15 * bright, 4.2), (4.1, 0.08 * bright, 5.5)]
    x = sum(g * np.sin(2 * np.pi * f0 * r * t * (1 + 0.0012 * np.sin(2 * np.pi * 2.7 * t)) + r) * np.exp(-t * k) for r, g, k in parts)
    x[:int(0.003 * SR)] *= np.linspace(0, 1, int(0.003 * SR)); return x
def chirp(f0=3000, f1=4200, d=0.08):
    t = tt(d); f = np.linspace(f0, f1, len(t)) + 300 * np.sin(2 * np.pi * 30 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2
def damru_hit(f0=200, accent=1.0):
    d = 0.32; t = tt(d); f = f0 * (0.62 + 0.38 * np.exp(-t * 28))
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)
    skin = bp(noise(d), 900, 3800) * np.exp(-t * 60) * 0.5
    rattle = bp(noise(d), 2500, 7000) * np.exp(-t * 40) * 0.25
    return (body + skin + rattle) * accent
def big_drum(d=1.6):
    t = tt(d); f = 70 * (0.55 + 0.45 * np.exp(-t * 9))
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.2) + lp(noise(d), 400) * np.exp(-t * 18) * 0.6)
def flute_note(f0, d, f_prev=None, glide=0.0, breath=0.18):
    t = tt(d); f = np.full(len(t), f0)
    if f_prev and glide > 0:
        ng = int(glide * SR); f[:ng] = f_prev * (f0 / f_prev) ** (0.5 - 0.5 * np.cos(np.pi * np.linspace(0, 1, ng)))
    vib = 1 + 0.006 * np.sin(2 * np.pi * 5.2 * t) * np.clip((t - 0.35) / 0.5, 0, 1)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    tone = np.sin(ph) + 0.18 * np.sin(2 * ph) + 0.05 * np.sin(3 * ph)
    air = bp(noise(d), f0 * 0.8, f0 * 3.5) * breath
    e = adsr(len(t), 0.09, min(0.35, d * 0.4)) * (0.85 + 0.15 * np.sin(np.pi * np.clip(t / d, 0, 1)))
    return (tone + air) * e
def santoor_note(f0, d=2.2):
    t = tt(d); x = np.zeros(len(t))
    for det in (-0.6, 0.0, 0.7):  # three strings per course, slightly detuned (cents-ish in Hz)
        for k in range(1, 9):
            fk = (f0 + det) * k * (1 + 0.0004 * k * k)
            x += np.sin(2 * np.pi * fk * t + rng.random() * 6) * (0.9 / k ** 1.1) * np.exp(-t * (1.2 + 0.55 * k))
    x[:int(0.002 * SR)] *= np.linspace(0, 1, int(0.002 * SR))
    return x / 3
def formant_voice(f0, d, formants, jitter=0.003):
    t = tt(d); vib = 1 + jitter * np.sin(2 * np.pi * (4.6 + rng.random()) * t) + 0.002 * lp(noise(d), 3) * 20
    ph = 2 * np.pi * np.cumsum(f0 * vib) / SR
    src = signal.sawtooth(ph) + 0.4 * signal.sawtooth(ph * 0.5 * 2)  # bright buzz
    out = np.zeros(len(t))
    for fc, bw, g in formants: out += bp(src, max(40, fc - bw / 2), fc + bw / 2, 2) * g
    return out


# ---------- beds (60 s) ----------
D = 60.0
SA = 146.83  # D3 as Sa for melodic beds
BHUP = {'S': 1, 'R': 9 / 8, 'G': 5 / 4, 'P': 3 / 2, 'D': 5 / 3}


def bed_dawn():
    st = np.zeros((int(D * SR), 2))
    w = lp(pink(D), 700) * (0.55 + 0.45 * np.sin(2 * np.pi * 0.07 * tt(D))) * 0.35
    st += np.stack([w, np.roll(w, 2400)], 1)
    hum = (np.sin(2 * np.pi * SA / 2 * tt(D)) + 0.4 * np.sin(2 * np.pi * SA * 3 / 4 * tt(D))) * 0.05 * (0.7 + 0.3 * np.sin(2 * np.pi * tt(D) / 11))
    st += stereo(lp(hum, 600))
    t = 1.0
    while t < D - 2:  # bird calls in little groups
        n, f0 = rng.integers(2, 6), rng.uniform(2600, 3600); pan = rng.uniform(-0.9, 0.9)
        for k in range(n):
            place(st, lp(chirp(f0 * rng.uniform(0.95, 1.1), f0 * rng.uniform(1.15, 1.45), rng.uniform(0.05, 0.12)), 7000) * 0.12, t + k * rng.uniform(0.09, 0.18), pan)
        t += rng.uniform(1.6, 4.5)
    t = 2.5
    while t < D - 4:  # far temple bells
        place(st, bell_tone(rng.choice([587, 659, 784, 880]), 5.0, 0.6) * 0.07, t, rng.uniform(-0.5, 0.5)); t += rng.uniform(6, 11)
    return finish(reverb(st, 3.5, 0.35, 4500))


def bed_om():
    A = [(730, 120, 1.0), (1090, 140, 0.55), (2440, 200, 0.25)]   # "a"
    U = [(320, 90, 1.0), (800, 110, 0.4), (2240, 200, 0.12)]      # "u"
    M = [(260, 80, 1.0), (1000, 100, 0.08)]                         # "m" (nasal hum)
    cyc = 9.0; st = np.zeros((int(D * SR), 2))
    for vi, (f0, pan, off) in enumerate([(98.0, -0.4, 0.0), (98.4, 0.4, 0.35), (65.4, 0.0, 0.15), (130.8, 0.15, 0.6)]):
        g = 0.55 if f0 < 70 else 1.0
        a, u, m = formant_voice(f0, D, A), formant_voice(f0, D, U), formant_voice(f0, D, M)
        t = (tt(D) + off) % cyc / cyc   # 0..1 through one A-U-M breath
        ea = np.clip(1 - np.abs(t - 0.18) / 0.2, 0, 1); eu = np.clip(1 - np.abs(t - 0.42) / 0.18, 0, 1); em = np.clip(1 - np.abs(t - 0.72) / 0.25, 0, 1)
        breath = np.clip(t / 0.06, 0, 1) * np.clip((0.97 - t) / 0.06, 0, 1)
        v = (a * ea + u * eu + m * em) * breath * g
        place(st, v, 0, pan, 0.5)
    st += stereo(np.sin(2 * np.pi * 49 * tt(D)) * 0.08)
    return finish(reverb(lp(st.T, 4000).T, 4.5, 0.45, 3500))


def bed_damru():
    st = np.zeros((int(D * SR), 2)); bpm = 116; beat = 60 / bpm; bar = 4 * beat
    drone = (np.sin(2 * np.pi * 55 * tt(D)) + 0.5 * np.sin(2 * np.pi * 82.4 * tt(D)) + 0.25 * signal.sawtooth(2 * np.pi * 110 * tt(D)))
    st += stereo(lp(drone, 350) * 0.12 * (0.8 + 0.2 * np.sin(2 * np.pi * tt(D) / bar / 2)))
    nb = int(D / bar)
    for b in range(nb):
        t0 = 1.0 + b * bar
        if t0 > D - 2: break
        if b % 4 == 0: place(st, big_drum() * 0.9, t0, 0)
        if b % 8 == 7:   # accelerating roll into the next phrase
            for k in range(14):
                tk = t0 + bar * (1 - (1 - k / 14) ** 1.6); place(st, damru_hit(210, 0.35 + 0.5 * k / 14) * 0.5, tk, 0.2 * np.sin(k))
            continue
        for q in range(4):  # "da-ma" double strokes, accent on 1 and 3
            for s, (dt, f, acc) in enumerate([(0, 205, 1.0 if q % 2 == 0 else 0.7), (beat * 0.5, 170, 0.6)]):
                place(st, damru_hit(f * rng.uniform(0.98, 1.02), acc) * 0.45, t0 + q * beat + dt + rng.normal(0, 0.004), -0.25 if s == 0 else 0.25)
    return finish(reverb(st, 2.2, 0.25, 5000))


def bed_bansuri():
    st = np.zeros((int(D * SR), 2))
    pad = sum(signal.sawtooth(2 * np.pi * f * tt(D)) * g for f, g in [(SA / 2, 0.5), (SA / 2 * 1.5, 0.3), (SA, 0.25), (SA * 1.002, 0.25)])
    st += stereo(lp(pad, 900) * 0.07 * (0.75 + 0.25 * np.sin(2 * np.pi * tt(D) / 13)))
    # phrases (note, beats); '.' = lower octave, "'" = upper; ~ = glide from previous
    phrases = [
        [('G', 2), ('~R', 1), ('S', 3)], [('D.', 1), ('S', 1), ('R', 1), ('G', 3)], [('P', 1.5), ('G', 1), ('~R', 1), ('G', 2.5)],
        [('D', 2), ('~P', 1), ('G', 1), ('R', 1), ('S', 3)], [("S'", 2), ('D', 1), ('~P', 2), ('G', 3)], [('R', 1), ('G', 1), ('P', 1), ('D', 1), ('~P', 1), ('G', 3)],
        [('G', 1), ('R', 1), ('S', 1), ('D.', 2), ('~S', 3)],
    ]
    beat = 0.62; t = 2.0; base = SA * 2
    def freq(n):
        n = n.lstrip('~'); mul = 0.5 if n.endswith('.') else 2 if n.endswith("'") else 1
        return base * BHUP[n.rstrip(".'")] * mul
    pi = 0
    while t < D - 6:
        prev = None
        for n, b in phrases[pi % len(phrases)]:
            d = b * beat; f = freq(n)
            place(st, flute_note(f, d + 0.25, prev, 0.16 if n.startswith('~') else 0.0) * 0.16, t, 0.1)
            prev = f; t += d
        t += rng.uniform(2.0, 3.2); pi += 1
    return finish(reverb(st, 3.8, 0.42, 6000))


def bed_santoor():
    st = np.zeros((int(D * SR), 2)); base = SA * 2
    scale = [base * BHUP[k] for k in 'SRGPD'] + [base * 2 * BHUP[k] for k in 'SRG']
    pad = sum(np.sin(2 * np.pi * f * tt(D)) * g for f, g in [(SA, 0.4), (SA * 1.5, 0.25), (SA * 2, 0.2)])
    st += stereo(lp(pad, 700) * 0.05)
    patterns = [[0, 2, 3, 5, 3, 2], [1, 3, 4, 6, 4, 3], [2, 4, 5, 7, 5, 4], [0, 2, 4, 5, 4, 2], [3, 2, 1, 0, 1, 2]]
    step = 0.21; t = 1.5; k = 0
    while t < D - 4:
        pat = patterns[(k // 2) % len(patterns)]
        for j, i in enumerate(pat):
            f = scale[i]; pan = -0.6 + 1.2 * i / 7
            place(st, santoor_note(f) * (0.9 if j == 0 else 0.6), t, pan, 0.22)
            if j == len(pat) - 1:  # tremolo on the last note of each figure
                for r in range(1, 5): place(st, santoor_note(f, 1.2) * 0.35, t + r * step / 2.2, pan, 0.22)
            t += step
        t += step * (2 if k % 2 else 0.5); k += 1
    return finish(reverb(st, 3.0, 0.35, 7000))


def bed_rain():
    st = np.zeros((int(D * SR), 2))
    r1, r2 = lp(bp(noise(D), 500, 5000), 3500), lp(bp(noise(D), 500, 5000), 3500)
    lvl = np.clip(0.75 + 0.25 * lp(noise(D), 0.3) * 30, 0.5, 1.1)
    st += np.stack([r1, r2], 1) * 0.10 * lvl[:, None]
    st += stereo(lp(pink(D), 250) * 0.10)               # body of the rain on the roof
    drop = lambda: lp(bp(noise(0.03), 800, 4000), 3000) * np.exp(-tt(0.03) * 160) * np.hanning(int(0.03 * SR))
    for _ in range(int(D * 14)):  # soft nearby drops (windowed: no clicks)
        place(st, drop() * rng.uniform(0.03, 0.10), rng.uniform(0, D - 0.1), rng.uniform(-1, 1))
    for t0 in (14.0, 41.0):  # distant thunder
        d = 6.0; th = lp(noise(d), 140, 3) * (np.exp(-tt(d) * 0.8) * (1 - np.exp(-tt(d) * 4))) * 2.5
        place(st, th, t0, rng.uniform(-0.4, 0.4))
    t = 3.0
    while t < D - 3:  # wind chimes
        for k in range(rng.integers(2, 5)): place(st, bell_tone(rng.choice([1568, 1760, 2093, 2349, 2637]), 3.0, 0.4) * 0.06, t + k * rng.uniform(0.1, 0.3), rng.uniform(-0.7, 0.7))
        t += rng.uniform(5, 10)
    return finish(reverb(st, 2.5, 0.25, 5000))


# ---------- effects ----------
def fx_shankh():
    d = 4.2; t = tt(d); f0 = 233.08
    bend = f0 * (0.94 + 0.06 * (1 - np.exp(-t * 5))) * (1 + 0.004 * np.sin(2 * np.pi * 5.5 * t))
    ph = 2 * np.pi * np.cumsum(bend) / SR
    tone = sum(np.sin(k * ph) * g for k, g in [(1, 1.0), (2, 0.6), (3, 0.45), (4, 0.3), (5, 0.2), (6, 0.12), (7, 0.08)])
    e = np.clip(t / 0.7, 0, 1) ** 1.5 * np.clip((d - t) / 1.2, 0, 1)
    air = bp(noise(d), 400, 3000) * 0.18
    return finish(reverb(stereo(lp((tone + air) * e, 4500)), 3.0, 0.35), -1, 0, 0.3)
def fx_ghanta():
    x = bell_tone(196, 7.0, 1.0); x[:int(5.0 * SR)] += 0.5 * bell_tone(392.5, 5.0, 0.8)
    return finish(reverb(stereo(x), 4.0, 0.35), -1, 0, 0.5)
def fx_boom():
    d = 3.0; t = tt(d); f = 52 * (0.6 + 0.4 * np.exp(-t * 6))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.6) + lp(noise(d), 300) * np.exp(-t * 10) * 0.8
    return finish(reverb(stereo(x), 3.0, 0.3, 2000), -1, 0, 0.5)
def fx_riser():
    d = 2.2; t = tt(d); x = np.zeros(len(t))
    for k in range(40):
        seg_ = slice(int(k / 40 * len(t)), int((k + 1) / 40 * len(t))); fc = 300 * (20 ** (k / 40))
        x[seg_] = bp(noise(d), fc, fc * 1.6)[seg_]
    s = np.sin(2 * np.pi * np.cumsum(200 * (8 ** (t / d))) / SR) * 0.3
    return finish(reverb(stereo((x * 0.7 + s) * (t / d) ** 2), 1.5, 0.25), -1, 0.05, 0.05)
def fx_damru_roll():
    st = np.zeros((int(2.0 * SR), 2))
    for k in range(18): place(st, damru_hit(215, 0.4 + 0.6 * k / 18), 1.6 * (1 - (1 - k / 18) ** 1.7), 0.3 * np.sin(k))
    return finish(reverb(st, 1.5, 0.2), -1, 0, 0.2)
def fx_fire():
    d = 3.0; t = tt(d); roar = lp(noise(d), 500) * 0.6 * np.sin(np.pi * t / d)
    x = roar.copy()
    for _ in range(90):
        i = int(rng.uniform(0, d - 0.02) * SR); x[i:i + 600] += hp(noise(600 / SR), 1500)[:600] * np.exp(-np.arange(600) / 80) * rng.uniform(0.2, 0.9)
    return finish(stereo(x), -1, 0.2, 0.6)
def fx_wind():
    d = 3.5; t = tt(d); fc = 400 + 900 * np.sin(np.pi * t / d)
    x = np.zeros(len(t)); n = pink(d)
    for k in range(20):
        s_ = slice(int(k / 20 * len(t)), int((k + 1) / 20 * len(t))); x[s_] = bp(n, fc[s_].mean() * 0.7, fc[s_].mean() * 1.4)[s_]
    return finish(stereo(x * np.sin(np.pi * t / d) ** 1.5), -1, 0, 0.2)
def fx_chimes():
    st = np.zeros((int(3.5 * SR), 2))
    for k, f in enumerate([2093, 2349, 2637, 3136, 2794]): place(st, bell_tone(f, 2.5, 0.5) * 0.4, k * 0.09, -0.6 + 0.3 * k)
    return finish(reverb(st, 2.0, 0.3), -1, 0, 0.3)
def fx_ping():
    st = np.zeros((int(0.9 * SR), 2))
    for k, f in enumerate([1568.0, 2093.0]):
        d = 0.6; t = tt(d); x = (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 9) * adsr(len(t), 0.003, 0.05)
        place(st, x * 0.6, k * 0.09)
    return finish(reverb(st, 0.8, 0.15), -1, 0, 0.1)
def fx_heartbeat():
    st = np.zeros((int(2.4 * SR), 2))
    for t0 in (0.0, 1.1):
        for dt, g in ((0, 1.0), (0.22, 0.7)):
            d = 0.25; t = tt(d); x = np.sin(2 * np.pi * np.cumsum(60 * (0.7 + 0.3 * np.exp(-t * 20))) / SR) * np.exp(-t * 18) * g
            place(st, x, t0 + dt)
    return finish(st, -1, 0, 0.1)


BEDS = dict(dawn=bed_dawn, om=bed_om, damru=bed_damru, bansuri=bed_bansuri, santoor=bed_santoor, rain=bed_rain)
FX = dict(shankh=fx_shankh, ghanta=fx_ghanta, boom=fx_boom, riser=fx_riser, damru_roll=fx_damru_roll, fire=fx_fire, wind=fx_wind, chimes=fx_chimes, heartbeat=fx_heartbeat, ping=fx_ping)

if __name__ == '__main__':
    import sys
    only = set(sys.argv[1:])
    for name, f in BEDS.items():
        if not only or name in only: save(f(), OUT / 'beds' / f'{name}.wav')
    for name, f in FX.items():
        if not only or name in only: save(f(), OUT / 'fx' / f'{name}.wav')
    # preview: 12 s of each bed, then each effect, with a cue sheet
    parts, cues, t = [], [], 0.0
    gap = np.zeros((int(0.8 * SR), 2))
    for name in BEDS:
        sr, x = wavfile.read(OUT / 'beds' / f'{name}.wav'); x = x[int(14 * SR):int(26 * SR)].astype(float) / 32767
        x[:int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR))[:, None]; x[-int(0.8 * SR):] *= np.linspace(1, 0, int(0.8 * SR))[:, None]
        cues.append(f'{t:5.1f}s  bed: {name}'); parts += [x, gap]; t += len(x) / SR + 0.8
    for name in FX:
        sr, x = wavfile.read(OUT / 'fx' / f'{name}.wav'); x = x.astype(float) / 32767
        cues.append(f'{t:5.1f}s  fx: {name}'); parts += [x, gap]; t += len(x) / SR + 0.8
    allx = np.concatenate(parts); save(allx, OUT / 'preview.wav')
    (OUT / 'preview.txt').write_text('\n'.join(cues) + '\n')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(OUT / 'preview.wav'), '-af', 'loudnorm=I=-16:TP=-1.5', '-b:a', '192k', str(OUT / 'preview.mp3')], check=True)
    print('\n'.join(cues))
