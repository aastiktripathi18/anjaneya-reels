SON = dict(skin='#D9A074', shade='#B87E52', hair='#1E1614', shirt='#35607E', shirtS='#264A64', tie='', pant='#2E3448', beard=1)
YOUNG = dict(SON, shirt='#D9803A', shirtS='#B4642A', pant='#3E5A86', beard=0)
PAPA = dict(skin='#CF9468', shade='#A87048', hair='#A9A4A2', shirt='#E8DFC8', shirtS='#CFC3A4', tie='', pant='#6A5444', beard=0)
def son(c, t, e, pose=None): M.update(SON); return man(c, t, e, pose)
def yson(c, t, e, pose=None): M.update(YOUNG); return man(c, t, dict(e, tired=0), pose)
def papa(c, t, e, pose=None):
    M.update(PAPA); r_ = man(c, t, dict(e, tired=.8), pose); c.save(); c.translate(0, math.sin(t * 2.2) * 3); c.rotate(e.get('tilt', 0)); my = HEAD_Y + 60
    for sd in (-1, 1):
        c.move_to(0, my - 12); c.curve_to(sd * 18, my - 22, sd * 40, my - 14, sd * 50, my - 2); c.curve_to(sd * 36, my + 4, sd * 14, my + 2, 0, my - 2); c.close_path(); fs(c, '#8E8886', 3)
        ell(c, sd * 50, HEAD_Y + 15, 40, 36); c.set_source_rgba(*rgb('#2E2A30')); c.set_line_width(5.5); c.stroke()
    c.move_to(-10, HEAD_Y + 12); c.line_to(10, HEAD_Y + 12); c.stroke(); c.restore(); return r_
WO.update(dadi=dict(skin='#D49C70', shade='#AE7850', hair='#ECE8E4', sari='#F4EFE4', sariS='#CFC6B4', bor='#4A6FB0', bl='#4A6FB0'),
          shabY=dict(skin='#B97C50', shade='#925C38', hair='#1E1412', sari='#B4632E', sariS='#8A4820', bor='#F0C25A', bl='#7A8E3A'), shab=dict(skin='#B97C50', shade='#925C38', hair='#EDE8E2', sari='#B4632E', sariS='#8A4820', bor='#F0C25A', bl='#7A8E3A'))
def sudama(c, t, e, pose=None): hero(c, t, e, pose, '#CDBB98', '#A08E6C', True, '#6E6660'); c.save(); c.translate(0, math.sin(t * 2.1) * 3); [(rrect(c, x, y, 24, 20, 3), fs(c, col, 3)) for x, y, col in ((-52, -84, '#A8926A'), (26, -100, '#B8A47C'))]; c.restore()
def ram(c, t, e, pose=None):
    c.save(); c.translate(0, -190); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w_, col in ((22, INK), (12, '#C98A2E')): c.move_to(110, -330); c.curve_to(250, -200, 230, 60, 80, 130); c.set_source_rgba(*rgb(col)); c.set_line_width(w_); c.stroke()
    c.move_to(110, -330); c.line_to(80, 130); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(3); c.stroke(); c.restore()
    if (pose or {}).get('glow'): glow(c, 0, -260, 420, '#FFE08A', .5)
    hero(c, t, e, {k_: v for k_, v in (pose or {}).items() if k_ != 'glow'}, '#F08A2E', '#C4641A', False, '#1C1620', ('#5B93D6', '#3C6CAE'))
def scooter(c, x, y, s=1, col='#3E8EA8', dk='#2A6A80', face_=1, t=0, ribbon=0, spin=0):
    c.save(); c.translate(x, y); c.scale(s * face_, s); ell(c, 0, 6, 230, 16); c.set_source_rgba(0, 0, 0, .28); c.fill()
    for wx in (-140, 150):
        ell(c, wx, -44, 48, 48); fs(c, '#2A2730'); ell(c, wx, -44, 24, 24); fs(c, '#C8CDD6', 4)
        for i in range(3): a = i * math.pi / 3 + spin; c.move_to(wx - math.cos(a) * 22, -44 - math.sin(a) * 22); c.line_to(wx + math.cos(a) * 22, -44 + math.sin(a) * 22); c.set_source_rgba(*rgb('#6A7080')); c.set_line_width(4); c.stroke()
    spath(c, [(-214, -60), (-206, -150), (-150, -196), (-40, -190), (-10, -120), (20, -74), (-60, -60), (-90, -84), (-140, -100), (-186, -80)]); fs(c, col)
    c.move_to(0, -74); c.line_to(108, -74); c.line_to(112, -50); c.line_to(-30, -50); c.close_path(); fs(c, dk)
    spath(c, [(96, -56), (104, -160), (120, -262), (146, -270), (160, -170), (168, -110), (206, -76), (196, -58), (150, -96), (116, -50)]); fs(c, col)
    ell(c, 150, -262, 30, 30); fs(c, col); ell(c, 164, -262, 20, 22); fs(c, '#FFF3C0', 4); c.move_to(136, -284); c.line_to(96, -312); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(INK)); c.stroke()
    rrect(c, -190, -216, 180, 32, 15); fs(c, '#3A2A2A'); ell(c, -206, -118, 12, 14); fs(c, '#E0443E', 4); c.move_to(-170, -130); c.curve_to(-120, -160, -80, -160, -50, -130); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(7); c.stroke()
    if ribbon:
        for i in range(12): u = i / 11; ell(c, lerp(104, 170, u), -236 + math.sin(u * math.pi) * 60, 11, 11); fs(c, '#F59A2A' if i % 2 else '#FBC94A', 2)
        c.save(); c.translate(-100, -218)
        for sd in (-1, 1): c.move_to(0, 0); c.curve_to(sd * 24, -56, sd * 78, -44, sd * 60, -10); c.curve_to(sd * 46, 6, sd * 16, 4, 0, 0); c.close_path(); fs(c, '#E0344A', 4)
        ell(c, 0, -4, 13, 13); fs(c, '#F0586A', 4); c.restore()
    c.restore()
