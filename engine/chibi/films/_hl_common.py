# ---------------- Hinglish captions: bold, outlined, current word in yellow ----------------
ROMAN = [l.split() for l in open(P + 'roman.txt').read().strip().split('\n')]
_n = {}
for w in WORDS: i = _n.get(w['line'], 0); w['r'] = ROMAN[w['line']][i]; _n[w['line']] = i + 1
CHR = []
for ln in range(len(ROMAN)):
    if ln in SKIP: continue
    cur = []
    for i in [i for i, w in enumerate(WORDS) if w['line'] == ln]:
        if cur and (len(cur) == 3 or WORDS[i]['s'] - WORDS[cur[-1]]['e'] > .3): CHR.append(cur); cur = []
        cur.append(i)
    if cur: CHR.append(cur)
    if len(CHR) > 1 and len(cur) == 1 and WORDS[CHR[-2][0]]['line'] == ln and WORDS[cur[0]]['s'] - WORDS[CHR[-2][-1]]['e'] < .3: CHR.pop(); CHR[-1] = CHR[-1] + cur
def caption(t):
    for j, ch in enumerate(CHR):
        s = WORDS[ch[0]]['s'] - .06; nx = WORDS[CHR[j + 1][0]]['s'] - .06 if j + 1 < len(CHR) else 99; e = min(WORDS[ch[-1]]['e'] + .35, nx)
        if s <= t < e:
            now = max([i for i in ch if WORDS[i]['s'] <= t + .03] or [ch[0]]); key = ('hc', j, now)
            if key not in _cache:
                im = Image.new('RGBA', (W, 180), (0, 0, 0, 0)); d = ImageDraw.Draw(im); sz = 88
                while True:
                    f = F(sz); ws = [d.textlength(WORDS[i]['r'], font=f) for i in ch]; tot = sum(ws) + 24 * (len(ws) - 1)
                    if tot < 960: break
                    sz -= 4
                x = (W - tot) / 2
                for i, wd in zip(ch, ws): d.text((x, 90), WORDS[i]['r'], font=f, fill=(255, 214, 60, 255) if i == now else (255, 255, 255, 255), anchor='lm', stroke_width=9, stroke_fill=(20, 10, 34, 255)); x += wd + 24
                _cache[key] = to_bgra(im)
            return _cache[key]
    return None
