WO.update(maay=dict(skin='#DDA57A', shade='#B87F57', hair='#221614', sari='#8FA08A', sariS='#6E7E6A', bor='#C9B48A', bl='#B4A07A'), beti=dict(skin='#DDA57A', shade='#B87F57', hair='#1E1412', sari='#2F8E9A', sariS='#1E6A76', bor='#F2D08A', bl='#F2D08A'),
          dul=dict(skin='#DDA57A', shade='#B87F57', hair='#1E1412', sari='#C8202E', sariS='#92121E', bor='#F2C23C', bl='#F2C23C'), bachi=dict(skin='#DDA57A', shade='#B87F57', hair='#1E1412', sari='#F2B84A', sariS='#C98E2A', bor='#E0703A', bl='#E0703A'),
          bachir=dict(skin='#DDA57A', shade='#B87F57', hair='#1E1412', sari='#C8202E', sariS='#92121E', bor='#F2C23C', bl='#F2C23C'), drau=dict(skin='#B97C50', shade='#925C38', hair='#15101C', sari='#C2307A', sariS='#8E1E56', bor='#F2C23C', bl='#F2C23C'))
def girl(c, t, e, pose=None, kind='bachi'):
    c.save(); c.translate(0, math.sin(t * 2) * 3)
    for sd in (-1, 1): ell(c, sd * 138, HEAD_Y + 40, 30, 56, sd * -.25); fs(c, WO[kind]['hair'], 5); ell(c, sd * 128, HEAD_Y - 6, 15, 13); fs(c, '#E0344A', 3)
    c.restore(); woman(c, t, e, pose, kind)
def bride(c, t, e, pose=None):
    woman(c, t, e, pose, 'dul'); c.save(); c.translate(0, math.sin(t * 2) * 3); c.rotate(e.get('tilt', 0)); c.move_to(0, HEAD_Y - 132); c.line_to(0, HEAD_Y - 78); c.set_source_rgba(*rgb('#F2C23C')); c.set_line_width(6); c.stroke(); ell(c, 0, HEAD_Y - 72, 13, 15); fs(c, '#F2C23C', 3); [(ell(c, lerp(-44, 44, i / 8), -222 + math.sin(i / 8 * math.pi) * 46, 8, 8), fs(c, '#F2C23C', 2.5)) for i in range(9)]
    for i in range(7): ell(c, 74 + 46 * math.cos(i * .9), HEAD_Y - 118 + 42 * math.sin(i * .9), 10, 10); fs(c, '#FFF6E6', 2.5)
    c.restore()
def draupadi(c, t, e, pose=None):
    c.save(); c.translate(0, math.sin(t * 2) * 3); spath(c, [(-118, HEAD_Y), (-140, HEAD_Y + 90), (-128, HEAD_Y + 220), (-70, HEAD_Y + 250), (70, HEAD_Y + 250), (128, HEAD_Y + 220), (140, HEAD_Y + 90), (118, HEAD_Y)]); fs(c, '#15101C', 5); c.restore(); woman(c, t, e, pose, 'drau')
    c.save(); c.translate(0, math.sin(t * 2) * 3); c.rotate(e.get('tilt', 0)); spath(c, [(-66, HEAD_Y - 112), (-44, HEAD_Y - 146), (0, HEAD_Y - 172), (44, HEAD_Y - 146), (66, HEAD_Y - 112), (0, HEAD_Y - 126)]); fs(c, '#F2C23C', 5); ell(c, 0, HEAD_Y - 142, 10, 12); fs(c, '#D2343E', 3); c.restore()
CAST.update(maay=(woman, ('maay',)), beti=(woman, ('beti',)), bachi=(girl, ('bachi',)), bachir=(girl, ('bachir',)), bride=(bride, ()), drau=(draupadi, ()), dush=(janak, ()))
def cloth(c, x, y, w_=300, h_=190, torn=1, s=1):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(3): rrect(c, -w_ / 2 + i * 6, -h_ + i * 46, w_ - i * 12, 66, 14); fs(c, '#C8202E' if i % 2 == 0 else '#B01824', 5); c.rectangle(-w_ / 2 + i * 6 + 6, -h_ + i * 46 + 46, w_ - i * 12 - 12, 12); c.set_source_rgba(*rgb('#F2C23C')); c.fill()
    if torn:
        c.move_to(w_ / 2 - 6, -h_ - 6); [c.line_to(w_ / 2 - (34 if j % 2 else 6), -h_ - 6 + j * 24) for j in range(8)]; c.line_to(w_ / 2 + 30, -h_ + 170); c.line_to(w_ / 2 + 30, -h_ - 10); c.close_path(); c.set_source_rgba(*rgb('#FBE6B0')); c.fill()
        for j in range(7): c.move_to(w_ / 2 - 20, -h_ + 8 + j * 23); c.line_to(w_ / 2 + 14, -h_ + 14 + j * 23); c.set_source_rgba(*rgb('#E0444E')); c.set_line_width(3); c.stroke()
    c.restore()
