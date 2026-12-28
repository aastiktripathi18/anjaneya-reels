DUR = 49.95
SHOTS = [(0, 'hook'), (ST[1] - .12, 'promise'), (Wd(1, 6) - .1, 'pull'), (ST[2] - .12, 'who'), (ST[3] - .18, 'king'), (Wd(3, 10) - .15, 'v1'), (ST[4] - .15, 'flip'), (ST[5] - .12, 'how'),
         (ST[6] - .12, 'fight'), (Wd(6, 2) - .1, 'watch'), (ST[7] - .15, 'wave'), (ST[8] - .1, 'tiny'), (ST[9] - .15, 'gita'), (Wd(9, 3) - .15, 'v2'), (ST[10] - .15, 'done'), (ST[11] - .15, 'ask')]
def shot_at(t):
    i = max(j for j, s in enumerate(SHOTS) if t >= s[0]); end = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else DUR
    return SHOTS[i][1], (t - SHOTS[i][0]) / max(.01, end - SHOTS[i][0]), SHOTS[i][0]
def new(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def arr(s): return np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
def cam(c, cx, cy, z): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
def put(c, x, fn, *a, s=1.1, y=None, **k): c.save(); c.translate(x, FLOOR if y is None else y); c.scale(s, s); fn(c, *a, **k); c.restore()
def ex(**k): d = dict(eyes='open', mouth='smile', base='smile', brow=0, look=(0, 0), talk=0, blush=.3); d.update(k); return d
def speak(who, t, **k): v = talk(who, t); d = ex(**k); d['talk'] = v; d['mouth'] = 'talk' if v > 0 else d['base']; return d
def bl(e, t, off=0): return dict(e, eyes='closed') if blinkf(t, 3.4, off) and e['eyes'] in ('open', 'half', 'wide') else e
def verse(t, ln, first, toks, ref, mean, mean_at):
    ws = [w for w in WORDS if w['line'] == ln][first:]; said = sum(1 for w in ws if w['s'] - .05 <= t); m = t > mean_at; key = ('v', ln, said, m)
    if key not in _cache:
        from PIL import ImageFilter
        im = Image.new('RGBA', (W, 640), (0, 0, 0, 0)); gl = im.copy(); f1 = F(104, '/home/claude/anime/fonts/tiro.ttf')
        band = np.zeros((640, W, 4), np.uint8); band[..., :3] = (24, 8, 30); band[..., 3] = (np.sin(np.linspace(0, np.pi, 640)) ** .6 * 175).astype(np.uint8)[:, None]
        for ps, dd in ((0, ImageDraw.Draw(gl)), (1, ImageDraw.Draw(im))):
            n = 0
            for r, row in enumerate(toks):
                ww = [dd.textlength(w, font=f1) for w in row]; x = (W - sum(ww) - 28 * (len(ww) - 1)) / 2
                for w, wd in zip(row, ww):
                    if ps: dd.text((x, 90 + r * 145), w, font=f1, fill=(255, 238, 180, 255 if n < said else 80))
                    elif n < said: dd.text((x, 90 + r * 145), w, font=f1, fill=(255, 160, 40, 255), stroke_width=12, stroke_fill=(255, 150, 40, 170))
                    x += wd + 28; n += 1
            if ps:
                dd.text((540, 50), ref, font=F(44), fill=(255, 211, 110, 255), anchor='mm')
                if m: dd.text((540, 470), mean, font=F(56), fill=(255, 255, 255, 255), anchor='mm', stroke_width=5, stroke_fill=(30, 10, 40, 255))
        _cache[key] = to_bgra(Image.alpha_composite(Image.alpha_composite(Image.fromarray(band, 'RGBA'), gl.filter(ImageFilter.GaussianBlur(12))), im))
    return _cache[key]
def em(out, ch, x, y, size):
    if size < 14: return out
    e = to_bgra(emoji_img(ch, int(size) // 4 * 4)); h, w = e.shape[:2]; x0, y0 = int(x - w / 2), int(y - h / 2); xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xb > xa and yb > ya: out[ya:yb, xa:xb] = over(out[ya:yb, xa:xb], e[ya - y0:yb - y0, xa - x0:xb - x0])
    return out
HAB = [('🚬', 210, 640), ('📱', 860, 600), ('🍺', 170, 1130), ('🎮', 910, 1120), ('🍩', 540, 480), ('🎰', 540, 1560)]
def timer(t):    # five minutes, sped up across the watching beat
    u = clamp((t - Wd(6, 6)) / (Wd(7, 8) + .3 - Wd(6, 6))); s_ = int(round(300 * (1 - u) / 5) * 5); return f'{s_ // 60}:{s_ % 60:02d}'
def scene(kind, t, k, t0):
    s, c = new(); z = 1 + .03 * sm(k)
    if kind == 'hook':
        c.save(); cam(c, 540, 1000, 1); balcony(c, t); c.restore(); c.rectangle(0, 0, W, H); c.set_source_rgba(.05, .02, .12, .45); c.fill()
        tk = talk('T', t); pull = sm((t - Wd(0, 4)) / 1.3); hx = 455 - 60 * pull
        wisp(c, hx + 560 - 40 * pull, 1090, 620, t, .55, 9, 1.4)
        talab(c, 235, 1060, 1.12, t, 'evil', max(tk * .8, .25), look=(.8, .1))
        # the man, held sideways like a cigarette, his head the burning end
        c.save(); c.translate(hx, 1150); c.rotate(math.pi / 2 + math.sin(t * 22) * .012); c.scale(1.2, 1.2); man(c, t, ex(eyes='wide', mouth='open', brow=-1, sweat=1, look=(0, -.5)), dict(armL=1.0, armR=-1.0, shadow=0)); c.restore()
        g_ = .65 + .35 * math.sin(t * 6) * (.4 + pull); glow(c, hx + 545, 1150, 200, '#FF6A1E', .85 * g_)
        for i in range(10): u = (t * .9 + i / 10) % 1; ell(c, hx + 540 + math.sin(i * 9) * 70 * u, 1130 - 300 * u, 5 * (1 - u) + 1, 5 * (1 - u) + 1); c.set_source_rgba(1, .6, .2, 1 - u); c.fill()
        finger(c, [(-60, 1720), (180, 1640), (330, 1480), (hx + 180, 1262)]); finger(c, [(-60, 1500), (150, 1480), (300, 1420), (hx + 90, 1262)])
        return arr(s)
    if kind == 'flip':
        void(c, t, 0); turn = sm((t - Wd(4, 5) + .1) / .9); ms = lerp(1.7, .62, turn); 
        if turn > .3: talab(c, 540, 960, 1.9 * sm((turn - .3) / .7), t, 'evil', .3 * turn, .5 * turn)
        put(c, 540, man, t, ex(eyes='wide', mouth='o', brow=-1, look=(.5 * math.sin(t * 5), -.5), sweat=.8) if turn > .4 else ex(brow=.4, mouth='grin'), dict(shadow=0), s=ms, y=1010 + ms * 260); out = arr(s)
        for i, (ch, x, y) in enumerate(HAB):
            a = t * .5 + i * math.pi / 3; g_ = lerp(90, 270, turn); r = lerp(400, 1, turn); x2, y2 = 540 + math.cos(a) * 400, 960 + math.sin(a) * 560; out = em(out, ch, lerp(x2, x, turn), lerp(y2, y, turn), g_ + 10 * math.sin(t * 5 + i))
        return out
    if kind in ('king', 'v1', 'fight', 'gita', 'v2'):
        if kind in ('king', 'v1'): cam(c, 520, 1190 if kind == 'king' else 1130, (1.35 if kind == 'king' else 1.6) * z); forest(c, t); put(c, 440, rishi, t, bl(speak('K', t, eyes='open'), t), dict(armR=-1.0 if kind == 'v1' else -.35))
        elif kind == 'fight':
            cam(c, 540, 1210, 1.45 * z); balcony(c, t); put(c, 320, rishi, t, bl(speak('K', t, look=(.7, 0)), t), dict(armR=-1.35)); put(c, 760, man, t, ex(brow=1, mouth='flat', look=(-.6, 0), sweat=.6), dict(armL=1.7 + .5 * math.sin(t * 26), armR=-1.7 + .5 * math.cos(t * 26)))
        else: cam(c, 540, 1190 if kind == 'gita' else 1120, 1.42 * z); balcony(c, t, .55 + .25 * sm(k)); put(c, 330, man, t, bl(ex(look=(.6, 0), tired=.4), t)); put(c, 760, rishi, t, bl(speak('K', t, look=(-.6, 0)), t, 1))
        return arr(s)
    if kind in ('promise', 'pull', 'who', 'how'):
        cx, cy, zz = dict(promise=(540, 1210, 1.5), pull=(560, 1200, 1.6), who=(540, 1190, 2.1), how=(540, 1200, 2.35))[kind]; cam(c, cx, cy, zz * z); balcony(c, t)
        if kind == 'who': talab(c, 560, 1010, .95, t, 'evil', .1, sm((t - Wd(2, 5)) / .7) * .92, look=(0, .8))
        e = speak('A', t, base='flat', brow=-.6); p = {}
        if kind == 'promise': e.update(brow=.6 if t < Wd(1, 4) else .2); p = dict(armR=-2.3)
        if kind == 'pull':
            u = sm((t - Wd(1, 7) + .3) / 1.1); e.update(eyes='wide', look=(.8, lerp(.6, -.2, u)), brow=-1, sweat=u); p = dict(armR=lerp(-.25, -1.95, u), cig=1)
            ax, ay = 540 + 1.1 * (60 + 92 * math.sin(lerp(.25, 1.95, u))), FLOOR + 1.1 * (-208 + 92 * math.cos(lerp(.25, 1.95, u)))
            talab(c, 860, 660, .62, t, 'evil', .3, 1, look=(-.4, .9)); c.move_to(840, 800); c.curve_to(850, 900, ax + 30, ay - 160, ax, ay - 14); c.set_source_rgba(*rgb('#B9A8E0', .95)); c.set_line_width(8); c.stroke()
        if kind == 'who': e.update(look=(-.3, -.2)); p = dict(cig=1, armR=-.5)
        if kind == 'how': e.update(look=(.6, 0), brow=-.9); p = dict(armL=.9, armR=-.9)
        put(c, 540, man, t, bl(e, t) if kind != 'pull' else e, p)
        if kind == 'pull': wisp(c, ax + 60, ay - 50, 260, t, .4)
        return arr(s)
    if kind in ('watch', 'wave', 'tiny'):
        A_, B_, C_ = Wd(7, 4), Wd(7, 5), Wd(7, 7)
        if kind == 'watch': size, shake = lerp(.25, .8, sm(k * 1.3)), 0
        elif kind == 'wave': size = lerp(.8, 1.35, sm((t - A_ + .1) / .7)); size = lerp(size, .2, sm((t - C_ + .1) / .9)); shake = sm((t - B_) / .15) * (1 - sm((t - C_) / .3))
        else: size, shake = .2 * (1 - .5 * sm((k - .5) / .5)), 0
        if kind == 'tiny': cam(c, 690, 1330, 2.5 * z)
        else: cam(c, 540 + math.sin(t * 50) * 9 * shake, 1130 + math.cos(t * 43) * 9 * shake, 1.28)
        balcony(c, t, .12 + (.3 if kind == 'tiny' else .3 * sm((t - C_) / .8) if kind == 'wave' else 0))
        tk = talk('T', t); base = 1500; talab(c, 790, base - 430 * size, size, t, 'scared' if kind == 'tiny' or (kind == 'wave' and t > C_ + .4) else 'evil', tk if kind == 'tiny' else (1 if shake > .3 else .25), 1 if kind != 'tiny' else 1 - .55 * sm((k - .6) / .4), look=(-.8, .2 if size > .5 else -.3), wob=1 + 2 * shake)
        glow(c, 330, 1250, 330, '#FFE08A', .4 + .25 * math.sin(t * 2)); put(c, 330, man, t, bl(ex(eyes='half' if kind == 'watch' else 'open', look=(.8, -.4 if size > .7 else .2), mouth='flat' if kind != 'tiny' else 'smile', tired=.5), t))
        return arr(s)
    cam(c, 540, 1200 if kind == 'done' else 1215, (1.6 if kind == 'done' else 1.75) * z); balcony(c, t, 1); e = speak('A', t, brow=.3, tired=.15, blush=.6); p = {}
    if kind == 'done': sn = t > Wd(10, 6) - .1; p = dict(armR=-1.5, cig=0 if sn else 1, broken=1 if sn else 0); e.update(look=(.6, .2) if not sn else (0, 0), eyes='open')
    else: p = dict(armR=-.9 if t > Wd(11, 7) else -.25)
    put(c, 540, man, t, bl(e, t), p); return arr(s)
def frame(t):
    kind, k, t0 = shot_at(t); out = scene(kind, t, k, t0); Y = (255, 211, 78, 255)
    if kind == 'hook': out = place(out, pill('कौन किसे पी रहा है?', 1, 80, bg=Y, h=180), 340)
    if kind == 'promise':
        for i, (d_, ta) in enumerate((('सोमवार: आज आख़िरी', Wd(1, 0)), ('मंगलवार: आज आख़िरी', Wd(1, 3)), ('बुधवार: आज आख़िरी…', Wd(1, 4) + .3))): 
            if t > ta - .05: out = place(out, pill(d_, sm((t - ta + .05) / .2), 52, h=130), 1390 + i * 122)
    if kind == 'v1': out = place(out, verse(t, 3, 10, [['भोगा', 'न', 'भुक्ता'], ['वयमेव', 'भुक्ताः']], 'भर्तृहरि · वैराग्य शतक', '', 99), 190)
    if kind == 'king' and t > Wd(3, 5) - .1: out = place(out, pill('राजा भर्तृहरि, जो राज छोड़ गए', sm((t - Wd(3, 5) + .1) / .25), 52), 1500)
    if kind == 'fight': out = place(out, pill('लड़ो मत', sm((t - Wd(6, 0) + .1) / .2), 84, bg=Y, h=190), 1480)
    if kind in ('watch', 'wave') and t > Wd(6, 6) - .1: out = place(out, pill(timer(t), sm((t - Wd(6, 6) + .1) / .2), 100, bg=(29, 26, 43, 240), fg=(255, 255, 255, 255), border=(61, 220, 132, 255), h=220), 330)
    if kind == 'watch' and t > Wd(6, 8) - .1: out = place(out, pill('बस देखो', sm((t - Wd(6, 8) + .1) / .2), 72, bg=Y, h=170), 1530)
    if kind == 'v2': out = place(out, verse(t, 9, 3, [['अभ्यासेन', 'तु', 'कौन्तेय'], ['वैराग्येण', 'च', 'गृह्यते']], 'भगवद्गीता 6.35', 'अभ्यास और वैराग्य से मन वश में आता है', Wd(9, 6)), 170)
    if kind == 'ask':
        for i, (tx, ta) in enumerate((('सिगरेट 🚬', 0), ('रील्स 📱', .25), ('चीनी 🍩', .5))):
            kk = sm((t - Wd(11, 1) - ta) / .2)
            if kk > 0: out = place(out, pill(tx, kk, 54, h=130), 300 + i * 0) if False else out
        out = place(out, pill('कौन सी आदत आपको पी रही है?', sm((t - t0) / .25), 58, bg=Y), 330)
        for i, (ch, x) in enumerate((('🚬', 250), ('📱', 540), ('🍩', 830))): out = em(out, ch, x, 590 + 8 * math.sin(t * 4 + i), 130 * sm((t - Wd(11, 1) - i * .18) / .2))
        out = place(out, quit_card(sm((t - Wd(11, 3)) / .3)), 1420)
    cp = caption(t)
    if cp is not None: out = place(out, cp, 170)
    return place(out, watermark(), 1820)[..., :3]
def quit_card(k):
    if k <= 0: return None
    key = ('qc', round(k, 2))
    if key not in _cache:
        im = Image.new('RGBA', (W, 340), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((110, 20, 970, 320), radius=48, fill=(255, 248, 236, 255), outline=(58, 34, 24, 255), width=7)
        d.text((540, 82), 'तंबाकू छोड़ने में मुफ़्त मदद', font=F(50), fill=(58, 34, 24, 255), anchor='mm'); d.text((540, 168), '1800-11-2356', font=F(92), fill=(200, 52, 40, 255), anchor='mm')
        d.text((540, 262), 'राष्ट्रीय क्विटलाइन  ·  गीता पाठ: अंजनेय ऐप', font=F(40, '/home/claude/anime/fonts/mukta700.ttf'), fill=(106, 78, 46, 255), anchor='mm')
        _cache[key] = (to_bgra(im).astype(np.float32) * k).astype(np.uint8)
    return _cache[key]
def cues():
    q = lambda t, ty, g: dict(t=round(max(0, t), 2), type=ty, gain=g)
    C = [q(.02, 'boom', .5), q(.1, 'fire', .5), q(Wd(0, 4), 'inhale', .8), q(Wd(1, 0), 'pop', .4), q(Wd(1, 3), 'pop', .4), q(Wd(1, 4) + .3, 'pop', .4), q(Wd(1, 7) - .3, 'riser', .5), q(Wd(2, 5), 'heartbeat', .7), q(ST[3] - .15, 'chimes', .5), q(Wd(3, 10), 'shimmer', .6), q(Wd(4, 5), 'whoosh', .7), q(Wd(4, 8), 'thud', .7),
         q(Wd(6, 0), 'slam', .4), q(Wd(6, 6), 'tick', .6), q(Wd(6, 6) + .5, 'tick', .6), q(Wd(6, 6) + 1, 'tick', .6), q(Wd(7, 4), 'riser', .6), q(Wd(7, 5), 'boom', .5), q(Wd(7, 7), 'whoosh', .5), q(ST[8], 'boing', .3), q(ST[9] - .1, 'ghanta', .7), q(Wd(9, 3), 'shimmer', .6), q(Wd(10, 6), 'tock', .8), q(Wd(10, 6) + .1, 'bell', .5), q(Wd(11, 1), 'pop', .4), q(Wd(11, 3), 'pop', .5)]
    json.dump({'cues': C, 'duration': DUR}, open(P + 'data/cues.json', 'w'))
    json.dump({'title': 'तू मुझे नहीं पीता', 'sources': ['Bhartrihari Vairagya Shatakam 7', 'Bhagavad Gita 6.35', 'HSE cravings 3-5 min', 'NTQLS 1800-11-2356'], 'lines': [{'text': x, 'caps': '-'} for x in open(P + 'script.txt').read().strip().split('\n')],
        'music': [dict(bed='om', start=0, end=round(ST[3], 2), fade_in=.3, fade_out=.4, level=-31), dict(bed='rain', start=0, end=round(ST[3], 2), fade_in=.3, fade_out=.3, level=-40), dict(bed='santoor', start=round(ST[3] - .1, 2), end=round(Wd(4, 5), 2), fade_in=.6, fade_out=.3, level=-31),
                  dict(bed='om', start=round(Wd(4, 5), 2), end=round(ST[9], 2), fade_in=.4, fade_out=.5, level=-32), dict(bed='bansuri', start=round(ST[9] - .1, 2), fade_in=.6, fade_out=1.0, level=-32), dict(bed='om', start=round(ST[9], 2), fade_in=.6, fade_out=1.0, level=-35)]}, open(P + 'script.json', 'w'), ensure_ascii=False, indent=1)
