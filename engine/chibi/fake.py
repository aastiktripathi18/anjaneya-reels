"""provisional timings from the text, so films can be drawn before the voices exist"""
import sys, re, json, os, unicodedata, glob, numpy as np, subprocess, wave
cl = lambda t: unicodedata.normalize('NFD', re.sub(r'[^ऀ-ॿA-Za-z]|[।॥]', '', t))
for p in sys.argv[1:]:
    L = [l.split('|') for l in open(f'/home/claude/anime/scripts_jan5/{p}.txt', encoding='utf-8').read().strip().split('\n')]
    d = f'/home/claude/anime/{p}/data'; os.makedirs(d, exist_ok=True)
    if not os.path.isdir(f'/home/claude/anime/{p}/tools'): subprocess.run(['cp', '-r', '/home/claude/anime/papa/tools', f'/home/claude/anime/{p}/']); subprocess.run(['cp', '/home/claude/anime/papa/voiceproc.py', f'/home/claude/anime/{p}/'])
    t = .35; W = []; st = []; en = []
    for i, (n, v, spk, gap, dev, rom) in enumerate(L):
        toks = [x for x in re.split(r'[\s\-]+', dev) if cl(x)]; assert len(toks) == len(rom.split()), (p, n, len(toks), len(rom.split()), toks, rom.split()); st.append(round(t, 3))
        for x in toks:
            du = .1 + .062 * len(cl(x)); W.append(dict(w=re.sub(r'[“”"…,।?!]', '', x), line=i, s=round(t, 2), e=round(t + du, 2))); t += du
            if '…' in x: t += .6
            elif '।' in x or '?' in x: t += .5
            elif ',' in x: t += .28
        en.append(round(W[-1]['e'], 3)); t = en[-1] + float(gap)
    json.dump(W, open(d + '/words.json', 'w'), ensure_ascii=False); json.dump(dict(starts=st, ends=en, dur=round(t, 3), spk=[l[2] for l in L]), open(d + '/timing.json', 'w'))
    open(f'{d}/../roman.txt', 'w').write('\n'.join(l[5] for l in L) + '\n'); open(f'{d}/../script.txt', 'w').write('\n'.join(l[4] for l in L) + '\n')
    n_ = int(t * 48000); w = wave.open(d + '/narration.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000); w.writeframes((np.random.default_rng(1).normal(0, 1500, (n_, 2))).astype('<i2').tobytes()); w.close(); print(p, len(L), 'lines', round(t, 1), 's')
