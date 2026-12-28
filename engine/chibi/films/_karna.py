# Karna ke aakhri 5 minute : landscape, long form
karnaa = royal('#D9542E', '#A83A1C', SK1, None, armor='#F2C23C', gem='#FF8A2A'); babyk = royal('#D9542E', '#A83A1C', SK1, None, armor='#F2C23C', gem='#FF8A2A', tache=False); abhi = royal('#5AA0C8', '#3A7898', SK3, 0, armor='#D9A93E', tache=False); kripa = royal('#5A7A9A', '#3E5A78', SK3, 0, hair='#8C8480'); kuntir = queen('kuntir'); WO['kuntir'] = dict(WO['kuntiy'], sari='#C87AA0', sariS='#96527A')
karnan = karna_n
CAST.update(karnaa=(karnaa, ()), abhi=(abhi, ()), kripa=(kripa, ()), kuntir=(kuntir, ()))
def bow(c, x, y, s=1, rot=0, arrow=1, pull=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for w_, col in ((24, INK), (13, '#C98A2E')): c.move_to(-40, -190); c.curve_to(70, -120, 70, 120, -40, 190); c.set_source_rgba(*rgb(col)); c.set_line_width(w_); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    line(c, [(-40, -190), (-40 - pull * 90, 0), (-40, 190)], '#FFF6E0', 4)
    if arrow: arrow_(c, 120 - pull * 90, 0, 1)
    c.restore()
def arrow_(c, x, y, s=1, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); line(c, [(-230, 0), (0, 0)], INK, 14); line(c, [(-230, 0), (0, 0)], '#B98A50', 7); c.move_to(44, 0); c.line_to(-14, -20); c.line_to(-4, 0); c.line_to(-14, 20); c.close_path(); fs(c, '#E8ECF2', 4); [(c.move_to(-230 + d_, 0), c.line_to(-256 + d_, sd * 20), c.line_to(-226 + d_, sd * 20), c.line_to(-200 + d_, 0), c.close_path(), fs(c, '#D2343E', 3)) for d_ in (0, 24) for sd in (-1, 1)]; c.restore()
def nadi(c, t, dusk=0):
    A_, B_ = (('#F2A07A', '#FFE8C0') if not dusk else ('#4A2450', '#F0803A')); c.rectangle(-900, -600, 2900, 2300); lin(c, 0, 500, 0, 1400, [(0, A_, 1), (1, B_, 1)]); c.fill(); ell(c, 780, 1180, 120, 120); c.set_source_rgba(1, .95, .7, 1); c.fill(); glow(c, 780, 1180, 520, '#FFE08A', .7)
    [(ell(c, x, 1400, 420, 150), fs(c, '#8FA87A' if not dusk else '#4A2E4E', 5)) for x in (-520, 140, 1500)]; c.rectangle(-900, 1390, 2900, 1300); lin(c, 0, 1390, 0, 1900, [(0, '#6EB4D0' if not dusk else '#A8586A', 1), (1, '#2A5E8E' if not dusk else '#3A1E4A', 1)]); c.fill(); c.rectangle(640, 1392, 280, 460); c.set_source_rgba(1, .92, .62, .28); c.fill()
    for i, (a, b, d) in enumerate(RND[160:196]): x = (a * 2700 - 850 + t * 26) % 2800 - 850; y = 1410 + b * 380; line(c, [(x, y), (x + 60 + 60 * d, y)], '#DDF2F8' if not dusk else '#F8C8A8', 5)
def bank(c, x0=-900, x1=330): spath(c, [(x0, 1500), (x1 - 160, 1480), (x1, 1570), (x1 + 60, 1700), (x1 - 40, 2000), (x0, 2000)]); fs(c, '#A8844E', 6); [line(c, [(x, 1510), (x + d_, 1450)], '#5E9E3A', 8) for x in range(int(x0) + 60, int(x1) - 180, 130) for d_ in (-14, 0, 14)]
def tokri(c, x, y, s, t, baby=1, e=None):
    c.save(); c.translate(x, y + 6 * math.sin(t * 2)); c.rotate(.03 * math.sin(t * 1.6)); c.scale(s, s); glow(c, 0, -60, 320, '#FFE08A', .5)
    if baby: c.save(); c.rectangle(-300, -500, 600, 500); c.clip(); c.save(); c.translate(0, 96); c.scale(.62, .62); babyk(c, t, bl(e or ex(mouth='smile', blush=.7), t), dict(shadow=0)); c.restore(); c.restore()
    c.move_to(-170, -30); c.curve_to(-160, 96, 160, 96, 170, -30); c.curve_to(90, 4, -90, 4, -170, -30); c.close_path(); fs(c, '#C98A4A', 6); [line(c, [(-146 + i * 6, -8 + i * 26), (146 - i * 6, -8 + i * 26)], '#9A6428', 5) for i in range(3)]; [line(c, [(x_, -8), (x_ * .8, 60)], '#9A6428', 5) for x_ in range(-120, 121, 48)]; c.restore()
CROWD = ['#C8503A', '#5A8EB8', '#E0A83A', '#6EA05A', '#9A6AB0', '#D87A9A']
def maidan(c, t):
    c.rectangle(-900, -600, 2900, 2300); lin(c, 0, 500, 0, 1300, [(0, '#8CCBEE', 1), (1, '#FDEBC4', 1)]); c.fill(); [(line(c, [(x, 1200), (x, 860)], '#8A5A2E', 12), c.move_to(x, 864), c.line_to(x + 130, 892 + 8 * math.sin(t * 3 + x)), c.line_to(x, 930), c.close_path(), fs(c, CROWD[i % 6], 5)) for i, x in enumerate(range(-700, 1900, 330))]
    for r in range(3):
        y = 1180 + r * 74; c.rectangle(-900, y + 8, 2900, 100); fs(c, ['#B98A5A', '#A87848', '#96683A'][r], 5)
        for i in range(34): x = -860 + i * 84 + (r % 2) * 40; ell(c, x, y - 26 + 4 * math.sin(t * 5 + i * 1.7 + r), 30, 32); fs(c, SK3[0] if (i + r) % 3 else SK2[0], 4); c.new_path(); c.arc(x, y - 32 + 4 * math.sin(t * 5 + i * 1.7 + r), 31, math.pi, math.tau); c.close_path(); fs(c, CROWD[(i * 5 + r) % 6], 4)
    c.rectangle(-900, 1420, 2900, 1300); lin(c, 0, 1420, 0, 1900, [(0, '#D9B07A', 1), (1, '#A87848', 1)]); c.fill()
def target(c, x, y, s=1, n=3): c.save(); c.translate(x, y); c.scale(s, s); [line(c, [(0, 0), (d_, 210)], '#7A4A2E', 14) for d_ in (-90, 90)]; [(ell(c, 0, 0, r_, r_), fs(c, col, 5)) for r_, col in ((110, '#FBF4E4'), (78, '#D2343E'), (46, '#FBF4E4'), (20, '#F2C23C'))]; [arrow_(c, -4 + 6 * i, -8 + 9 * i, .8, .06 * (i - 1)) for i in range(n)]; c.restore()
def dwar(c, x, y, s, op, t, col='#8A5A2E'):
    """a carved door; op 0..1 opens it onto light"""
    c.save(); c.translate(x, y); c.scale(s, s); spath_ = lambda g: (c.move_to(-190 - g, 0), c.line_to(-190 - g, -440), c.curve_to(-190 - g, -650 - g, 190 + g, -650 - g, 190 + g, -440), c.line_to(190 + g, 0), c.close_path()); spath_(46); fs(c, '#C9922A', 9); spath_(14); fs(c, '#6E3F1E', 7); spath_(0); c.save(); c.clip(); c.rectangle(-300, -800, 600, 900); lin(c, 0, -700, 0, 0, [(0, '#FFF6D8', 1), (1, '#FFC86A', 1)]); c.fill(); glow(c, 0, -300, 460, '#FFFFFF', .7 * op)
    for sd in (-1, 1): ww = 190 * (1 - .82 * op); c.save(); c.translate(sd * 190, 0); c.scale(-sd * ww / 190, 1); c.rectangle(0, -700, 190, 700); fs(c, col, 7); [(rrect(c, 26, yy_, 138, 170, 10), c.set_source_rgba(*rgb(tone(col, .75))), c.set_line_width(8), c.stroke()) for yy_ in (-200, -410)]; ell(c, 166, -230, 13, 13); fs(c, '#F2C23C', 4); c.restore()
    c.restore(); [(ell(c, sd * 226, -30, 32, 24), fs(c, '#F59A2A', 5)) for sd in (-1, 1)]; c.restore()
    if op > 0: glow(c, x, y - 280 * s, 620 * s, '#FFE08A', .5 * op)
def big(txt_, y, sz=130, t1=0): return lambda o, t, t0: place(o, bigword(txt_, sz), y) if t > t0 + t1 else o
def chapter(ln, n, word):
    def post(c, t, k, t0): c.save(); c.identity_matrix(); c.translate(0, 0); dwar(c, W / 2, 1010, 1.18, sm((t - w(ln, 4)) / .9), t); c.restore()
    def ov(o, t, k, t0): o = at(o, bigw2('Minute', 74), 480, 420); o = at(o, bigw2(str(n), 260), 480, 590); return at(o, bigw2(word, 110), 1450, 540) if t > w(ln, 4) else o
    S(ST[ln] - .55, 'void', 1130, 1.0, [], post=post, ov=ov, fade=.4, push=0)
def bigw2(tx, size):
    key = ('bw2', tx, size)
    if key not in _cache: im = Image.new('RGBA', (760, int(size * 1.6)), (0, 0, 0, 0)); ImageDraw.Draw(im).text((380, size * .8), tx, font=F(size), fill=(255, 220, 90, 255), anchor='mm', stroke_width=12, stroke_fill=(20, 8, 36, 255)); _cache[key] = to_bgra(im)
    return _cache[key]
def left(t):
    k_ = [ST[5], ST[10], ST[19], ST[26], ST[32], ST[44]]
    if t < k_[0]: return 300
    for i in range(5):
        if t < k_[i + 1]: return 300 - 60 * (i + (t - k_[i]) / (k_[i + 1] - k_[i]))
    return 0
def clockim(sec):
    key = ('ck', sec)
    if key not in _cache:
        im = Image.new('RGBA', (300, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im); hot = sec <= 60; d.rounded_rectangle((8, 8, 292, 112), radius=52, fill=(30, 14, 30, 225), outline=(226, 66, 60, 255) if hot else (242, 194, 60, 255), width=6); d.ellipse((30, 32, 86, 88), outline=(255, 230, 160, 255), width=6); a = sec / 60 * math.tau; d.line((58, 60, 58 + 20 * math.sin(-a), 60 - 20 * math.cos(a)), fill=(255, 230, 160, 255), width=6); d.text((186, 60), f'{sec // 60}:{sec % 60:02d}', font=F(66), fill=(255, 120, 110, 255) if hot else (255, 236, 180, 255), anchor='mm'); _cache[key] = to_bgra(im)
    return _cache[key]
frame0 = frame
def frame(t):
    o = frame0(t)
    if t < ST[44] + .8: o = np.ascontiguousarray(o); b = np.dstack([o, np.full(o.shape[:2], 255, np.uint8)]); o = at(b, clockim(int(math.ceil(left(t)))), 1740, 90)[..., :3]
    return o
BG.update(nadi=nadi, nadid=lambda c, t: nadi(c, t, 1), maidan=maidan)
P1 = 60
def pl(s_, sz=64, ta=None): return [(s_, sz, P1) + ((ta,) if ta else ())]
def C(t, bg, who, m='ok', z=1.85, **o):      # close-up
    ak = {k_: o.pop(k_) for k_ in ('talk_', 'look', 'pose', 'tears', 'brow', 'sweat', 'tilt', 'mouth', 'y') if k_ in o}; S(t, bg, o.pop('cy', 1232 if (ak.get('y') or 0) < 1590 else 1270), z * .93, [A(who, 540, m, **ak)], **o)
def stuck(t_=0, kx=250, m='sad', extra=None): return dict(pre=lambda c, t, k, t0: rath(c, 700, 1620, 1.35, t, 1))
def push_(c, t, k, t0): rath(c, 760, 1640, 1.55, t, 1); put(c, 470, karnan, t, bl(ex(brow=.8, mouth='flat', sweat=1, look=(.8, .4)), t), dict(armR=-1.35, armL=-1.0), s=1.15, y=1620, rot=.12 + .02 * math.sin(t * 6))
def arjrath(c, t, k, t0, x=540, kr=1): 
    if kr: put(c, x - 100, krishna, t, ex(mouth='smile', look=(-.6, 0)), dict(shadow=0), s=.8, y=1500)
    put(c, x + 90, arjunw, t, ex(brow=.7, mouth='flat', look=(-.8, 0)), dict(shadow=0, armL=1.3), s=.8, y=1500); bow(c, x - 20, 1370, .8, math.pi, 1, .7) if kr == 0 else None; rath(c, x, 1620, 1.35, t, flag='#F08A2E')
def abaan(c, t, k, t0): dim(c, .1, .02, .06, .35); glow(c, 540, 1280, 620, '#FFE08A', .6); bow(c, 480, 1280, 1.9, 0, 1, .4 + .4 * k)
def doors5(op): 
    def f(c, t, k, t0): c.save(); c.identity_matrix(); [dwar(c, 260 + i * 350, 960, .74, op(i, t, k), t, ['#8A5A2E', '#7A3E5A', '#3E6E5A', '#4A5A9A', '#A83A2E'][i]) for i in range(5)]; c.restore()
    return f
S(0, 'kurud', 1232, 1.72, [A('karnan', 540, 'sad', look=(-.4, .3), brow=-.5)], still=1)
S(w(0, 7), 'kurud', 1300, 1.12, [A('karnan', 200, 'sad', look=(.6, .4))], ov=lambda o, t, k, t0: at(o, bigw2('5 minute', 150), 1080, 130), **stuck())
S(ST[1] - .2, 'kurud', 1400, 1.5, [], post=push_)
S(w(1, 8), 'kuru', 1300, 1.2, [], post=lambda c, t, k, t0: arjrath(c, t, k, t0, 540, 0), fade=.2)
S(w(1, 12), 'kuru', 1280, 1.2, [], post=abaan)
S(ST[2] - .2, 'kurud', 1390, 1.5, [], post=push_, fade=.3)
S(w(2, 13), 'kurud', 1480, 2.0, [], post=lambda c, t, k, t0: (rath(c, 540, 1620, 2.2, t, 1)))
C(w(2, 18) - .15, 'kurud', 'karnan', 'cry', z=1.95, look=(-.3, -.2))
S(ST[3] - .3, 'void', 1130, 1.0, [], post=doors5(lambda i, t, k: 0), fade=.5, push=0)
S(w(3, 7), 'void', 1130, 1.0, [], post=doors5(lambda i, t, k: sm((t - w(3, 7) - i * .55) / .7) if i < 4 else 0), push=0)
S(w(3, 12), 'void', 1130, 1.0, [], post=lambda c, t, k, t0: (c.save(), c.identity_matrix(), dwar(c, W / 2, 1030, 1.3, .16 + .05 * math.sin(t * 3), t, '#A83A2E'), c.restore()), fade=.4, push=0)
C(ST[4] - .4, 'void', 'karnan', 'cry', z=1.8, talk_='Q', look=(0, -.5), fade=.5)
S(EN[4] + .25, 'void', 1230, 1.4, [A('karnan', 540, 'sad', look=(0, .6))])
chapter(5, 5, 'Ek nadi')
S(ST[6] - .3, 'nadi', 1330, 1.15, [A('kuntiy', 180, 'cry', look=(.7, .5), y=1590, pose=dict(armR=-1.0))], pre=lambda c, t, k, t0: bank(c), post=lambda c, t, k, t0: tokri(c, 470 + 60 * k, 1620, .8, t), fade=.4)
S(w(6, 6), 'nadi', 1480, 1.5, [], post=lambda c, t, k, t0: tokri(c, 480 + 80 * k, 1590, 1.1, t))
S(w(6, 12) - .1, 'nadi', 1430, 2.0, [], post=lambda c, t, k, t0: tokri(c, 540, 1560, 1.3, t, 1, ex(mouth='smile', eyes='happy', blush=.7)), pill=pl('Janm se: kavach aur kundal', 62, w(6, 17)))
C(ST[7] - .2, 'nadi', 'kuntiy', 'cry', talk_='U', look=(.4, .4))
S(ST[8] - .2, 'nadi', 1330, 1.1, [A('kuntiy', 0, 'cry', look=(.8, .2), y=1590)], pre=lambda c, t, k, t0: bank(c, -900, 200), post=lambda c, t, k, t0: tokri(c, 700 + 200 * k, 1560, .6, t))
S(w(8, 7) - .1, 'nadi', 1270, 1.7, [], pre=lambda c, t, k, t0: glow(c, 780, 1180, 700, '#FFE08A', .5), post=lambda c, t, k, t0: tokri(c, 760, 1500, .8, t), cx=770, pill=pl('Surya ka beta', 66))
C(w(8, 10), 'nadi', 'kuntiy', 'sad', look=(-.3, .6))
S(ST[9] - .2, 'nadi', 1330, 1.2, [A('adhirath', 850, 'shock', look=(-.7, .6), y=1590)], pre=lambda c, t, k, t0: (c.save(), c.translate(1080, 0), c.scale(-1, 1), bank(c, -900, 420), c.restore()), post=lambda c, t, k, t0: tokri(c, 300 + 200 * k, 1610, .75, t), fade=.4, pill=pl('Adhirath, ek saarthi', 60, w(9, 5)))
S(w(9, 6), 'hut', 1290, 1.6, [A('radha', 540, 'joycry', look=(.1, .7), pose=dict(armL=-.7, armR=.7))], post=lambda c, t, k, t0: (put(c, 545, babyk, t, ex(eyes='closed', mouth='smile', tilt=.2), dict(shadow=0), s=.5, y=1520), arm(c, 480, 1420, 1.35, 120, WO['radha']['bl'], WO['radha']['skin'], 30)), pill=pl('Radha', 64), fade=.3)
S(w(9, 16), 'hut', 1310, 1.3, [A('adhirath', 220, 'happy', look=(.6, .3)), A('radha', 860, 'happy', look=(-.6, .3))], post=lambda c, t, k, t0: put(c, 540, babyk, t, bl(ex(eyes='happy', mouth='grin'), t), {}, s=.8), pill=pl('Rajkumar se saarthi ka beta', 60, w(9, 19)), fade=.3)
chapter(10, 4, 'Ek maidan')
S(ST[11] - .3, 'maidan', 1310, 1.15, [A('arjunw', 380, 'proud', look=(.7, 0))], post=lambda c, t, k, t0: (bow(c, 480, 1400, .9, 0, 1, .4), target(c, 1040, 1370, 1, 3)), fade=.4)
S(w(11, 10), 'maidan', 1310, 1.15, [A('arjunw', 740, 'shock', look=(-.8, 0)), A('karnaa', (-420, -60), 'proud', look=(.7, 0), walk=1)])
C(ST[12] - .15, 'maidan', 'karnaa', 'proud', talk_='Q', look=(.4, 0))
S(ST[13] - .2, 'maidan', 1310, 1.15, [A('karnaa', 260, 'proud', look=(.7, 0))], post=lambda c, t, k, t0: (bow(c, 370, 1400, .9, 0, 1, .5), target(c, 980, 1370, 1, min(6, int((t - t0) * 3)))))
S(w(13, 6), 'maidan', 1200, 1.7, [], pill=pl('...', 80), push=.08)
C(ST[14] - .2, 'maidan', 'kripa', 'flat', talk_='L', look=(-.4, .2), pose=dict(armR=-1.2), brow=.6)
C(ST[15] - .2, 'maidan', 'karnaa', 'sad', look=(0, .9), tilt=.08, tears=.3)
S(w(15, 5), 'maidan', 1300, 1.3, [A('kuntir', 540, 'shock', look=(-.6, .2))], pill=pl('Kunti', 64))
C(w(15, 11), 'maidan', 'kuntir', 'cry', z=1.95, look=(-.5, .3))
S(ST[16] - .3, 'palace', 1300, 1.25, [A('duryo', (760, 500), 'proud', look=(-.7, 0), walk=1)], pre=lambda c, t, k, t0: throne(c, 900, 1520), pill=pl('Duryodhan', 66, w(16, 4)))
C(ST[17] - .15, 'maidan', 'duryo', 'proud', talk_='D', look=(-.4, 0))
S(w(17, 3), 'maidan', 1300, 1.35, [A('karna', 330, 'joycry', look=(.6, 0)), A('duryo', 760, 'happy', look=(-.6, 0), talk_='D', pose=dict(armL=1.2))], post=lambda c, t, k, t0: stars_(c, t, 160, 1020, 340, 300, 7), pill=pl('Ang desh ka raja', 64))
C(w(17, 8), 'maidan', 'karna', 'joycry', z=1.95, look=(.4, 0))
S(ST[18] - .3, 'maidan', 1300, 1.0, [A('karnaa', 540, 'sad', look=(0, .6))], pre=lambda c, t, k, t0: dim(c, .05, .03, .15, .45))
S(w(18, 7), 'maidan', 1290, 1.6, [A('karna', 360, 'joycry', look=(.6, 0), pose=dict(armR=-1.2)), A('duryo', 720, 'happy', look=(-.6, 0), pose=dict(armL=1.2))], fade=.3)
C(w(18, 13) - .1, 'maidan', 'duryo', 'half', z=1.95, look=(-.5, 0), pre=lambda c, t, k, t0: dim(c, .16, .02, .08, .35 + .25 * k))
chapter(19, 3, 'Do shraap')
S(ST[20] - .3, 'forest', 1300, 1.25, [A('parashu', 800, 'flat', look=(-.6, 0)), A('karnaa', 280, 'soft', look=(.6, -.1), pose=dict(clasp=0, armL=-.4, armR=.4))], fade=.4, pill=pl('Guru Parashuram', 62, w(20, 8)))
C(w(20, 14), 'forest', 'karnaa', 'flat', look=(.6, .2), sweat=1, pill=pl('"Main Brahman hoon"', 66, w(20, 19)))
def lap(c, t, k, t0): put(c, 330, karnaa, t, bl(ex(mouth='smile' if t < w(21, 11) else 'flat', look=(.4, .7), sweat=t > w(21, 11)), t), dict(armR=-.7), s=1.1, y=1600); c.save(); c.rectangle(-900, 1520, 2900, 600); c.clip(); c.restore(); rrect(c, 250, 1500, 230, 84, 40); fs(c, '#D9542E', 6); put(c, 1010, parashu, t, ex(eyes='closed', mouth='smile'), dict(shadow=0), s=1.0, y=1470, rot=-1.5); zzz(c, 720, 1230, t) if t < w(21, 11) else None
S(ST[21] - .3, 'forest', 1360, 1.2, [], post=lap, fade=.3)
def keeda(c, t, k, t0):
    c.save(); c.identity_matrix(); c.rectangle(0, 0, W, H); lin(c, 0, 0, 0, H, [(0, '#6E8A4A', 1), (1, '#4A6A32', 1)]); c.fill(); rrect(c, 620, -100, 420, 900, 170); fs(c, SK1[0], 12); ell(c, 900, 830, 380, 150); fs(c, SK1[0], 12); x, y = 860 + 16 * math.sin(t * 3), 520 + 10 * math.sin(t * 9); glow(c, x, y, 220, '#FF4A3A', .55); [line(c, [(x + sd * 60, y + d_), (x + sd * 118, y + d_ * 1.6 + 8 * math.sin(t * 16 + d_))], '#2A1610', 12) for sd in (-1, 1) for d_ in (-40, 0, 40)]; ell(c, x, y, 70, 92); fs(c, '#5A2A1E', 8); line(c, [(x, y - 84), (x, y + 88)], '#2A1610', 7); ell(c, x, y - 96, 40, 32); fs(c, '#3A1A14', 7); [(ell(c, x + sd * 15, y - 102, 7, 8), c.set_source_rgba(1, .85, .3, 1), c.fill()) for sd in (-1, 1)]; c.restore()
S(w(21, 11), 'none', 1000, 1.0, [], post=keeda, push=0)
C(w(21, 19), 'forest', 'karnaa', 'cry', z=1.95, sweat=1, brow=-1, mouth='flat', look=(.3, .6))
S(w(21, 23), 'forest', 1360, 1.25, [], post=lap)
C(ST[22] - .2, 'forest', 'parashu', 'shock', look=(-.4, .4))
C(w(22, 5), 'forest', 'karnaa', 'sad', sweat=1, look=(.3, .5))
C(w(22, 10), 'forest', 'parashu', 'angry', look=(-.4, 0))
C(ST[23] - .2, 'forest', 'parashu', 'angry', z=1.7, talk_='P', pose=dict(armR=-2.2), pre=lambda c, t, k, t0: (dim(c, .3, .03, .05, .5), glow(c, 540, 1250, 520, '#FF6A3A', .5)), pill=pl('Pehla shraap', 66))
S(ST[24] - .3, 'khet', 1310, 1.25, [A('brahman', 700, 'cry', look=(-.6, .6)), A('karnaa', 230, 'shock', look=(.6, .3))], fade=.4)
C(w(24, 17), 'khet', 'brahman', 'angry', pose=dict(armR=-1.9), pre=lambda c, t, k, t0: dim(c, .3, .03, .05, .42), pill=pl('Doosra shraap', 66))
S(w(24, 22) - .1, 'kurud', 1490, 1.8, [], post=lambda c, t, k, t0: rath(c, 540, 1620, 2.0, t, .3 + .7 * sm(k * 1.3)))
S(ST[25] - .3, 'kurud', 1390, 1.35, [], post=push_, fade=.3)
C(w(25, 4), 'kurud', 'karnan', 'cry', z=1.95, look=(0, .4))
chapter(26, 2, 'Ek bhikhaari')
S(ST[27] - .3, 'nadi', 1320, 1.25, [A('karna', 440, 'shut', pose=dict(armL=2.7, armR=-2.7), y=1600)], pre=lambda c, t, k, t0: bank(c, -900, 640), fade=.4)
S(w(27, 10), 'palace', 1300, 1.25, [A('karna', 330, 'happy', look=(.6, .2), pose=dict(armR=-1.1)), A('kisaan', 720, 'joycry', look=(-.6, 0), pose=dict(armL=1.0)), A('biwi', 990, 'happy', look=(-.7, 0), s=1.0)], post=lambda c, t, k, t0: (ell(c, 520, 1345, 40, 34), fs(c, '#F2C23C', 6), stars_(c, t, 420, 1260, 200, 140, 5)))
C(w(27, 19), 'heaven', 'indra', 'half', look=(.5, .4), y=1600)
S(w(27, 27) - .15, 'heaven', 1330, 1.45, [], post=lambda c, t, k, t0: (put(c, 540, bhikhari if k > .5 else indra, t, ex(look=(.3, 0)), {}, s=1.15, y=1600), glow(c, 540, 1350, 640, '#FFFFFF', 1 - abs(k - .5) * 2.2 if abs(k - .5) < .45 else 0)))
C(ST[28] - .2, 'palace', 'bhikhari', 'flat', talk_='I', look=(-.4, 0), pose=dict(armR=-.9))
C(ST[29] - .2, 'palace', 'karna', 'ok', look=(.5, 0))
C(w(29, 11), 'palace', 'karna', 'flat', z=1.6, look=(0, .8), post=lambda c, t, k, t0: glow(c, 540, 1395, 330, '#FFE08A', .5 + .2 * math.sin(t * 4)), pill=pl('Kavach dena = maut', 66, w(29, 14)))
C(w(29, 18), 'palace', 'karna', 'soft', z=1.95, look=(.3, 0))
C(ST[30] - .2, 'palace', 'karna', 'soft', talk_='Q', look=(.4, 0))
def kavach(c, x, y, s=1, t=0): c.save(); c.translate(x, y); c.scale(s, s); glow(c, 0, 0, 260, '#FFE08A', .9); c.translate(0, 165); spath(c, [(-60, -222), (-20, -206), (20, -206), (60, -222), (70, -150), (52, -112), (0, -100), (-52, -112), (-70, -150)]); fs(c, '#F2C23C', 5); ell(c, 0, -160, 15, 15); fs(c, '#FF8A2A', 4); [(ell(c, sd * 66, -212, 30, 20, sd * .35), fs(c, '#F2C23C', 5)) for sd in (-1, 1)]; c.restore()
S(ST[31] - .3, 'palace', 1300, 1.35, [A('karnan', 330, 'shut', look=(.6, 0), pose=dict(armR=-1.0), tears=.3), A('bhikhari', 790, 'shock', look=(-.6, 0), pose=dict(armL=1.0))], post=lambda c, t, k, t0: kavach(c, lerp(330, 565, sm(k * 1.2)), 1370, 1.15, t))
S(w(31, 7), 'palace', 1300, 1.35, [A('karnan', 330, 'soft', look=(.6, 0)), A('indra', 790, 'cry', look=(-.4, .7), pose=dict(armL=-.3, armR=.3))], post=lambda c, t, k, t0: kavach(c, 790, 1390, 1.0, t), fade=.4)
chapter(32, 1, 'Maa')
S(ST[33] - .3, 'nadid', 1320, 1.2, [A('kunti', (1000, 760), 'sad', look=(-.6, 0), y=1600, walk=1), A('karnan', 240, 'ok', look=(.6, 0), y=1600)], pre=lambda c, t, k, t0: bank(c, -900, 1500), fade=.4)
C(w(33, 8), 'nadid', 'kunti', 'cry', look=(-.4, .2))
C(ST[34] - .2, 'nadid', 'kunti', 'joycry', z=1.95, talk_='U', look=(-.4, 0))
S(w(34, 7), 'palace', 1300, 1.15, [A('yudhi', 540, 'soft'), A('bhima', 270, 'soft'), A('arjunw', 810, 'soft'), A('lakshman', 30, 'soft'), A('lok', 1050, 'soft')], fade=.3, pill=pl('Paanch bhai', 64))
C(w(34, 11), 'nadid', 'kunti', 'joycry', z=1.7, talk_='U', pose=dict(armL=1.2, armR=-1.2), fade=.3)
C(ST[35] - .2, 'nadid', 'karnan', 'joycry', z=1.9, look=(.4, 0))
S(w(35, 10), 'nadid', 1320, 1.3, [A('kunti', 720, 'cry', look=(-.6, 0), y=1600), A('karnan', 340, 'cry', look=(.6, .2), y=1600)], pre=lambda c, t, k, t0: bank(c, -900, 1500))
S(w(35, 13), 'nadid', 1290, .98, [A('kunti', 740, 'cry', look=(-.6, 0), y=1600), A('karnan', 330, 'cry', look=(.6, .6), y=1600)], pre=lambda c, t, k, t0: bank(c, -900, 1500))
C(ST[36] - .2, 'nadid', 'karnan', 'sad', talk_='Q', look=(.4, 0))
S(w(36, 5), 'maidan', 1300, 1.35, [A('karna', 330, 'joycry', look=(.6, 0)), A('duryo', 760, 'happy', look=(-.6, 0), pose=dict(armL=1.2))], pre=lambda c, t, k, t0: dim(c, .5, .3, .1, .25), fade=.3)
C(w(36, 9), 'nadid', 'karnan', 'flat', z=1.95, talk_='Q', look=(.3, 0), tears=.5, fade=.3)
S(w(36, 14), 'nadid', 1290, 1.45, [A('kunti', 720, 'cry', look=(-.6, 0), y=1600), A('karnan', 350, 'soft', talk_='Q', look=(.6, 0), y=1600, tears=.5)], pre=lambda c, t, k, t0: bank(c, -900, 1500), pill=pl('Paanch bete zinda rahenge', 62, w(36, 16)))
C(w(36, 21) - .1, 'nadid', 'karnan', 'joycry', z=2.0, talk_='Q', look=(.2, 0))
S(ST[37] - .4, 'kurud', 1390, 1.35, [], post=push_, fade=.5)
C(w(37, 8), 'kurud', 'karnan', 'shut', mouth='flat', sweat=1, brow=-.8, pose=dict(armL=-.4, armR=.4), pill=pl('Mantra yaad nahi aaya', 64))
S(w(37, 12), 'kurud', 1310, 1.25, [A('karnan', 300, 'shock', look=(-.6, 0), pose=dict(armL=1.9))], pre=lambda c, t, k, t0: rath(c, 760, 1620, 1.35, t, 1))
C(ST[38] - .2, 'kurud', 'karnan', 'shock', talk_='Q', brow=.4, look=(-.4, 0), pose=dict(armL=1.9), z=1.75)
S(ST[39] - .3, 'kuru', 1300, 1.2, [], post=lambda c, t, k, t0: arjrath(c, t, k, t0, 540, 1))
C(ST[40] - .2, 'kuru', 'krishna', 'flat', talk_='K', brow=.5, look=(-.4, 0))
S(w(40, 2) - .1, 'palace', 1300, 1.2, [A('drau', 540, 'cry', look=(0, .7), pose=dict(clasp=1, armL=-.4, armR=.4)), A('duryo', 160, 'proud', look=(.6, 0), s=1.05), A('karna', 920, 'half', look=(-.6, 0), s=1.05)], pre=lambda c, t, k, t0: dim(c, .1, .04, .2, .3), fade=.25, pill=pl('Bhari sabha', 62, -1))
SH[-1][5]['pill'] = pl('Bhari sabha', 62)
C(w(40, 9), 'kuru', 'krishna', 'flat', z=1.95, talk_='K', brow=.4, look=(-.3, 0), tears=.3)
def chakra(c, t, k, t0):
    dim(c, .14, .04, .12, .4); [put(c, 540 + 520 * math.cos(a), duryo, t, ex(brow=1, mouth='flat', look=(-math.cos(a), 0)), {}, s=.78, y=1600 + 130 * math.sin(a)) for a in (3.6, 4.2, 5.2, 5.8)]; glow(c, 540, 1380, 330, '#FFE08A', .5); wheel(c, 540 + 140, 1330, .72, t * 3); put(c, 540, abhi, t, ex(brow=.9, mouth='flat'), dict(armR=-1.9), s=1.0, y=1640); [put(c, 540 + 560 * math.cos(a), duryo, t, ex(brow=1, mouth='flat', look=(-math.cos(a), 0)), {}, s=.85, y=1640 + 150 * math.sin(a)) for a in (2.7, .45)]
S(ST[41] - .2, 'kurud', 1390, 1.12, [], post=chakra, fade=.3, pill=pl('Akela Abhimanyu', 62))
S(w(41, 6) + .7, 'void', 1080, .95, [A('krishna', 540, 'flat', talk_='K', s=1.2, y=1690, brow=.3)], fade=.4, ov=lambda o, t, k, t0: place(o, verse(t, 41, [['', '', '', '', '', '', ''], ['क्व', 'ते', 'धर्मस्तदा', 'गतः']], '', '', 999), -0 + 0))
C(w(41, 11) - .3, 'kuru', 'krishna', 'sad', z=2.0, talk_='K', tears=.6, look=(-.3, 0))
C(ST[42] - .3, 'kurud', 'karnan', 'shock', tears=.4, look=(-.4, 0), brow=-.8)
C(w(42, 9), 'kurud', 'karnan', 'cry', z=1.95, look=(0, 1), tilt=.09, push=.08)
S(ST[43] - .4, 'void', 1130, 1.0, [], post=doors5(lambda i, t, k: 1), fade=.5, push=0)
S(w(43, 5), 'nadi', 1440, 1.7, [], post=lambda c, t, k, t0: tokri(c, 540, 1580, 1.1, t), fade=.2)
S(w(43, 10), 'forest', 1290, 1.5, [A('parashu', 540, 'angry', pose=dict(armR=-2.2))], pre=lambda c, t, k, t0: dim(c, .3, .03, .05, .4), fade=.2)
S(w(43, 14), 'kurud', 1480, 1.8, [], post=lambda c, t, k, t0: rath(c, 540, 1620, 2.0, t, 1), fade=.2)
S(w(43, 18), 'palace', 1300, 1.2, [A('drau', 540, 'cry', look=(0, .7), pose=dict(clasp=1, armL=-.4, armR=.4)), A('duryo', 160, 'proud', look=(.6, 0), s=1.05), A('karna', 920, 'half', look=(-.6, 0), s=1.05)], pre=lambda c, t, k, t0: dim(c, .1, .04, .2, .3), fade=.4)
C(w(43, 25), 'palace', 'karna', 'flat', z=1.95, look=(-.6, .3), pre=lambda c, t, k, t0: dim(c, .1, .04, .2, .35))
S(w(43, 33) - .1, 'palace', 1290, 1.5, [A('karna', 360, 'sad', look=(.6, 0)), A('duryo', 720, 'happy', look=(-.6, 0))], pre=lambda c, t, k, t0: dim(c, .1, .04, .2, .35))
S(ST[44] - .5, 'kurud', 1200, 1.3, [], post=lambda c, t, k, t0: arrow_(c, lerp(-500, 1700, k), 1180 - 60 * math.sin(k * math.pi), 1.5, .06), fade=.4)
S(w(44, 2), 'nadid', 1240, 1.15, [], cx=780, fade=.5)
def atma(c, t, k, t0): u = sm(k * 1.05); rath(c, 250, 1620, 1.3, t, 1); [(lambda v: (glow(c, lerp(250, 780, v), 1330 - 90 * v - 220 * math.sin(v * math.pi), 170 * (1 - .5 * j / 12), '#FFF0B0', .85 * (1 - j / 13))))(max(0, u - j * .02)) for j in range(12)]; glow(c, 780, 1240, 460 + 320 * u, '#FFE08A', .5 + .4 * u)
S(w(44, 8) - .2, 'kurud', 1290, 1.1, [], post=atma, fade=.6)
S(ST[45] - .5, 'kurud', 1310, 1.15, [A('kunti', 860, 'cry', look=(-.6, .2)), A('yudhi', 420, 'shock', look=(.6, 0)), A('bhima', 150, 'shock', look=(.6, 0)), A('arjunw', -110, 'shock', look=(.6, 0))], fade=.6)
C(w(45, 9), 'kurud', 'arjunw', 'cry', z=1.95, look=(-.3, .7))
S(w(45, 16) - .1, 'void', 1310, 1.15, [A('karna', 540, 'soft', s=1.25), A('yudhi', 260, 'joycry', look=(.6, 0), s=1.0), A('bhima', 20, 'joycry', look=(.6, 0), s=1.0), A('arjunw', 820, 'joycry', look=(-.6, 0), s=1.0), A('lok', 1060, 'joycry', look=(-.6, 0), s=1.0)], fade=.6, pill=pl('Sabse bada bhai', 66))
S(ST[46] - .5, 'street', 1300, 1.25, [A('son', 330, 'happy', look=(.6, 0)), A('rich1', 750, 'happy', look=(-.6, 0))], fade=.6)
S(w(46, 8), 'nroadk', 1300, 1.4, [A('son', 360, 'cry', look=(.4, .5)), A('rich1', 720, 'soft', look=(-.6, 0), pose=dict(armL=1.2))], fade=.4)
C(w(46, 18), 'street', 'son', 'joycry', look=(.4, 0), fade=.3)
S(w(46, 23), 'dusk', 1300, 1.4, [A('rich1', 720, 'angry', look=(.7, 0), pose=dict(armR=-1.5)), A('son', 340, 'shock', look=(.7, 0))], fade=.4)
S(w(46, 29) - .1, 'dusk', 1290, 1.55, [A('rich1', 730, 'shock', look=(-.6, 0)), A('son', 370, 'flat', look=(.7, 0), pose=dict(armR=-1.35), brow=.5)], pill=pl('Use rokiye', 76))
S(w(46, 31), 'street', 1300, 1.35, [A('son', 340, 'soft', look=(.6, 0)), A('rich1', 740, 'sad', look=(-.4, .7))], fade=.4)
S(w(46, 39) - .1, 'street', 1290, 1.55, [A('son', 370, 'joycry', look=(.6, 0), pose=dict(armR=-1.2)), A('rich1', 710, 'joycry', look=(-.6, 0), pose=dict(armL=1.2))], pill=pl('Dosti = sahi waqt par rok lena', 66, w(46, 40)))
S(ST[47] - .4, 'void', 1300, 1.3, [A('karna', 290, 'sad', look=(.6, 0)), A('duryo', 790, 'soft', look=(-.6, 0))], fade=.5)
def hn(o, t, k, t0): o = at(o, bigw2('HAAN', 140), 200, 470); return at(o, bigw2('NA', 150), 1725, 470)
S(w(47, 13) - .1, 'void', 1300, 1.3, [A('karna', 290, 'ok', look=(0, 0)), A('duryo', 790, 'ok', look=(0, 0))], ov=hn)
S(ST[48] - .4, 'void', 1240, 1.4, [A('karna', 540, 'soft', s=1.15)], fade=.5)
S(w(48, 9), 'void', 1240, 1.4, [A('karna', 540, 'happy', s=1.15)], pill=pl('Subscribe kijiye 🔔', 84))
S(w(48, 13), 'void', 1130, 1.0, [], post=lambda c, t, k, t0: (c.save(), c.identity_matrix(), dwar(c, W / 2, 1010, 1.18, sm((t - w(48, 16)) / 1.2), t, '#3E6E5A'), c.restore()), fade=.5, push=0)
S(EN[48] + .4, 'void', 1130, 1.0, [], post=lambda c, t, k, t0: (c.save(), c.identity_matrix(), dwar(c, W / 2, 1010, 1.18, 1, t, '#3E6E5A'), c.restore()), ov=lambda o, t, k, t0: place(o, app_card(sm((t - t0) / .2)), 60), push=0)
def nroadk(c, t): street(c, t, 0, 1); dim(c, .06, .04, .2, .35)
BG['nroadk'] = nroadk
def cues():
    C_ = [q(.3, 'heartbeat', .5), q(w(0, 7), 'thud', .5), q(w(1, 14), 'swell', .3), q(ST[3], 'chimes', .4), q(w(3, 12), 'heartbeat', .5)]
    for l in (5, 10, 19, 26, 32): C_ += [q(ST[l] - .5, 'ghanta', .5), q(w(l, 4), 'shimmer', .5), *[q(ST[l] + .5 + i * .5, 'tock', .35) for i in range(4)]]
    C_ += [q(w(6, 12), 'shimmer', .4), q(w(8, 7), 'chimes', .4), q(w(9, 6), 'shimmer', .4), q(w(11, 10), 'thud', .4), *[q(ST[13] + .3 + i * .35, 'tock', .4) for i in range(5)], q(w(13, 6), 'wind', .3), q(ST[14], 'heartbeat', .4), q(w(17, 3), 'chimes', .5), q(w(18, 13), 'thud', .4), q(w(21, 11), 'pop', .4), q(w(21, 19), 'heartbeat', .5), q(ST[23], 'boom', .4), q(w(24, 17), 'boom', .35), q(w(24, 22), 'thud', .5), q(w(27, 28), 'shimmer', .5), q(w(29, 16), 'heartbeat', .5), q(w(31, 2), 'shimmer', .6), q(ST[34], 'chimes', .4), q(w(35, 13), 'heartbeat', .4), q(w(37, 8), 'heartbeat', .5), q(ST[40], 'thud', .5), q(w(41, 7), 'ghanta', .6), q(w(42, 9), 'heartbeat', .5), q(ST[43], 'chimes', .4), q(w(43, 18), 'thud', .5), q(ST[44] - .2, 'swipe', .5), q(w(44, 8), 'shimmer', .6), q(w(45, 16), 'chimes', .5), q(w(46, 29), 'thud', .4), q(w(47, 13), 'pop', .5), q(w(48, 9), 'bell', .5), q(EN[48] + .5, 'chimes', .4)]
    dump('Karna ke aakhri 5 minute', sorted(C_, key=lambda x: x['t']), [bed_('karna', 0, None, -31, .2, 1.5), bed_('om', ST[4] - .3, ST[5] - .5, -33), bed_('bansuri', ST[6], ST[10] - .5, -35, 1, 1.5), bed_('bansuri', w(29, 18), ST[32] - .6, -34, 1, 1.5), bed_('bansuri', ST[34], ST[37] - .4, -34, 1, 1.5), bed_('om', w(41, 6) + .5, w(41, 11), -31), bed_('bansuri', w(44, 6), ST[46] - .3, -33, 1, 1.5)], ['Mahabharata: Adi Parva (birth, arena), Karna Parva 90-91, Vana Parva (Indra, kavach-kundal), Udyoga Parva 144-146 (Kunti, five sons)', 'Shanti Parva 2-3 (Parashurama)'])
MUS = (60, 0, [(0, .45, .35, 0), (3, .5, .3, .2), (4, .25, .5, 0), (6, .55, .35, .25), (11, .65, .3, .3), (14, .35, .5, 0), (17, .65, .5, .4), (18, .4, .4, 0), (20, .5, .3, 0), (22, .3, .55, 0), (27, .55, .35, .2), (29, .4, .5, .2), (31, .55, .6, .4), (33, .45, .45, .2), (36, .5, .5, .3), (37, .3, .6, 0), (40, .3, .6, 0), (42, .25, .5, 0), (43, .5, .5, .2), (44, .45, .65, .4), (45, .55, .55, .4), (46, .6, .45, .3), (47, .55, .4, .3), (48, .7, .6, .55)])