def lehenga(c, x, y, s=1):
    c.save(); c.translate(x, y); c.scale(s, s); spath(c, [(-46, -190), (46, -190), (56, -120), (150, 20), (0, 40), (-150, 20), (-56, -120)]); fs(c, '#C8202E', 6)
    for u in (-.6, -.2, .2, .6): c.move_to(u * 50, -116); c.line_to(u * 150, 16); c.set_source_rgba(*rgb('#92121E')); c.set_line_width(4); c.stroke()
    c.move_to(-146, 6); c.curve_to(-60, 32, 60, 32, 146, 6); c.set_source_rgba(*rgb('#F2C23C')); c.set_line_width(16); c.stroke(); c.rectangle(-54, -132, 108, 14); c.fill(); c.restore()
def bed_(b, a, z, l, fi=.8, fo=.8): return dict(bed=b, start=round(a, 2), **({'end': round(z, 2)} if z else {}), fade_in=fi, fade_out=fo, level=l)
def palang(c, t=0): rrect(c, 90, 1210, 900, 90, 18); fs(c, '#7A4524', 7); rrect(c, 110, 1290, 860, 190, 20); fs(c, '#E9DCC4', 6); rrect(c, 110, 1400, 860, 120, 16); fs(c, '#7FA6C8', 6); rrect(c, 160, 1250, 220, 90, 30); fs(c, '#FBF6EA', 5)
def frame_(c, x, y, s=1):
    c.save(); c.translate(x, y); c.scale(s, s); rrect(c, -190, -230, 380, 440, 12); fs(c, '#C9922A', 8); c.rectangle(-160, -200, 320, 380); lin(c, 0, -200, 0, 180, [(0, '#FBE6B0', 1), (1, '#F0B070', 1)]); c.fill(); c.save(); c.rectangle(-160, -200, 320, 380); c.clip()
    c.save(); c.translate(-70, 280); c.scale(.72, .72); bride(c, 0, ex(blush=.6)); c.restore(); c.save(); c.translate(88, 280); c.scale(.76, .76); M.update(dict(SON, shirt='#F4EBD6', shirtS='#D6C8A8', beard=0)); man(c, 0, ex(mouth='smile')); c.restore(); c.restore(); c.restore()
def mandap(c, t):
    frontdoor(c, t, 0); c.rectangle(-900, -600, 2900, 2100); lin(c, 0, 200, 0, 1430, [(0, '#5A1E3A', 1), (1, '#C8602E', 1)]); c.fill(); lights(c, -180, 1260, 700, t, 60, 240, 10); lights(c, -60, 1140, 860, t, 50, 240, 9)
    for x in (60, 1020): rrect(c, x - 40, 560, 80, 940, 10); fs(c, '#C9922A', 7); [(ell(c, x + (14 if j % 2 else -14), 600 + j * 42, 24, 20), fs(c, '#F59A2A' if j % 2 else '#FBC94A', 3)) for j in range(21)]
    c.rectangle(-900, 1430, 2900, 1300); lin(c, 0, 1430, 0, 2050, [(0, '#A83A2E', 1), (1, '#3A1220', 1)]); c.fill(); [diya(c, x, 1500, t, .8) for x in (150, 280, 800, 930)]
