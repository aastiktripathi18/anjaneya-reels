"""hook.py PROJ SRC.mp4 OUT.mp4 [stills]: re-draw a film's opening, add the act's sound, cut the lead silence; the rest of the film is copied from SRC."""
import sys, subprocess, json, re, numpy as np
p, SRC, OUT = sys.argv[1:4]; ST_ = len(sys.argv) > 4; TRIM = .25
src = open(f'{p}.py').read().split("if __name__ == '__main__':")[0]
if p == 'dadi': src = src.replace(open('hk/dadi_old.txt').read().rstrip('\n'), open('hk/dadi_new.txt').read().rstrip('\n')); assert 'HOOK2' in src
G = {'__name__': 'film'}; exec(compile(src, p + '.py', 'exec'), G)
exec(compile(open('hk/lib.py').read(), 'lib', 'exec'), G)
hk = open(f'hk/{p}.py').read(); keep = None
if p != 'dadi':
    old = list(G['SH']); G['SH'].clear(); exec(compile(hk, p, 'exec'), G); keep = G['KEEP']; new = list(G['SH']); rest = [s for s in old if s[0] >= keep - .02]; assert rest and all(s[0] < rest[0][0] for s in new), (keep, [s[0] for s in new]); G['SH'][:] = new + rest; END = rest[0][0] + rest[0][5].get('fade', 0) + .05
else: exec(compile(hk, p, 'exec'), G); END = G['KEEP']
FPS = 24; f0 = round(TRIM * FPS); f1 = int(END * FPS) + 1; frame = G['frame']; cv2 = G['cv2']
if ST_:
    from PIL import Image
    ts = np.concatenate([[TRIM + .02], np.linspace(TRIM + .3, 2.2, 6), np.linspace(2.6, END - .1, 5)]); ims = [cv2.cvtColor(np.ascontiguousarray(frame(float(t)))[..., :3], cv2.COLOR_BGR2RGB) for t in ts]
    W_ = Image.new('RGB', (12 * 216, 384)); [W_.paste(Image.fromarray(i).resize((216, 384)), (k * 216, 0)) for k, i in enumerate(ims)]; W_.save(f'review/hook_{p}.jpg', quality=88); sys.exit()
SR = 48000; m = open(f'../saree/tools/mix.py').read(); M = {'np': np}; exec("from scipy import signal\nSR=48000\nrng=np.random.default_rng(5)\n" + m[m.index('def lp('):m.index('def music_tanpura')], M); exec(open('hk/sfx.py').read(), M)
a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', SRC, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
for t, kind, lev, *kw in G['FX_']:
    x = M[kind](**(kw[0] if kw else {})); x = x / (np.abs(x).max() + 1e-9) * 10 ** (lev / 20); i = int(t * SR); n = min(len(x), len(a) - i); a[i:i + n] += x[:n, None]
a = a[int(f0 / FPS * SR):]; a[:480] *= np.linspace(0, 1, 480)[:, None]; pk = np.abs(a).max(); a = np.where(np.abs(a) > .89, np.sign(a) * (.89 + .08 * np.tanh((np.abs(a) - .89) / .08)), a); open(f'/tmp/hk_{p}.raw', 'wb').write(a.astype(np.float32).tobytes())
enc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '24', '-i', '-', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', f'/tmp/hk_{p}.raw', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for i in range(f0, f1): enc.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-vf', f'select=gte(n\\,{f1})', '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE); B = 1080 * 1920 * 3
while (b := dec.stdout.read(B)): enc.stdin.write(b)
enc.stdin.close(); enc.wait(); print(p, 'done peak %.2f' % pk, 'hook to', round(END, 2))
