BHA = dict(skin='#CF9468', shade='#A87048', hair='#241A18', shirt='#8A3B4E', shirtS='#662838', tie='', pant='#3A3440', beard=0)
def tache_(c, t, e, col='#241A18'):
    c.save(); c.translate(0, math.sin(t * 2.2) * 3); c.rotate(e.get('tilt', 0)); my = HEAD_Y + 60
    for sd in (-1, 1): c.move_to(0, my - 11); c.curve_to(sd * 16, my - 20, sd * 34, my - 13, sd * 42, my - 3); c.curve_to(sd * 30, my + 3, sd * 12, my, 0, my - 3); c.close_path(); fs(c, col, 2.5)
    c.restore()
def bhaiya(c, t, e, pose=None): M.update(BHA); r_ = man(c, t, dict(e, tired=.6), pose); tache_(c, t, e); return r_
def kbhai(c, t, e, pose=None): M.update(BHA); return man(c, t, dict(e, tired=0), pose)
def judge(c, t, e, pose=None): M.update(dict(PAPA, shirt='#22222A', shirtS='#101016', hair='#D8D4D0')); return man(c, t, e, pose)
def bharat(c, t, e, pose=None): hero(c, t, e, pose, '#2E9A78', '#1E7258', False, '#1C1620', ('#7FA6D0', '#5A7EA8'))
CAST.update(bhaiya=(bhaiya, ()), kbhai=(kbhai, ()), judge=(judge, ()), bharat=(bharat, ()))
def court(c, t):
    c.rectangle(-900, -600, 2900, 2100); lin(c, 0, 200, 0, 1430, [(0, '#3A2418', 1), (1, '#8A5A38', 1)]); c.fill()
    for i in range(-4, 10): rrect(c, i * 190, 640, 160, 760, 8); c.set_source_rgba(*rgb('#6E4428')); c.set_line_width(7); c.stroke()
    ell(c, 540, 640, 76, 76); fs(c, '#D9A93E', 7); c.set_source_rgba(*rgb('#5A3418')); c.set_line_width(8); c.move_to(540, 590); c.line_to(540, 680); c.move_to(496, 612); c.line_to(584, 612); c.stroke(); [(c.arc(x, 640, 22, 0, math.pi), c.fill()) for x in (496, 584)]
    c.rectangle(-900, 1430, 2900, 1300); lin(c, 0, 1430, 0, 2050, [(0, '#7A4E30', 1), (1, '#2E1A12', 1)]); c.fill()
BG['court'] = court
def emptyhome(c, t): home(c, t, 1); c.rectangle(-900, -600, 2900, 3400); c.set_source_rgba(.06, .05, .16, .45); c.fill()
BG['khaali'] = emptyhome
def carrom(c, x, y, s=1, sq=.62, t=0, coins=1):
    c.save(); c.translate(x, y); c.scale(s, s * sq); rrect(c, -230, -230, 460, 460, 18); fs(c, '#7A4524', 8); rrect(c, -196, -196, 392, 392, 6); fs(c, '#F0D2A0', 5)
    for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)): ell(c, a * 172, b * 172, 24, 24); c.set_source_rgba(*rgb('#2A1610')); c.fill()
    ell(c, 0, 0, 52, 52); c.set_source_rgba(*rgb('#B8402E')); c.set_line_width(5); c.stroke(); rrect(c, -130, -130, 260, 260, 4); c.set_source_rgba(*rgb('#8A5A32')); c.set_line_width(4); c.stroke()
    if coins:
        for i in range(9): a = i * .7 + .3; r_ = 20 + 34 * (i % 3); ell(c, math.cos(a) * r_, math.sin(a) * r_, 14, 14); fs(c, '#2E2220' if i % 2 else '#FBF0D8', 3)
        ell(c, 0, 0, 14, 14); fs(c, '#E0344A', 3); ell(c, 60 * math.sin(t * 1.5), 128, 20, 20); fs(c, '#F6EAD0', 4)
    c.restore()
