
# ---------------- Ep 4 overlays ----------------
def phone_chat(msgs, k):
    """Big phone on screen with chat bubbles. msgs = [(side 'L'/'R', text, appear 0..1)]"""
    key = ('chat', tuple((m[0], m[1], round(min(m[2], 1), 1)) for m in msgs), round(min(k, 1), 2))
    if key in _cache: return _cache[key]
    im = Image.new('RGBA', (W, 1100), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = 0.75 + 0.25 * (1 - (1 - min(1, k)) ** 3)
    pw, ph = 640 * s, 1000 * s; x0, y0 = W / 2 - pw / 2, 550 - ph / 2
    d.rounded_rectangle((x0 + 10, y0 + 14, x0 + pw + 10, y0 + ph + 14), radius=int(70 * s), fill=(30, 10, 26, 120))
    d.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), radius=int(70 * s), fill=(30, 28, 40, 255), outline=(58, 34, 24, 255), width=8)
    d.rounded_rectangle((x0 + 24 * s, y0 + 24 * s, x0 + pw - 24 * s, y0 + ph - 24 * s), radius=int(52 * s), fill=(250, 240, 230, 255))
    if s > 0.97:
        d.rounded_rectangle((x0 + 24, y0 + 24, x0 + pw - 24, y0 + 150), radius=52, fill=(238, 122, 60, 255))
        d.rectangle((x0 + 24, y0 + 100, x0 + pw - 24, y0 + 150), fill=(238, 122, 60, 255))
        d.text((x0 + pw / 2, y0 + 95), 'कॉलेज गैंग', font=F(46), fill=(255, 255, 255, 255), anchor='mm')
        y = y0 + 200
        for side, txt, a in msgs:
            if a <= 0: continue
            f = F(42); tw = min(440, d.textlength(txt.replace('🔥', '').replace('😏', '').replace('🙏', '').replace('❤️', ''), font=f) + 80)
            bx = x0 + 60 if side == 'L' else x0 + pw - 60 - tw; col = (255, 255, 255, 255) if side == 'L' else ((255, 120, 90, 255) if 'जीनियस' in txt else (255, 211, 120, 255))
            d.rounded_rectangle((bx, y, bx + tw, y + 110), radius=36, fill=col, outline=(58, 34, 24, 255), width=4)
            text_with_emoji(d, im, (bx + tw / 2, y + 55), txt, f, (58, 34, 24, 255))
            y += 150
    out = to_bgra(im); _cache[key] = out; return out
def reactions(t, t0):
    em = [('😠', 120, 520), ('😤', 860, 600), ('😒', 180, 1000), ('😠', 900, 1050), ('🙄', 520, 420)]
    im = Image.new('RGBA', (W, 1300), (0, 0, 0, 0)); any_ = False
    for i, (ch, x, y) in enumerate(em):
        k = sm((t - t0 - i * 0.18) / 0.2)
        if k <= 0: continue
        any_ = True; sz = int(120 * (0.6 + 0.4 * k) + 6 * math.sin(t * 6 + i)); e = emoji_img(ch, max(20, sz))
        im.alpha_composite(e, (int(x - e.width / 2), int(y - e.height / 2)))
    return to_bgra(im) if any_ else None
