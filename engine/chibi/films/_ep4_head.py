# आज का अर्जुन — Ep 3 in the chibi storybook style (warm dusk palette, block-print walls, top captions).
import sys, json, math, subprocess, numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont
from chibi import *

P = '/home/claude/anime/ep4/'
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

# ---------------- the room (world = 1080 x 1920) ----------------
FLOOR = 1560
rng = np.random.default_rng(5)
SKY_WIN = [(rng.uniform(0, 1), rng.uniform(0, 1)) for _ in range(60)]
def room(c, t, divine=0.0):
    g = cairo.LinearGradient(0, 0, 0, 1400); g.add_color_stop_rgba(0, *rgb('#6E2A48')); g.add_color_stop_rgba(1, *rgb('#A5486A'))
    c.rectangle(-600, -400, 2300, 1800); c.set_source(g); c.fill()
    # block-print lattice + little flowers
    for y in range(-400, 1400, 90):
        for x in range(-600, 1700, 90):
            xx = x + (45 if (y // 90) % 2 else 0)
            for ang in range(4):
                a = ang * math.pi / 2; ell(c, xx + math.cos(a) * 8, y + math.sin(a) * 8, 6, 6); c.set_source_rgba(*rgb('#E89AAE', 0.45)); c.fill()
            ell(c, xx, y, 4, 4); c.set_source_rgba(*rgb('#F6D28A', 0.6)); c.fill()
    c.set_source_rgba(*rgb('#C9708C', 0.35)); c.set_line_width(2)
    for k in range(-30, 40):
        c.move_to(k * 90 - 600, -400); c.line_to(k * 90 - 600 + 1800, 1400); c.stroke()
        c.move_to(k * 90 - 600, -400); c.line_to(k * 90 - 600 - 1800, 1400); c.stroke()
    # trim band
    c.rectangle(-600, 150, 2300, 26); c.set_source_rgba(*rgb('#D98A3C')); c.fill()
    for x in range(-600, 1700, 40): ell(c, x, 163, 6, 6); c.set_source_rgba(*rgb('#FFE2A0')); c.fill()
    # window with the dusk city
    wx, wy, ww, wh = 540, 360, 440, 640
    def arch(m=0):
        c.move_to(wx - ww / 2 - m, wy + wh + m); c.line_to(wx - ww / 2 - m, wy + 180)
        c.curve_to(wx - ww / 2 - m, wy - 20 - m, wx + ww / 2 + m, wy - 20 - m, wx + ww / 2 + m, wy + 180); c.line_to(wx + ww / 2 + m, wy + wh + m); c.close_path()
    arch(34); c.set_source_rgba(*rgb('#F2C97A')); c.fill(); arch(22); c.set_source_rgba(*rgb('#B8642E')); c.fill()
    c.save(); arch(); c.clip()
    g = cairo.LinearGradient(0, wy, 0, wy + wh); g.add_color_stop_rgba(0, *rgb('#3A1E5A')); g.add_color_stop_rgba(0.55, *rgb('#B04A78')); g.add_color_stop_rgba(1, *rgb('#F2A05A'))
    c.rectangle(wx - 300, wy - 100, 600, 900); c.set_source(g); c.fill()
    ell(c, wx + 110, wy + 140, 34, 34); c.set_source_rgba(*rgb('#FFF4D6')); c.fill(); ell(c, wx + 126, wy + 128, 30, 30); c.set_source_rgba(*rgb('#5A2A6A')); c.fill()
    for i, (u, v) in enumerate(SKY_WIN[:25]): ell(c, wx - 220 + u * 440, wy + v * 260, 2, 2); c.set_source_rgba(1, 1, 1, 0.5 + 0.4 * math.sin(t * 2 + i)); c.fill()
    base = wy + wh
    for k, (x, w, h, dome) in enumerate([(-240, 90, 170, 1), (-150, 70, 230, 0), (-80, 110, 190, 1), (30, 80, 260, 0), (100, 100, 200, 1), (190, 90, 150, 0)]):
        X = wx + x; c.rectangle(X, base - h, w, h); c.set_source_rgba(*rgb('#4A1E52')); c.fill()
        if dome: ell(c, X + w / 2, base - h, w / 2, w / 2.2); c.fill(); c.rectangle(X + w / 2 - 3, base - h - w / 2.2 - 26, 6, 26); c.fill()
        for j in range(4):
            u, v = SKY_WIN[25 + (k * 4 + j) % 35]; ell(c, X + 12 + u * (w - 24), base - h + 30 + v * (h - 50), 6, 9); c.set_source_rgba(*rgb('#FFC56E', 0.9)); c.fill()
    c.restore()
    # marigold toran across the arch
    for i in range(23):
        u = i / 22; x = wx - 250 + u * 500; y = wy - 30 + math.sin(u * math.pi * 4) ** 2 * 30
        ell(c, x, y, 12, 12); c.set_source_rgba(*rgb('#F28C28' if i % 2 else '#F6C232')); c.fill()
    # floor
    g = cairo.LinearGradient(0, 1380, 0, 1920); g.add_color_stop_rgba(0, *rgb('#7A2E4A')); g.add_color_stop_rgba(1, *rgb('#4E1C34'))
    c.rectangle(-600, 1380, 2300, 900); c.set_source(g); c.fill()
    c.set_source_rgba(*rgb('#9A4A66', 0.5)); c.set_line_width(2)
    for k in range(-12, 13): c.move_to(540 + k * 60, 1380); c.line_to(540 + k * 260, 2300); c.stroke()
    for y in (1450, 1560, 1700, 1880): c.move_to(-600, y); c.line_to(1700, y); c.stroke()
    c.rectangle(-600, 1372, 2300, 14); c.set_source_rgba(*rgb('#D98A3C')); c.fill()
    # study desk (left) with lamp + books
    c.rectangle(40, 1250, 300, 26); fs(c, '#9A5A34', 4)
    for x in (60, 300): c.rectangle(x, 1276, 20, 190); fs(c, '#7A4426', 4)
    for k, col in enumerate(['#3F7FC8', '#E2B33C', '#C8343E']): rrect(c, 70, 1222 - k * 26, 120 - k * 10, 24, 5); fs(c, col, 3)
    g = cairo.RadialGradient(280, 1150, 10, 280, 1150, 260); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.45); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    c.rectangle(0, 880, 600, 560); c.set_source(g); c.fill()
    c.move_to(280, 1250); c.line_to(280, 1160); c.set_source_rgba(*rgb(INK)); c.set_line_width(6); c.stroke()
    c.move_to(240, 1170); c.line_to(320, 1170); c.line_to(300, 1110); c.line_to(260, 1110); c.close_path(); fs(c, '#F6D28A', 4)
    # diya stand (right)
    for x in (960,):
        c.rectangle(x - 5, 1260, 10, 200); fs(c, '#C9962E', 3); ell(c, x, 1462, 40, 10); fs(c, '#C9962E', 3); ell(c, x, 1258, 30, 9); fs(c, '#C9962E', 3)
        fl = 0.85 + 0.15 * math.sin(t * 17) * math.sin(t * 7)
        g = cairo.RadialGradient(x, 1230, 4, x, 1230, 150); g.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.6 * fl); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
        c.rectangle(x - 160, 1080, 320, 320); c.set_source(g); c.fill()
        c.move_to(x, 1214 - 10 * fl); c.curve_to(x + 12, 1232, x + 8, 1252, x, 1252); c.curve_to(x - 8, 1252, x - 12, 1232, x, 1214 - 10 * fl); c.set_source_rgba(*rgb('#FFD36E')); c.fill()
    if divine > 0:
        g = cairo.RadialGradient(740, 1250, 40, 740, 1250, 900); g.add_color_stop_rgba(0, 1, 0.88, 0.55, 0.55 * divine); g.add_color_stop_rgba(1, 1, 0.8, 0.45, 0.12 * divine)
        c.rectangle(-600, -400, 2300, 2400); c.set_source(g); c.fill()

def petals(c, t, k):
    for i in range(22):
        x = (i * 97 + t * 30 * (1 + i % 3)) % 1300 - 100; y = (i * 173 + t * 60 * (1 + i % 2)) % 2100 - 100
        c.save(); c.translate(x, y); c.rotate(t * 2 + i); ell(c, 0, 0, 9, 5); c.set_source_rgba(*rgb('#F6C232' if i % 2 else '#F28C28', 0.8 * k)); c.fill(); c.restore()