def street(c, t, off=0, dusk=0):
    A_, B_ = (('#8CCBEE', '#FDEBC4') if not dusk else ('#5A3A6E', '#F29A5E')); c.rectangle(-900, -600, 2900, 2300); lin(c, 0, 100, 0, 1400, [(0, A_, 1), (1, B_, 1)]); c.fill(); ell(c, 820, 620, 80, 80); c.set_source_rgba(1, .93, .66, 1); c.fill(); glow(c, 820, 620, 340, '#FFE9A0', .5)
    for i in range(-1, 7):
        x = ((i * 320 - off * .5) % 2560) - 760; h_ = 300 + 90 * ((i * 7) % 3); col = ['#E8A87C', '#D98A8A', '#8FB8A8', '#E6C46A', '#A89AC8'][i % 5]; c.rectangle(x, 1330 - h_, 290, h_); fs(c, col, 6); c.rectangle(x - 10, 1330 - h_ - 22, 310, 26); fs(c, '#7A5444', 5)
        for wx in (50, 180): rrect(c, x + wx, 1330 - h_ + 60, 62, 84, 8); fs(c, '#FFE6A8' if dusk else '#CDE8F2', 5)
        rrect(c, x + 115, 1330 - 120, 66, 122, 8); fs(c, '#6E4434', 5)
    for i in range(-1, 5): x = ((i * 520 - off) % 2600) - 760; c.rectangle(x - 14, 1130, 28, 230); fs(c, '#7A5234', 5); [(ell(c, x + dx, 1080 + dy, r_, r_ * .9), fs(c, '#5E9E54', 5)) for dx, dy, r_ in ((-60, 30, 74), (60, 26, 76), (0, -40, 88))]
    c.rectangle(-900, 1330, 2900, 130); lin(c, 0, 1330, 0, 1460, [(0, '#CDB692', 1), (1, '#B49C78', 1)]); c.fill(); c.rectangle(-900, 1456, 2900, 14); c.set_source_rgba(*rgb('#8A7458')); c.fill(); c.rectangle(-900, 1470, 2900, 1200); lin(c, 0, 1470, 0, 2100, [(0, '#6E6A74', 1), (1, '#46424E', 1)]); c.fill()
    for i in range(-2, 9): x = ((i * 300 - off * 1.3) % 3000) - 900; rrect(c, x, 1690, 150, 14, 6); c.set_source_rgba(1, 1, 1, .7); c.fill()
def frontdoor(c, t, day=1):
    c.rectangle(-900, -600, 2900, 2300); lin(c, 0, 200, 0, 1300, [(0, '#8CCBEE' if day else '#241A48', 1), (1, '#FDEBC4' if day else '#C8607A', 1)]); c.fill(); c.rectangle(60, 760, 960, 740); fs(c, '#E3B58A' if day else '#9A6458', 7); c.rectangle(20, 730, 1040, 44); fs(c, '#8E5A44', 6)
    rrect(c, 400, 930, 280, 570, 8); fs(c, '#6E3F28', 7); c.rectangle(420, 950, 240, 550); lin(c, 0, 950, 0, 1500, [(0, '#FFD88A', 1), (1, '#F0A050', 1)]); c.fill()
    for x in (130, 770): rrect(c, x, 960, 180, 200, 8); fs(c, '#6E3F28', 6); c.rectangle(x + 14, 974, 152, 172); c.set_source_rgba(*rgb('#FFE6A8')); c.fill(); c.rectangle(x + 86, 974, 8, 172); c.set_source_rgba(*rgb('#6E3F28')); c.fill()
    for i in range(14): ell(c, 400 + i * 21.5, 940 + 14 * abs(math.sin(i * .9)), 12, 12); fs(c, '#F59A2A' if i % 2 else '#FBC94A', 2)
    for x in (90, 960): rrect(c, x - 40, 1420, 90, 84, 8); fs(c, '#B4582E', 5); [(ell(c, x + 5 + dx, 1396 + dy, 38, 34), fs(c, '#4E9A54', 4)) for dx, dy in ((-30, 0), (30, 0), (0, -34))]
    c.rectangle(-900, 1496, 2900, 1200); lin(c, 0, 1496, 0, 2050, [(0, '#C4A27A' if day else '#6A4A50', 1), (1, '#8E6E50' if day else '#2A1E30', 1)]); c.fill()
