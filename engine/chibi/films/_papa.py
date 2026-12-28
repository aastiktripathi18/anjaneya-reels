SHOTS = [(0, 'hook'), (W_(0, 8) - .15, 'sehat'), (ST[1] - .2, 'maana'), (W_(1, 10) - .1, 'fees'), (ST[2] - .15, 'chinta'), (ST[3] - .2, 'chale'), (W_(3, 7) - .15, 'joote'), (W_(3, 10) - .1, 'chup'), (ST[4] - .3, 'almari'), (W_(4, 6) - .1, 'raseed'), (W_(4, 10) - .1, 'date'), (W_(4, 17) - .1, 'samjha'), (ST[5] - .15, 'yaad'),
         (ST[6] - .3, 'bhookh'), (W_(6, 9) - .1, 'dost'), (ST[7] - .2, 'potli'), (ST[8] - .1, 'dauda'), (W_(9, 4) - .1, 'gale'), (W_(9, 6) - .1, 'dhoye'), (ST[10] - .2, 'sharm'), (W_(10, 10) - .15, 'khaali'), (ST[11] - .2, 'pahunche'), (W_(11, 3) - .1, 'mahalx'), (ST[12] - .2, 'bataya'), (ST[13] - .4, 'verse'), (W_(13, 3) - .15, 'ginata'),
         (ST[14] - .5, 'paas'), (ST[15] - .15, 'poocha'), (ST[16] - .3, 'arey'), (ST[17] - .5, 'naya'), (ST[18] - .15, 'kiska'), (ST[19] - .15, 'pata'), (EN[19] + .15, 'hug'), (ST[20] - .3, 'sawari'), (W_(20, 8) - .1, 'gale2'), (W_(20, 15) - .1, 'comment'), (EN[20] + .15, 'app')]
FADE = dict(chinta=.3, chale=.5, almari=.7, bhookh=.8, potli=.5, sharm=.4, pahunche=.5, bataya=.4, verse=.6, paas=.9, naya=.7, hug=.4, sawari=.7)
def potli(c, x, y, s=1): c.save(); c.translate(x, y); c.scale(s, s); spath(c, [(-40, 0), (-44, -36), (-12, -58), (12, -58), (44, -36), (40, 0), (0, 10)]); fs(c, '#D8B06A', 5); [(c.move_to(0, -56), c.curve_to(sd * 10, -84, sd * 34, -84, sd * 26, -62), c.close_path(), fs(c, '#D8B06A', 4)) for sd in (-1, 1)]; rrect(c, -14, -64, 28, 11, 5); fs(c, '#B4823E', 3); c.restore()
def gold(c, t, k):
    c.push_group(); glow(c, 600, 1050, 760, '#FFD86A', .7); c.rectangle(220, 960, 780, 520); fs(c, '#F0C24A', 7)
    for x, w_, h_ in ((610, 170, 300), (330, 110, 210), (890, 110, 210)):
        c.move_to(x - w_, 962); c.curve_to(x - w_ * 1.1, 962 - h_ * .7, x - w_ * .3, 962 - h_ * .8, x, 962 - h_); c.curve_to(x + w_ * .3, 962 - h_ * .8, x + w_ * 1.1, 962 - h_ * .7, x + w_, 962); c.close_path(); fs(c, '#FBDD7C', 7); c.move_to(x, 962 - h_); c.line_to(x, 890 - h_); c.set_source_rgba(*rgb(INK)); c.set_line_width(7); c.stroke(); c.move_to(x, 890 - h_); c.line_to(x + 64, 908 - h_); c.line_to(x, 928 - h_); c.close_path(); fs(c, '#F07A2A', 4)
    for i in range(5): x = 300 + i * 155; rrect(c, x - 40, 1040, 80, 130, 40); fs(c, '#FFF3C8', 5)
    rrect(c, 520, 1220, 180, 262, 80); fs(c, '#8A3A2A', 7); [(rrect(c, 250 + i * 104, 1200, 26, 280, 6), fs(c, '#E0A82E', 4)) for i in (0, 1, 5, 6)]
    c.pop_group_to_source(); c.paint_with_alpha(k); [star(c, 200 + 760 * a, 560 + 420 * b, 10 + 12 * d * abs(math.sin(t * 2 + i)), t, '#FFF0A8') for i, (a, b, d) in enumerate(RND[40:52]) if k > .6]