XC = ('#FF5A5A', '#FFD24A', '#5AD07A', '#5AB4FF', '#FF8AD0'); BG['mandap'] = mandap
def mstage(c, t): home(c, t); c.rectangle(-900, -600, 2900, 3400); c.set_source_rgba(.05, .04, .16, .4); c.fill(); glow(c, 560, 1250, 600, '#FFC86A', .5)
BG['nhome'] = mstage
def finger_(c, t, k, t0): u = sm((t - t0) / .8); feed(c, 1, K['skin'], K['skin']) if False else None
def endless(c, t, k, t0):
    glow(c, 540, 700, 700, '#FFE08A', .7)
    for j in range(5):
        c.move_to(540, 560); xs = []
        for i in range(40): u = i / 39; r_ = 90 + 460 * u; a = u * 7 + j * 1.25 + t * 1.3; xs.append((540 + math.cos(a) * r_, 620 + 1020 * u + 30 * math.sin(a * 2)))
        c.move_to(*xs[0]); [c.line_to(*p_) for p_ in xs[1:]]; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(*rgb('#8E1E56')); c.set_line_width(54); c.stroke_preserve(); c.set_source_rgba(*rgb(['#C2307A', '#D8468E', '#B8286E', '#E05A9E', '#C2307A'][j])); c.set_line_width(44); c.stroke_preserve(); c.set_source_rgba(*rgb('#F2C23C')); c.set_line_width(7); c.stroke()
