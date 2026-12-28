def hero(c, t, e, pose=None, col='#E08A3A', cs='#B8641E', tache=True):
    """a Pandava in forest exile: simple wrap, tied-up hair"""
    p = dict(armL=.25, armR=-.25, water=0, shadow=1); p.update(pose or {}); br = math.sin(t * 2.1) * 3; sk, sh, hr = '#D29A6A', '#AE7748', '#1E1412'; c.save()
    if p['shadow']: ell(c, 0, 4, 82, 13); c.set_source_rgba(0, 0, 0, .3); c.fill()
    for sd in (-1, 1): rrect(c, sd * 28 - 15, -60, 30, 52, 10); fs(c, sk); ell(c, sd * 31, -8, 27, 12); fs(c, sk, 4)
    c.translate(0, br); spath(c, [(-62, -224), (62, -224), (74, -150), (68, -104), (-68, -104), (-74, -150)]); fs(c, sk)
    spath(c, [(-72, -130), (72, -130), (84, -44), (0, -34), (-84, -44)]); fs(c, col); c.move_to(-4, -120); c.line_to(-2, -44); c.set_source_rgba(*rgb(cs)); c.set_line_width(6); c.stroke()
    spath(c, [(-62, -226), (-20, -226), (72, -128), (40, -104), (-66, -190)]); fs(c, col, 4)
    lx, ly = arm(c, -60, -208, -p['armL'], 92, sk, sk, 27); rx, ry = arm(c, 60, -208, -p['armR'], 92, sk, sk, 27)
    for x, y in ((lx, ly), (rx, ry)): ell(c, x, y - 15, 15, 6); c.set_source_rgba(*rgb('#8A5A2E')); c.fill()
    for k in range(13): u = k / 12; ell(c, lerp(-44, 44, u), -224 + math.sin(u * math.pi) * 50, 6, 6); fs(c, '#6E3A1E', 2)
    c.save(); c.rotate(e.get('tilt', 0))
    for sd in (-1, 1): spath(c, [(sd * 100, HEAD_Y - 30), (sd * 134, HEAD_Y + 20), (sd * 128, HEAD_Y + 110), (sd * 96, HEAD_Y + 100)]); fs(c, hr, 5); ell(c, sd * 118, HEAD_Y + 8, 18, 22); fs(c, sk, 4)
    head_shape(c); fs(c, sk, 5.5); c.save(); head_shape(c); c.clip(); ell(c, 165, HEAD_Y + 20, 90, 160); c.set_source_rgba(*rgb(sh, .35)); c.fill(); c.restore(); face(c, e, sk, sh, t)
    if tache:
        my = HEAD_Y + 58
        for sd in (-1, 1): c.move_to(0, my - 4); c.curve_to(sd * 16, my - 13, sd * 32, my - 4, sd * 44, my - 14); c.curve_to(sd * 34, my + 8, sd * 14, my + 7, 0, my + 3); c.close_path(); c.set_source_rgba(*rgb(hr)); c.fill()
    c.move_to(-6, HEAD_Y - 74); c.line_to(-6, HEAD_Y - 40); c.move_to(6, HEAD_Y - 74); c.line_to(6, HEAD_Y - 40); c.set_source_rgba(*rgb('#F2C23C')); c.set_line_width(5); c.stroke()
    spath(c, [(-122, HEAD_Y), (-126, HEAD_Y - 64), (-84, HEAD_Y - 120), (0, HEAD_Y - 138), (84, HEAD_Y - 120), (126, HEAD_Y - 64), (122, HEAD_Y), (102, HEAD_Y - 52), (52, HEAD_Y - 82), (0, HEAD_Y - 88), (-52, HEAD_Y - 82), (-102, HEAD_Y - 52)]); fs(c, hr); ell(c, 0, HEAD_Y - 166, 46, 40); fs(c, hr); rrect(c, -34, HEAD_Y - 142, 68, 14, 6); fs(c, '#F2C23C', 3)
    c.restore(); c.restore()