def scene(kind, t, k, t0):
    s, c = new(); z = 1 + .03 * sm(k)
    if kind == 'hook': cam(c, 560, 1180, 1.12 * z); street(c, t); put(c, 330, papa, t, ex(brow=-.7, look=(.7, .5), mouth='smile'), dict(armR=-1.1), s=1.15, y=1640); scooter(c, 740, 1690, 1.15)
    elif kind in ('sehat', 'chinta', 'arey', 'chup', 'kiska'):
        cam(c, 540, dict(sehat=1165, chinta=1185, arey=1150, chup=1165, kiska=1160)[kind], dict(sehat=1.75, chinta=1.3, arey=2.0, chup=1.75, kiska=1.7)[kind] * z)
        (street(c, t, t * 60) if kind == 'chup' else frontdoor(c, t) if kind == 'kiska' else home(c, t))
        if kind == 'chinta': put(c, 730, yson, t, bl(ex(look=(-.7, -.2), brow=-.6, mouth='flat'), t), s=1.0); put(c, 360, papa, t, speak('P', t, look=(.6, .1), blush=.5), dict(armR=-1.25), s=1.15)
        else:
            e = dict(sehat=ex(eyes='happy', mouth='grin', blush=.6), arey=speak('P', t, eyes='happy' if t > W_(16, 1) else 'open', blush=.7, tears=.55, brow=-.5), chup=ex(eyes='half', mouth='smile', sweat=.9, brow=-.4), kiska=speak('P', t, eyes='wide', base='o', brow=-.6, look=(.6, .5)))[kind]
            put(c, 540, papa, t, bl(e, t), dict(armR=-1.9 if kind == 'sehat' else -1.4 if kind == 'kiska' else -.25), s=1.15)
    elif kind in ('maana', 'fees'): cam(c, 540, 1175, (1.55 if kind == 'maana' else 1.7) * z); home(c, t); put(c, 540, yson, t, bl(ex(mouth='smile') if kind == 'maana' else ex(brow=-.9, mouth='sad', look=(.1, .9)), t), dict(armL=-.3, armR=.3) if kind == 'fees' else None, s=1.15)
    elif kind == 'chale': cam(c, 540, 1200, 1.2 * z); street(c, t, (t - t0) * 260); b_ = abs(math.sin(t * 5)); put(c, 540, papa, t, bl(ex(look=(.7, 0), sweat=.7), t), dict(armL=.5 * math.sin(t * 5), armR=.5 * math.sin(t * 5)), s=1.15, y=1640 - b_ * 14, rot=.03)
    elif kind == 'joote':
        street(c, t, (t - t0) * 260); c.rectangle(0, 0, W, H); lin(c, 0, 0, 0, H, [(0, '#C8B08C', 1), (.62, '#A8906C', 1), (.63, '#6E6A74', 1), (1, '#46424E', 1)]); c.fill()
        for i, ph in ((0, 0), (1, math.pi)):
            x = 540 + 210 * math.sin(t * 4.5 + ph); y = 1290 - 70 * max(0, math.cos(t * 4.5 + ph)); c.save(); c.translate(x, y); c.scale(2.0, 2.0); rrect(c, -44, -420, 76, 400, 20); fs(c, PAPA['pant'], 4); ell(c, 34, 6, 104, 10); c.set_source_rgba(0, 0, 0, .25); c.fill()
            spath(c, [(-54, -6), (-58, -58), (-10, -66), (40, -50), (110, -34), (128, -6)]); fs(c, '#6E4A34', 4); c.rectangle(-58, -10, 188, 14); fs(c, '#2E2220', 3.5); ell(c, 96, -24, 22, 13, .2); fs(c, '#D9A074', 3); [(c.move_to(88 + d_, -28), c.line_to(92 + d_, -18), c.set_source_rgba(*rgb('#A87048')), c.set_line_width(2), c.stroke()) for d_ in (0, 9)]
            for d_ in (0, 14, 28): c.move_to(-4 + d_, -60 + d_ * .4); c.line_to(6 + d_, -46 + d_ * .4); c.set_source_rgba(*rgb('#E8DCC0')); c.set_line_width(3.5); c.stroke()
            for a_, b_ in ((-40, -40), (10, -26), (56, -30)): c.move_to(a_, b_); c.line_to(a_ + 16, b_ + 7); c.set_source_rgba(*rgb('#4A2E20')); c.set_line_width(3); c.stroke()
            c.restore()
    elif kind in ('almari', 'raseed', 'date'):
        cam(c, 540, 1200, 1.3 * z); home(c, t); rrect(c, 600, 760, 420, 720, 10); fs(c, '#7A4A2E', 7); c.rectangle(626, 786, 368, 668); c.set_source_rgba(*rgb('#3A2016')); c.fill()
        for y in (980, 1180): c.rectangle(626, y, 368, 16); c.set_source_rgba(*rgb('#8A5A3A')); c.fill()
        for i in range(9): rrect(c, 640 + (i % 5) * 68, (1140 if i > 4 else 940) - 60, 56, 100, 6); fs(c, ['#C8563A', '#4C7FC0', '#D9A03A', '#5AA05A', '#8E5AB0'][i % 5], 4)
        put(c, 380, son, t, bl(ex(look=(.7, .3 if kind == 'almari' else .8), brow=-.2, mouth='flat'), t), dict(armR=-1.5), s=1.15)
    elif kind in ('samjha', 'yaad', 'poocha', 'pata'):
        cam(c, 540, 1160, dict(samjha=1.9, yaad=2.0, poocha=1.9, pata=1.75)[kind] * z); (frontdoor(c, t) if kind == 'pata' else home(c, t)); e = dict(samjha=ex(eyes='wide', mouth='o', brow=-1, tears=.6), yaad=ex(brow=-.9, mouth='sad', tears=.9, look=(-.2, -.4)), poocha=speak('S', t, brow=-1, base='sad', tears=.9), pata=speak('S', t, look=(-.8, -.6) if t < W_(19, 3) else (.7, 0), blush=.8, tears=.3))[kind]; put(c, 540, son, t, bl(e, t), dict(armL=1.0 if kind == 'pata' else .2, armR=-1.0 if kind == 'pata' else -.2), s=1.15)
    elif kind == 'bhookh': cam(c, 540, 1200, 1.4 * z); hut(c, t); put(c, 540, sudama, t, bl(ex(look=(-.3, .9), brow=-.9, mouth='sad'), t), dict(armL=-.3, armR=.3), s=1.12); table(c, 300, 780, 1490); c.move_to(400, 1430); c.curve_to(400, 1512, 560, 1512, 560, 1430); c.close_path(); fs(c, '#6A5A52', 5); ell(c, 480, 1430, 80, 20); fs(c, '#2A201C', 5)
    elif kind == 'dost': cam(c, 540, 1130, 1.2 * z); palace(c, t); put(c, 540, krishna, t, bl(ex(), t), dict(glow=1), s=1.3)
    elif kind in ('potli', 'khaali'):
        cam(c, 540, 1180, 1.15 * z); night(c, t); u = k if kind == 'potli' else 1 - k; put(c, lerp(250, 800, u), sudama, t, bl(ex(look=(.7, 0)) if kind == 'potli' else ex(look=(-.6, .6), brow=-.8, mouth='sad', tears=.6), t), dict(armL=.2, armR=-.2 if kind == 'khaali' else .35), s=1.1, y=1640 - abs(math.sin(t * 5)) * 9)
        if kind == 'potli': potli(c, lerp(250, 800, u) + 34, 1530 - abs(math.sin(t * 5)) * 9, 1.0)
    elif kind == 'dauda': cam(c, 540, 1150, 1.08 * z); palace(c, t); u = sm(k * 1.05); put(c, 230, sudama, t, ex(eyes='wide', mouth='o', look=(.8, 0), tears=.5), dict(armL=-.3, armR=.3), s=1.0); put(c, lerp(930, 520, u), krishna, t, speak('K', t, eyes='open', base='open', look=(-.8, .1), blush=.8), dict(armL=1.5, armR=-1.5, glow=.8), s=lerp(1.0, 1.15, u), y=1590 - abs(math.sin(t * 9)) * 34, rot=-.07); c.set_source_rgba(1, 1, 1, .4); c.set_line_width(7); [(c.move_to(lerp(1010, 640, u) + 40 * i, 1330 + i * 70), c.line_to(lerp(1010, 640, u) + 150 + 40 * i, 1330 + i * 70), c.stroke()) for i in range(3)]
    elif kind == 'gale': cam(c, 540, 1180, 1.6 * z); palace(c, t); hugp(c, t, sm((t - t0) / .4), krishna, sudama, sl=K['skin'], sk=K['skin'], sa=1.15)
    elif kind == 'dhoye':
        cam(c, 540, 1240, 1.25 * z); palace(c, t); rrect(c, 250, 1180, 330, 330, 20); fs(c, '#C9922A', 7); rrect(c, 230, 1010, 370, 200, 40); fs(c, '#8E2A4A', 7); put(c, 415, sudama, t, ex(eyes='closed' if k > .4 else 'open', look=(.7, .7), mouth='smile', brow=-1, tears=1), dict(armL=.2, armR=-.2, shadow=0), s=.95, y=1500)
        put(c, 780, krishna, t, bl(ex(look=(-.8, .7), blush=.7, tears=.6, tilt=-.08), t), dict(armL=.95 + .1 * math.sin(t * 4), glow=.6), s=1.0, y=1690); ell(c, 480, 1610, 170, 44); fs(c, '#F2C23C', 6); ell(c, 480, 1602, 146, 32); fs(c, '#8FD6F0', 4); [(ell(c, 480 + 100 * (a - .5) * 2, 1600 - 60 * ((t * 1.3 + b) % 1), 6, 8), c.set_source_rgba(*rgb('#CFF2FF', .9)), c.fill()) for a, b, d in RND[:12]]
    elif kind == 'sharm': cam(c, 540, 1190, 1.6 * z); palace(c, t); put(c, 540, sudama, t, bl(ex(look=(-.5, .8), brow=-1, mouth='sad', sweat=.8, blush=.9), t), dict(armL=-.4, armR=.4), s=1.15); potli(c, 540, 1440, 1.1)
    elif kind in ('pahunche', 'mahalx'):
        cam(c, 540, 1130, 1.0 * z); night(c, t); u = sm((t - W_(11, 5)) / .9)
        if u < 1: hutx(c, t)
        if u > 0: gold(c, t, u)
        put(c, 190, sudama, t, ex(eyes='wide', mouth='o', look=(.8, -.7), brow=-.6) if u > .1 else ex(look=(.7, .3), brow=-.6, mouth='flat'), dict(armR=-1.2 if u > .2 else -.25), s=.9, y=1700)
    elif kind == 'bataya': cam(c, 540, 1165, 1.9 * z); night(c, t); glow(c, 860, 1000, 700, '#FFD86A', .6); put(c, 540, sudama, t, speak('U', t, look=(.2, -.6), brow=-1, tears=1, base='smile'), dict(armL=-.4, armR=.4), s=1.15)
    elif kind in ('verse', 'ginata'): void(c, t, 1); glow(c, 540, 1250, 680, '#FFE08A', .5); put(c, 540, krishna, t, bl(speak('K', t, eyes='half' if kind == 'verse' else 'open', brow=-.3), t), None, s=1.3 if kind == 'verse' else 1.75, y=1720 if kind == 'verse' else 1840)
    elif kind == 'paas': cam(c, 540, 1190, 1.3 * z); home(c, t); put(c, 350, papa, t, bl(ex(look=(.7, 0)), t), dict(armL=-.3, armR=.3), s=1.1); put(c, lerp(1000, 740, sm(k * 1.3)), son, t, ex(look=(-.8, .1), brow=-.8, mouth='flat', tears=.6), dict(armL=.7), s=1.15); x = lerp(1000, 740, sm(k * 1.3)) - 140; rrect(c, x - 34, 1340, 62, 80, 4); fs(c, '#FFFCF0', 4); [(c.rectangle(x - 24, 1356 + i * 16, 42, 5), c.set_source_rgba(*rgb('#A8988A')), c.fill()) for i in range(4)]
    elif kind == 'naya': cam(c, 540, 1230, 1.08 * z); frontdoor(c, t); scooter(c, 540, 1660, 1.45, '#D8323E', '#9E1E2C', 1, t, 1); [star(c, 180 + 720 * a, 1180 + 380 * b, 8 + 12 * d * abs(math.sin(t * 2.5 + i)), t, '#FFF0A8') for i, (a, b, d) in enumerate(RND[60:69])]
    elif kind == 'hug': cam(c, 540, 1180, 1.6 * z); frontdoor(c, t); hugp(c, t, sm((t - t0) / .4), son, papa, sl=SON['shirt'], sk=SON['skin'], sa=1.2, sb=1.0)
    elif kind in ('sawari', 'gale2', 'comment', 'app'):
        cam(c, 540, 1160, 1.08); street(c, t, t * 420, 1); b_ = 5 * math.sin(t * 11)
        put(c, 400, son, t, ex(eyes='happy', mouth='grin', blush=.7, tilt=.05), dict(armR=-1.2, armL=.3, shadow=0), s=.92, y=1560 + b_); put(c, 580, papa, t, ex(eyes='happy' if int(t * .5) % 2 else 'open', mouth='grin', blush=.7, look=(.6, 0)), dict(armR=-1.15, armL=-.9, shadow=0), s=.95, y=1585 + b_); scooter(c, 560, 1690 + b_, 1.35, '#D8323E', '#9E1E2C', 1, t, 0, t * 9)
        c.set_source_rgba(1, 1, 1, .5); c.set_line_width(6); [(c.move_to(((b * 1500 - t * 900) % 1500) - 200, 1240 + 420 * a), c.rel_line_to(120, 0), c.stroke()) for a, b, d in RND[:8]]
    return arr(s)
