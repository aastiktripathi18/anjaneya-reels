SHOTS = [(0, 'hook'), (W_(0, 7) - .15, 'sab'), (ST[1] - .2, 'sheher'), (ST[2] - .15, 'kab'), (ST[3] - .15, 'agle'), (ST[4] - .2, 'cal'), (ST[5] - .3, 'shaam'), (W_(5, 8) - .15, 'khidki'), (W_(5, 11) - .5, 'dekha'), (W_(5, 16) - .15, 'saamne'), (ST[6] - .3, 'yaad'),
         (ST[7] - .3, 'guru'), (ST[8] - .15, 'jhaadu'), (W_(8, 9) - .1, 'phool'), (W_(8, 11) - .1, 'ber'), (ST[9] - .2, 'din'), (W_(9, 8) - .1, 'hanse'), (ST[10] - .1, 'koi'), (ST[11] - .15, 'aayenge'), (ST[12] - .4, 'patte'), (W_(12, 7) - .1, 'aawaaz'), (ST[13] - .3, 'ramaaye'), (ST[14] - .3, 'royi'), (W_(14, 3) - .2, 'chakhti'), (W_(14, 14) - .15, 'khaaye'), (ST[15] - .4, 'verse'), (W_(15, 10) - .2, 'rishta'),
         (ST[16] - .7, 'andar'), (W_(16, 4) - .1, 'baitha'), (ST[17] - .4, 'aagaya'), (ST[18] - .3, 'roz'), (ST[19] - .15, 'tune'), (ST[20] - .4, 'bhool'), (EN[20] + .1, 'khilaya'), (ST[21] - .3, 'ghar'), (W_(21, 8) - .1, 'mat'), (W_(21, 14) - .1, 'comment'), (EN[21] + .15, 'app')]
