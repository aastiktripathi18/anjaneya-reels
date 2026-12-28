Y = dict(skin='#3F6E86', shade='#2B5068', robe='#A81E30', gold='#F2C23C', hair='#15101C')
def yamraj(c, t, e, pose=None):
    p = dict(armL=.35, armR=-.35, mace=1); p.update(pose or {}); br = math.sin(t * 1.5) * 4; c.save()
    ell(c, 0, 4, 110, 15); c.set_source_rgba(0, 0, 0, .35); c.fill()
    for sd in (-1, 1): ell(c, sd * 36, -10, 34, 16); fs(c, Y['gold'])
    c.translate(0, br)
    spath(c, [(-90, -222), (90, -222), (130, -120), (128, -18), (0, -8), (-128, -18), (-130, -120)]); fs(c, '#3A1020')      # cloak
    spath(c, [(-72, -226), (72, -226), (88, -140), (92, -22), (0, -14), (-92, -22), (-88, -140)]); fs(c, Y['robe'])
    c.move_to(-90, -38); c.curve_to(-30, -24, 30, -24, 90, -38); c.set_source_rgba(*rgb(Y['gold'])); c.set_line_width(14); c.stroke(); rrect(c, -84, -146, 168, 28, 10); fs(c, '#C9922A', 4); ell(c, 0, -132, 16, 16); fs(c, '#1E9A7A', 4)
    lx, ly = arm(c, -72, -206, -p['armL'], 96, Y['skin'], Y['skin'], 32); rx, ry = arm(c, 72, -206, -p['armR'], 96, Y['skin'], Y['skin'], 32)
    for x, y in ((lx, ly), (rx, ry)): ell(c, x, y - 17, 20, 8); c.set_source_rgba(*rgb(Y['gold'])); c.fill()
    if p['mace']:
        c.save(); c.translate(rx, ry); c.rotate(.12); rrect(c, -7, -190, 14, 250, 6); fs(c, '#8A5A32', 4); ell(c, 0, -210, 40, 44); fs(c, Y['gold'])
        for k in range(8): a = k * math.pi / 4; c.move_to(math.cos(a - .2) * 38, -210 + math.sin(a - .2) * 42); c.line_to(math.cos(a) * 62, -210 + math.sin(a) * 66); c.line_to(math.cos(a + .2) * 38, -210 + math.sin(a + .2) * 42); c.close_path(); fs(c, '#D9A02E', 3)
        c.restore()
    for r, n in ((52, 11), (84, 13)):
        for k in range(n): u = k / (n - 1); ell(c, lerp(-56, 56, u), -226 + math.sin(u * math.pi) * r, 7, 7); fs(c, Y['gold'] if r < 60 else '#D2343E', 2)
    c.save(); c.rotate(e.get('tilt', 0))
    spath(c, [(-126, HEAD_Y), (-150, HEAD_Y + 80), (-120, HEAD_Y + 140), (120, HEAD_Y + 140), (150, HEAD_Y + 80), (126, HEAD_Y)]); fs(c, Y['hair'])
    for sd in (-1, 1): ell(c, sd * 118, HEAD_Y + 8, 18, 22); fs(c, Y['skin'], 4); ell(c, sd * 122, HEAD_Y + 46, 13, 15); fs(c, Y['gold'], 4)
    head_shape(c); fs(c, Y['skin'], 5.5); c.save(); head_shape(c); c.clip(); ell(c, 165, HEAD_Y + 20, 90, 160); c.set_source_rgba(*rgb(Y['shade'], .5)); c.fill(); c.restore()
    face(c, e, Y['skin'], Y['shade'], t); my = HEAD_Y + 59
    for sd in (-1, 1): c.move_to(0, my - 6); c.curve_to(sd * 26, my - 22, sd * 56, my - 6, sd * 86, my - 46); c.curve_to(sd * 74, my + 14, sd * 26, my + 14, 0, my + 5); c.close_path(); fs(c, Y['hair'], 2)
    c.move_to(-9, HEAD_Y - 76); c.line_to(9, HEAD_Y - 76); c.line_to(0, HEAD_Y - 38); c.close_path(); c.set_source_rgba(*rgb('#D2343E')); c.fill()
    for sd in (-1, 1):      # buffalo-horn crown
        c.move_to(sd * 76, HEAD_Y - 104); c.curve_to(sd * 160, HEAD_Y - 96, sd * 196, HEAD_Y - 176, sd * 166, HEAD_Y - 240); c.curve_to(sd * 160, HEAD_Y - 180, sd * 116, HEAD_Y - 160, sd * 52, HEAD_Y - 150); c.close_path(); fs(c, '#E9DCC4')
    spath(c, [(-106, HEAD_Y - 78), (-94, HEAD_Y - 140), (-46, HEAD_Y - 168), (0, HEAD_Y - 226), (46, HEAD_Y - 168), (94, HEAD_Y - 140), (106, HEAD_Y - 78), (50, HEAD_Y - 98), (0, HEAD_Y - 104), (-50, HEAD_Y - 98)]); fs(c, Y['gold']); ell(c, 0, HEAD_Y - 146, 17, 20); fs(c, '#D2343E', 4)
    c.restore(); c.restore()
