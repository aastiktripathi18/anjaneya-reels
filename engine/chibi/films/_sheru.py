# Swarg ya ek kutta
def tower(c, t):
    street(c, t); c.rectangle(-900, -600, 2900, 2030); lin(c, 0, 200, 0, 1430, [(0, '#8CCBEE', 1), (1, '#FDEBC4', 1)]); c.fill(); rrect(c, 230, 480, 620, 960, 14); fs(c, '#C8D4E4', 8)
    for r in range(8): [(rrect(c, 280 + j * 134, 530 + r * 104, 96, 66, 6), fs(c, '#FFE6A8' if (r * 3 + j) % 4 == 0 else '#8FB8D8', 4)) for j in range(4)]
    rrect(c, 440, 1300, 200, 140, 8); fs(c, '#5A6A7E', 6); rrect(c, 380, 1262, 320, 42, 8); fs(c, '#3E4A5E', 5)
BG['tower'] = tower
def carin(c, t):
    c.rectangle(-900, -600, 2900, 3400); c.set_source_rgba(*rgb('#3A3440')); c.fill(); rrect(c, 60, 760, 960, 420, 90); c.save(); c.clip_preserve(); c.new_path(); c.translate(0, -330); street(c, t, t * 240, 1); c.restore(); rrect(c, 60, 760, 960, 420, 90); c.set_source_rgba(*rgb('#1E1A24')); c.set_line_width(26); c.stroke(); rrect(c, 90, 1200, 900, 700, 80); fs(c, '#8A5A4A', 8); line(c, [(540, 1230), (540, 1900)], '#6A4236', 8)
BG['carin'] = carin
def dash(c, t, k, t0): rrect(c, -200, 1500, 1500, 700, 60); fs(c, '#2A2630', 9); c.save(); c.translate(540, 1570); c.rotate(.12 * math.sin(t * 1.7)); ell(c, 0, 0, 190, 170); c.set_source_rgba(*rgb('#121016')); c.set_line_width(36); c.stroke(); ell(c, 0, 0, 46, 42); fs(c, '#3A3642', 6); [line(c, [(sd * 46, 0), (sd * 178, 0)], '#121016', 22) for sd in (-1, 1)]; c.restore(); [(ell(c, sd * 160 + 540, 1500, 32, 30), fs(c, SON['skin'], 5)) for sd in (-1, 1)]
def fseat(c, t, k, t0): [(rrect(c, x, 1490, 470, 700, 90), fs(c, '#6A4236', 9), rrect(c, x + 120, 1400, 230, 130, 50), fs(c, '#7A4E40', 8)) for x in (-90, 700)]
def nroad(c, t): street(c, t, 0, 1); dim(c, .06, .04, .2, .35)
BG['nroad'] = nroad
def drive(c, t, k, t0, d=1): carside(c, lerp(300, 760, k) if d > 0 else lerp(760, 300, k), 1650, .95 , t * 8)
def drive2(c, t, k, t0): x = lerp(860, 260, k); c.save(); c.translate(2 * x, 0); c.scale(-1, 1); carside(c, x, 1650, .95, t * 8); c.restore(); glow(c, x - 420, 1540, 260, '#FFF3C0', .5)
def mirror(c, t, k, t0):
    dim(c, .08, .06, .12, .72); c.save(); c.identity_matrix(); line(c, [(540, 0), (540, 700)], '#23202A', 40); rrect(c, 70, 700, 940, 520, 150); c.save(); c.clip_preserve(); c.new_path(); c.save(); c.translate(-90, -440); c.scale(1.18, 1.18); street(c, t, 0, 1); c.restore(); put(c, 540, dogcollar, t, ex(eyes='wide', brow=-.9, mouth='sad', tears=.5), dict(run=1), s=lerp(1.0, .62, sm(k)), y=lerp(1170, 1090, sm(k))); c.restore(); rrect(c, 70, 700, 940, 520, 150); c.set_source_rgba(*rgb('#23202A')); c.set_line_width(34); c.stroke(); c.restore()
def crownsnow(n): 
    def f(c, t, k, t0):
        for i in range(n): c.save(); c.translate(150 + i * 200, 1640 + 46 * (i % 2)); c.rotate(-.25 + .13 * i); c.scale(.72, .72); c.translate(0, -HEAD_Y + 90); crown(c, gem=('#D2343E', '#2E8ACB', '#2EA06A', '#8E5AB0', '#E0608A')[i], s=1 if i < 4 else .8); c.restore(); ell(c, 150 + i * 200, 1650 + 46 * (i % 2), 92, 20); c.set_source_rgba(1, 1, 1, 1); c.fill()
        [(ell(c, 100 + i * 84, 1530 + 14 * (i % 2), 18, 8), c.set_source_rgba(*rgb('#9FB2D2')), c.fill()) for i in range(12)]
    return f
