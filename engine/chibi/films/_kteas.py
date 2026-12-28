# vertical teaser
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
def bigw2(tx, size):
    key = ('bw2', tx, size)
    if key not in _cache: im = Image.new('RGBA', (760, int(size * 1.6)), (0, 0, 0, 0)); ImageDraw.Draw(im).text((380, size * .8), tx, font=F(size), fill=(255, 220, 90, 255), anchor='mm', stroke_width=12, stroke_fill=(20, 8, 36, 255)); _cache[key] = to_bgra(im)
    return _cache[key]
def push_(c, t, k, t0): rath(c, 760, 1640, 1.55, t, 1); put(c, 470, karnan, t, bl(ex(brow=.8, mouth='flat', sweat=1, look=(.8, .4)), t), dict(armR=-1.35, armL=-1.0), s=1.15, y=1620, rot=.12 + .02 * math.sin(t * 6))
def arjrath(c, t, k, t0, x=540, kr=1): 
    if kr: put(c, x - 100, krishna, t, ex(mouth='smile', look=(-.6, 0)), dict(shadow=0), s=.8, y=1500)
    put(c, x + 90, arjunw, t, ex(brow=.7, mouth='flat', look=(-.8, 0)), dict(shadow=0, armL=1.3), s=.8, y=1500); bow(c, x - 20, 1370, .8, math.pi, 1, .7) if kr == 0 else None; rath(c, x, 1620, 1.35, t, flag='#F08A2E')
def abaan(c, t, k, t0): dim(c, .1, .02, .06, .35); glow(c, 540, 1280, 620, '#FFE08A', .6); bow(c, 480, 1280, 1.9, 0, 1, .4 + .4 * k)
def doors5(op): 
    def f(c, t, k, t0): c.save(); c.identity_matrix(); [dwar(c, 260 + i * 350, 960, .74, op(i, t, k), t, ['#8A5A2E', '#7A3E5A', '#3E6E5A', '#4A5A9A', '#A83A2E'][i]) for i in range(5)]; c.restore()
    return f
def chakra(c, t, k, t0):
    dim(c, .14, .04, .12, .4); [put(c, 540 + 520 * math.cos(a), duryo, t, ex(brow=1, mouth='flat', look=(-math.cos(a), 0)), {}, s=.78, y=1600 + 130 * math.sin(a)) for a in (3.6, 4.2, 5.2, 5.8)]; glow(c, 540, 1380, 330, '#FFE08A', .5); wheel(c, 540 + 140, 1330, .72, t * 3); put(c, 540, abhi, t, ex(brow=.9, mouth='flat'), dict(armR=-1.9), s=1.0, y=1640); [put(c, 540 + 560 * math.cos(a), duryo, t, ex(brow=1, mouth='flat', look=(-math.cos(a), 0)), {}, s=.85, y=1640 + 150 * math.sin(a)) for a in (2.7, .45)]

S(0, 'kurud', 1165, 1.7, [A('karnan', 540, 'cry', look=(-.4, .3), brow=-.6)], pill=[('Bas 5 minute bache the', 72, 330)], still=1)
S(w(0, 6), 'kurud', 1230, 1.15, [A('karnan', 220, 'sad', look=(.6, .4))], pre=lambda c, t, k, t0: rath(c, 700, 1620, 1.2, t, 1), pill=[('Bas 5 minute bache the', 72, 330)], still=1)
S(ST[1] - .2, 'kurud', 1360, 1.35, [], post=lambda c, t, k, t0: (c.save(), c.translate(-80, 0), push_(c, t, k, t0), c.restore()))
S(w(1, 8), 'kuru', 1290, 1.2, [], post=lambda c, t, k, t0: arjrath(c, t, k, t0, 540, 0), fade=.2)
S(w(1, 12), 'kuru', 1250, 1.3, [], post=abaan)
S(ST[2] - .3, 'void', 1165, 1.65, [A('karnan', 540, 'cry', talk_='Q', look=(0, -.5))], fade=.4)
S(ST[3] - .5, 'kuru', 1290, 1.2, [], post=lambda c, t, k, t0: arjrath(c, t, k, t0, 540, 1), fade=.3)
S(ST[4] - .2, 'kuru', 1165, 1.75, [A('krishna', 540, 'flat', talk_='K', brow=.5, look=(-.3, 0))])
S(w(4, 2) - .1, 'palace', 1190, 1.05, [A('drau', 540, 'cry', look=(0, .7), pose=dict(clasp=1, armL=-.4, armR=.4)), A('duryo', 210, 'proud', look=(.6, 0), s=1.0), A('karna', 870, 'half', look=(-.6, 0), s=1.0)], fade=.25, pill=[('Bhari sabha', 66, 330)])
S(w(4, 9), 'kuru', 1160, 1.9, [A('krishna', 540, 'flat', talk_='K', brow=.4, look=(-.3, 0), tears=.3)])
S(ST[5] - .2, 'kurud', 1290, .95, [], post=chakra, fade=.3, pill=[('Akela Abhimanyu', 66, 330)])
S(w(5, 6) + .7, 'void', 1130, 1.05, [A('krishna', 540, 'flat', talk_='K', s=1.35, y=1720, brow=.3)], fade=.4, ov=lambda o, t, k, t0: place(o, verse(t, 5, [[''] * 7, ['क्व', 'ते', 'धर्मस्तदा', 'गतः']], '', '', 999), 60))
S(w(5, 11) - .3, 'kuru', 1160, 1.9, [A('krishna', 540, 'sad', talk_='K', tears=.6, look=(-.3, 0))])
S(ST[6] - .7, 'kurud', 1160, 1.8, [A('karnan', 540, 'cry', look=(0, .9), tilt=.08)], pill=[('Karna ka jawaab?', 76, 330, ST[6])])
S(w(6, 5), 'void', 1130, 1.0, [], post=lambda c, t, k, t0: (c.save(), c.identity_matrix(), dwar(c, W / 2, 1500, 1.5, .12 + .1 * sm(k * 2), t, '#A83A2E'), c.restore()), fade=.4, pill=[('Poori kahani YouTube par', 72, 330), ('@anjaneyaapp', 60, -480)])
def cues():
    dump('Karna teaser', [q(.3, 'heartbeat', .5), q(w(0, 6), 'thud', .5), q(w(1, 14), 'swell', .3), q(ST[3], 'wind', .3), q(ST[4], 'thud', .5), q(w(5, 7), 'ghanta', .6), q(ST[6] - .6, 'heartbeat', .5), q(w(6, 5), 'chimes', .5)], [bed_('kteas', 0, None, -30, .2, 1.5), bed_('om', w(5, 6) + .5, w(5, 11), -31)], ['Mahabharata, Karna Parva 91'])
MUS = (60, 0, [(0, .45, .4, 0), (2, .25, .55, 0), (4, .3, .6, 0), (6, .5, .55, .3)])