N = dict(skin='#E0A878', shade='#BE8454', hair='#1E1412')
def nachi(c, t, e, pose=None):
    p = dict(armL=.25, armR=-.25, namaste=0); p.update(pose or {}); br = math.sin(t * 2.4) * 3; c.save()
    ell(c, 0, 4, 74, 12); c.set_source_rgba(0, 0, 0, .3); c.fill()
    for sd in (-1, 1): rrect(c, sd * 26 - 13, -56, 26, 48, 10); fs(c, N['skin']); ell(c, sd * 29, -8, 24, 11); fs(c, N['skin'], 4)
    c.translate(0, br); spath(c, [(-56, -222), (56, -222), (66, -150), (62, -106), (-62, -106), (-66, -150)]); fs(c, N['skin'])
    spath(c, [(-66, -126), (66, -126), (76, -44), (0, -36), (-76, -44)]); fs(c, '#FBF3E2'); c.move_to(0, -118); c.line_to(0, -44); c.set_source_rgba(*rgb('#D8C8A8')); c.set_line_width(5); c.stroke(); c.move_to(-74, -52); c.curve_to(-30, -42, 30, -42, 74, -52); c.set_source_rgba(*rgb('#E8782A')); c.set_line_width(8); c.stroke()
    c.move_to(-46, -218); c.curve_to(0, -180, 40, -150, 58, -116); c.set_source_rgba(*rgb('#FFFFFF')); c.set_line_width(5); c.stroke()
    if p['namaste']:
        for sd in (-1, 1): arm(c, sd * 54, -204, sd * -.62, 66, N['skin'], N['skin'], 22)
    else: arm(c, -56, -206, -p['armL'], 84, N['skin'], N['skin'], 23); arm(c, 56, -206, -p['armR'], 84, N['skin'], N['skin'], 23)
    c.save(); c.rotate(e.get('tilt', 0))
    for sd in (-1, 1): ell(c, sd * 118, HEAD_Y + 8, 18, 22); fs(c, N['skin'], 4)
    c.move_to(-10, HEAD_Y - 112); c.curve_to(-34, HEAD_Y - 176, 30 + 6 * math.sin(t * 3), HEAD_Y - 190, 44 + 8 * math.sin(t * 3), HEAD_Y - 132); c.curve_to(26, HEAD_Y - 150, 14, HEAD_Y - 134, 14, HEAD_Y - 112); c.close_path(); fs(c, N['hair'])
    head_shape(c); fs(c, N['skin'], 5.5); c.save(); head_shape(c); c.clip(); c.rectangle(-130, HEAD_Y - 130, 260, 62); c.set_source_rgba(*rgb(N['hair'], .3)); c.fill(); ell(c, 165, HEAD_Y + 20, 90, 160); c.set_source_rgba(*rgb(N['shade'], .35)); c.fill(); c.restore()
    face(c, e, N['skin'], N['shade'], t); c.move_to(0, HEAD_Y - 74); c.line_to(0, HEAD_Y - 38); c.set_source_rgba(*rgb('#E8782A')); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore(); c.restore()
