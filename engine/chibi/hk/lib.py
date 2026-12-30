FX_ = []
def at_(t, a, b): return clamp((t - a) / max(1e-6, b - a))
def out3(u): return 1 - (1 - clamp(u)) ** 3
def shake_(c, t, t1, amp=16, d=.35):
    v = clamp(1 - (t - t1) / d) if t >= t1 else 0; c.translate(amp * v * math.sin(t * 90), amp * v * math.cos(t * 77))
def burst(c, x, y, u, col='#FFF3B0', r0=70, r1=210, n=11, w_=13):
    if not 0 < u < 1: return
    for i in range(n): a = i * math.tau / n + .3; r_ = lerp(r0, r1, out3(u)); line(c, [(x + math.cos(a) * r_ * .75, y + math.sin(a) * r_ * .75), (x + math.cos(a) * r_, y + math.sin(a) * r_)], col, w_ * (1 - u) + .5)
def ln(c, pts, col, w_): c.move_to(*pts[0]); [c.line_to(*p_) for p_ in pts[1:]]; c.set_source_rgba(*rgb(col)); c.set_line_width(w_); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
if 'line' not in globals(): line = ln
def P_(tx, sz=74): return [(tx, sz, 330)]
