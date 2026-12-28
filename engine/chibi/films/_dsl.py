# ---------- table-driven shots ----------
MO = dict(ok={}, happy=dict(eyes='happy', mouth='grin', blush=.6), soft=dict(mouth='smile', brow=-.4, blush=.5), sad=dict(brow=-.9, mouth='sad', look=(0, .4)), cry=dict(brow=-1, mouth='sad', tears=.9), joycry=dict(brow=-.7, mouth='smile', tears=.9, blush=.7), shock=dict(eyes='wide', mouth='o', brow=-.7), flat=dict(mouth='flat'), angry=dict(brow=.9, mouth='flat', blush=.1), shut=dict(eyes='closed', mouth='smile'), half=dict(eyes='half', mouth='smile'), proud=dict(brow=.6, mouth='grin'))
CAST = dict(son=(son, ()), yson=(yson, ()), papa=(papa, ()), krishna=(krishna, ()), ram=(ram, ()), sudama=(sudama, ()), vidur=(vidur, ()), arjunm=(arjun, ()))
for k_ in WO: CAST[k_] = (woman, (k_,))
BG = dict(home=lambda c, t: home(c, t), hut=hut, night=night, palace=palace, forest=forest, street=street, dusk=lambda c, t: street(c, t, 0, 1), door=frontdoor, ndoor=lambda c, t: frontdoor(c, t, 0), none=lambda c, t: None)
def void_(c, t): c.save(); c.identity_matrix(); void(c, t, 1); glow(c, W / 2, H * .65, 680, '#FFE08A', .5); c.restore()
BG['void'] = void_
def act(c, t, k, name, x, mood='ok', talk_=None, pose=None, s=1.15, y=None, look=None, rot=0, walk=0, a=1, **e_):
    fn, extra = CAST[name]; d = ex(**dict(MO[mood], **e_))
    if look: d['look'] = look
    if talk_:
        v = talk(talk_, t); d['talk'] = v
        if v > 0: d['mouth'] = 'talk'; d['eyes'] = 'open' if d['eyes'] in ('closed',) else d['eyes']
    if isinstance(x, tuple): x = lerp(x[0], x[1], sm(k) if not walk else k)
    yy_ = (FLOOR if y is None else y) - (abs(math.sin(t * 5.5)) * 10 if walk else 0); P_ = dict(pose or {})
    if walk: P_.setdefault('armL', .4 * math.sin(t * 5.5)); P_.setdefault('armR', .4 * math.sin(t * 5.5))
    if a < 1: c.push_group()
    put(c, x, fn, t, bl(d, t, x * .01), P_, *extra, s=s, y=yy_, rot=rot)
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
SH = []
def S(t, bg, cy=1180, z=1.4, acts=(), **o): SH.append((max(0, t), bg, cy, z, acts, o))
def w(l, i): return Wd(l, i) - .1
def drawshot(i, t, tcl=None):
    t0, bg, cy, z, acts, o = SH[i]; end = SH[i + 1][0] if i + 1 < len(SH) else DUR; k = clamp((t - t0) / max(.01, end - t0)); s, c = new(); cam(c, o.get('cx', 540), cy, z * (1 + o.get('push', .03) * sm(k))); BG[bg](c, t)
    if 'pre' in o: o['pre'](c, t, k, t0)
    for a_ in acts: a_ = dict(a_); act(c, t, k, a_.pop('n'), a_.pop('x'), a_.pop('m', 'ok'), **a_)
    if 'post' in o: o['post'](c, t, k, t0)
    out = arr(s)
    return o['em'](out, t, k, t0) if 'em' in o else out
def A(n, x=540, m='ok', **o): return dict(n=n, x=x, m=m, **o)
PILLY = 330
def frame(t):
    i = max(j for j, s_ in enumerate(SH) if t >= s_[0]); t0, bg, cy, z, acts, o = SH[i]; end = SH[i + 1][0] if i + 1 < len(SH) else DUR; k = clamp((t - t0) / max(.01, end - t0)); out = drawshot(i, t); f_ = o.get('fade', 0)
    if f_ and t - t0 < f_ and i: out = cv2.addWeighted(out, sm((t - t0) / f_), drawshot(i - 1, t0 - 1e-3), 1 - sm((t - t0) / f_), 0)
    if VIG is not None: out = cv2.multiply(out, VIG, scale=1 / 255); out[..., 3] = 255
    for pl in o.get('pill', ()):
        tx, sz, y_, *r = pl; ta = r[0] if r else t0; out = place(out, pill(tx, sm((t - ta) / .25) if not o.get('still') else 1, sz, **(dict(bg=YEL, h=int(sz * 2.55)) if y_ >= 0 else {})), abs(y_))
    if 'ov' in o: out = o['ov'](out, t, k, t0)
    if t > DUR - .5: out = cv2.convertScaleAbs(out, alpha=clamp((DUR - t) / .5))
    return finish(out, t, 'x', () if not o.get('nocap') else ('x',))
def cards(out, t, t0): return place(out, app_card(sm((t - t0) / .2)), 330)
