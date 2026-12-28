# ---------------- overlays (screen space) ----------------
_cache = {}
CH = []
for ln in range(9):
    if ln == 3: continue
    ws = [i for i, w in enumerate(WORDS) if w['line'] == ln]; cur = []
    for i in ws:
        if cur and (len(cur) == 3 or WORDS[i]['s'] - WORDS[cur[-1]]['e'] > 0.35): CH.append(cur); cur = []
        cur.append(i)
    CH.append(cur)
def caption(t):   # top-centre, white, words fade in as they are said (the reference's look)
    for j, ch in enumerate(CH):
        s = WORDS[ch[0]]['s'] - 0.08; nxt = WORDS[CH[j + 1][0]]['s'] - 0.08 if j + 1 < len(CH) else 99
        e = min(WORDS[ch[-1]]['e'] + 0.35, nxt)
        if s <= t <= e:
            lv = tuple(min(1.0, max(0.25, round((t - WORDS[i]['s'] + 0.12) / 0.18, 1))) for i in ch)
            key = ('cap', j, lv)
            if key not in _cache:
                im = Image.new('RGBA', (W, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = F(68); sp = 20
                ws = [d.textlength(WORDS[i]['w'], font=f) for i in ch]; x = (W - sum(ws) - sp * (len(ws) - 1)) / 2
                sh = Image.new('RGBA', (W, 170), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); xs = x
                for i, wd, a in zip(ch, ws, lv): ds.text((xs + 3, 58), WORDS[i]['w'], font=f, fill=(40, 10, 30, int(170 * a))); xs += wd + sp
                from PIL import ImageFilter
                im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(5))); d = ImageDraw.Draw(im)
                for i, wd, a in zip(ch, ws, lv): d.text((x, 52), WORDS[i]['w'], font=f, fill=(255, 255, 255, int(255 * a))); x += wd + sp
                _cache[key] = to_bgra(im)
            return _cache[key]
    return None
