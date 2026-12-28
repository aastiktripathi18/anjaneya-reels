# ---------------- shots (Ep 4: तीर या मरहम — Gita 17.15) ----------------
AX, KX = 400, 740
CAM = dict(WIDE=(560, 1190, 1.22), MED_A=(AX, 1240, 1.65), CU_A=(AX, 1215, 2.5), MED_K=(KX, 1240, 1.65), CU_K=(KX, 1215, 2.5),
           TWO=(570, 1280, 1.3), WIN=(540, 620, 1.6))
K_IN = EN[2] + 0.25
SHOTS = [(0.0, 'WIDE', 'hook'), (ST[1] - 0.1, 'MED_A', 'chat'), (Wd(1, 7) - 0.1, 'CU_A', 'angry'), (ST[2] - 0.15, 'MED_A', 'sad'),
         (Wd(2, 5) - 0.1, 'CU_A', 'confused'),
         (K_IN - 0.1, 'WIN', 'glow'), (K_IN + 0.8, 'TWO', 'arrive'), (ST[3] + 0.6, 'MED_K', 'shloka'), (Wd(3, 3) - 0.1, 'CU_A', 'listen'),
         (Wd(3, 5) - 0.1, 'MED_K', 'shloka2'), (ST[4] - 0.15, 'MED_K', 'speak'), (Wd(4, 14) - 0.1, 'CU_A', 'soften'),
         (ST[5] - 0.2, 'TWO', 'three'), (ST[6] - 0.2, 'MED_A', 'decide'), (ST[7] - 0.15, 'CU_A', 'ask'), (ST[8] - 0.15, 'TWO', 'together')]
def shot_at(t):
    cur = SHOTS[0]
    for s in SHOTS:
        if t >= s[0]: cur = s
    i = SHOTS.index(cur); end = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else DUR
    return cur, (t - cur[0]) / max(0.01, end - cur[0])

def acting(name, t, k):
    tA, tK = talk('A', t), talk('K', t)
    a = dict(eyes='open', mouth='talk' if tA > 0 else 'smile', talk=tA, base='smile', brow=0, look=(0, 0))
    ap = dict(armL=0.25, armR=-0.25, phone=1, armR_=0)
    ap['armR'] = -0.9
    kk = dict(eyes='open', mouth='talk' if tK > 0 else 'smile', talk=tK, base='smile', look=(-0.4, 0))
    kp = dict(armL=0.3, armR=-0.3)
    if name == 'hook': a.update(look=(0, 0), base='smile')
    if name == 'chat': a.update(look=(0.7, 0.5), base='flat', brow=0.3)
    if name == 'angry': a.update(brow=1, base='flat', look=(0.6, 0.5), eyes='open', blush=1.0)
    if name == 'sad': a.update(brow=-0.8, base='sad', look=(0, 0.3)); ap.update(armR=-0.4)
    if name == 'confused': a.update(brow=-1, base='flat', look=(-0.5, -0.4), sweat=0.9); ap.update(armR=-0.4)
    if name in ('glow', 'arrive'): a.update(eyes='wide', mouth='o', look=(0.9, -0.2), brow=-0.2); ap.update(armR=-0.3)
    if name == 'listen': a.update(eyes='wide', mouth='o', look=(0.9, 0), brow=0.2); ap.update(armR=-0.25)
    if name == 'soften': a.update(brow=-0.3, base='smile', look=(0.8, 0)); ap.update(armR=-0.25)
    if name == 'three': a.update(look=(0.8, 0), base='smile', brow=0.3); ap.update(armR=-0.25)
    if name == 'decide': a.update(brow=0.4, base='smile', look=(0.7, 0.5)); ap.update(armR=-0.9)
    if name == 'ask': a.update(base='smile', blush=0.75); ap.update(phone=0, armR=-2.2 if t > Wd(7, 8) else -0.25)
    if name == 'together':
        a.update(eyes='happy' if tA == 0 else 'open', base='smile', look=(0.5, 0)); ap.update(phone=0, armR=-2.5 + 0.3 * math.sin(t * 9))
        kk.update(eyes='happy', base='smile'); kp.update(armL=2.5 + 0.3 * math.sin(t * 9 + 1))
    if name == 'arrive': kk.update(eyes='closed' if t < ST[3] - 0.3 else 'open')
    if name in ('speak', 'three'): kk.update(eyes='open' if tK > 0 else 'happy')
    if blinkf(t, 3.1, 0.5) and a['eyes'] in ('open', 'wide'): a['eyes'] = 'closed'
    if blinkf(t, 3.9, 1.7) and kk['eyes'] in ('open', 'half'): kk['eyes'] = 'closed'
    return a, ap, kk, kp

def steam(c, t, k):   # angry steam puffs from his head
    if k <= 0: return
    for i in range(3):
        u = ((t * 1.6 + i / 3) % 1.0)
        for sd in (-1, 1):
            x = AX + sd * (70 + 30 * u); y = FLOOR - 1.1 * 470 - 160 * u
            ell(c, x, y, 18 + 20 * u, 14 + 16 * u); c.set_source_rgba(1, 1, 1, 0.75 * (1 - u) * k); c.fill()