BRO = [('#4C7FC0', '#2F5A94'), ('#C8443E', '#96282A'), ('#5AA05A', '#3A763C'), ('#8E5AB0', '#683C88')]
def yaksh(c, x, y, s, t, talk_=0, mood='evil', look=(0, 0), a=1):
    """the lake spirit: a huge shape of water and moonlight"""
    c.push_group(); c.save(); c.translate(x, y + 8 * math.sin(t * 1.3)); c.scale(s, s)
    glow(c, 0, -60, 640, '#3AD6C0', .5)
    body = [(-330, 520), (-360, 260), (-290, 90), (-170, 40), (170, 40), (290, 90), (360, 260), (330, 520)]
    spath(c, body, closed=False); c.close_path(); lin(c, 0, 40, 0, 520, [(0, '#1F7F86', 1), (1, '#0F3E58', .2)]); c.fill()
    for sd in (-1, 1):    # antlers of driftwood
        for w_, col in ((34, '#0A2430'), (20, '#C9B48A')):
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(w_); c.set_source_rgba(*rgb(col)); c.move_to(sd * 90, -230); c.curve_to(sd * 130, -330, sd * 220, -340, sd * 230, -460); c.stroke(); c.move_to(sd * 176, -344); c.line_to(sd * 268, -378); c.stroke(); c.move_to(sd * 222, -410); c.line_to(sd * 164, -470); c.stroke()
    for i in range(9):   # flowing hair of water
        a_ = math.pi * (1 + i / 8); hx, hy = math.cos(a_) * 200, -90 + math.sin(a_) * 190; ell(c, hx + 8 * math.sin(t * 2 + i), hy + 60, 74, 104); c.set_source_rgba(*rgb('#135A6C' if i % 2 else '#1A6E7E')); c.fill()
    spath(c, [(-200, -120), (-180, -220), (-90, -280), (0, -292), (90, -280), (180, -220), (200, -120), (180, 0), (110, 84), (0, 112), (-110, 84), (-180, 0)]); fs(c, '#2FA7A2', 9, '#0A2430')
    c.save(); spath(c, [(-200, -120), (-180, -220), (-90, -280), (0, -292), (90, -280), (180, -220), (200, -120), (180, 0), (110, 84), (0, 112), (-110, 84), (-180, 0)]); c.clip(); ell(c, 250, -40, 150, 260); c.set_source_rgba(*rgb('#1B7480', .7)); c.fill(); ell(c, -110, -220, 90, 40, -.5); c.set_source_rgba(1, 1, 1, .16); c.fill(); c.restore()
    happy = mood == 'happy'
    for sd in (-1, 1):
        ex_, ey = sd * 84, -96; glow(c, ex_, ey, 120, '#FFD86A', .6)
        if happy: c.move_to(ex_ - 44, ey + 12); c.curve_to(ex_ - 20, ey - 38, ex_ + 20, ey - 38, ex_ + 44, ey + 12); c.set_source_rgba(*rgb('#0A2430')); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        else:
            ell(c, ex_, ey, 52, 48); fs(c, '#FFE27A', 7, '#0A2430'); ell(c, ex_ + look[0] * 20, ey + look[1] * 16, 15, 30); c.set_source_rgba(*rgb('#0A2430')); c.fill()
        c.move_to(ex_ - sd * 60, ey - (34 if not happy else 74)); c.line_to(ex_ + sd * 58, ey - (86 if not happy else 70)); c.set_source_rgba(*rgb('#0A2430')); c.set_line_width(20); c.stroke()
    c.move_to(0, -196); c.curve_to(26, -232, 0, -262, 0, -262); c.curve_to(0, -262, -26, -232, 0, -196); glow(c, 0, -226, 70, '#FFF0A0', .8); ell(c, 0, -226, 15, 21); fs(c, '#FFE27A', 5, '#0A2430')
    o = 14 + 60 * talk_; c.move_to(-76, 14); c.curve_to(-30, 32, 30, 32, 76, 14); c.curve_to(50, 24 + o, -50, 24 + o, -76, 14); c.close_path(); fs(c, '#0A2430', 6, '#0A2430')
    for sd in (-1, 1): c.move_to(sd * 60, 20); c.line_to(sd * 48, -22); c.line_to(sd * 36, 24); c.close_path(); fs(c, '#FFF6DE', 4, '#0A2430')
    c.restore(); c.pop_group_to_source(); c.paint_with_alpha(a)