def strip(c, x, y, s=1, blood=0): c.save(); c.translate(x, y); c.scale(s, s); rrect(c, -11, -40, 22, 62, 10); fs(c, K['skin'], 4); [(rrect(c, -15, -26 + j * 11, 30, 11, 4), fs(c, '#C2307A' if j % 2 else '#D8468E', 2.5)) for j in range(3)]; c.move_to(12, -6); c.curve_to(34, -18, 38, 8, 24, 14); c.set_source_rgba(*rgb('#C2307A')); c.set_line_width(8); c.stroke(); c.restore()
HP = ('Phaadi kyun thi?', 72, 330)
S(0, 'home', 1190, 1.3, [A('maa', 540, 'soft', look=(0, .8), pose=dict(armL=-.4, armR=.4))], post=lambda c, t, k, t0: (table(c, 160, 920, 1480), cloth(c, 540, 1470, 380, 170, 1)), pill=[HP], still=1)
S(w(0, 8), 'nhome', 1160, 1.8, [A('maay', 540, 'joycry', look=(0, .7))], pill=[HP], still=1)
S(ST[1] - .2, 'home', 1230, 1.35, [A('bachi', 540, 'happy', s=.85, y=1580)], fade=.5, pill=[('7 saal ki thi', 60, 330)])
S(w(1, 5), 'home', 1230, 1.5, [A('bachi', 540, 'proud', s=.85, y=1580, pose=dict(armL=1.4, armR=-1.4))])
S(w(1, 14), 'home', 1200, 1.3, [A('maay', 340, 'soft', look=(.7, .4)), A('bachi', 740, 'sad', look=(-.7, -.6), s=.8, y=1580)])
S(ST[2] - .15, 'home', 1155, 1.8, [A('maay', 540, 'soft', talk_='M', look=(.4, .4))])
S(EN[2] + .1, 'home', 1155, 1.9, [A('maay', 540, 'sad', look=(-.6, .1))])
S(ST[3] - .2, 'home', 1250, 1.12, [A('bachi', 830, 'shock', look=(-.8, .2), s=.8, y=1640)], pre=lambda c, t, k, t0: (palang(c), lehenga(c, 560, 1420, .95)), fade=.6)
S(w(3, 12), 'home', 1330, 1.8, [], pre=lambda c, t, k, t0: (palang(c), glow(c, 540, 1340, 400, '#FFE08A', .5), lehenga(c, 540, 1430, 1.0), [star(c, 330 + 420 * a, 1220 + 230 * b, 8 + 10 * d * abs(math.sin(t * 2.5 + i)), t, '#FFF0A8') for i, (a, b, d) in enumerate(RND[30:38])]))
S(w(3, 16), 'home', 1200, 1.4, [A('bachir', 540, 'happy', s=.95, y=1580, look=(0, -.4))])
S(ST[4] - .3, 'home', 1155, 1.85, [A('maay', 540, 'soft', talk_='M', look=(-.5, .4))])
S(ST[5] - .3, 'home', 1190, 1.35, [A('beti', 540, 'ok', look=(0, .7), pose=dict(armL=-.4, armR=.4))], fade=.7, pill=[('20 saal baad', 62, 330)])
S(w(5, 7), 'home', 1130, 1.1, [], post=lambda c, t, k, t0: (c.identity_matrix(), c.rectangle(0, 0, W, H), c.set_source_rgba(.1, .04, .08, .5), c.fill(), frame_(c, 540, 1060, 1.7)), fade=.3)
S(ST[6] - .3, 'home', 1230, 1.5, [A('beti', 540, 'shock', look=(0, .8), pose=dict(armL=-.4, armR=.4))], post=lambda c, t, k, t0: (table(c, 160, 920, 1480), cloth(c, 540, 1470, 380, 170, 1)), fade=.3)
S(w(6, 7), 'nhome', 1220, 1.35, [A('maay', 540, 'joycry', look=(.1, .8), pose=dict(armL=-.4, armR=.5))], post=lambda c, t, k, t0: (table(c, 160, 920, 1480), cloth(c, 400, 1470, 300, 160, 1), lehenga(c, 740, 1455, .6)), fade=.6)
S(ST[7] - .3, 'home', 1155, 1.95, [A('beti', 540, 'cry', look=(-.2, -.3))], fade=.5)
S(ST[8] - .4, 'palace', 1190, 1.2, [A('drau', 310, 'ok', look=(.7, 0), s=1.1), A('krishna', 770, 'soft', look=(-.5, .3), s=1.1)], fade=.7)
S(w(8, 5), 'palace', 1170, 1.7, [A('krishna', 540, 'shock', look=(.3, .3), pose=dict(armR=-.6))], post=lambda c, t, k, t0: strip(c, 660, 1290, 1.3) if False else (rrect(c, 646, 1240, 28, 74, 12), fs(c, K['skin'], 5), ell(c, 660, 1248, 9, 7), c.set_source_rgba(*rgb('#D2343E')), c.fill()))
S(w(8, 13), 'palace', 1160, 1.75, [A('drau', 540, 'sad', look=(-.5, .6), pose=dict(armL=-.4, armR=.4))])
S(w(8, 18), 'palace', 1190, 1.35, [A('drau', 330, 'joycry', look=(.7, .3), pose=dict(armR=-1.2)), A('krishna', 750, 'joycry', look=(-.7, .2), pose=dict(armL=1.2, glow=.7))], post=lambda c, t, k, t0: strip(c, 584, 1326, 1.2))
S(ST[9] - .2, 'palace', 1210, 1.85, cx=665, acts=[A('krishna', 750, 'soft', pose=dict(armL=1.2))], post=lambda c, t, k, t0: (glow(c, 584, 1320, 240, '#FFE08A', .6), strip(c, 584, 1326, 1.2)))
S(ST[10] - .3, 'palace', 1190, 1.0, [A('drau', 540, 'cry', look=(0, .6), pose=dict(clasp=1, armL=-.4, armR=.4), s=.95), A('dush', 895, 'proud', look=(-.8, 0), s=.95), A('vidur', 180, 'sad', look=(-.4, .9), s=.88)], fade=.6)
S(w(10, 12), 'palace', 1190, 1.0, [A('drau', 540, 'shut', pose=dict(clasp=1, armL=-.4, armR=.4), s=1.05, tears=.6)], pre=endless, fade=.6)
S(w(10, 23), 'palace', 1170, 1.5, [A('dush', 540, 'shock', sweat=1, look=(-.6, -.5), pose=dict(armL=1.0, armR=-1.0))])
S(ST[11] - .4, 'void', 1130, 1.0, [A('krishna', 540, 'half', talk_='K', s=1.3, y=1720)], fade=.6, ov=lambda o, t, k, t0: place(o, verse(t, 11, [['ऋणमेतत्', 'प्रवृद्धं', 'मे'], ['हृदयान्नापसर्पति']], 'Mahabharat, Udyog Parva', '', 999), 190))
S(w(11, 4) - .1, 'void', 1130, 1.0, [A('krishna', 540, 'soft', talk_='K', s=1.75, y=1840, tears=.5)], post=lambda c, t, k, t0: None, fade=.4)
S(ST[12] - .7, 'mandap', 1190, 1.2, [A('maa', 540, 'soft', look=(.3, 0), s=1.05)], fade=.9)
S(w(12, 6), 'mandap', 1190, 1.3, [A('bride', 540, 'happy', s=1.15)], post=lambda c, t, k, t0: [star(c, 200 + 680 * a, 900 + 600 * b, 7 + 11 * d * abs(math.sin(t * 2.5 + i)), t, '#FFF0A8') for i, (a, b, d) in enumerate(RND[30:40])])
S(w(12, 12), 'mandap', 1155, 1.85, [A('maa', 540, 'shock', look=(.2, .4), tears=.4)])
S(ST[13] - .2, 'mandap', 1155, 1.95, [A('maa', 540, 'joycry', talk_='M', look=(.3, .5), pose=dict(armL=-.4, armR=.4, shake=1, clasp=1))])
S(ST[14] - .2, 'mandap', 1155, 1.9, [A('bride', 540, 'joycry', talk_='S', look=(-.4, .1))])
S(EN[14] + .2, 'mandap', 1180, 1.6, (), post=lambda c, t, k, t0: hugp(c, t, sm((t - t0) / .4), bride, woman, ('maa',), sl=WO['dul']['bl'], sk=WO['dul']['skin'], sa=1.1, sb=1.0), fade=.3)
def joined(c, t, k, t0):
    c.identity_matrix(); c.rectangle(0, 0, W, H); c.set_source_rgba(*rgb('#B01824')); c.fill(); glow(c, 540, 1000, 1000, '#FF7A6A', .3)
    for i in range(9): c.move_to(i * 140 - 40, 0); c.curve_to(i * 140 + 40, 600, i * 140 - 90, 1300, i * 140, 1920); c.set_source_rgba(*rgb('#92121E', .5)); c.set_line_width(12); c.stroke()
    c.rectangle(0, 1180, W, 740); c.set_source_rgba(*rgb('#D2323E')); c.fill(); c.rectangle(0, 1120, W, 60); c.set_source_rgba(*rgb('#F2C23C')); c.fill(); [(ell(c, 40 + i * 80, 1150, 18, 14), fs(c, '#C9922A', 3)) for i in range(14)]; n = int(sm(k * 1.6) * 28)
    for i in range(n): x = 20 + i * 38; c.move_to(x, 1088); c.line_to(x + 22, 1212); c.move_to(x + 22, 1088); c.line_to(x, 1212); c.set_source_rgba(1, .97, .86, 1); c.set_line_width(5); c.stroke()