def checklist(items, t):
    """items: [(label, appear_time)] — gold card with ticks"""
    n = sum(1 for _, ta in items if t >= ta)
    if n == 0: return None
    key = ('chk', tuple(l for l, _ in items), n)
    if key not in _cache:
        im = Image.new('RGBA', (W, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((150 + 8, 20 + 10, 930 + 8, 500 + 10), radius=50, fill=(30, 10, 26, 110))
        d.rounded_rectangle((150, 20, 930, 500), radius=50, fill=(255, 248, 236, 255), outline=(58, 34, 24, 255), width=7)
        for i, (lab, _) in enumerate(items[:n]):
            y = 110 + i * 140; d.ellipse((210, y - 45, 300, y + 45), fill=(61, 190, 110, 255), outline=(58, 34, 24, 255), width=5)
            d.line((228, y, 250, y + 22, 284, y - 22), fill=(255, 255, 255, 255), width=12, joint='curve')
            d.text((340, y), lab, font=F(66), fill=(58, 34, 24, 255), anchor='lm')
        _cache[key] = to_bgra(im)
    return _cache[key]

# ---------------- frame ----------------
def frame(t):
    (st, cam, name), k = shot_at(t)
    cx, cy, z = CAM[cam]; z *= 1 + 0.035 * sm(k)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
    arrived = t >= K_IN + 0.8
    divine = sm((t - K_IN) / 1.2) * (1 - 0.6 * sm((t - ST[4]) / 1.0))
    room(c, t, divine)
    a, ap, kk, kp = acting(name, t, k)
    if cam != 'WIN': c.save(); c.translate(AX, FLOOR); c.scale(1.1, 1.1); arjun(c, t, a, ap); c.restore()
    if name == 'angry': steam(c, t, sm(k * 4))
    if arrived:
        pop = sm((t - K_IN - 0.8) / 0.35); sc = 1.1 * (0.3 + 0.7 * pop + 0.08 * math.sin(pop * math.pi))
        c.save(); c.translate(KX, FLOOR); c.scale(sc, sc); krishna(c, t, kk, dict(kp, glow=0.6)); c.restore()
    if cam == 'WIN' or (name == 'arrive' and t < K_IN + 1.2):
        u = sm((t - K_IN) / 0.9); x, y = lerp(540, KX, u), lerp(700, FLOOR - 300, u)
        g = cairo.RadialGradient(x, y, 4, x, y, 220 * (1 - 0.6 * sm((t - K_IN - 0.8) / 0.4))); g.add_color_stop_rgba(0, 1, 1, 0.9, 1); g.add_color_stop_rgba(0.2, 1, 0.85, 0.4, 0.75); g.add_color_stop_rgba(1, 1, 0.8, 0.3, 0)
        c.rectangle(x - 260, y - 260, 520, 520); c.set_source(g); c.fill()
    if arrived and t < ST[5]: petals(c, t, sm((t - K_IN - 0.8) / 0.5))
    img = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
    fl = math.exp(-((t - K_IN - 0.85) / 0.25) ** 2)
    if fl > 0.02 and cam in ('TWO', 'WIN'):
        g = np.zeros_like(img); cv2.circle(g, (int(W / 2 + (KX - cx) * z), int(H / 2 + (FLOOR - 300 - cy) * z)), 260, (170, 225, 255, 255), -1)
        g = cv2.GaussianBlur(g, (0, 0), 90); img = cv2.add(img, (g.astype(np.float32) * fl).astype(np.uint8))
    out = img
    out = place(out, watermark(), 1820)
    if name == 'hook':
        out = place(out, pill('शब्द — तीर या मरहम?', 1.0, 70, bg=(255, 211, 78, 255)), 330)
        out = place(out, choice_cards(sm((t - Wd(0, 2) + 0.1) / 0.25), sm((t - Wd(0, 6) + 0.1) / 0.25), t, ('तीर', '🏹'), ('मरहम', '🩹')), 500)
    if name == 'chat':
        msgs = [('L', 'भाई तू तो रहने ही दे 😏', sm((t - Wd(1, 3) + 0.1) / 0.2))]
        out = place(out, phone_chat(msgs, sm(k * 5)), 420)
    if name == 'angry':
        msgs = [('L', 'भाई तू तो रहने ही दे 😏', 1), ('R', 'हाँ, तुझसे बड़ा जीनियस कौन! 🔥', sm((t - Wd(1, 12) + 0.1) / 0.2))]
        if t >= Wd(1, 9) - 0.1: out = place(out, phone_chat(msgs, 1), 420)
    if name == 'sad':
        r = reactions(t, ST[2] + 0.1)
        if r is not None: out = place(out, r, 300)
    if name == 'speak':
        items = [('सच्ची', Wd(4, 7) - 0.05), ('प्यारी', Wd(4, 9) - 0.05), ('भला करे', Wd(4, 12) - 0.05)]
        ck = checklist(items, t)
        if ck is not None: out = place(out, ck, 1300)
    if name == 'three':
        items = [('सच है?', Wd(5, 6) - 0.05), ('प्यारा है?', Wd(5, 8) - 0.05), ('भला करेगा?', Wd(5, 10) - 0.05)]
        out = place(out, pill('बोलने से पहले 3 सवाल', sm((t - ST[5] + 0.1) / 0.3), 58, bg=(255, 211, 78, 255)), 340)
        ck = checklist(items, t)
        if ck is not None: out = place(out, ck, 1300)
    if name == 'decide':
        msgs = [('R', 'Sorry यार, ग़ुस्से में ज़्यादा बोल गया 🙏', sm((t - Wd(6, 4) + 0.1) / 0.2)), ('L', 'कोई ना भाई ❤️', sm((t - Wd(6, 6) - 0.3) / 0.2))]
        if t >= Wd(6, 2) - 0.2: out = place(out, phone_chat(msgs, sm((t - Wd(6, 2) + 0.2) / 0.25)), 420)
    sh = shloka(t)
    if sh is not None: out = place(out, sh, 150)
    cap = caption(t)
    if cap is not None and name not in ('chat',) : out = place(out, cap, 150)
    if name == 'chat' and cap is not None: out = place(out, cap, 150)
    if name == 'ask':
        out = place(out, pill('आज आपके शब्द क्या थे?', sm((t - ST[7] + 0.1) / 0.3), 60), 360)
        out = place(out, choice_cards(sm((t - Wd(7, 5) + 0.1) / 0.25), sm((t - Wd(7, 7) + 0.1) / 0.25), t, ('तीर', '🏹'), ('मरहम', '🩹')), 1440)
    if name == 'together': out = place(out, app_card(sm((t - Wd(8, 7) + 0.4) / 0.4)), 380)
    for cut in [x[0] for x in SHOTS[1:]]:
        if 0 <= t - cut < 0.06: out = cv2.addWeighted(out, 0.88, np.full_like(out, 255), 0.12, 0)
    return out[..., :3]

def cues():
    C = [dict(t=round(Wd(0, 2), 2), type='pop', gain=0.45), dict(t=round(Wd(0, 6), 2), type='pop', gain=0.45),
         dict(t=round(Wd(1, 3), 2), type='ping', gain=0.5), dict(t=round(Wd(1, 12), 2), type='whoosh', gain=0.5), dict(t=round(Wd(1, 12) + 0.05, 2), type='fire', gain=0.35),
         dict(t=round(ST[2] + 0.1, 2), type='pop', gain=0.35), dict(t=round(ST[2] + 0.46, 2), type='pop', gain=0.35), dict(t=round(ST[2] + 0.82, 2), type='pop', gain=0.35),
         dict(t=round(K_IN, 2), type='chimes', gain=0.5), dict(t=round(K_IN + 0.8, 2), type='ghanta', gain=0.7), dict(t=round(K_IN + 0.85, 2), type='shimmer', gain=0.7),
         dict(t=round(Wd(4, 7), 2), type='tick', gain=0.6), dict(t=round(Wd(4, 9), 2), type='tick', gain=0.6), dict(t=round(Wd(4, 12), 2), type='tick', gain=0.6),
         dict(t=round(Wd(5, 6), 2), type='bell', gain=0.4), dict(t=round(Wd(5, 8), 2), type='bell', gain=0.4), dict(t=round(Wd(5, 10), 2), type='bell', gain=0.45),
         dict(t=round(Wd(6, 4), 2), type='swipe', gain=0.45), dict(t=round(Wd(6, 6) + 0.3, 2), type='ping', gain=0.5),
         dict(t=round(ST[7], 2), type='pop', gain=0.5), dict(t=round(Wd(7, 5), 2), type='pop', gain=0.4), dict(t=round(Wd(7, 7), 2), type='pop', gain=0.4),
         dict(t=round(Wd(8, 7) - 0.4, 2), type='shimmer', gain=0.6)]
    json.dump({'cues': C, 'duration': DUR}, open(P + 'data/cues.json', 'w'))

if __name__ == '__main__':
    if sys.argv[1] == 'cues': cues(); print('cues ok'); sys.exit()
    if sys.argv[1] == 'stills':
        import os; os.makedirs('review', exist_ok=True)
        for tt in [float(x) for x in sys.argv[2].split(',')]: cv2.imwrite(f'review/s{tt:05.2f}.jpg', frame(tt))
        sys.exit()
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', P + 'data/mix.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                          '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-shortest', '-movflags', '+faststart', sys.argv[1]], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): p.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
    p.stdin.close(); p.wait(); print('done')