def yamlok(c, t, calm=0):
    c.rectangle(-1500, -900, 4200, 3600); lin(c, 0, 0, 0, 1400, [(0, '#120616', 1), (.6, '#3E0E22', 1), (1, '#8E2A1E', 1)]); c.fill(); glow(c, 540, 1300, 1000, '#FF7A30' if not calm else '#FFC860', .5)
    for i in range(-4, 6):
        x = 540 + i * 330; c.rectangle(x + 100, 100, 130, 1300); lin(c, x + 100, 0, x + 230, 0, [(0, '#1E0A18', 1), (.5, '#4C1A2C', 1), (1, '#180812', 1)]); c.fill()
        for yy in (460, 1330): rrect(c, x + 84, yy, 162, 40, 8); fs(c, '#7E3A24', 4)
        fx, fy = x + 165, 960; c.move_to(fx - 46, fy); c.line_to(fx + 46, fy); c.line_to(fx + 26, fy + 44); c.line_to(fx - 26, fy + 44); c.close_path(); fs(c, '#B8862E', 4); fl = 1 + .16 * math.sin(t * 13 + i * 2); glow(c, fx, fy - 40, 200, '#FF9A3A', .7)
        for s_, col in ((1, '#FF7A2A'), (.6, '#FFD25A')): c.move_to(fx - 34 * s_, fy); c.curve_to(fx - 46 * s_, fy - 50 * s_, fx - 6, fy - 70 * s_ * fl, fx + 6 * math.sin(t * 9 + i), fy - 124 * s_ * fl); c.curve_to(fx + 10, fy - 70 * s_, fx + 46 * s_, fy - 50 * s_, fx + 34 * s_, fy); c.close_path(); c.set_source_rgba(*rgb(col)); c.fill()
    c.rectangle(-1500, 1390, 4200, 1600); lin(c, 0, 1390, 0, 2000, [(0, '#5A1C22', 1), (1, '#170810', 1)]); c.fill(); c.set_source_rgba(1, .5, .2, .35); c.set_line_width(4)
    for k in range(-12, 13): c.move_to(540 + k * 90, 1390); c.line_to(540 + k * 310, 2400); c.stroke()
    for y in (1470, 1600, 1790): c.move_to(-1500, y); c.line_to(2700, y); c.stroke()
    for i in range(36): a, b, d = RND[i]; u = (b + t * (.05 + .08 * d)) % 1; ell(c, a * 2000 - 460 + 20 * math.sin(t + i), 1700 - 1500 * u, 3 + 4 * d, 3 + 4 * d); c.set_source_rgba(1, .7, .3, .8 * (1 - u)); c.fill()