YEL = (255, 211, 78, 255)
def new(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def arr(s): return np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
def cam(c, cx, cy, z): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
def put(c, x, fn, *a, s=1.1, y=None, rot=0, **k): c.save(); c.translate(x, FLOOR if y is None else y); c.rotate(rot); c.scale(s, s); fn(c, *a, **k); c.restore()
def ex(**k): d = dict(eyes='open', mouth='smile', base='smile', brow=0, look=(0, 0), talk=0, blush=.4); d.update(k); return d
def speak(who, t, **k): v = talk(who, t); d = ex(**k); d['talk'] = v; d['mouth'] = 'talk' if v > 0 else d['base']; return d
def bl(e, t, off=0): return dict(e, eyes='closed') if blinkf(t, 3.4, off) and e['eyes'] in ('open', 'half', 'wide') else e
def shot_at(t):
    i = max(j for j, s in enumerate(SHOTS) if t >= s[0]); end = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else DUR
    return SHOTS[i][1], (t - SHOTS[i][0]) / max(.01, end - SHOTS[i][0]), SHOTS[i][0]
def em(out, ch, x, y, size):
    if size < 14: return out
    e = to_bgra(emoji_img(ch, int(size) // 4 * 4)); h, w = e.shape[:2]; x0, y0 = int(x - w / 2), int(y - h / 2); xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xb > xa and yb > ya: out[ya:yb, xa:xb] = over(out[ya:yb, xa:xb], e[ya - y0:yb - y0, xa - x0:xb - x0])
    return out
def verse(t, ln, toks, ref, mean, mean_at):
    ws = [w for w in WORDS if w['line'] == ln]; said = sum(1 for w in ws if w['s'] - .05 <= t); m = t > mean_at; key = ('v', ln, said, m)
    if key not in _cache:
        from PIL import ImageFilter
        im = Image.new('RGBA', (W, 640), (0, 0, 0, 0)); gl = im.copy()
        for ps, dd in ((0, ImageDraw.Draw(gl)), (1, ImageDraw.Draw(im))):
            n = 0
            for r, row in enumerate(toks):
                sz = 112
                while sum(dd.textlength(w, font=F(sz, '/home/claude/anime/fonts/tiro.ttf')) for w in row) + 28 * (len(row) - 1) > 980: sz -= 4
                f1 = F(sz, '/home/claude/anime/fonts/tiro.ttf'); ww = [dd.textlength(w, font=f1) for w in row]; x = (W - sum(ww) - 28 * (len(ww) - 1)) / 2
                for w, wd in zip(row, ww):
                    if ps: dd.text((x, 170 + r * 145), w, font=f1, fill=(255, 238, 180, 255 if n < said else 80), anchor='lm')
                    elif n < said: dd.text((x, 170 + r * 145), w, font=f1, fill=(255, 160, 40, 255), stroke_width=12, stroke_fill=(255, 150, 40, 170), anchor='lm')
                    x += wd + 28; n += 1
            if ps:
                dd.text((540, 50), ref, font=F(46), fill=(255, 211, 110, 255), anchor='mm')
                if m: dd.multiline_text((540, 500), mean, font=F(58), fill=(255, 255, 255, 255), anchor='mm', align='center', stroke_width=6, stroke_fill=(30, 10, 40, 255), spacing=4)
        _cache[key] = to_bgra(Image.alpha_composite(gl.filter(ImageFilter.GaussianBlur(12)), im))
    return _cache[key]
def app_card(k):
    if k <= 0: return None
    key = ('app2', round(k, 2))
    if key not in _cache:
        im = Image.new('RGBA', (W, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((110, 20, 970, 280), radius=48, fill=(255, 248, 236, 255), outline=(58, 34, 24, 255), width=7)
        d.rounded_rectangle((145, 60, 325, 240), radius=38, fill=(226, 105, 58, 255)); d.text((235, 158), 'ॐ', font=F(112), fill=(255, 243, 214, 255), anchor='mm')
        d.text((360, 100), 'Anjaneya App', font=F(74), fill=(58, 34, 24, 255), anchor='lm'); d.text((362, 164), 'Har shlok, arth ke saath', font=F(44), fill=(106, 78, 46, 255), anchor='lm'); d.text((362, 222), 'App Store  ·  Play Store', font=F(40), fill=(200, 72, 40, 255), anchor='lm')
        _cache[key] = (to_bgra(im).astype(np.float32) * k).astype(np.uint8)
    return _cache[key]
def bigword(txt, size, ch=None):
    key = ('bw', txt, size)
    if key not in _cache:
        im = Image.new('RGBA', (W, int(size * 1.7)), (0, 0, 0, 0)); ImageDraw.Draw(im).text((540, size * .85), txt, font=F(size), fill=(255, 220, 90, 255), anchor='mm', stroke_width=16, stroke_fill=(20, 8, 36, 255)); _cache[key] = to_bgra(im)
    return _cache[key]
def seer(c, x, y, s, k, t):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(24):
        a = i * math.pi / 12 + t * .12; r = 330 + 50 * math.sin(t * 2 + i * 2); c.move_to(math.cos(a) * 170, -120 + math.sin(a) * 170); c.line_to(math.cos(a) * r, -120 + math.sin(a) * r); c.set_source_rgba(1, .86, .45, .4 * k); c.set_line_width(7 if i % 2 else 3); c.stroke()
    glow(c, 0, -120, 420, '#FFDC7A', .95 * k); c.push_group(); ell(c, 0, -216, 60, 66); c.set_source_rgba(1, .98, .88, 1); c.fill()
    spath(c, [(-26, -160), (26, -160), (84, -122), (92, -40), (60, 6), (-60, 6), (-92, -40), (-84, -122)]); c.fill(); spath(c, [(-150, 34), (-96, -8), (0, 6), (96, -8), (150, 34), (90, 60), (0, 48), (-90, 60)]); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(k); c.restore()
def finish(out, t, kind, nocap=()):
    if kind not in nocap:
        cp = caption(t)
        if cp is not None: out = place(out, cp, 1500 if kind in LOWCAP else 170)
    return place(out, watermark(), 1820)[..., :3]
def q(t, ty, g): return dict(t=round(max(0, t), 2), type=ty, gain=g)
def dump(title, C, music, src):
    json.dump({'cues': C, 'duration': DUR}, open(P + 'data/cues.json', 'w')); json.dump({'title': title, 'sources': src, 'lines': [{'text': x, 'caps': '-'} for x in open(P + 'script.txt').read().strip().split('\n')], 'music': music}, open(P + 'script.json', 'w'), ensure_ascii=False, indent=1)