def frame(t):
    out, kind, k, t0 = base_frame(t)
    if kind in ('hook', 'sehat'): out = place(out, pill('Papa ne mujhse kya chhupaya?', 1, 60, bg=YEL, h=160), 330)
    if kind == 'fees': out = at(out, slip((('COLLEGE', 52), ('-', 0), ('Fees jama karein', 42), ('*Aakhri din: 12 July', 40)), sm((t - t0) / .25), w=520, h=430), 540, 1500)
    if kind == 'chale': out = place(out, pill('Roz 4 km', sm((t - W_(3, 2) + .1) / .2), 84, bg=YEL, h=180), 330)
    if kind == 'raseed': out = at(out, slip((('RASEED', 58), ('-', 0), ('Purana scooter becha', 44), ('*12 July', 58)), sm((t - t0) / .2), h=400), 540, 1430)
    if kind == 'date': a = sm((t - t0) / .3); out = at(at(out, slip((('RASEED', 50), ('-', 0), ('Scooter becha', 44), ('*12 July', 58)), 1, hl=1, w=500, h=400), 275, 1430), slip((('COLLEGE', 50), ('-', 0), ('Fees bhari', 44), ('*12 July', 58)), a, hl=1, w=500, h=400), 805, 1430)
    if kind == 'dost': out = place(out, pill('Dwarka ke raja, Krishna', sm((t - W_(6, 14)) / .25), 58), 330)
    if kind == 'bhookh': out = place(out, pill('Sudama ka ghar', sm((t - t0 - .4) / .25), 58), 330)
    if kind == 'verse': out = place(out, verse(t, 13, [['दातव्यमिति', 'यद्दानं'], ['दीयतेऽनुपकारिणे']], 'Bhagavad Gita 17.20', '', 999), 190)
    if kind == 'gale2': out = place(out, pill('Aaj unhe gale laga lijiye', sm((t - t0) / .25), 66, bg=YEL, h=170), 340)
    if kind == 'comment': out = place(out, pill('Comment mein likhiye: Papa ❤', sm((t - t0) / .25), 60, bg=YEL, h=170), 340)
    if kind == 'app': out = place(out, app_card(sm((t - t0) / .2)), 330)
    return lastf(out, t, kind)