def board(c, t, k, t0): c.save(); c.identity_matrix(); rrect(c, 250, 840, 580, 520, 40); fs(c, '#FFF8E8', 10); c.restore(); put(c, 540, dogcollar, t, ex(brow=-.9, mouth='sad'), {}, s=.9, y=1310); c.save(); c.identity_matrix(); ell(c, 540, 1090, 215, 215); c.set_source_rgba(*rgb('#D2343E')); c.set_line_width(34); c.stroke(); line(c, [(392, 940), (688, 1240)], '#D2343E', 34); c.restore()
S(0, 'swarg', 1190, 1.05, [A('yudhiv', 400, 'flat', look=(.4, 0), s=1.15, y=1600), A('dogy', 760, 'soft', s=.95, y=1610)], pill=[('Swarg ya kutta?', 72, 330)], still=1)
S(w(0, 6), 'swarg', 1165, 1.75, [A('yudhiv', 540, 'flat', brow=.4)], pill=[('Swarg ya kutta?', 72, 330)], still=1)
S(w(0, 14), 'swarg', 1290, 1.7, [A('dogy', 540, 'soft', s=1.2)], pill=[('Swarg ya kutta?', 72, 330)], still=1)
S(ST[1] - .2, 'carin', 1165, 1.45, [A('son', 540, 'sad', look=(-.5, 0), y=1640)], post=dash, fade=.5)
S(w(1, 9), 'ndoor', 1280, 1.35, [A('dog', 540, 'sad', look=(0, -.3), s=1.05)], pill=[('Sheru', 72, 330, w(1, 10))])
S(ST[2] - .2, 'tower', 1000, .98, [], fade=.4)
S(w(2, 6), 'tower', 1000, .98, [], post=board, pill=[('Kutte allowed nahi', 64, 380, w(2, 10))])
S(ST[3] - .2, 'dusk', 1290, 1.0, [], post=drive, fade=.3)
S(w(3, 3), 'none', 1000, 1.0, [], post=mirror)
S(w(3, 11), 'nroad', 1290, 1.3, [A('dog', (420, 540), 'cry', s=1.0, y=1640, look=(.3, -.2), pose=dict(run=0))], fade=.2)
S(w(3, 14), 'nroad', 1230, .92, [A('dog', 540, 'cry', s=.72, y=1640)], fade=.8, push=-.05)
S(ST[4] - .4, 'himalaya', 1230, 1.1, [A('yudhiv', (300, 440), 'sad', look=(.6, 0), walk=1, s=1.0), A('dogy', (560, 730), 'soft', s=.7, y=1580, look=(-.5, -.4))], fade=.7, pill=[('Mahabharat', 58, -330)])
S(w(4, 11), 'himalaya', 1390, 1.0, [], post=crownsnow(4), fade=.4)
S(w(4, 16), 'himalaya', 1390, 1.0, [], post=crownsnow(5))
S(w(4, 18), 'himalaya', 1310, 1.6, [A('dogy', (440, 620), 'soft', s=1.0, look=(.4, -.5))], fade=.3)
S(ST[5] - .3, 'swarg', 1180, 1.25, [A('indra', 540, 'soft', talk_='I', pose=dict(armL=1.0, armR=-1.0), y=1600)], fade=.5)
S(w(5, 8), 'swarg', 1170, 1.7, [A('indra', 540, 'flat', talk_='I', look=(.6, .8))])
S(ST[6] - .2, 'swarg', 1160, 1.8, [A('yudhiv', 540, 'flat', talk_='Y', look=(-.3, 0), brow=.4)])
S(w(6, 5), 'swarg', 1230, 1.3, [A('yudhiv', 400, 'soft', talk_='Y', look=(.6, .6), s=1.15, y=1600, pose=dict(armR=-.9)), A('dogy', 700, 'joycry', look=(-.6, -.6), s=.95, y=1610)])
S(ST[7] - .2, 'swarg', 1270, 1.6, [A('dogy', 540, 'shut', s=1.15)], post=lambda c, t, k, t0: glow(c, 540, 1330, 200 + 500 * k, '#FFF3C0', .3 + .6 * k), fade=.3)
S(w(7, 7), 'void', 1130, 1.0, [A('dharma', 540, 'half', s=1.35, y=1720)], fade=.7, pill=[('Swayam Dharma', 66, 330)])
S(ST[8] - .1, 'void', 1150, 1.45, [A('dharma', 540, 'soft', talk_='K', s=1.3, y=1650)])
S(ST[9] - .5, 'carin', 1165, 1.5, [A('girl', 540, 'cry', talk_='C', look=(.2, -.5), y=1640, s=1.05)], post=fseat, fade=.6)
S(EN[9] + .1, 'carin', 1160, 1.65, [A('son', 540, 'cry', look=(0, .3), y=1640)], post=dash)
S(w(10, 1), 'dusk', 1290, 1.0, [], post=drive2, fade=.2)
S(ST[11] - .3, 'nroad', 1230, 1.0, [A('dog', 540, 'sad', s=.8, y=1640)], fade=.5)
S(w(11, 5), 'nroad', 1330, 1.7, [A('dog', 540, 'cry', y=1620, look=(-.3, -.1))])
S(w(11, 8), 'nroad', 1330, 1.7, [A('dog', 540, 'joycry', y=1620, look=(-.7, -.2), pose=dict(wag=14))], post=lambda c, t, k, t0: glow(c, 150, 1300, 700 * k + 100, '#FFF3C0', .55))
S(w(11, 13) - .1, 'nroad', 1280, 1.5, [A('son', 430, 'joycry', look=(.6, .5), s=1.05, y=1690, tilt=.12, pose=dict(armR=-1.15)), A('dog', 690, 'happy', s=1.0, y=1680, tilt=-.12, pose=dict(wag=16))], fade=.4)
S(EN[11] + .3, 'nroad', 1280, 1.75, [A('son', 460, 'shut', s=1.05, y=1690, tilt=.2, tears=.8, pose=dict(armR=-1.25)), A('dog', 660, 'shut', s=1.0, y=1680, tilt=-.16, pose=dict(wag=16))])
S(ST[12] - .3, 'tower', 1000, .98, [], fade=.4)
S(w(12, 5), 'door', 1215, 1.12, [A('son', 250, 'happy', look=(.6, 0), s=1.0), A('girl', 820, 'happy', s=.8, look=(-.6, .3)), A('dog', 540, 'happy', s=.85, y=1640, pose=dict(wag=14))], fade=.5)
S(ST[13] - .3, 'heaven', 1100, 1.0, [], fade=.6)
S(w(13, 7), 'door', 1330, 1.5, [A('dog', 540, 'happy', s=1.1, y=1590, pose=dict(wag=16))], fade=.6)
def EN_(t, **o): S(t, 'door', 1215, 1.12, [A('son', 250, 'happy', look=(.6, .3), s=1.0), A('girl', 820, 'happy', s=.8, look=(-.6, .3)), A('dog', 540, 'happy', s=.85, y=1640, pose=dict(wag=14))], **o)
EN_(ST[14] - .5, fade=.4); EN_(w(14, 7), pill=[('Uska naam likhiye ❤', 72, 340)]); EN_(EN[14] + .15, ov=lambda o, t, k, t0: cards(o, t, t0))
def cues():
    dump('Swarg chhod diya ek kutte ke liye', [q(.3, 'shimmer', .4), q(w(2, 10), 'thud', .4), q(w(3, 3), 'swipe', .3), q(w(3, 14), 'heartbeat', .5), q(ST[4] - .4, 'wind', .4), q(ST[5] - .3, 'chimes', .4), q(ST[7], 'shimmer', .5), q(w(7, 7), 'ghanta', .5), q(w(10, 1), 'swipe', .4), q(w(11, 8), 'shimmer', .4), q(w(11, 13), 'chimes', .5), q(w(12, 5), 'chimes', .35), q(w(13, 7), 'shimmer', .4), q(w(14, 7), 'pop', .4), q(EN[14] + .2, 'chimes', .4)],
        [bed_('sheru', 0, None, -30, .2, 1.5), bed_('om', w(7, 7) - .2, ST[9] - .5, -33), bed_('bansuri', ST[7], ST[9] - .5, -32, .8, 1.2), bed_('bansuri', w(11, 8), ST[13], -34, .8, 1.2)], ['Mahabharata, Mahaprasthanika Parva 3'])
MUS = (62, 3, [(0, .5, .2, 0), (1, .5, .3, 0), (3, .4, .45, 0), (4, .5, .4, .2), (6, .5, .5, .3), (7, .3, .5, 0), (8, .5, .5, .4), (9, .3, .4, 0), (11, .55, .5, .3), (12, .7, .6, .5), (14, .7, .6, .55)])