SHL = ['पार्थ…', 'अनुद्वेगकरं', 'वाक्यं,', 'सत्यं', 'प्रियहितं', 'च', 'यत्।']
def shloka(t):
    a = sm((t - ST[3] + 0.3) / 0.4) * (1 - sm((t - EN[3] - 0.05) / 0.3))
    if a <= 0: return None
    said = sum(1 for w in WORDS if w['line'] == 3 and w['s'] - 0.05 <= t); key = ('s', said, round(a, 1))
    if key not in _cache:
        from PIL import ImageFilter
        im = Image.new('RGBA', (W, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im); fsml = F(42, '/home/claude/anime/fonts/mukta700.ttf'); fsh = F(68, '/home/claude/anime/fonts/tiro.ttf')
        glow = Image.new('RGBA', (W, 520), (0, 0, 0, 0)); dg = ImageDraw.Draw(glow)
        rows = [[0], [1, 2], [3, 4, 5, 6]]
        for pass_ in (0, 1):
            dd = dg if pass_ == 0 else d
            dd.text((W / 2, 40), '— भगवद्गीता 17.15 —', font=fsml, fill=(255, 214, 120, 255) if pass_ else (60, 10, 30, 200), anchor='mm')
            for r, idx in enumerate(rows):
                ww = [d.textlength(SHL[i], font=fsh) for i in idx]; sp = 20; x = (W - sum(ww) - sp * (len(ww) - 1)) / 2; y = 90 + r * 100
                for i, wd in zip(idx, ww):
                    lit = i < said
                    if pass_ == 0: dd.text((x, y), SHL[i], font=fsh, fill=(255, 170, 60, 220) if lit else (40, 10, 30, 160), stroke_width=8 if lit else 4, stroke_fill=(255, 150, 40, 150) if lit else (40, 10, 30, 120))
                    else: dd.text((x, y), SHL[i], font=fsh, fill=(255, 236, 180, 255) if lit else (255, 236, 180, 110))
                    x += wd + sp
        band = np.zeros((520, W, 4), np.uint8); band[..., 0:3] = (30, 8, 26); band[..., 3] = (np.sin(np.linspace(0, np.pi, 520)) ** 0.7 * 150).astype(np.uint8)[:, None]
        im = Image.alpha_composite(Image.alpha_composite(Image.fromarray(band, 'RGBA'), glow.filter(ImageFilter.GaussianBlur(8))), im)
        _cache[key] = (to_bgra(im).astype(np.float32) * a).astype(np.uint8)
    return _cache[key]
def pill(text, k, size=60, bg=(255, 248, 236, 255), fg=(58, 34, 24, 255), border=(58, 34, 24, 255), h=150, wpad=60):
    if k <= 0: return None
    key = ('pill', text, round(min(k, 1), 2), size)
    if key not in _cache:
        im = Image.new('RGBA', (W, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = F(size); tw = d.textlength(text, font=f); s = 0.6 + 0.4 * (1 - (1 - min(1, k)) ** 3)
        w2, h2 = (tw / 2 + wpad + (size * 0.6 if any(ord(ch) > 0x1F000 for ch in text) else 0)) * s, (size * 0.75) * s
        d.rounded_rectangle((W / 2 - w2 + 6, h / 2 - h2 + 8, W / 2 + w2 + 6, h / 2 + h2 + 8), radius=int(h2), fill=(40, 10, 30, 110))
        d.rounded_rectangle((W / 2 - w2, h / 2 - h2, W / 2 + w2, h / 2 + h2), radius=int(h2), fill=bg, outline=border, width=6)
        if s > 0.9: text_with_emoji(d, im, (W / 2, h / 2), text, f, fg)
        _cache[key] = to_bgra(im)
    return _cache[key]
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def emoji_img(ch, size):
    key = ('emo', ch, size)
    if key not in _cache:
        im = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10, 10), ch, font=EMO, embedded_color=True)
        bb = im.getbbox(); im = im.crop(bb) if bb else im; _cache[key] = im.resize((size, int(size * im.height / im.width)), Image.LANCZOS)
    return _cache[key]
def text_with_emoji(d, im, xy, text, font, fill, anchor='mm'):
    parts = text.split(' '); emo = [p for p in parts if p and ord(p[0]) > 0x1F000]
    plain = ' '.join(p for p in parts if p not in emo)
    if not emo: d.text(xy, plain, font=font, fill=fill, anchor=anchor); return
    es = int(font.size * 1.1); tw = d.textlength(plain, font=font); tot = tw + 14 + es; x0 = xy[0] - tot / 2
    d.text((x0, xy[1]), plain, font=font, fill=fill, anchor='lm'); e = emoji_img(emo[0], es); im.alpha_composite(e, (int(x0 + tw + 14), int(xy[1] - e.height / 2)))
def choice_cards(k1, k2, t, A_=('घोड़ा', '🐎'), B_=('सारथी', '🏇')):
    if k1 <= 0 and k2 <= 0: return None
    key = ('cc', A_, B_, round(min(k1, 1), 2), round(min(k2, 1), 2))
    if key not in _cache:
        im = Image.new('RGBA', (W, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = F(62)
        for k, cx, txt, ch, bg in ((k1, 290, A_[0], A_[1], (255, 248, 236, 255)), (k2, 790, B_[0], B_[1], (255, 211, 78, 255))):
            if k <= 0: continue
            s_ = 0.6 + 0.4 * (1 - (1 - min(1, k)) ** 3); w2, h2 = 200 * s_, 140 * s_
            d.rounded_rectangle((cx - w2 + 6, 165 - h2 + 8, cx + w2 + 6, 165 + h2 + 8), radius=int(40 * s_), fill=(40, 10, 30, 110))
            d.rounded_rectangle((cx - w2, 165 - h2, cx + w2, 165 + h2), radius=int(40 * s_), fill=bg, outline=(58, 34, 24, 255), width=7)
            if s_ > 0.9:
                e = emoji_img(ch, 130); im.alpha_composite(e, (int(cx - e.width / 2), int(165 - 120)))
                d.text((cx, 165 + 82), txt, font=f, fill=(58, 34, 24, 255), anchor='mm')
        d.text((540, 165), 'या', font=F(56), fill=(255, 255, 255, 255), anchor='mm', stroke_width=6, stroke_fill=(58, 34, 24, 255))
        _cache[key] = to_bgra(im)
    return _cache[key]
def chips(n, labels):
    key = ('chips', n)
    if key not in _cache:
        im = Image.new('RGBA', (W, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = F(50)
        for i, txt in enumerate(labels[:n]):
            x = 230 + i * 310; d.rounded_rectangle((x - 125, 20, x + 125, 110), radius=45, fill=(255, 248, 236, 255), outline=(58, 34, 24, 255), width=6)
            d.text((x, 65), txt, font=f, fill=(58, 34, 24, 255), anchor='mm')
        _cache[key] = to_bgra(im)
    return _cache[key]
def app_card(k):
    if k <= 0: return None
    key = ('app', round(min(k, 1), 2))
    if key not in _cache:
        im = Image.new('RGBA', (W, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = 0.7 + 0.3 * (1 - (1 - min(1, k)) ** 3)
        cx, cy, w2, h2 = 540, 165, 420 * s, 130 * s
        d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), radius=int(48 * s), fill=(255, 248, 236, 255), outline=(58, 34, 24, 255), width=7)
        d.rounded_rectangle((cx - w2 + 30 * s, cy - 85 * s, cx - w2 + 200 * s, cy + 85 * s), radius=int(36 * s), fill=(226, 105, 58, 255))
        if s > 0.95:
            d.text((cx - w2 + 115, cy + 5), 'ॐ', font=F(110), fill=(255, 243, 214, 255), anchor='mm')
            d.text((cx - w2 + 230, cy - 50), 'अंजनेय', font=F(80), fill=(58, 34, 24, 255), anchor='lm')
            d.text((cx - w2 + 232, cy + 28), 'गीता का हर श्लोक, अर्थ के साथ', font=F(40, '/home/claude/anime/fonts/mukta700.ttf'), fill=(106, 78, 46, 255), anchor='lm')
            for x0, txt in ((232, 'App Store'), (450, 'Play Store')):
                d.rounded_rectangle((cx - w2 + x0, cy + 62, cx - w2 + x0 + 200, cy + 104), radius=21, fill=(74, 30, 82, 255))
                d.text((cx - w2 + x0 + 100, cy + 83), txt, font=F(30), fill=(255, 255, 255, 255), anchor='mm')
        _cache[key] = to_bgra(im)
    return _cache[key]
def watermark():
    if 'wm' not in _cache:
        im = Image.new('RGBA', (W, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.text((1040, 40), '@anjaneya.app', font=F(30), fill=(255, 255, 255, 170), anchor='rm'); _cache['wm'] = to_bgra(im)
    return _cache['wm']