def cues():
    dump('Papa ka scooter', [q(.2, 'shimmer', .2), *[q(W_(3, 7) - .1 + i * .35, 'tock', .35) for i in range(4)], q(W_(4, 6) - .1, 'swipe', .4), q(W_(4, 10) - .05, 'swipe', .4), q(W_(4, 11), 'thud', .45), q(ST[6] - .4, 'chimes', .4), q(ST[7] - .1, 'wind', .3), q(ST[8] - .1, 'bell', .4), q(W_(9, 4), 'shimmer', .4), q(W_(11, 5), 'swell', .4), q(W_(11, 6), 'chimes', .6), q(ST[13] - .4, 'ghanta', .5), q(ST[17] - .4, 'shimmer', .5), q(W_(17, 5), 'chimes', .5), q(EN[19] + .2, 'shimmer', .5), q(W_(20, 15), 'pop', .4), q(EN[20] + .2, 'chimes', .4)],
        [bed_('papa', 0, None, -30, .2, 1.5), bed_('om', ST[13] - .4, ST[14] - .5, -33), bed_('bansuri', ST[8] - .2, ST[10] - .3, -33, .8, 1.2), bed_('bansuri', ST[13] - .4, ST[14] - .5, -32, .8, 1.2)], ['Bhagavad Gita 17.20', 'Srimad Bhagavatam 10.80-81'])
