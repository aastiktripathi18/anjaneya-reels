def teer(c, t, k, t0):
    u = out3(at_(t, .25, .6)); c.save(); c.translate(lerp(1250, 740, u) + 5 * math.sin(t * 47), 1085 + 3 * math.sin(t * 39)); c.scale(-1.7, 1.7); arrow_(c, 0, 0, 1); c.restore()
def pahiya(c, t, k, t0): u = out3(at_(t, t0 + .05, t0 + .35)); shake_(c, t, t0 + .3, 14, .35); rath(c, 700, 1590 + 40 * u, 1.2, t, 1)
S(0, 'kurud', 1130, 1.45, [A('karnan', 440, 'shock', look=(.9, 0), tears=.7, brow=-.9, s=1.25, y=1590)], post=teer, pill=P_('Bas 5 minute bache the', 72), still=1)
S(w(0, 6), 'kurud', 1230, 1.15, [A('karnan', 220, 'cry', look=(.6, .4))], pre=pahiya, pill=P_('Bas 5 minute bache the', 72), still=1)
KEEP = ST[1] - .2; FX_ += [(.24, 'whoosh', -13), (.75, 'heartbeat', -13), (1.75, 'heartbeat', -14), (w(0, 6) + .25, 'slam', -12)]
