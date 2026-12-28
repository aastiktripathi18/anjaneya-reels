# आज का अर्जुन — Janak's dream in the chibi storybook style (warm dusk palette, block-print walls, top captions).
import sys, json, math, subprocess, numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont
from chibi import *

P = '/home/claude/anime/janak/'
W, H, FPS = 1080, 1920, 24
T = json.load(open(P + 'data/timing.json')); WORDS = json.load(open(P + 'data/words.json'))
ST, EN, SPK = T['starts'], T['ends'], T['spk']; DUR = T['dur'] + 0.5
def Wd(line, i): return [w for w in WORDS if w['line'] == line][i]['s']
import scipy.io.wavfile as wv
fs_, nar = wv.read(P + 'data/narration.wav'); mono = nar.astype(np.float32).mean(1) / 32768; hop = fs_ // FPS
ENV = np.array([np.sqrt(np.mean(mono[i:i + hop] ** 2)) for i in range(0, len(mono), hop)]); ENV = list(ENV / ENV.max())
def talk(who, t):
    for s, e, sp in zip(ST, EN, SPK):
        if sp == who and s - 0.04 <= t <= e + 0.04:
            v = ENV[min(int(t * FPS) // 2 * 2, len(ENV) - 1)]; return 0 if v < 0.1 else min(1, 0.15 + v * 1.2)
    return 0.0
def blinkf(t, period=3.3, off=0.0): return ((t + off) % period) < 0.1

FONT = '/home/claude/anime/fonts/mukta800.ttf'
def F(sz, f=FONT): return ImageFont.truetype(f, sz, layout_engine=ImageFont.Layout.RAQM)
def to_bgra(im):
    a = np.array(im); b = a[..., [2, 1, 0, 3]].astype(np.float32); b[..., :3] *= b[..., 3:4] / 255; return b.astype(np.uint8)
def over(dst, src):
    a = src[..., 3:4].astype(np.float32) / 255
    return (src.astype(np.float32) + dst.astype(np.float32) * (1 - a)).astype(np.uint8)
def place(out, img, y):
    if img is None: return out
    h = img.shape[0]; out[y:y + h] = over(out[y:y + h], img); return out