def scoreback(k):
    if k <= 0: return None
    key = ('sb', round(k, 2))
    if key not in _cache:
        im = Image.new('RGBA', (820, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((10, 10, 810, 630), radius=24, fill=(122, 74, 42, 255), outline=(58, 34, 24, 255), width=10)
        for i in range(12): d.line((30, 40 + i * 50, 790, 48 + i * 50), fill=(108, 62, 34, 255), width=4)
        d.text((235, 120), 'CHHOTU', font=F(80), fill=(255, 250, 235, 255), anchor='mm'); d.text((595, 120), 'BHAIYA', font=F(80), fill=(255, 250, 235, 255), anchor='mm'); d.line((410, 70, 410, 580), fill=(255, 250, 235, 255), width=6); d.line((60, 180, 760, 180), fill=(255, 250, 235, 255), width=6)
        for g in range(8):
            gx, gy = 80 + (g % 4) * 78, 225 + (g // 4) * 90; [d.line((gx + j * 13, gy, gx + j * 13, gy + 58), fill=(255, 250, 235, 230), width=5) for j in range(4)]; d.line((gx - 8, gy + 48, gx + 48, gy + 10), fill=(255, 250, 235, 230), width=5)
        d.text((235, 500), '57', font=F(150), fill=(255, 220, 90, 255), anchor='mm'); d.text((595, 390), '0', font=F(260), fill=(255, 220, 90, 255), anchor='mm'); _cache[key] = (to_bgra(im).astype(np.float32) * k).astype(np.uint8)
    return _cache[key]
def khadaun(c, x, y, s=1):
    for sd in (-1, 1): c.save(); c.translate(x + sd * 46 * s, y); c.scale(s, s); spath(c, [(-30, 14), (-34, -8), (-16, -30), (16, -30), (34, -8), (30, 14), (0, 22)]); fs(c, '#C98A3E', 5); ell(c, 0, -14, 8, 8); fs(c, '#F2C23C', 3); rrect(c, -4, -34, 8, 20, 4); fs(c, '#7A4A1E', 3); c.restore()
def throne(c, x=540, y=1500):
    spath(c, [(x - 170, y - 160), (x - 180, y - 430), (x - 90, y - 540), (x, y - 590), (x + 90, y - 540), (x + 180, y - 430), (x + 170, y - 160)]); fs(c, '#C9922A', 8); spath(c, [(x - 130, y - 170), (x - 136, y - 410), (x, y - 520), (x + 136, y - 410), (x + 130, y - 170)]); fs(c, '#A8263E', 6); rrect(c, x - 200, y - 180, 400, 70, 18); fs(c, '#C8324A', 7); rrect(c, x - 210, y - 116, 420, 116, 12); fs(c, '#F2C23C', 7)
def khgold(c, t, k, t0, x=540, y=1310, s=1.1): glow(c, x, y, 260, '#FFE08A', .7); khadaun(c, x, y, s)
def notable(c, t, k, t0): table(c, 120, 960, 1470)
S(0, 'court', 1190, 1.15, [A('bhaiya', 800, 'soft', look=(-.7, .2), s=1.1), A('son', 290, 'proud', s=1.1)], pre=lambda c, t, k, t0: (put(c, 540, judge, t, ex(mouth='flat'), s=.8, y=1330), rrect(c, 350, 1215, 380, 215, 10), fs(c, '#6E4428', 6), rrect(c, 325, 1192, 430, 40, 10), fs(c, '#8A5A32', 6)), pill=[('Wo jaanbujhkar kyun haare?', 62, 330)], still=1)
S(w(0, 10), 'khaali', 1150, 1.85, [A('son', 540, 'shock', tears=.5)], pill=[('Wo jaanbujhkar kyun haare?', 62, 330)], still=1)
S(ST[1] - .2, 'home', 1190, 1.25, [A('bhaiya', 330, 'sad', look=(.6, .1)), A('son', 750, 'sad', look=(-.6, .1))], fade=.5)
S(w(1, 12), 'home', 1190, 1.25, [A('bhaiya', (330, 210), 'flat', look=(-.8, 0)), A('son', (750, 870), 'angry', look=(.8, 0))])
S(w(1, 16), 'court', 1190, 1.5, [A('son', 540, 'angry', look=(-.4, 0))])
S(ST[2] - .15, 'court', 1170, 1.6, [A('bhaiya', 540, 'soft', look=(.5, 0))], fade=.3)
S(ST[3] - .15, 'court', 1150, 1.9, [A('bhaiya', 540, 'soft', talk_='H', look=(.3, -.3), tears=.3)])
S(ST[4] - .3, 'khaali', 1150, 1.05, [A('son', 540, 'ok', s=.95)], fade=.6, post=lambda c, t, k, t0: None)
S(w(4, 9), 'khaali', 1160, 1.7, [A('son', 540, 'sad', look=(-.5, .3))])
S(ST[5] - .2, 'khaali', 1210, 1.35, [A('son', 540, 'ok', look=(0, .8), pose=dict(armL=-.35, armR=.35))], post=lambda c, t, k, t0: carrom(c, 540, 1460, .95, .75, t, 0), fade=.4)
S(w(5, 8), 'khaali', 1210, 1.35, [A('son', 540, 'flat', look=(0, .8))], ov=lambda o, t, k, t0: at(o, scoreback(sm((t - t0) / .3)), 540, 1120))
S(ST[6] - .2, 'street', 1200, 1.2, [A('kbhai', 540, 'proud', s=.95), A('yson', 210, 'shock', s=.8, look=(.7, 0)), A('yson', 880, 'shock', s=.8, look=(-.7, 0))], post=lambda c, t, k, t0: carrom(c, 540, 1560, .75, .6, t), fade=.4, pill=[('Mohalle ka champion', 62, 330)])
S(EN[6] + .15, 'khaali', 1150, 1.95, [A('son', 540, 'shock', tears=.9, brow=-1)])
S(ST[7] - .15, 'khaali', 1160, 1.9, [A('son', 540, 'cry', look=(-.2, -.3))])
S(ST[8] - .3, 'palace', 1150, 1.1, [A('bharat', 220, 'sad', look=(.8, 0), s=1.0)], pre=lambda c, t, k, t0: throne(c, 640), fade=.7, pill=[('Ayodhya', 58, -330)])
S(ST[9] - .15, 'palace', 1160, 1.7, [A('bharat', 540, 'sad', look=(.4, .3))])
S(w(9, 5), 'forest', 1200, 1.15, [A('ram', 760, 'soft', look=(-.8, .4), s=1.1), A('bharat', (120, 430), 'cry', look=(.8, 0), s=1.0, walk=1)], fade=.4)
S(w(9, 8), 'forest', 1270, 1.45, [A('ram', 720, 'soft', look=(-.7, .8), s=1.15), A('bharat', 400, 'cry', look=(.7, -.6), s=.9, y=1700, pose=dict(armR=-1.2))])
S(ST[10] - .15, 'forest', 1160, 1.8, [A('bharat', 540, 'cry', talk_='B', look=(.4, -.4))])
S(ST[11] - .15, 'forest', 1150, 1.75, [A('ram', 540, 'soft', talk_='R', look=(-.4, .2), tears=.35, pose=dict(glow=1))])
S(ST[12] - .3, 'void', 1130, 1.0, [A('bharat', 540, 'joycry', look=(0, -.8), pose=dict(armL=2.75, armR=-2.75), s=1.15, y=1700)], post=lambda c, t, k, t0: khgold(c, t, k, t0, 540, 1145, 1.0), fade=.5, ov=lambda o, t, k, t0: place(o, verse(t, 12, [['प्रभु', 'करि', 'कृपा', 'पाँवरीं', 'दीन्हीं'], ['सादर', 'भरत', 'सीस', 'धरि', 'लीन्हीं']], 'Ramcharitmanas, Ayodhyakand', '', 999), 120))
S(ST[13] - .2, 'night', 1190, 1.2, [A('bharat', (220, 760), 'joycry', look=(.5, 0), pose=dict(armL=2.75, armR=-2.75), y=1640)], post=lambda c, t, k, t0: khgold(c, t, k, t0, lerp(220, 760, sm(k)), 1085, 1.0), fade=.4)
S(w(13, 7), 'palace', 1170, 1.25, [], pre=lambda c, t, k, t0: (throne(c), khgold(c, t, k, t0)), pill=[('14 saal', 84, 330)], fade=.4)
S(w(13, 13), 'palace', 1290, 1.2, [], pre=lambda c, t, k, t0: (throne(c), khgold(c, t, k, t0)), post=lambda c, t, k, t0: (rrect(c, 260, 1650, 560, 50, 12), fs(c, '#B98A40', 5), put(c, 700, bharat, t, ex(eyes='closed', mouth='smile'), dict(shadow=0), s=.95, y=1640, rot=-1.5)))
S(ST[14] - .3, 'forest', 1160, 1.7, [A('ram', 540, 'soft', look=(.2, 0), pose=dict(glow=1))], fade=.4)
S(w(14, 5), 'palace', 1160, 1.7, [A('bharat', 540, 'soft')], fade=.3)
S(w(14, 13), 'khaali', 1155, 1.95, [A('son', 540, 'cry', look=(0, .3))], fade=.4)
S(ST[15] - .3, 'ndoor', 1210, 1.2, [A('son', (160, 470), 'sad', look=(.6, 0), pose=dict(armL=-.35, armR=.35), y=1620, s=1.1)], post=lambda c, t, k, t0: carrom(c, lerp(160, 470, sm(k)), 1530, .62, .9, t, 0), fade=.5, pill=[('Raat 2 baje', 62, 330)])
S(ST[16] - .3, 'ndoor', 1155, 1.85, [A('son', 540, 'cry', talk_='S', look=(.4, -.1))])
S(ST[17] - .4, 'ndoor', 1155, 1.85, [A('bhaiya', 540, 'joycry', talk_='H', look=(-.4, 0))])
S(EN[17] + .15, 'ndoor', 1180, 1.6, (), post=lambda c, t, k, t0: hugp(c, t, sm((t - t0) / .4), bhaiya, son, sl=BHA['shirt'], sk=BHA['skin'], sa=1.2, sb=1.05), fade=.3)
def khel(c, t, k, t0): table(c, 200, 880, 1500); carrom(c, 540, 1470, .85, .5, t); [(ell(c, x, 1440, 18, 18), fs(c, col, 4)) for x, col in ((400, BHA['skin']), (690 + 20 * math.sin(t * 3), SON['skin']))]
S(ST[18] - .4, 'home', 1210, 1.2, [A('bhaiya', 300, 'happy', look=(.7, .5)), A('son', 780, 'happy', look=(-.7, .5), tears=.4)], post=khel, fade=.6)
S(w(18, 6), 'home', 1160, 1.8, [A('son', 540, 'joycry')])
S(ST[19] - .4, 'home', 1210, 1.2, [A('bhaiya', 300, 'happy', look=(.7, .5)), A('son', 780, 'happy', look=(-.7, .5))], post=khel, fade=.4)
S(w(19, 9), 'home', 1210, 1.2, [A('bhaiya', 300, 'happy', look=(.7, .5)), A('son', 780, 'happy', look=(-.7, .5))], post=khel, pill=[('Pehla phone aap kijiye', 66, 340)])
S(w(19, 15), 'home', 1210, 1.2, [A('bhaiya', 300, 'happy', look=(.7, .5)), A('son', 780, 'happy', look=(-.7, .5))], post=khel, pill=[('Unka naam likhiye ❤', 72, 340)])
S(EN[19] + .15, 'home', 1210, 1.2, [A('bhaiya', 300, 'happy', look=(.7, .5)), A('son', 780, 'happy', look=(-.7, .5))], post=khel, ov=lambda o, t, k, t0: cards(o, t, t0))
def cues():
    dump('Bhaiya jaanbujhkar haare', [q(.3, 'thud', .4), q(ST[4] - .2, 'wind', .3), q(ST[5], 'swipe', .3), q(w(5, 8), 'thud', .4), q(w(5, 13), 'heartbeat', .4), q(ST[8] - .4, 'chimes', .4), q(w(9, 8), 'shimmer', .4), q(ST[12] - .3, 'ghanta', .5), q(w(13, 7), 'shimmer', .4), *[q(ST[15] - .2 + i * .35, 'tock', .3) for i in range(3)], q(EN[17] + .2, 'shimmer', .5), q(ST[18], 'tock', .4), q(ST[18] + .7, 'tock', .4), q(w(19, 15), 'pop', .4), q(EN[19] + .2, 'chimes', .4)],
        [bed_('bhai', 0, None, -30, .2, 1.5), bed_('om', ST[12] - .4, ST[13] - .1, -33), bed_('bansuri', ST[9], ST[11], -33, .8, 1.2), bed_('bansuri', ST[12] - .3, ST[13] + 1, -32, .8, 1.2)], ['Ramcharitmanas, Ayodhyakand 316', 'Valmiki Ramayana, Ayodhya Kanda 112-115'])
MUS = (66, -3, [(0, .5, 0, 0), (1, .55, .25, 0), (4, .4, .3, 0), (5, .55, .3, 0), (8, .45, .4, 0), (10, .6, .5, .3), (12, 0, .35, 0), (13, .6, .5, .3), (14, .5, .4, 0), (16, .4, .4, 0), (17, .7, .65, .5), (19, .7, .65, .55)])