FADE = dict(sheher=.5, cal=.4, shaam=.6, dekha=.4, yaad=.5, guru=.8, phool=.3, ber=.3, din=.4, patte=.5, ramaaye=.5, royi=.4, verse=.6, rishta=.4, andar=.9, aagaya=.4, bhool=.4, khilaya=.4, ghar=.8)
def fphone(c, k=1): c.save(); c.translate(116, -268); c.rotate(.25); rrect(c, -15, -46, 30, 88, 8); fs(c, '#23263A', 4); c.restore(); ell(c, 124, -250, 17, 17)
def broom(c, x, y, r): c.save(); c.translate(x, y); c.rotate(r); rrect(c, -6, -190, 12, 170, 5); fs(c, '#8A5A32', 4); [(c.move_to(0, -24), c.line_to(-44 + i * 11, 60), c.set_source_rgba(*rgb('#C9A050')), c.set_line_width(7), c.stroke()) for i in range(9)]; rrect(c, -13, -36, 26, 18, 5); fs(c, '#A83A2E', 3); c.restore()
def berry(c, x, y, s=1): c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 15, 17); fs(c, '#B8402E', 3.5); ell(c, -4, -6, 4, 5); c.set_source_rgba(1, 1, 1, .7); c.fill(); c.restore()
def basket(c, x, y, s=1): c.save(); c.translate(x, y); c.scale(s, s); [berry(c, -54 + i * 27 + 8 * (i // 5), -14 - 16 * (i // 5)) if i < 5 else berry(c, -40 + (i - 5) * 27, -30) for i in range(9)]; c.move_to(-82, -10); c.curve_to(-72, 58, 72, 58, 82, -10); c.curve_to(40, 8, -40, 8, -82, -10); c.close_path(); fs(c, '#B98A40', 5); [(c.move_to(-60 + i * 24, 0), c.line_to(-46 + i * 19, 40), c.set_source_rgba(*rgb('#8A6428')), c.set_line_width(4), c.stroke()) for i in range(6)]; c.restore()
def flowers(c, t, y0=1500, y1=1740):
    for i in range(34): a, b, d = RND[i + 20]; x = a * 1200 - 60; y = lerp(y0, y1, b); r_ = 8 + 7 * d; [(ell(c, x + math.cos(j * 1.257) * r_, y + math.sin(j * 1.257) * r_ * .6, r_ * .62, r_ * .5), c.set_source_rgba(*rgb(['#F59A2A', '#F27A9A', '#FBE08A', '#FFFFFF'][i % 4])), c.fill()) for j in range(5)]; ell(c, x, y, r_ * .4, r_ * .3); c.set_source_rgba(*rgb('#8A4A1A')); c.fill()
def city(c, t): night(c, t); rrect(c, 0, 0, 1080, 1430, 0); lin(c, 0, 0, 0, 1430, [(0, '#1C2440', 1), (1, '#3A3E62', 1)]); c.fill(); rrect(c, 180, 560, 720, 620, 12); fs(c, '#11182E', 9); c.save(); c.rectangle(196, 576, 688, 588); c.clip(); lin(c, 0, 576, 0, 1164, [(0, '#0C1434', 1), (1, '#4A4A86', 1)]); c.paint(); [(c.rectangle(190 + i * 88, 1164 - h_, 78, h_), c.set_source_rgba(*rgb('#141B38')), c.fill(), [(c.rectangle(202 + i * 88 + 20 * (j % 3), 1180 - h_ + 32 * (j // 3), 10, 14), c.set_source_rgba(1, .85, .45, .9 if (i * 5 + j * 3) % 4 else .15), c.fill()) for j in range(int(h_ // 32) * 3)]) for i, h_ in enumerate((260, 390, 210, 450, 330, 240, 420, 300))]; c.restore(); c.rectangle(-300, 1430, 1700, 900); lin(c, 0, 1430, 0, 2000, [(0, '#3E3A56', 1), (1, '#1C1A2E', 1)]); c.fill(); glow(c, 540, 1150, 600, '#7A9AFF', .18)
def eat2(c, t, x1, x2, spread=1):
    table(c, 40, 1040, 1490); sthali(c, x1, 1474, .95); sthali(c, x2, 1474, .95, spread)
def scene(kind, t, k, t0):
    s, c = new(); z = 1 + .03 * sm(k)
    if kind == 'hook': cam(c, 540, 1200, 1.12 * z); home(c, t); u = sm((t - .2) / 1.1); put(c, 330, woman, t, bl(ex(look=(.7, .7), blush=.5), t), dict(armL=-.3, armR=-.9 + .3 * u, shake=1), 'dadi', s=1.1); table(c, 40, 1040, 1490); sthali(c, 300, 1474, .95); sthali(c, lerp(560, 780, u), 1474 - 40 * math.sin(u * math.pi), .95, 0)
    elif kind in ('sab', 'kab', 'aagaya', 'tune'):
        cam(c, 540, 1155, dict(sab=1.7, kab=1.7, aagaya=1.9, tune=2.0)[kind] * z); home(c, t); e = dict(sab=ex(look=(.6, -.5), brow=-.5, mouth='smile'), kab=speak('M', t, look=(.4, -.3), brow=-.8), aagaya=speak('M', t, eyes='open', blush=.7, tears=.5 if t > W_(17, 1) else 0), tune=speak('M', t, brow=-.7, blush=.6, tears=.5, base='smile'))[kind]
        put(c, 540, woman, t, bl(e, t), dict(armL=-.4, armR=.4, shake=1, clasp=kind != 'kab') if kind != 'kab' else dict(armR=-.6, shake=1), 'dadi', s=1.15)
        if kind == 'kab': put(c, 540, lambda c_: (feed(c_, 0, WO['dadi']['bl'], WO['dadi']['skin']) if False else None, fphone(c_), fs(c_, WO['dadi']['skin'], 4)), s=1.15)
    elif kind in ('sheher', 'agle'):
        cam(c, 540, 1165, (1.35 if kind == 'sheher' else 1.75) * z); city(c, t); put(c, 540, son, t, bl(speak('S', t, look=(-.5, .6) if kind == 'sheher' else (.5, .3), brow=0, mouth='flat', base='smile'), t), dict(armR=-.6), s=1.15); put(c, 540, lambda c_: (fphone(c_), fs(c_, SON['skin'], 4)), s=1.15)
    elif kind == 'cal':
        cam(c, 540, 1100, 1.0); home(c, t); c.rectangle(-100, -100, 1300, 2200); c.set_source_rgba(.1, .04, .1, .55); c.fill(); n = min(35, int(clamp((t - t0) / 2.3) * 36)); fl = (clamp((t - t0) / 2.3) * 36) % 1 if n < 35 else 1; rrect(c, 250, 660, 580, 700, 20); fs(c, '#FBF6EA', 8); c.rectangle(250, 700, 580, 170); c.set_source_rgba(*rgb('#C8323E')); c.fill(); txt(c, str(2023 + (n // 12)), 540, 815, 96, '#FFFFFF'); txt(c, ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'][n % 12], 540, 1160, 190, '#3A2218')
        if fl < 1: c.save(); c.translate(540, 880); c.scale(1, 1 - fl * 1.6 if fl < .6 else .04); rrect(c, -286, 0, 572, 470, 10); c.set_source_rgba(1, 1, 1, .85 * (1 - fl)); c.fill(); c.restore()
        for i in range(8): c.move_to(310 + i * 66, 640); c.line_to(310 + i * 66, 690); c.set_source_rgba(*rgb('#3A2218')); c.set_line_width(10); c.stroke()
    elif kind == 'shaam': cam(c, 540, 1160, 1.02 * z); frontdoor(c, t, 0); u = sm(k * 1.15); x = lerp(980, 640, u); put(c, x, son, t, ex(look=(-.7, -.2)), dict(armR=-.25), s=1.05, y=1680 - abs(math.sin(t * 6)) * 9 * (1 - u)); rrect(c, x + 40, 1560, 120, 96, 14); fs(c, '#8A5A32', 5); c.move_to(x + 74, 1560); c.curve_to(x + 74, 1526, x + 126, 1526, x + 126, 1560); c.set_source_rgba(*rgb(INK)); c.set_line_width(9); c.stroke()
    elif kind == 'khidki':
        c.rectangle(0, 0, W, H); lin(c, 0, 0, 0, H, [(0, '#5A3440', 1), (1, '#2A1A2C', 1)]); c.fill(); glow(c, 540, 1100, 800, '#FFC86A', .75); cam(c, 540, 1130, 1.6 * z); put(c, 540, son, t, bl(ex(look=(0, .1), mouth='smile', eyes='open'), t), s=1.15); c.identity_matrix(); c.set_source_rgba(*rgb('#6E3F28'))
        for x, y, w_, h_ in ((40, 480, 1000, 44), (40, 1560, 1000, 60), (40, 480, 44, 1130), (996, 480, 44, 1130)): rrect(c, x, y, w_, h_, 8); fs(c, '#6E3F28', 7)
    elif kind in ('dekha', 'saamne'):
        cam(c, 540, 1230, (1.12 if kind == 'dekha' else 1.16) * z); home(c, t); u = sm((t - W_(5, 12)) / .9)
        put(c, 300, woman, t, bl(ex(look=(.8, .4), blush=.4, mouth='smile', brow=-.4), t), dict(armL=-.3, armR=-.8 + .2 * u, shake=1), 'dadi', s=1.1); table(c, 40, 1040, 1490); sthali(c, 280, 1474, .95); sthali(c, lerp(520, 780, u) if kind == 'dekha' else 780, 1474, .95, 0)
        if kind == 'dekha': c.identity_matrix(); [(rrect(c, x, y, w_, h_, 8), fs(c, '#4A2A1E', 7)) for x, y, w_, h_ in ((-10, 440, 1100, 40), (-10, 1720, 1100, 60), (-10, 440, 50, 1330), (1040, 440, 50, 1330), (522, 460, 26, 1290))]
    elif kind in ('yaad', 'roz', 'bhool'): cam(c, 540, 1160, dict(yaad=1.9, roz=1.8, bhool=2.0)[kind] * z); (frontdoor(c, t, 0) if kind == 'yaad' else home(c, t)); put(c, 540, son, t, bl(ex(brow=-1, mouth='sad', tears=.9, look=(-.2, -.3)) if kind != 'roz' else speak('S', t, brow=-.9, tears=.6, base='flat', look=(-.4, .1)), t), s=1.15)
    elif kind == 'guru': cam(c, 540, 1190, 1.15 * z); forest(c, t); put(c, 350, rishi, t, ex(eyes='half', mouth='talk', talk=.5 + .5 * math.sin(t * 9), look=(.6, .1)), dict(armR=-1.3), s=1.1); put(c, 740, woman, t, bl(ex(eyes='open', look=(-.7, -.1), blush=.6), t), dict(armL=-.4, armR=.4, clasp=1), 'shabY', s=1.05)
    elif kind in ('jhaadu', 'phool', 'ber', 'din'):
        cam(c, 540, 1210, 1.2 * z); forest(c, t); u = sm((t - W_(9, 4)) / 1.0) if kind == 'din' else 0
        if kind in ('phool', 'din'): flowers(c, t)
        P_ = dict(jhaadu=dict(armL=-.4, armR=.5), phool=dict(armR=-1.1 + .3 * math.sin(t * 5), armL=-.3), ber=dict(armL=-.45, armR=.45), din=dict(armL=-.4, armR=.4, clasp=1))[kind]; E_ = ex(look=(.3, .7), blush=.6) if kind != 'din' else ex(look=(.7, -.2), brow=-.3, blush=.5)
        c.push_group(); put(c, 540, woman, t, bl(E_, t), P_, 'shabY', s=1.15); c.pop_group_to_source(); c.paint_with_alpha(1 - u)
        if u > 0: c.push_group(); put(c, 540, woman, t, bl(dict(E_, brow=-.6), t), dict(P_, shake=1), 'shab', s=1.15); c.pop_group_to_source(); c.paint_with_alpha(u)
        if kind == 'jhaadu': broom(c, 560 + 60 * math.sin(t * 5), 1570, .25 * math.sin(t * 5)); [(ell(c, 540 + 220 * math.sin(t * 5) + 90 * a, 1610 - 60 * b, 16 * d + 6, 10 * d + 4), c.set_source_rgba(*rgb('#D9A24A', .5)), c.fill()) for a, b, d in RND[:14]]
        if kind == 'ber': basket(c, 540, 1420, 1.1); [(ell(c, 540 + sd * 92, 1424, 19, 19), fs(c, WO['shabY']['skin'], 4)) for sd in (-1, 1)]
    elif kind in ('hanse', 'koi'):
        cam(c, 540, 1180, (1.2 if kind == 'hanse' else 1.6) * z); forest(c, t); g_ = ex(eyes='happy', mouth='grin', blush=.3)
        if kind == 'hanse': put(c, 780, hero, t, g_, dict(armL=1.3), '#4C7FC0', '#2F5A94', s=1.05); put(c, 960, hero, t + 1, g_, None, '#5AA05A', '#3A763C', False, s=1.0); put(c, 280, woman, t, bl(ex(look=(.7, .5), brow=-.8, mouth='flat'), t), dict(armL=-.4, armR=.4, clasp=1, shake=1), 'shab', s=1.05)
        else: put(c, 540, hero, t, speak('L', t, brow=.4, eyes='open', base='grin', look=(-.5, .2)), dict(armL=1.3, armR=-1.0), '#4C7FC0', '#2F5A94', s=1.15)
    elif kind in ('aayenge', 'aawaaz', 'royi'): cam(c, 540, 1155, dict(aayenge=1.85, aawaaz=1.75, royi=1.95)[kind] * z); forest(c, t); put(c, 540, woman, t, bl(dict(aayenge=speak('B', t, brow=.2, blush=.6), aawaaz=ex(eyes='wide', mouth='o', look=(.8, -.1), brow=-.8), royi=ex(eyes='closed' if k > .5 else 'open', brow=-1, mouth='smile', tears=1, blush=.8, look=(.3, -.5)))[kind], t), dict(armL=-.4, armR=.4, clasp=1, shake=1), 'shab', s=1.15)
    elif kind == 'patte':
        c.rectangle(0, 0, W, H); lin(c, 0, 0, 0, H, [(0, '#8FBF6A', 1), (.55, '#6E8E4A', 1), (1, '#4A5E34', 1)]); c.fill(); glow(c, 700, 500, 900, '#FFF0B0', .6)
        for i in range(90): a, b, d = RND[(i * 3) % 190]; ell(c, a * 1200 - 60, 1120 + b * 760, 26 + 20 * d, 11 + 8 * d, d * 6); fs(c, ['#D98A2E', '#C8562E', '#E8B84A', '#8FA03A'][i % 4], 3)
        for ph in (0, math.pi):
            x = 540 + 190 * math.sin(t * 3.2 + ph); y = 1390 - 80 * max(0, math.cos(t * 3.2 + ph)); c.save(); c.translate(x, y); c.scale(2.1, 2.1); rrect(c, -34, -500, 60, 480, 24); fs(c, '#5B93D6', 4); c.rectangle(-80, -520, 150, 330); fs(c, '#F08A2E', 4); rrect(c, -38, -70, 68, 14, 6); fs(c, '#F2C23C', 3); spath(c, [(-36, -4), (-38, -44), (20, -46), (70, -22), (84, -4)]); fs(c, '#5B93D6', 4); [(ell(c, 82 - i * 10, -10 - i * 2, 7, 6), fs(c, '#6FA4E2', 2.5)) for i in range(3)]; c.restore()
    elif kind == 'ramaaye': cam(c, 540, 1150, 1.7 * z); forest(c, t); put(c, 540, ram, t, bl(speak('R', t, brow=-.8, blush=.6, tears=.3), t), dict(glow=1), s=1.15)
    elif kind in ('chakhti', 'khaaye'):
        cam(c, 540, 1210, (1.12 if kind == 'chakhti' else 1.25) * z); forest(c, t); flowers(c, t, 1560, 1760); cyc = ((t - t0) / 1.55) % 1 if kind == 'chakhti' else 1; f1 = sm(cyc / .25) * (1 - sm((cyc - .45) / .2)); gv = sm((cyc - .55) / .4) if kind == 'chakhti' else 0
        put(c, 310, woman, t, bl(ex(eyes='closed' if f1 > .7 else 'open', look=(.8, 0), brow=-.6, tears=.8, blush=.8), t), dict(armL=-.3, armR=-.6, shake=1), 'shab', s=1.08); put(c, 310, lambda c_: feed(c_, f1, WO['shab']['bl'], WO['shab']['skin']), s=1.08)
        e2 = ((t - t0) * .75) % 1; f2 = sm(e2 / .35) * (1 - sm((e2 - .6) / .3)) if kind == 'khaaye' else 0
        put(c, 780, ram, t, bl(ex(eyes='happy' if f2 > .8 else 'open', look=(-.8, .1), blush=.7, mouth='grin' if f2 > .8 else 'smile'), t), dict(armL=.7 if kind == 'chakhti' else .2, armR=-.6 if kind == 'khaaye' else -.25, glow=1), s=1.1)
        if kind == 'khaaye': put(c, 780, lambda c_: feed(c_, f2, '#5B93D6', '#5B93D6'), s=1.1); berry(c, 780 + 1.1 * (lerp(66, 44, f2) - 12), 1560 + 1.1 * (lerp(-92, -226, f2) - 14))
        else: berry(c, lerp(310 + 1.08 * (lerp(66, 44, f1) - 8), 690, gv), lerp(1560 + 1.08 * (lerp(-92, -226, f1) - 14), 1420, gv) - 60 * math.sin(gv * math.pi), 1.15)
        table(c, 200, 880, 1500); basket(c, 540, 1476, 1.0)
    elif kind in ('verse', 'rishta'):
        void(c, t, 1); glow(c, 540, 1250, 680, '#FFE08A', .5); g_ = sm((t - W_(15, 18)) / .6) if kind == 'rishta' else 0
        if g_ > 0: [heart(c, 540 + math.cos(i * math.pi / 5 + t * .3) * 440 * g_, 1080 + math.sin(i * math.pi / 5 + t * .3) * 460 * g_, .8, .9 * g_) for i in range(10)]
        put(c, 540, ram, t, bl(speak('R', t, eyes='half' if kind == 'verse' else 'open', brow=-.3, blush=.5), t), None, s=1.25 if kind == 'verse' else 1.7, y=1720 if kind == 'verse' else 1840)
    elif kind in ('andar', 'baitha', 'khilaya'):
        cam(c, 540, 1230, (1.12 if kind != 'khilaya' else 1.2) * z); home(c, t); sx = lerp(1150, 760, sm(k * 1.2)) if kind == 'andar' else 760; f_ = sm((t - t0 - .2) / .7) if kind == 'khilaya' else 0
        put(c, sx, son, t, bl(ex(look=(-.8, .3), brow=-.8, tears=.8, mouth='o' if f_ > .5 else 'smile', eyes='closed' if f_ > .9 else 'open'), t), dict(armL=.2), s=1.15); put(c, 310, woman, t, bl(ex(eyes='wide' if kind == 'andar' and k > .4 else 'open', look=(.8, 0), blush=.6, tears=.6 if kind != 'andar' else 0, mouth='o' if kind == 'andar' and k > .4 else 'smile', brow=-.5), t), dict(armL=-.3, armR=-1.5 if f_ else -.6, shake=1), 'dadi', s=1.1)
        if f_: hx = lerp(450, 672, f_); hy = lerp(1400, 1300, f_); c.move_to(385, 1345); c.line_to(hx, hy); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*rgb(INK)); c.set_line_width(40); c.stroke(); c.move_to(385, 1345); c.line_to(hx, hy); c.set_source_rgba(*rgb(WO['dadi']['bl'])); c.set_line_width(29); c.stroke(); ell(c, hx + 16, hy - 6, 20, 14); fs(c, '#F0D29C', 3.5); ell(c, hx, hy, 19, 19); fs(c, WO['dadi']['skin'], 4)
        eat2(c, t, 280, 780, 0 if kind != 'khilaya' else 1)
    else:
        cam(c, 540, 1080, 1.04); frontdoor(c, t, 0); c.save(); c.rectangle(784, 974, 152, 172); c.rectangle(144, 974, 152, 172); c.clip(); put(c, 220, woman, t, ex(eyes='happy', blush=.6), None, 'dadi', s=.42, y=1240); put(c, 860, son, t, ex(eyes='happy', blush=.6), s=.44, y=1245); c.restore(); [(c.rectangle(x + 86, 974, 8, 172), c.set_source_rgba(*rgb('#6E3F28')), c.fill()) for x in (130, 770)]; [diya(c, x, 1510, t, .8) for x in (330, 440, 640, 750)]; glow(c, 540, 1200, 600, '#FFC86A', .3)
    return arr(s)
def frame(t):
    out, kind, k, t0 = base_frame(t)
    if kind in ('hook', 'sab'): out = place(out, pill('Ye khaali thaali kiske liye?', 1, 62, bg=YEL, h=160), 330)
    if kind == 'cal': out = place(out, pill('3 saal', sm((t - W_(4, 3) + .1) / .2), 100, bg=YEL, h=200), 1500)
    if kind == 'guru': out = place(out, pill('Shabari ki kahani', sm((t - t0 - .5) / .25), 58), 330)
    if kind == 'verse': out = place(out, verse(t, 15, [['कह', 'रघुपति', 'सुनु'], ['भामिनि', 'बाता'], ['मानउँ', 'एक', 'भगति'], ['कर', 'नाता']], 'Ramcharitmanas, Aranyakand', '', 999), 180)
    if kind == 'mat': out = place(out, pill('"Agla mahina" mat kahiye', sm((t - t0) / .25), 66, bg=YEL, h=170), 340)
    if kind == 'comment': out = place(out, pill('Aap kisse milne jayenge?', sm((t - t0) / .25), 66, bg=YEL, h=170), 340)
    if kind == 'app': out = place(out, app_card(sm((t - t0) / .2)), 330)
    return lastf(out, t, kind)
def cues():
    dump('Dadi ki khaali thaali', [q(1.2, 'tock', .35), q(ST[2] - .3, 'ping', .35), *[q(ST[4] + i * .3, 'swipe', .22) for i in range(7)], q(W_(5, 16) - .1, 'heartbeat', .4), q(ST[7] - .4, 'chimes', .4), *[q(W_(8, 5) + i * .63, 'swipe', .25) for i in range(3)], q(W_(9, 4), 'wind', .35), *[q(ST[12] - .2 + i * .95, 'tock', .35) for i in range(3)], q(ST[13] - .3, 'shimmer', .6), q(ST[15] - .4, 'ghanta', .5), q(W_(15, 18), 'shimmer', .5), q(ST[17] - .3, 'shimmer', .35), q(EN[20] + .2, 'shimmer', .5), q(W_(21, 14), 'pop', .4), q(EN[21] + .2, 'chimes', .4)],
        [bed_('dadi', 0, None, -30, .2, 1.5), bed_('om', ST[15] - .4, ST[16] - .7, -33), bed_('bansuri', ST[12] - .4, ST[14] + 3, -33, .8, 1.5), bed_('bansuri', ST[15] - .4, ST[16] - .7, -32, .8, 1.2)], ['Ramcharitmanas, Aranyakand 35', 'Shabari ber: lok katha'])
