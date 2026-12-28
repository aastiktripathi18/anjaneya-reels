# ---------------- shots ----------------
WAKE = Wd(2, 3) - .12
SHOTS = [(0, 'split'), (Wd(0, 3) - .1, 'hungry'), (ST[1] - .1, 'fall'), (Wd(1, 4) - .12, 'roti'), (ST[2] - .12, 'scream'), (WAKE, 'wake'), (Wd(2, 6) - .1, 'room'),
         (ST[3] - .15, 'meet'), (Wd(3, 1) - .1, 'askQ'), (ST[4] - .15, 'a1'), (ST[5] - .12, 'n1'), (ST[6] - .1, 'a2'), (ST[7] - .1, 'n2'), (ST[8] - .15, 'void'),
         (ST[9] - .18, 'who'), (ST[10] - .12, 'you'), (Wd(10, 1) - .15, 'verse'), (ST[11] - .15, 'gone'), (ST[12] - .15, 'viewer'), (Wd(12, 12) - .12, 'choose'), (EN[12] + .05, 'app')]
def shot_at(t):
    i = max(j for j, s in enumerate(SHOTS) if t >= s[0]); end = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else DUR
    return SHOTS[i][1], (t - SHOTS[i][0]) / max(.01, end - SHOTS[i][0]), SHOTS[i][0]
