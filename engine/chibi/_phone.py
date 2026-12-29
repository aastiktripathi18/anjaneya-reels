# Beta phone kar raha tha
'''
S(0
'''
def two_(t0, mode='far'): pass
def sofaS(c, t, k, t0): sofa(c)
def sofaT(c, t, k, t0):    # child holding a phone, dad scrolling
    phonep(c, 330, 1326, .62, .1, 1, t)
def sofaT2(c, t, k, t0): phonep(c, 330, 1326, .62, .1, 1, t); phonep(c, 742, 1330, .62, -.1, 1, t)
def SO(t, m1, m2, post=None, bg='gharn', cy=1200, z=1.25, x1=330, x2=745, l1=(.6, -.3), l2=(0, .8), p1=None, p2=None, ta=None, tb=None, **o): S(t, bg, cy, z, [A('betak', x1, m1, s=.88, y=1512, look=l1, pose=p1, talk_=ta), A('son', x2, m2, s=1.1, y=1512, look=l2, pose=p2, talk_=tb)], pre=sofaS, **dict(dict(post=post) if post else {}, **o))
H1 = dict(armL=-.5, armR=.5)
SO(0, 'soft', 'flat', sofaT2, p1=H1, p2=H1, pill=[('Saamne baithkar phone?!', 72, 330)], still=1)
SO(w(0, 5) - .1, 'soft', 'shock', sofaT2, p1=H1, p2=H1, cy=1185, z=1.4, l2=(-.7, .2), pill=[('Saamne baithkar phone?!', 72, 330)], still=1)
SO(ST[1] - .2, 'soft', 'flat', sofaT2, p1=H1, p2=H1, z=1.05, pill=[('1 haath ki doori', 66, 330, w(1, 9))])
S(w(1, 14) - .1, 'gharn', 1200, 1.4, [], ov=lambda o, t, k, t0: at(o, callcard('Beta', 'Calling...', sm((t - t0) / .15)), 540, 1120))
SO(ST[2] - .1, 'soft', 'ok', None, p1=H1, tb='S', l2=(-.7, .2), cy=1185, z=1.4)
S(ST[3] - .15, 'gharn', 1235, 2.05, [A('betak', 540, 'sad', talk_='C', look=(.5, -.4), s=1.0, y=1540)], pre=sofaS)
S(ST[4] - .2, 'gharn', 1155, 1.85, [A('son', 540, 'shock', look=(-.4, .5))], fade=.3)
S(w(4, 5) - .1, 'gharn', 1200, 1.4, [], pre=lambda c, t, k, t0: vig_(c, .4), ov=lambda o, t, k, t0: at(o, screen('msg' if t < w(4, 7) else 'reel' if t < w(4, 9) else 'reel2', sm((t - t0) / .15)), 540, 1120))
S(w(4, 14) - .1, 'gharn', 1230, 1.45, [A('betak', 540, 'sad', look=(.6, -.5), s=.95, y=1560)], pre=lambda c, t, k, t0: vig_(c, .3), fade=.3)
S(ST[5] - .3, 'gharn', 1155, 1.8, [A('son', 540, 'sad', look=(0, .6))], pre=lambda c, t, k, t0: vig_(c, .35), fade=.4)
S(ST[6] - .3, 'palace', 1185, 1.1, [A('rajab', 540, 'soft', s=1.15)], pre=lambda c, t, k, t0: throne(c, 820, 1500), fade=.7, pill=[('Raja Bharat', 64, 330)])
S(w(6, 6) - .1, 'forest', 1200, 1.3, [A('rishib', (380, 540), 'shut', walk=1)], fade=.5)
def bah(c, t, k, t0): c.rectangle(-900, 1500, 2900, 700); lin(c, 0, 1500, 0, 1900, [(0, '#6EB4D0', 1), (1, '#2A5E8E', 1)]); c.fill(); [line(c, [(x_, y_), (x_ + 110, y_)], '#DDF2F8', 6) for x_, y_ in [((a * 1700 - 300 + t * 160) % 1700 - 300, 1520 + b * 300) for a, b, d in RND[160:182]]]; put(c, lerp(80, 620, k), deer, t, ex(eyes='wide', brow=-.9, mouth='sad', tears=.6), dict(lie=1), s=.95, y=1610 + 12 * math.sin(t * 4)); c.rectangle(-900, 1590, 2900, 600); c.set_source_rgba(*rgb('#3A7EA8', .62)); c.fill()
S(ST[7] - .3, 'forest', 1290, 1.1, [], post=bah, fade=.5)
S(w(7, 11) - .1, 'forest', 1210, 1.35, [A('rishib', 350, 'soft', look=(.6, .5), pose=dict(armR=-.8)), A('deer', 740, 'soft', s=1.0, look=(-.6, -.3))], fade=.3)
S(ST[8] - .2, 'forest', 1210, 1.35, [A('rishib', 350, 'happy', look=(.6, .4), pose=dict(armR=-1.0)), A('deer', 740, 'happy', s=1.0)])
S(w(8, 4) - .1, 'forest', 1200, 1.3, [A('rishib', (240, 420), 'soft', look=(.7, .3), walk=1), A('deer', (600, 800), 'happy', s=1.0, pose=dict(run=1))], fade=.25)
S(w(8, 8) - .1, 'void', 1150, 1.5, [A('rishib', 540, 'shut')], post=lambda c, t, k, t0: [(c.push_group(), put(c, 540 + 290 * math.cos(a + t * .5), deer, t, ex(eyes='happy', mouth='smile'), {}, s=.5, y=1190 + 230 * math.sin(a + t * .5)), c.pop_group_to_source(), c.paint_with_alpha(.85 * sm(k * 3))) for a in (0, 1.57, 3.14, 4.71)], fade=.4)
S(ST[9] - .3, 'palace', 1200, 1.0, [], pre=lambda c, t, k, t0: (throne(c, 540, 1520), vig_(c, .3)), fade=.4, pill=[('Poora raaj chhoda', 64, 330)])
S(w(9, 5) - .1, 'forest', 1300, 1.7, [A('deer', 540, 'soft', s=1.05)], fade=.3, pill=[('1 hiran mein atke', 64, 330)])
S(w(9, 11) - .1, 'forest', 1330, 1.25, [A('deer', 800, 'cry', s=1.0, look=(-.6, .4))], pre=lambda c, t, k, t0: (vig_(c, .4), glow(c, 540, 1300, 560, '#FFE08A', .3)), post=lambda c, t, k, t0: put(c, 660, rishi_b, t, ex(eyes='half', mouth='smile', look=(.7, 0), tears=.5), dict(shadow=0), s=1.0, y=1560, rot=-1.45), fade=.4)
def pocket(c, t, k, t0): put(c, 540, son, t, bl(ex(brow=-.5, mouth='flat', look=(0, .9)), t), dict(armR=-.25), s=1.2, y=1600); phonep(c, 620, 1424, .62, .06, 1, t); FS(c, 576, 1428, 92, 56, 10, SON['shirtS'], 5); (put(c, 640, deer, t, ex(eyes='happy', mouth='smile'), dict(shadow=0), s=.42, y=1396 - 20 * sm((t - w(10, 3)) / .4)), FS(c, 576, 1428, 92, 56, 10, SON['shirtS'], 5)) if t > w(10, 3) else None
S(ST[10] - .4, 'gharn', 1225, 1.65, [], post=pocket, fade=.6, pill=[('Hamara hiran?', 76, 330)])
S(ST[11] - .2, 'ghar', 1210, 1.35, [A('son', 740, 'soft', look=(-.6, .5), pose=dict(armL=1.1))], pre=lambda c, t, k, t0: (table(c, 170, 560, 1500), phonep(c, lerp(600, 370, sm(k * 1.6)), lerp(1360, 1440, sm(k * 1.6)), .9, 0, 0, t)), fade=.3, pill=[('Phone doosre kamre mein', 66, 330)])
SO(w(11, 6) - .1, 'ok', 'soft', None, l1=(.7, -.2), l2=(-.7, .3), x2=690, x1=370, cy=1190, z=1.3, bg='ghar', fade=.4)
SO(ST[12] - .1, 'ok', 'soft', None, l1=(.7, -.2), l2=(-.7, .3), x2=690, x1=370, cy=1185, z=1.5, bg='ghar', tb='S')
S(ST[13] - .15, 'ghar', 1240, 2.05, [A('betak', 540, 'joycry', talk_='C', look=(.4, -.4), s=1.0, y=1540)], pre=sofaS)
S(w(13, 3) + .5, 'ghar', 1235, 1.6, [A('son', 640, 'shut', s=1.15, y=1545, tilt=-.14, tears=.8, pose=dict(armL=1.2)), A('betak', 440, 'shut', s=.95, y=1545, tilt=.16, pose=dict(armR=-1.0))], pre=sofaS, fade=.3)
def EN_(t, **o): SO(t, 'happy', 'happy', None, l1=(.5, -.2), l2=(-.5, .3), x2=690, x1=370, cy=1200, z=1.2, bg='ghar', **o)
EN_(ST[14] - .4, pill=[('Aaj raat: 1 ghanta bina phone', 64, 340)], fade=.4); EN_(w(14, 9) - .1, pill=[('Kiska hiran jeb mein hai? 😅', 66, 340)]); EN_(EN[14] + .15, ov=lambda o, t, k, t0: cards(o, t, t0))
def cues():
    dump('Beta saamne baithkar phone kar raha tha', [q(.3, 'bell', .45), q(1.0, 'bell', .35), q(w(1, 14), 'bell', .5), q(ST[4], 'thud', .4), q(w(4, 5), 'pop', .4), q(w(4, 7), 'swipe', .4), q(w(4, 9), 'swipe', .4), q(w(4, 14), 'heartbeat', .4), q(ST[6] - .3, 'chimes', .4), q(ST[7], 'wind', .3), q(w(8, 8), 'shimmer', .4), q(w(9, 11), 'heartbeat', .5), q(w(10, 3), 'pop', .5), q(ST[11] + .4, 'tock', .5), q(ST[13] + .3, 'chimes', .4), q(w(14, 9), 'pop', .4), q(EN[14] + .2, 'chimes', .4)],
        [bed_('phone', 0, None, -30, .2, 1.5), bed_('om', w(6, 6), ST[10] - .4, -35), bed_('bansuri', w(6, 6), ST[9], -34, .8, 1.2), bed_('bansuri', ST[13], None, -34, .8, 1.5)], ['Shrimad Bhagavatam 5.8'])
MUS = (68, 1, [(0, .55, .1, .1), (4, .35, .4, 0), (6, .55, .4, .2), (9, .35, .55, 0), (10, .4, .3, 0), (11, .55, .4, .2), (13, .7, .55, .45), (14, .7, .55, .5)])
