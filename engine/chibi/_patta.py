# sona vs patta
def TZ(tl, L='sona', R='patta', y=1610, s=1.02):
    def f(c, t, k, t0):
        a = tl(t, t0) if callable(tl) else tl
        fL = (lambda c_: sona(c_)) if L == 'sona' else (lambda c_: put(c_, 0, krishna, t, bl(ex(mouth='smile', eyes='open', blush=.5), t), dict(shadow=0, armL=-.4, armR=.4), s=.62, y=6)) if L == 'krishna' else None
        fR = (lambda c_: tulsi(c_, 0, -26, 1, t)) if R == 'patta' else (lambda c_: sona(c_)) if R == 'sona' else (lambda c_: (sona(c_), tulsi(c_, 10, -120, .9, t))) if R == 'dono' else None
        taraazu(c, 540, y, s, a, fL, fR)
    return f
def mudaa(c, x, y, s=1, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); spath(c, [(-50, -34), (46, -40), (52, 34), (-46, 40)]); fs(c, '#FFFDF4', 5); line(c, [(0, -38), (2, 38)], '#D8D0BC', 4); ell(c, 24, 4, 9, 9); c.set_source_rgba(*rgb('#F29AB4')); c.fill(); c.restore()
S(0, 'palace', 1190, .98, [], post=TZ(lambda t, t0: lerp(-.85, -.7, .5 + .5 * math.sin(t * 2))), pill=[('Sona ya ek patta?', 80, 330)], still=1)
S(w(0, 9) - .1, 'palace', 1330, 1.7, [], post=lambda c, t, k, t0: (glow(c, 540, 1300, 460, '#C8F0A0', .5), tulsi(c, 540, 1300, 2.6, t)), pill=[('Sona ya ek patta?', 80, 330)], still=1)
S(w(0, 12) - .1, 'palace', 1190, .98, [], post=TZ(lambda t, t0: lerp(-.8, .85, sm((t - w(0, 13)) / .7))), pill=[('Patta jeeta?!', 84, 330, w(0, 14))])
S(ST[1] - .3, 'ghar', 1190, 1.3, [A('son', 540, 'happy')], post=lambda c, t, k, t0: ([(FS(c, x, 1440, 110, 100, 8, cc_, 6), line(c, [(x + 55, 1440), (x + 55, 1540)], '#F2C23C', 10), line(c, [(x, 1486), (x + 110, 1486)], '#F2C23C', 10)) for x, cc_ in ((120, '#C8503A'), (240, '#3A8EB8'), (770, '#7A5AB8'), (880, '#3E9A6E'))]), fade=.6, pill=[('Happy Birthday 🎂', 70, 330)])
S(w(1, 5) - .1, 'office', 1185, 1.35, [A('rich2', 330, 'happy', look=(.6, 0), pose=dict(armR=-1.1)), A('son', 750, 'happy', look=(-.6, .1))], post=lambda c, t, k, t0: (c.save(), c.translate(545, 1360), c.scale(1.2, 1.2), FS(c, -14, -70, 28, 140, 6, '#5A3A28', 5), ell(c, 0, 0, 36, 36), fs(c, '#F2C23C', 6), ell(c, 0, 0, 25, 25), fs(c, '#FFFDF4', 3), line(c, [(0, 0), (0, -15)], INK, 4), line(c, [(0, 0), (11, 4)], INK, 4), c.restore()))
S(w(1, 9) - .1, 'street', 1190, 1.35, [A('dost', 330, 'happy', look=(.6, 0), pose=dict(armR=-1.1)), A('son', 750, 'happy', look=(-.6, .1))], post=lambda c, t, k, t0: (FS(c, 460, 1330, 180, 110, 8, '#E0503A', 6), FS(c, 452, 1312, 196, 30, 6, '#C8402A', 5), txt(c, 'SHOES', 550, 1404, 40, '#FFFFFF')), pill=[('Sab mehenga', 70, 330, w(1, 12))])
S(ST[2] - .2, 'ghar', 1210, 1.45, [A('betu', 540, 'happy', look=(.2, -.5), s=1.0, pose=dict(armL=-.5, armR=.5))], post=lambda c, t, k, t0: mudaa(c, 540, 1420, .9), fade=.3, pill=[('Ek kaagaz', 72, 330, w(2, 8))])
S(ST[3] - .2, 'ghar', 1190, 1.35, [A('son', 720, 'flat', look=(.6, -.3), pose=dict(armR=-1.6)), A('betu', 320, 'soft', look=(.7, -.4), s=.95)], post=lambda c, t, k, t0: (phonep(c, 868, 1240, .55, .2, 1, t), mudaa(c, lerp(560, 690, sm((t - w(3, 4)) / .5)), lerp(1380, 1440, sm((t - w(3, 4)) / .5)), .6, .2) if t < w(3, 4) + .6 else None))
S(w(3, 8) - .1, 'ghar', 1230, 1.9, [A('betu', 540, 'sad', look=(.4, -.5), s=1.0, y=1540)])
S(ST[4] - .3, 'gharn', 1200, 1.4, [A('son', 330, 'soft', look=(.6, 0)), A('maa', 750, 'soft', look=(-.6, 0), pose=dict(armL=1.0))], fade=.5)
S(ST[5] - .3, 'palace', 1170, 1.7, [A('satya', 540, 'proud')], fade=.6, pill=[('Satyabhama', 62, 330)])
S(w(5, 6) - .1, 'palace', 1190, 1.35, [A('satya', 330, 'proud', look=(.7, 0), pose=dict(armR=-1.2)), A('krishna', 760, 'half', look=(-.6, 0), s=1.12)], pill=[('Sone se taulungi', 70, 330, w(5, 8))])
S(ST[6] - .2, 'palace', 1190, .98, [], post=TZ(lambda t, t0: 0 if t < w(6, 2) else -.8 * sm((t - w(6, 2)) / .6), 'krishna' , None))
S(w(6, 5) - .1, 'palace', 1190, .98, [A('satya', 1000, 'ok', look=(-.7, -.2), s=.8, y=1700)], post=TZ(lambda t, t0: -.8 + .06 * math.sin(t * 7) * clamp(1 - (t - w(6, 9))), 'krishna', 'sona'), pill=[('Hila tak nahi!', 80, 330, w(6, 11))])
S(EN[6] + .1, 'palace', 1165, 1.8, [A('satya', 540, 'shock', look=(-.3, 0), sweat=1)])
S(ST[7] - .1, 'palace', 1190, 1.35, [A('rukm', (330, 520), 'soft', walk=1, look=(.5, 0))], pill=[('Rukmini', 62, 330)], fade=.3)
S(w(7, 3) - .1, 'palace', 1230, 1.65, [A('rukm', 540, 'shut', pose=dict(armL=-.5, armR=.5))], post=lambda c, t, k, t0: tulsi(c, 540, 1400, .9, t), pre=lambda c, t, k, t0: glow(c, 540, 1300, 520, '#FFE08A', .45))
S(w(7, 9) - .1, 'palace', 1190, .98, [], post=TZ(-.8, 'krishna', 'dono'), pre=lambda c, t, k, t0: glow(c, 860, 1000, 460, '#C8F0A0', .4), pill=[('Bas prem se', 78, 330)])
S(ST[8] - .1, 'palace', 1190, .98, [], post=TZ(lambda t, t0: lerp(-.8, .85, sm((t - w(8, 2)) / .8)), 'krishna', 'dono'), pre=lambda c, t, k, t0: glow(c, 860, 1200, 560, '#FFE08A', .5 * k))
S(ST[9] - .5, 'gharn', 1165, 1.8, [A('son', 540, 'shock', look=(0, .5))], fade=.6)
S(w(9, 2) - .1, 'gharn', 1220, 1.6, [A('son', 540, 'sad', look=(0, .7), pose=dict(armL=-.5, armR=.5))], post=lambda c, t, k, t0: mudaa(c, 540, 1410, .85))
S(ST[10] - .2, 'gharn', 1190, 1.2, [], post=kaagaz, fade=.3)
def likha(c, t, k, t0): kaagaz(c, t, k, t0); c.save(); c.identity_matrix(); c.translate(540, 1110); c.rotate(.025); [txt(c, s_, 0, y_, 62, '#4A5AB8') for s_, y_, i_ in (('Papa, mere paas', 130, 0), ('12 rupaye hain.', 214, 3), ('Aap 1 din ki', 310, 6), ('chhutti le lo', 394, 10)) if t > w(11, i_)]; c.restore()
S(ST[11] - .1, 'gharn', 1190, 1.2, [], post=likha)
S(EN[11] + .2, 'gharn', 1165, 1.95, [A('son', 540, 'cry', look=(0, .5))])
S(ST[12] - .1, 'gharn', 1215, 1.6, [A('son', 620, 'shut', s=1.15, tilt=-.14, tears=.9, pose=dict(armL=1.2)), A('betu', 430, 'shut', s=.95, tilt=.16, pose=dict(armR=-1.0))], pre=lambda c, t, k, t0: glow(c, 540, 1250, 600, '#FFE08A', .4), fade=.4, pill=[('Sabse mehenga tohfa', 70, 330, w(12, 3))])
def EN_(t, **o): S(t, 'ghar', 1195, 1.25, [A('son', 700, 'happy', look=(-.5, .2)), A('betu', 370, 'happy', look=(.6, -.3), s=.98, pose=dict(armL=2.4, armR=-1.0))], **o)
EN_(ST[13] - .4, fade=.4, pill=[('Us papa ko bhejiye ❤', 72, 340)]); EN_(w(13, 6) - .1, pill=[('Jo abhi bhi daftar mein hain', 62, 340)]); EN_(EN[13] + .15, ov=lambda o, t, k, t0: cards(o, t, t0))
def cues():
    dump('Sona vs ek patta', [q(.3, 'shimmer', .5), q(w(0, 9), 'pop', .4), q(w(0, 13), 'swell', .4), q(w(0, 14) + .2, 'ghanta', .5), q(ST[1], 'chimes', .4), q(w(1, 5), 'pop', .35), q(w(1, 9), 'pop', .35), q(w(3, 8), 'heartbeat', .4), q(ST[5] - .2, 'bell', .4), q(w(6, 7), 'tock', .4), q(w(6, 8), 'tock', .4), q(w(6, 11), 'thud', .45), q(w(7, 3), 'shimmer', .4), q(w(8, 2), 'swell', .4), q(w(8, 2) + .7, 'ghanta', .5), q(w(9, 5), 'tock', .35), q(ST[11], 'heartbeat', .4), q(EN[11] + .2, 'chimes', .45), q(ST[13], 'pop', .4), q(EN[13] + .2, 'chimes', .4)],
        [bed_('patta', 0, None, -30, .2, 1.5), bed_('bansuri', w(7, 0), ST[9] - .3, -32, .8, 1.2), bed_('om', w(7, 3), ST[9] - .3, -34), bed_('bansuri', EN[11], None, -33, .8, 1.5)], ['Tulabhara: lok-parampara (Satyabhama, Rukmini)'])
MUS = (72, 2, [(0, .6, .3, .3), (1, .7, .15, .4), (3, .4, .35, 0), (4, .5, .3, .2), (6, .5, .45, .2), (7, .55, .5, .35), (8, .65, .6, .45), (9, .35, .4, 0), (11, .35, .5, 0), (12, .65, .6, .45), (13, .75, .6, .55)])