def new(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def arr(s): return np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
def cam(c, cx, cy, z): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
def put(c, x, fn, *a, s=1.1, y=None, **k): c.save(); c.translate(x, FLOOR if y is None else y); c.scale(s, s); fn(c, *a, **k); c.restore()
def ex(**k): d = dict(eyes='open', mouth='smile', base='smile', brow=0, look=(0, 0), talk=0); d.update(k); return d
def speak(who, t, **k):
    v = talk(who, t); d = ex(**k); d['talk'] = v; d['mouth'] = 'talk' if v > 0 else d['base']; return d
def bl(e, t, off=0):
    if blinkf(t, 3.4, off) and e['eyes'] in ('open', 'half', 'wide'): e = dict(e, eyes='closed')
    return e
JX, SX = 380, 740
SAD = dict(brow=-1, base='sad', mouth='sad', tears=.7)

def verse(t):
    ws = [w for w in WORDS if w['line'] == 10][1:]; said = sum(1 for w in ws if w['s'] - .05 <= t); mean = t > Wd(10, 3) + .15; key = ('v', said, mean)
    if key not in _cache:
        from PIL import ImageFilter
        im = Image.new('RGBA', (W, 520), (0, 0, 0, 0)); gl = im.copy(); f1 = F(112, '/home/claude/anime/fonts/tiro.ttf'); toks = ['एको', 'द्रष्टासि', 'सर्वस्य']
        for ps, dd in ((0, ImageDraw.Draw(gl)), (1, ImageDraw.Draw(im))):
            ww = [dd.textlength(w, font=f1) for w in toks]; x = (W - sum(ww) - 52) / 2
            for i, w in enumerate(toks):
                lit = i < said
                if ps: dd.text((x, 90), w, font=f1, fill=(255, 238, 180, 255 if lit else 80))
                elif lit: dd.text((x, 90), w, font=f1, fill=(255, 160, 40, 255), stroke_width=12, stroke_fill=(255, 150, 40, 170))
                x += ww[i] + 26
            if ps:
                dd.text((540, 40), 'अष्टावक्र गीता 1.7', font=F(44), fill=(255, 211, 110, 255), anchor='mm')
                if mean: dd.text((540, 330), 'सबको देखने वाला… एक तुम ही हो', font=F(62), fill=(255, 255, 255, 255), anchor='mm', stroke_width=5, stroke_fill=(30, 10, 50, 255))
        _cache[key] = to_bgra(Image.alpha_composite(gl.filter(ImageFilter.GaussianBlur(12)), im))
    return _cache[key]
def bigword(txt, size, a=1):
    key = ('bw', txt, size)
    if key not in _cache:
        im = Image.new('RGBA', (W, int(size * 1.9)), (0, 0, 0, 0)); ImageDraw.Draw(im).text((540, size * .95), txt, font=F(size), fill=(255, 225, 120, 255), anchor='mm', stroke_width=14, stroke_fill=(20, 8, 36, 255)); _cache[key] = to_bgra(im)
    return _cache[key]

def scene(kind, t, k, t0):
    s, c = new(); z = 1 + .03 * sm(k)
    if kind in ('king', 'hungry', 'fall', 'roti', 'scream', 'beggar'):
        if kind == 'king': pass
        fl = max(0, 1 - abs(t - 2.05) / .12) + max(0, 1 - abs(t - 9.55) / .1) + max(0, 1 - abs(t - 5.75) / .1)
        if kind == 'king':
            c.save(); cam(c, 540 + 270 / 1.75, 1240, 1.75); palace(c, t); put(c, 540, janak, t, bl(speak('A', t, brow=.3), t)); c.restore()
        else:
            c.save()
            if kind == 'beggar': cam(c, 540 - 270 / 1.75, 1240, 1.75)
            elif kind == 'hungry': cam(c, 540, 1240, 1.5 * z)
            elif kind == 'fall': cam(c, 560, 1300, 1.35 * z)
            elif kind == 'roti': cam(c, 560, 1210, 1.5 * z)
            else: cam(c, 540 + math.sin(t * 60) * 5, 1200, 2.35 + .5 * sm(k))
            dream(c, t, min(1, fl)); e, p = ex(**SAD, look=(0, .3)), dict(shiver=1, armL=-.55, armR=.55)
            if kind == 'fall': e = ex(**SAD, look=(.8, .8)); p = dict(shiver=.7, armL=.2, armR=-.2)
            if kind == 'roti':
                tk = Wd(1, 13) + .22; up = sm((t - Wd(1, 6)) / .4); have = t < tk
                e = ex(eyes='happy', mouth='open', brow=-.3, tears=.6) if have and up > .5 else ex(eyes='wide', mouth='open', brow=-1, look=(-.6, -.9), tears=.8)
                p = dict(shiver=.5, armR=lerp(-.2, -1.5, up) if have else -2.5, armL=.2 if have else 2.3, roti=up if have else 0)
            if kind == 'scream': e = ex(eyes='wide', mouth='open', brow=-1, tears=.9); p = dict(shiver=1.6, armL=2.4, armR=-2.4)
            put(c, 540, janak, t, e, p, beggar=True)
            if kind == 'fall': u = clamp((t - ST[1]) / .55); b = abs(math.sin(u * math.pi * 1.5)) * (1 - u) * 60; fallen_crown(c, 780, lerp(1060, 1575, u * u) - b, u * 2.6)
            if kind == 'roti':
                tk = Wd(1, 13) + .22; hx, hy = 540 + 1.1 * (60 + 92), 1310
                if t < tk: u = clamp((t - tk + .75) / .75); kite(c, lerp(1250, hx + 20, u), lerp(560, hy - 70, u ** 1.5), .95, t)
                else: u = (t - tk) / .8; kite(c, lerp(hx + 20, -100, u), lerp(hy - 70, 620, sm(u)), .95, t, roti=True)
            c.restore(); rain(c, t)
    elif kind in ('wake', 'room'):
        cam(c, 540, 1225 if kind == 'wake' else 1230, (2.0 if kind == 'wake' else 1.28) * z); palace(c, t); bed(c, 540)
        put(c, 540, janak, t, bl(ex(eyes='wide', mouth='o', brow=-.7, sweat=.9, look=(0, 0) if kind == 'wake' else (.9 * math.sin((t - t0) * 2.6), -.1)), t, .3), dict(armL=.5, armR=-.5), y=1590); blanket(c, 540)
    elif kind in ('meet', 'askQ', 'a1', 'n1', 'a2', 'n2', 'who', 'you', 'viewer', 'choose', 'app'):
        C = dict(meet=(560, 1240, 1.42), askQ=(JX, 1210, 2.2), a1=(SX, 1240, 1.9), n1=(JX, 1210, 2.45), a2=(SX, 1230, 2.3), n2=(JX, 1205, 2.75), who=(JX, 1200, 2.9), you=(SX - 30, 1240, 1.75), viewer=(560, 1250, 1.42), choose=(560, 1200, 1.42), app=(560, 1200, 1.42))[kind]
        cam(c, C[0], C[1], C[2] * z); dk = dict(n1=.2, a2=.25, n2=.42, who=.8).get(kind, 0); palace(c, t, dk)
        ej = speak('A', t, look=(.8, 0), brow=-.6, base='flat'); es = speak('K', t, look=(-.7, 0), base='smile'); pj, ps = {}, dict(glow=.6)
        if kind == 'askQ': ej.update(look=(.1, 0), brow=-.9, sweat=.6); pj = dict(armL=.9, armR=-.9)
        if kind in ('n1', 'n2'): ej.update(look=(.7 if kind == 'n1' else 0, 0), tilt=.07 * math.sin((t - t0) * 13) * (1 - sm((t - t0) / .7)), eyes='open' if kind == 'n1' else 'wide')
        if kind == 'who': ej.update(eyes='wide', look=(0, 0), brow=-.8, base='o')
        if kind == 'a1' or kind == 'a2': es.update(look=(-.5, 0))
        if kind == 'you': es.update(look=(0, 0)); ps = dict(glow=1.2)
        if kind in ('viewer', 'choose', 'app'):
            ej.update(look=(0, 0), brow=.1, base='smile'); es.update(look=(0, 0)); pj = dict(armR=-.25, armL=.25)
            if kind == 'app': ej.update(eyes='happy'); es.update(eyes='happy')
        put(c, JX, janak, t, bl(ej, t) if kind != 'who' else ej, pj); put(c, SX, ashta, t, bl(es, t, 1.4), ps)
    elif kind in ('void', 'verse', 'gone'):
        n1, n2 = sm((t - Wd(8, 1)) / .35), sm((t - Wd(8, 4)) / .35); w_ = sm((t - Wd(8, 7)) / .8)
        if kind == 'void':
            void(c, t, .35 * w_); q = sm((t - Wd(8, 11) + .1) / .4)
            if q:
                for x in (285, 795): c.move_to(x, 830); c.line_to(540, 1290); c.set_source_rgba(1, .86, .45, q); c.set_dash([18, 16], -t * 60); c.set_line_width(9); c.stroke(); c.set_dash([])
            orb(c, 285, 700, 225, 'b', t, n1, ex(**SAD)); orb(c, 795, 700, 225, 'k', t, n2, ex(brow=-.4)); seer(c, 540, 1500, .95, .55 * w_ + .1 * w_ * math.sin(t * 5), t)
            if w_: c.select_font_face('Mukta'); 
        elif kind == 'verse':
            void(c, t, 1); seer(c, 540, 1390, 1.75 * (.9 + .1 * sm((t - t0) / .5)), sm((t - t0) / .3), t)
        else:
            void(c, t, 1); g1, g2 = sm((t - Wd(11, 1)) / .7), sm((t - Wd(11, 4)) / .8); f = sm((t - Wd(11, 6)) / .8)
            seer(c, 540, 1500 - 90 * f, 1 + .75 * f, 1, t)
            orb(c, 285, 640 - 120 * g1, 215 * (1 - .35 * g1), 'b', t, 0, ex(**SAD), 1 - g1); orb(c, 795, 640 - 120 * g2, 215 * (1 - .35 * g2), 'k', t, 0, ex(brow=-.3), 1 - g2)
    return arr(s)

def frame(t):
    kind, k, t0 = shot_at(t)
    if kind == 'split':
        A, B = scene('king', t, k, t0), scene('beggar', t, k, t0); out = A.copy(); out[:, W // 2:] = B[:, W // 2:]
        s, c = new(); c.move_to(540, 0)
        for i in range(1, 17): c.line_to(540 + (16 if i % 2 else -16), i * 120)
        c.set_source_rgba(1, .87, .4, 1); c.set_line_width(12); c.stroke(); out = over(out, arr(s))
        out = place(out, pill('इनमें से सच कौन?', 1, 78, bg=(255, 211, 78, 255), h=180), 350)
    else: out = scene(kind, t, k, t0)
    if kind == 'wake':
        f = 1 - sm((t - WAKE) / .4)
        if f > 0: out = cv2.addWeighted(out, 1 - f, np.full_like(out, 255), f, 0)
    if kind == 'you':
        f = .8 * (1 - sm((t - t0) / .35))
        if f > 0: out = cv2.addWeighted(out, 1 - f, np.full_like(out, 255), f, 0)
        out = place(out, bigword('तुम', 300), 1240)
    if kind == 'askQ': out = place(out, choice_cards(sm((t - Wd(3, 1) + .1) / .25), sm((t - Wd(3, 5) + .1) / .25), t, ('वो भूख', '🌧️'), ('ये महल', '👑')), 1430)
    if kind == 'who': out = place(out, bigword('कौन?', 250), 1330)
    if kind == 'verse': out = place(out, verse(t), 250)
    if kind == 'choose': out = place(out, choice_cards(sm((t - Wd(12, 14)) / .25), sm((t - Wd(12, 16) + .1) / .25), t, ('सपना', '💭'), ('सच', '👁️')), 1430)
    if kind == 'app': out = place(out, app_card(sm((t - t0) / .25)), 300)
    if kind not in ('app', 'who', 'you'):
        cp = caption(t)
        if cp is not None: out = place(out, cp, 170)
    out = place(out, watermark(), 1820)
    return out[..., :3]

def cues():
    q = lambda t, ty, g: dict(t=round(max(0, t), 2), type=ty, gain=g)
    C = [q(.02, 'boom', .45), q(1.95, 'wind', .6), q(3.6, 'heartbeat', .5), q(ST[1] + .5, 'thud', .7), q(Wd(1, 8), 'shimmer', .3), q(Wd(1, 13) - .3, 'whoosh', .8), q(ST[2] - .5, 'riser', .5), q(WAKE, 'boom', .6), q(WAKE + .05, 'inhale', .7), q(Wd(2, 6), 'chimes', .4),
         q(Wd(3, 1), 'pop', .4), q(Wd(3, 5), 'pop', .4), q(ST[5], 'tock', .5), q(ST[7], 'tock', .6), q(Wd(8, 1), 'thud', .5), q(Wd(8, 4), 'thud', .5), q(Wd(8, 7), 'swell', .6), q(ST[9] - .3, 'heartbeat', .8), q(ST[10], 'ghanta', .8), q(Wd(10, 1), 'shimmer', .7),
         q(Wd(11, 1), 'whoosh', .4), q(Wd(11, 4), 'whoosh', .4), q(Wd(11, 12), 'bell', .5), q(Wd(12, 14), 'pop', .5), q(Wd(12, 16), 'pop', .5), q(EN[12] + .1, 'chimes', .5)]
    json.dump({'cues': C, 'duration': DUR}, open(P + 'data/cues.json', 'w'))
    json.dump({'title': 'जनक का सपना', 'sources': ['Ashtavakra Gita 1.7', "traditional story of Janak's dream"], 'lines': [{'text': x, 'caps': '-'} for x in open(P + 'script.txt').read().strip().split('\n')],
        'music': [dict(bed='rain', start=1.8, end=round(WAKE, 2), fade_in=.2, fade_out=.15, level=-27), dict(bed='om', start=0, end=round(WAKE, 2), fade_in=.3, fade_out=.2, level=-32), dict(bed='santoor', start=round(WAKE + .4, 2), end=round(ST[9] - .3, 2), fade_in=.8, fade_out=.5, level=-32),
                  dict(bed='om', start=round(ST[8], 2), end=round(ST[9] - .25, 2), fade_in=.8, fade_out=.3, level=-32), dict(bed='bansuri', start=round(ST[10], 2), fade_in=.5, fade_out=1.2, level=-30), dict(bed='om', start=round(ST[10], 2), fade_in=.5, fade_out=1.2, level=-33)]}, open(P + 'script.json', 'w'), ensure_ascii=False, indent=1)