def slip(txts, k, tint=(255, 252, 240, 255), hl=0, w=560, h=560):
    key = ('slip', txts, round(k, 2), hl)
    if k <= 0: return None
    if key not in _cache:
        im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.polygon([(20, 10), (w - 20, 10), (w - 20, h - 30)] + [(w - 20 - i * (w - 40) / 14, h - 30 + (14 if i % 2 else 0)) for i in range(15)] + [(20, h - 30)], fill=tint, outline=(58, 34, 24, 255)); y = 74
        for i, (s_, sz) in enumerate(txts):
            if s_.startswith('*'):
                if hl: d.rounded_rectangle((50, y - 42, w - 50, y + 42), radius=18, fill=YEL, outline=(200, 40, 50, 255), width=6)
                d.text((w / 2, y), s_[1:], font=F(sz), fill=(190, 30, 44, 255), anchor='mm')
            elif s_ == '-': d.line((50, y, w - 50, y), fill=(160, 140, 120, 255), width=3); y -= 26
            else: d.text((w / 2, y), s_, font=F(sz), fill=(58, 34, 24, 255), anchor='mm')
            y += 88 if s_ != '-' else 70
        _cache[key] = (to_bgra(im).astype(np.float32) * k).astype(np.uint8)
    return _cache[key]
def at(out, im, x, y):
    if im is None: return out
    h, w = im.shape[:2]; x0, y0 = int(x - w / 2), int(y - h / 2); xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h); out[ya:yb, xa:xb] = over(out[ya:yb, xa:xb], im[ya - y0:yb - y0, xa - x0:xb - x0]); return out
def sthali(c, x, y, s=1, full=1):
    c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 170, 46); fs(c, '#C4CDD8', 6); ell(c, 0, -4, 148, 36); fs(c, '#E4EAF0', 3)
    if full:
        ell(c, -56, -14, 58, 22); fs(c, '#E8C48A', 4); ell(c, -50, -24, 56, 21); fs(c, '#F0D29C', 4); [(ell(c, dx - 50, dy, 7, 3), c.set_source_rgba(*rgb('#B4824A')), c.fill()) for dx, dy in ((-20, -26), (10, -20), (24, -30))]
        spath(c, [(10, -4), (20, -44), (52, -50), (76, -8)]); fs(c, '#FFFDF6', 4)
    for dx, col in ((46, '#E2A52E'), (112, '#6E9E3E')):
        if full: c.save(); c.rectangle(dx - 40, -60, 80, 56); c.clip(); ell(c, dx, -2, 26, 20); fs(c, col, 3); c.restore()
        c.move_to(dx - 32, -4); c.curve_to(dx - 26, 26, dx + 26, 26, dx + 32, -4); c.curve_to(dx + 18, 6, dx - 18, 6, dx - 32, -4); c.close_path(); fs(c, '#D3DBE4', 4)
    c.restore()
def huts(c, t): forest(c, t)
def hugp(c, t, u, fa, fb, ka=None, xa=720, xb=655, ya=380, yb=430, sa=1.2, sb=.95, sl=None, sk=None, y2=1575):
    put(c, lerp(xa, xb, u), fa, t, ex(eyes='closed', mouth='smile', tears=.8, blush=.7, tilt=-.14 * u, brow=-.6), dict(armL=-.9, armR=.2), s=sa); put(c, lerp(ya, yb, u), fb, t, ex(eyes='closed', mouth='smile', tears=.9, blush=.8, tilt=.14 * u, brow=-.6), dict(armL=.1, armR=-1.1), *(ka or ()), s=sb, y=y2); arm(c, xb + 65, 1318, -1.32, 250, sl, sk, 32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); VIG = np.clip(1.06 - .42 * (((xx / W - .5) * 1.5) ** 2 + ((yy / H - .52) * 1.45) ** 2), .5, 1); VIG = np.repeat((VIG * 255).astype(np.uint8)[..., None], 4, 2)
def base_frame(t):
    kind, k, t0 = shot_at(t); out = scene(kind, t, k, t0); f_ = FADE.get(kind, 0)
    if f_ and t - t0 < f_:
        i = [s_[1] for s_ in SHOTS].index(kind) - 1; a = sm((t - t0) / f_); out = cv2.addWeighted(out, a, scene(SHOTS[i][1], t0 - 1e-3, 1, SHOTS[i][0]), 1 - a, 0)
    out = cv2.multiply(out, VIG, scale=1 / 255); out[..., 3] = 255
    return out, kind, k, t0
def lastf(out, t, kind): return finish(cv2.convertScaleAbs(out, alpha=clamp((DUR - t) / .5)) if t > DUR - .5 else out, t, kind, ())
W_ = Wd
bed_ = lambda b, a, z, l, fi=.8, fo=.8: dict(bed=b, start=round(a, 2), **({'end': round(z, 2)} if z else {}), fade_in=fi, fade_out=fo, level=l)