def lake(c, t, day=0):
    mx = lambda a, b: '#%02x%02x%02x' % tuple(int(255 * lerp(p, q_, day)) for p, q_ in zip(rgb(a)[:3], rgb(b)[:3]))
    c.rectangle(-1500, -900, 4200, 3600); lin(c, 0, 0, 0, 1300, [(0, mx('#06142A', '#6FB4DC'), 1), (1, mx('#1C5468', '#FCE6B0'), 1)]); c.fill(); glow(c, 850, 420, 420, '#CDF4FF', .4); ell(c, 850, 420, 92, 92); c.set_source_rgba(1, 1, .92, .95); c.fill()
    for lay, (col, dc) in enumerate((('#0E3444', '#8CBF8A'), ('#082230', '#4E8E5E'))):
        for i in range(16):
            x = -900 + i * 190 + 80 * lay; h_ = 520 + 280 * RND[i + 40 * lay, 0]; b = 1140 + 30 * lay; c.rectangle(x - 16, b - h_, 32, h_); c.set_source_rgba(*rgb(mx(col, dc))); c.fill()
            for k in range(4): ell(c, x + (RND[i * 4 + k, 1] - .5) * 150, b - h_ + 60 * k, 110, 84); c.fill()
    c.rectangle(-1500, 1140, 4200, 330); lin(c, 0, 1140, 0, 1470, [(0, mx('#17607A', '#8FD6E0'), 1), (1, mx('#0A2C44', '#3E9CB0'), 1)]); c.fill()
    for i in range(26): a, b, d = RND[i]; w_ = 60 + 120 * d; x = a * 2400 - 700 + 30 * math.sin(t + i); y = 1165 + b * 280; rrect(c, x, y, w_, 5, 2.5); c.set_source_rgba(1, 1, 1, .14 + .2 * abs(math.sin(t * 1.6 + i))); c.fill()
    for x, y in ((150, 1400), (930, 1360), (1130, 1430)):
        ell(c, x, y + 12, 58, 14); fs(c, mx('#1C6A4A', '#4CA860'), 4)
        for r in (-.7, -.35, 0, .35, .7): c.save(); c.translate(x, y); c.rotate(r); ell(c, 0, -26, 12, 30); fs(c, '#F29AC0', 3); c.restore()
    c.rectangle(-1500, 1466, 4200, 1500); lin(c, 0, 1466, 0, 2100, [(0, mx('#24503E', '#84B85A'), 1), (1, mx('#0A1E1C', '#4A7E3A'), 1)]); c.fill()
    for i in range(70): a, b, d = RND[i + 60]; x = a * 2400 - 700; y = 1480 + b * 500; c.move_to(x, y); c.line_to(x + 6 + 5 * math.sin(t * 2 + i), y - 26 - 16 * d); c.set_source_rgba(*rgb(mx('#3E7A56', '#B4DC74'), .7)); c.set_line_width(5); c.stroke()
    for i in range(18): a, b, d = RND[i + 130]; ell(c, a * 1400 - 160 + 40 * math.sin(t * .7 + i), 900 + b * 700 + 30 * math.cos(t * .9 + i), 5, 5); c.set_source_rgba(.85, 1, .55, (1 - day) * (.3 + .6 * abs(math.sin(t * 2 + i)))); c.fill()
def lying(c, t, up=0):
    for i, (x, y) in enumerate(((130, 1585), (1010, 1590), (330, 1760), (840, 1765))):
        sd = 1 if x < 540 else -1; k = sm(clamp(up * 1.6 - i * .15)); put(c, lerp(x + sd * 200, [170, 910, 330, 750][i], k), hero, t, ex(eyes='closed', mouth='flat', blush=0) if k < .7 else ex(eyes='happy', mouth='open'), dict(shadow=1 if k > .5 else 0, armR=-.25 if k < .8 else -2.4), s=.8, y=lerp(y, [1560, 1570, 1720, 1720][i], k), rot=-1.5 * sd * (1 - k), col=BRO[i][0], cs=BRO[i][1])