SHOTS = [(0, 'hook'), (ST[1] - .15, 'no'), (Wd(1, 6) - .4, 'uljha'), (ST[2] - .12, 'tempt'), (ST[3] - .15, 'ash'), (Wd(3, 8) - .15, 'want'), (ST[4] - .15, 'yes'), (ST[5] - .2, 'verse'), (ST[6] - .15, 'life'), (ST[7] - .15, 'body'), (Wd(7, 6) - .1, 'touch'), (ST[8] - .15, 'ask'), (EN[8] + .05, 'app')]
def scene(kind, t, k, t0):
    s, c = new(); z = 1 + .035 * sm(k)
    if kind in ('verse', 'life'): void(c, t, .9)
    if kind == 'verse': seer(c, 540, 1420, 1.6, sm((t - t0) / .4), t); return arr(s)
    if kind == 'life':
        seer(c, 540, 1230, 1.45, 1, t); out = arr(s); L_ = ['👶', '👦', '👨', '👴', '💀']; u = clamp((t - Wd(6, 7)) / (EN[6] - Wd(6, 7))) * 4.4
        for i, ch in enumerate(L_):
            if t > Wd(6, 7) - .1: d_ = i - u; a = max(0, 1 - abs(d_) * .5); out = em(out, ch, 540 + d_ * 300, 1590, 190 * (.45 + .55 * a))
        return out
    if kind == 'hook': cam(c, 540, 1130, 1.0 * z); yamlok(c, t); put(c, 590, yamraj, t, ex(brow=1, mouth='flat', look=(-.4, .9), blush=0), s=2.35, y=1640); put(c, 300, nachi, t, speak('A', t, look=(.6, -.9), brow=-.2), s=.92, y=1650)
    elif kind in ('no', 'uljha', 'yes'):
        cam(c, 600, 1090 if kind != 'yes' else 1110, (1.45 if kind != 'uljha' else 1.75) * z); yamlok(c, t, kind == 'yes'); e = speak('K', t, brow=.7, base='flat', look=(-.5, .7), blush=0)
        if kind == 'uljha': e.update(brow=-.8, look=(.8 * math.sin(t * 3), -.5), sweat=.9)
        if kind == 'yes': e.update(brow=0, base='smile', look=(-.4, .5))
        put(c, 600, yamraj, t, bl(e, t), dict(armL=1.5 if kind == 'no' else .35), s=1.75)
    elif kind in ('tempt', 'ash', 'want'):
        g = clamp((t - Wd(3, 5)) / 1.2) if kind == 'ash' else (1 if kind == 'want' else 0); cam(c, 540, 1240 if kind != 'want' else 1290, (1.3 if kind != 'want' else 1.75) * z); yamlok(c, t, .5)
        if kind == 'tempt': put(c, 800, yamraj, t, bl(speak('K', t, look=(-.8, .4), brow=.2, blush=0), t), dict(armL=1.3), s=1.45)
        put(c, 400 if kind == 'tempt' else 540, nachi, t, bl(speak('A', t, look=(.7, -.2) if kind == 'tempt' else (0, 0), brow=.1 if kind == 'tempt' else .6, base='flat'), t), s=1.0)
        out = arr(s); items = [('🪙', 190, 1480, Wd(2, 0)), ('🪙', 420, 1590, Wd(2, 0) + .2), ('💎', 110, 1240, Wd(2, 0) + .4), ('👑', 340, 660, Wd(2, 4)), ('🌍', 600, 560, Wd(2, 4) + .25), ('🐘', 160, 900, Wd(2, 6)), ('⏳', 640, 1540, Wd(2, 9))]
        for i, (ch, x, y, ta) in enumerate(items):
            kk = sm((t - ta) / .22)
            if kind == 'ash': x, y = [(170, 1500), (420, 1600), (130, 1130), (240, 640), (820, 640), (900, 1130), (860, 1520)][i]; y += 420 * g * g; kk *= 1 - g
            if kind == 'want': kk = 0
            out = em(out, ch, x, y + 9 * math.sin(t * 3 + i), 210 * kk)
        return out
    elif kind in ('body', 'touch'):
        cam(c, 540, 1150, 1.2 * z); yamlok(c, t, .6); u = sm((t - Wd(7, 2)) / 1.0); put(c, 790, yamraj, t, bl(speak('K', t, look=(-.8, .3) if kind == 'body' else (-.7, -.5), brow=.1 if kind == 'body' else -.6, blush=0), t), dict(armL=1.5 if kind == 'body' else 1.95 + .15 * math.sin(t * 5), mace=0), s=1.6)
        c.push_group(); put(c, lerp(520, 600, u if kind == 'body' else 1), man, t, ex(eyes='closed', mouth='flat', blush=0), dict(shadow=0), s=.8, y=1640, rot=-1.5); c.pop_group_to_source(); c.paint_with_alpha(.6)
        c.move_to(610, 1330); c.curve_to(560, 1420, 520, 1450, lerp(520, 600, u) - 150, 1625); c.set_source_rgba(*rgb('#E8D8B0')); c.set_line_width(11)
        if kind == 'body': c.stroke()
        else: c.new_path()
        ly = 1330 - (60 * sm(k) if kind == 'body' else 220 + 120 * sm(k)); seer(c, 300, ly, .55, .75 if kind == 'body' else 1, t)
    else: cam(c, 540, 1180, 1.12 * z); yamlok(c, t, 1); put(c, 760, yamraj, t, bl(ex(eyes='happy' if kind == 'app' else 'open', blush=.3), t, 1), s=1.55); put(c, 300, nachi, t, bl(speak('A', t), t), dict(armR=-2.3 if kind == 'app' else -.25), s=1.15)
    return arr(s)
