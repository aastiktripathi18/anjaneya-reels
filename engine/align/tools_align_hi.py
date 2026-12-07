import json, re, sys, os, wave, unicodedata
from pocketsphinx import Decoder, get_model_path
C = {'क':'K','ख':'K','ग':'G','घ':'G','ङ':'NG','च':'CH','छ':'CH','ज':'JH','झ':'JH','ञ':'N','ट':'T','ठ':'T','ड':'D','ढ':'D','ण':'N',
     'त':'T','थ':'T','द':'D','ध':'D','न':'N','प':'P','फ':'F','ब':'B','भ':'B','म':'M','य':'Y','र':'R','ल':'L','व':'V','श':'SH','ष':'SH','स':'S','ह':'HH'}
NUK = {'ज':'Z','फ':'F','ड':'R','ढ':'R','क':'K','ख':'K','ग':'G'}
V = {'अ':'AH','आ':'AA','इ':'IH','ई':'IY','उ':'UH','ऊ':'UW','ए':'EY','ऐ':'AE','ओ':'OW','औ':'AO','ऋ':'R IH'}
M = {'ा':'AA','ि':'IH','ी':'IY','ु':'UH','ू':'UW','े':'EY','ै':'AE','ो':'OW','ौ':'AO','ृ':'R IH'}
def g2p(w):
    w = unicodedata.normalize('NFD', w).replace('ज्ञ', 'ग्य')
    out = []; i = 0; schwa_at = []
    while i < len(w):
        ch = w[i]
        if ch in C:
            ph = C[ch]
            if i + 1 < len(w) and w[i+1] == '़': ph = NUK.get(ch, ph); i += 1
            out.append(ph); nx = w[i+1] if i + 1 < len(w) else ''
            if nx in M: out.append(M[nx]); i += 1
            elif nx == '्': i += 1
            else: out.append('AH'); schwa_at.append(len(out) - 1)
        elif ch in V: out.append(V[ch])
        elif ch in 'ंँ': out.append('N')
        elif ch == 'ः': out.append('HH')
        elif ch == 'ॐ': out += ['OW', 'M']
        i += 1
    if schwa_at and schwa_at[-1] == len(out) - 1 and len(out) > 2: out.pop()
    return ' '.join(out).split() or ['AH']
text = open(sys.argv[1], encoding='utf-8').read()
toks = [t for t in re.split(r'[\s\-]+', text) if re.sub(r'[^ऀ-ॿA-Za-z]', '', t)]
clean = lambda t: re.sub(r'[^ऀ-ॿA-Za-z]|[।॥]', '', t)
words = [(t, clean(t)) for t in toks]
Mp = get_model_path()
d = Decoder(hmm=os.path.join(Mp,'en-us/en-us'), dict=os.path.join(Mp,'en-us/cmudict-en-us.dict'), samprate=16000, loglevel='ERROR', beam=1e-100, wbeam=1e-80, pbeam=1e-100)
ids = {}
for _, c in words:
    if c not in ids:
        ids[c] = f'hw{len(ids)}'
        EN = {'iphone': 'AY F OW N', 'app': 'AE P', 'store': 'S T AO R', 'play': 'P L EY', 'now': 'N AW', 'i': 'AY', 'am': 'AE M', 'become': 'B IH K AH M', 'death': 'D EH TH', 'the': 'DH AH', 'destroyer': 'D IH S T R OY ER', 'of': 'AH V', 'worlds': 'W ER L D Z'}
        d.add_word(ids[c], EN[c.lower()] if c.isascii() else ' '.join(g2p(c)), True)
d.set_align_text(' '.join(ids[c] for _, c in words))
wv = wave.open(sys.argv[2], 'rb'); raw = wv.readframes(wv.getnframes())
d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
segs = [(s.word, s.start_frame/100, (s.end_frame+1)/100) for s in d.seg() if s.word.startswith('hw')]
print(len(segs), len(words))
if 0 < len(segs) < len(words):   # the decoder sometimes drops trailing words: share the last segment among them
    miss = len(words) - len(segs) + 1; w0, s0, e0 = segs[-1]; step = (e0 - s0) / miss
    print(f'WARNING: {miss - 1} trailing word(s) not aligned; split the last segment')
    segs = segs[:-1] + [(w0, s0 + i * step, s0 + (i + 1) * step) for i in range(miss)]
out = [{'w': o, 'c': c, 's': round(s,2), 'e': round(e,2)} for (o, c), (_, s, e) in zip(words, segs)]
json.dump(out, open(sys.argv[3], 'w'), ensure_ascii=False, indent=0)
for o in out: print(f"{o['s']:6.2f} {o['e']:6.2f} {o['w']}  {' '.join(g2p(o['c']))}")