S(ST[15] - .4, 'none', 1000, 1.0, (), post=joined, fade=.5, pill=[('Maa ki saree', 60, -520), ('Mera bachpan', 60, -1420, w(15, 7))])
S(w(15, 11), 'mandap', 1200, 1.15, [A('maa', 330, 'joycry', look=(.7, -.1), s=1.05), A('bride', 750, 'joycry', look=(-.7, .1), s=1.15)], fade=.5)
def EN_(**o): S(o.pop('t'), 'mandap', 1200, 1.15, [A('maa', 330, 'happy', look=(.7, -.1), s=1.05), A('bride', 750, 'happy', look=(-.7, .1), s=1.15)], **o)
EN_(t=ST[16] - .4, fade=.3); EN_(t=w(16, 7), pill=[('Aaj Maa se poochiye', 68, 340)]); EN_(t=w(16, 10), pill=[('Unhone kya kaha? Likhiye', 62, 340)]); EN_(t=EN[16] + .15, ov=lambda o, t, k, t0: cards(o, t, t0))
def cues():
    dump('Maa ki phati hui saree', [q(.3, 'shimmer', .3), q(ST[3] - .3, 'chimes', .3), q(w(3, 12), 'shimmer', .4), q(w(5, 11), 'thud', .35), q(w(6, 7), 'heartbeat', .4), q(ST[8] - .5, 'chimes', .4), q(w(8, 18), 'swipe', .4), q(ST[9], 'bell', .35), q(w(10, 12), 'swell', .4), q(w(10, 16), 'shimmer', .6), q(ST[11] - .4, 'ghanta', .5), q(w(12, 6), 'shimmer', .5), q(EN[14] + .2, 'shimmer', .5), q(w(16, 10), 'pop', .4), q(EN[16] + .2, 'chimes', .4)],
        [bed_('saree', 0, None, -30, .2, 1.5), bed_('om', ST[11] - .4, ST[12] - .7, -33), bed_('bansuri', w(8, 13), ST[10] - .3, -33, .8, 1.2), bed_('bansuri', w(10, 12), ST[12] - .7, -32, .8, 1.2)], ['Mahabharata, Udyoga Parva 58.21', 'Draupadi and Krishna finger story: lok katha'])
MUS = (64, 2, [(0, .5, 0, 0), (1, .65, .2, 0), (4, .5, .3, 0), (5, .55, .35, 0), (6, .4, .45, 0), (8, .6, .4, .3), (10, .3, .5, 0), (11, 0, .4, 0), (12, .65, .55, .4), (13, .4, .5, 0), (14, .7, .65, .5), (16, .7, .65, .55)])