def frame(t):
    kind, k, t0 = shot_at(t); out = scene(kind, t, k, t0)
    if kind == 'hook': out = place(out, pill('Jo sawaal Yamraj ne bhi taala', 1, 62, bg=YEL, h=170), 330)
    if kind == 'tempt':
        for tx, ta, tb in (('Sona? Le le', Wd(2, 0), Wd(2, 3)), ('Poori dharti? Le le', Wd(2, 3), Wd(2, 9)), ('Lambi zindagi? Le le', Wd(2, 9), 99)):
            if ta - .05 <= t < tb - .05: out = place(out, pill(tx, sm((t - ta + .05) / .2), 62, bg=YEL), 340)
    if kind == 'verse': out = place(out, verse(t, 5, [['न', 'जायते', 'म्रियते'], ['वा', 'विपश्चित्']], 'Katha Upanishad 1.2.18', 'Aatma na janm leti hai, na marti hai', Wd(5, 4)), 220)
    if kind == 'touch' and t > Wd(7, 9) - .1: out = place(out, pill('Shareer mera, aatma nahi', sm((t - Wd(7, 9) + .1) / .2), 70, bg=YEL, h=180), 1650)
    if kind == 'ask': out = place(out, pill('Yamraj se aapka 1 sawaal?', sm((t - Wd(8, 8) + .1) / .25), 64, bg=YEL, h=170), 1500)
    if kind == 'app': out = place(out, app_card(sm((t - t0) / .2)), 330)
    return finish(out, t, kind, ('verse',))
def cues():
    m = lambda b, a, z, l, fi=.6, fo=.6: dict(bed=b, start=round(a, 2), **({'end': round(z, 2)} if z else {}), fade_in=fi, fade_out=fo, level=l)
    dump('Nachiketa aur Yamraj', [q(.02, 'boom', .6), q(.1, 'fire', .5), q(ST[1] - .1, 'thud', .6), q(Wd(1, 8), 'heartbeat', .6), q(Wd(2, 0), 'sparkle', .5), q(Wd(2, 4), 'sparkle', .5), q(Wd(2, 9), 'shimmer', .5), q(Wd(3, 5), 'wind', .6), q(Wd(3, 8) - .1, 'tock', .5), q(ST[4], 'swell', .5), q(ST[5] - .1, 'ghanta', .8), q(Wd(6, 7), 'whoosh', .3), q(EN[6] - .2, 'bell', .5), q(Wd(7, 2), 'thud', .5), q(Wd(7, 6), 'shimmer', .7), q(Wd(7, 9), 'bell', .5), q(Wd(8, 8), 'pop', .5), q(EN[8] + .1, 'chimes', .5)],
        [m('om', 0, ST[3], -30, .3), m('santoor', ST[2] - .2, ST[3] + 1, -32), m('om', ST[3] + .2, ST[5], -34), m('bansuri', ST[5] - .2, None, -31, .6, 1), m('om', ST[5], None, -34, .6, 1)], ['Katha Upanishad 1.1.21-29, 1.2.18-19'])