A1, A2, A3 = EN[2] - .05, EN[4] - .05, EN[6] - .05
SHOTS = [(0, 'hook'), (ST[1] - .15, 'dead'), (ST[2] - .15, 'q1'), (ST[3] - .12, 'a1'), (ST[4] - .15, 'q2'), (ST[5] - .12, 'a2'), (ST[6] - .15, 'last'), (Wd(6, 3) - .15, 'q3'), (ST[7] - .15, 'door'), (ST[8] - .2, 'verse'), (ST[9] - .15, 'right'), (Wd(9, 2) - .1, 'rise'), (ST[10] - .15, 'ask'), (EN[10] + .02, 'app')]
def ring(txt_q, no, t, a, b):
    """question card with a 3-2-1 clock once the question ends"""
    k = clamp((t - a) / (b - a)); n = 3 - int(min(k, .999) * 3) if t > a else 0; key = ('ring', no, n, round(k * 60))
    if key not in _cache:
        im = Image.new('RGBA', (W, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((70, 60, 1010, 330), radius=54, fill=(255, 248, 236, 255), outline=(10, 36, 48, 255), width=9)
        d.rounded_rectangle((360, 10, 720, 104), radius=44, fill=YEL, outline=(10, 36, 48, 255), width=7); d.text((540, 56), f'SAWAAL {no}', font=F(54), fill=(10, 36, 48, 255), anchor='mm'); d.multiline_text((540, 208), txt_q, font=F(70), fill=(10, 36, 48, 255), anchor='mm', align='center', spacing=0)
        if n: d.ellipse((430, 380, 650, 600), fill=(10, 36, 48, 235)); d.arc((430, 380, 650, 600), -90, -90 + 360 * (1 - k), fill=YEL, width=20); d.text((540, 488), str(n), font=F(130), fill=(255, 255, 255, 255), anchor='mm')
        _cache[key] = to_bgra(im)
    return _cache[key]
def scene(kind, t, k, t0):
    s, c = new(); z = 1 + .035 * sm(k); tk = talk('K', t)
    if kind == 'verse': void(c, t, .8); seer(c, 540, 1440, 1.5, sm((t - t0) / .4), t); return arr(s)
    if kind == 'door':
        void(c, t, .1); glow(c, 960, 1130, 620, '#FFF2C0', .8); c.move_to(850, 1440); c.line_to(850, 960); c.curve_to(850, 800, 1080, 800, 1080, 960); c.line_to(1080, 1440); c.close_path(); c.set_source_rgba(1, .98, .88, 1); c.fill()
        c.rectangle(0, 1430, W, 700); c.set_source_rgba(*rgb('#160A34')); c.fill(); stay = t > Wd(7, 5) - .1
        for i in range(6):
            x = 700 - i * 250 + (min(t, Wd(7, 5) + .3) - t0) * 330; a_ = clamp((1010 - x) / 130); bob = abs(math.sin(t * 7 + i)) * 16 if not stay else 0
            if a_ <= 0: continue
            c.push_group(); put(c, x, hero, t, ex(eyes='closed' if not stay else 'happy', mouth='flat' if not stay else 'open', look=(.8, 0)), dict(armR=-.25 if not stay else -2.3), s=.86, y=1500 - bob, col=(['#E08A3A'] + [b[0] for b in BRO] + ['#3AA8A0'])[i], cs='#5A3A2A'); c.pop_group_to_source(); c.paint_with_alpha(a_)
        return arr(s)
    if kind in ('a1', 'a2'):
        c.rectangle(0, 0, W, H); lin(c, 0, 0, 0, H, [(0, '#0E4A66' if kind == 'a1' else '#3A2A5E', 1), (1, '#062034', 1)]); c.fill()
        for i in range(60):
            a, b, d = RND[i]
            if kind == 'a1': x = (a * 1700 + t * (1500 + 1500 * d)) % 1700 - 300; rrect(c, x, b * H, 150 + 200 * d, 6, 3); c.set_source_rgba(.8, 1, 1, .2 + .4 * d); c.fill()
            else: x = a * W; h_ = (260 + 900 * d) * sm((t - t0) / .8); c.move_to(x - 12, H); c.curve_to(x - 8, H - h_ * .5, x, H - h_ * .8, x + 26 * math.sin(t * 2 + i), H - h_); c.curve_to(x + 8, H - h_ * .7, x + 12, H - h_ * .4, x + 14, H); c.close_path(); c.set_source_rgba(*rgb('#5E9E5A' if i % 2 else '#3E7A4E')); c.fill()
        put(c, 540, hero, t, speak('A', t, brow=.5, look=(0, 0)), dict(armR=-2.2), s=1.7, y=1700); return arr(s)
    day = dict(right=.3, rise=.3 + .7 * sm(k * 1.6), ask=1, app=1).get(kind, 0)
    if kind == 'hook': cam(c, 540, 1080, 1.0 * z); lake(c, t); yaksh(c, 560, 985, 1.3, t, tk, look=(-.4, .9)); put(c, 330, hero, t, ex(eyes='wide', mouth='o', brow=-.8, look=(.5, -.8), sweat=.9), dict(armR=-1.2, armL=.4), s=1.0, y=1690)
    elif kind == 'dead': cam(c, 570 + 60 * (k - .5), 1430, 1.12 * z); lake(c, t); lying(c, t); put(c, 570, hero, t, speak('A', t, brow=-1, base='sad', look=(-.4, .8), tears=.7), s=.9, y=1610)
    elif kind in ('q1', 'q2', 'last', 'q3'):
        cam(c, 540, dict(q1=1010, q2=980, last=930, q3=960)[kind], dict(q1=1.3, q2=1.45, last=1.9, q3=1.6)[kind] * (1 + .07 * sm(k))); lake(c, t); yaksh(c, 540, 1080 if kind != 'last' else 1000, 1.25, t, tk, look=(0, .3))
    elif kind in ('right', 'rise'):
        cam(c, 540, 1230 if kind == 'rise' else 1080, (1.05 if kind == 'rise' else 1.3) * z); lake(c, t, day); yaksh(c, 540, 960, 1.2, t, tk, 'happy' if kind == 'rise' or t > Wd(9, 1) else 'evil')
        if kind == 'rise': lying(c, t, clamp((t - Wd(9, 2)) / 1.0))
    else: cam(c, 540, 1170, 1.3 * z); lake(c, t, 1); put(c, 540, hero, t, bl(speak('A', t, blush=.6), t), dict(armR=-.8 if t > Wd(10, 8) else -.25), s=1.25)
    return arr(s)
def frame(t):
    kind, k, t0 = shot_at(t); out = scene(kind, t, k, t0)
    if kind == 'hook': out = place(out, pill('3 sawaal. Galat jawaab = maut', 1, 66, bg=YEL, h=180), 320)
    if kind == 'q1': out = place(out, ring('Hawa se bhi tez\nkya hai?', 1, t, A1 + .1, ST[3] - .15), 1210)
    if kind == 'q2': out = place(out, ring('Ghaas ke tinkon se\nzyada kya hai?', 2, t, A2 + .1, ST[5] - .15), 1210)
    if kind == 'q3': out = place(out, ring('Duniya ka sabse bada\naashcharya?', 3, t, A3 + .1, ST[7] - .2), 1210)
    if kind == 'last': out = place(out, pill('AAKHRI SAWAAL', 1, 84, bg=YEL, h=200), 1420)
    if kind == 'a1': out = em(place(out, bigword('MANN', 270), 330), '🧠', 540, 230, 190)
    if kind == 'a2': out = em(place(out, bigword('CHINTA', 230), 340), '😟', 540, 230, 190)
    if kind == 'door' and t > Wd(7, 11) - .1: out = place(out, pill('Hum toh hamesha rahenge!', sm((t - Wd(7, 11) + .1) / .2), 66, bg=YEL, h=170), 1590)
    if kind == 'verse': out = place(out, verse(t, 8, [['शेषाः', 'स्थावरमिच्छन्ति'], ['किमाश्चर्यमतः', 'परम्']], 'Mahabharat, Van Parva', 'Isse bada aashcharya\naur kya hoga?', Wd(8, 2)), 210)
    if kind == 'ask':
        out = place(out, pill('Aapka score?', sm((t - t0) / .2), 80, bg=YEL, h=180), 330)
        out = place(out, score(sm((t - Wd(10, 3)) / .3)), 1560)
    if kind == 'app': out = place(out, app_card(sm((t - t0) / .2)), 330)
    return finish(out, t, kind, ('verse', 'a1', 'a2'))
def score(k):
    if k <= 0: return None
    key = ('sc', round(k, 2))
    if key not in _cache:
        im = Image.new('RGBA', (W, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for i in range(4): x = 180 + i * 240; d.ellipse((x - 95, 20, x + 95, 210), fill=YEL if i == 3 else (255, 248, 236, 255), outline=(10, 36, 48, 255), width=9); d.text((x, 113), str(i), font=F(112), fill=(10, 36, 48, 255), anchor='mm')
        _cache[key] = (to_bgra(im).astype(np.float32) * k).astype(np.uint8)
    return _cache[key]
def cues():
    m = lambda b, a, z, l, fi=.6, fo=.6: dict(bed=b, start=round(a, 2), **({'end': round(z, 2)} if z else {}), fade_in=fi, fade_out=fo, level=l)
    tk = lambda a, b: [q(a + .1 + i * (b - a - .1) / 3, 'tock', .7) for i in range(3)]
    dump('Yaksha ke 3 sawaal', [q(.02, 'boom', .6), q(.3, 'bubbles', .4), q(ST[1], 'heartbeat', .6), q(ST[2] - .1, 'thud', .5), *tk(A1, ST[3]), q(ST[3], 'whoosh', .5), q(ST[3] + .05, 'bell', .5), q(ST[4] - .1, 'thud', .5), *tk(A2, ST[5]), q(ST[5], 'bell', .5), q(ST[6] - .1, 'boom', .6), *tk(A3, ST[7]), q(ST[7] - .1, 'swell', .5), q(Wd(7, 11), 'pop', .5), q(ST[8] - .1, 'ghanta', .8), q(ST[9], 'chimes', .6), q(Wd(9, 2), 'shimmer', .7), q(Wd(10, 3), 'pop', .5), q(EN[10] + .05, 'chimes', .5)],
        [m('om', 0, ST[7], -30, .3), m('santoor', ST[2], ST[6], -34), m('om', ST[7], None, -34, .6, 1), m('bansuri', ST[8] - .1, None, -31, .6, 1)], ['Mahabharata, Vana Parva, Yaksha Prashna'])
