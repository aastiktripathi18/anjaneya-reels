"""build_data.py <proj> <script.txt> <align.json> <wav> <outro> [fix word:idx:s:e ...]
Lines = the non-empty lines of script.txt; caps default '-' (edit script.json after)."""
import json, re, sys, unicodedata, subprocess
proj, txt, al, wav, outro = sys.argv[1:6]; fixes = sys.argv[6:]
A = json.load(open(al))
for f in fixes:
    i, s, e = f.split(':'); A[int(i)]['s'], A[int(i)]['e'] = float(s), float(e)
cl = lambda t: unicodedata.normalize('NFD', re.sub(r'[^ऀ-ॿA-Za-z]|[।॥]', '', t))
lines_txt = [l.strip() for l in open(txt, encoding='utf-8') if l.strip()]
try: S = json.load(open(f'{proj}/script.json'))
except Exception: S = {}
old = {l['text']: l.get('caps', '-') for l in S.get('lines', [])}
S.update({'lines': [{'text': t, 'caps': old.get(t, '-')} for t in lines_txt], 'outro': float(outro)})
words, k, lines = [], 0, []
for i, ln in enumerate(lines_txt):
    toks = [t for t in re.split(r'[\s\-]+', ln) if cl(t)]; ws = []
    for t in toks:
        a = A[k]; assert cl(t) == unicodedata.normalize('NFD', a['c']), (t, a); k += 1
        ws.append({'w': re.sub(r'[“”"…,।?!]', '', t), 'line': i, 's': a['s'], 'e': a['e']})
    words += ws; lines.append({'i': i, 'text': ln, 'start': ws[0]['s'], 'end': ws[-1]['e']})
assert k == len(A)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav], capture_output=True, text=True).stdout)
json.dump(S, open(f'{proj}/script.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'duration': round(dur + float(outro), 3), 'lines': lines}, open(f'{proj}/data/lines.json', 'w'), ensure_ascii=False, indent=1)
json.dump(words, open(f'{proj}/data/words.json', 'w'), ensure_ascii=False, indent=1)
for l in lines: print(l['i'], l['start'], l['end'], l['text'][:40])
print('duration', round(dur + float(outro), 2))
