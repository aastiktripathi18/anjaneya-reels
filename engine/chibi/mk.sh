# mk.sh proj outname : build, music, cues, mix, levels, render
cd /home/claude/anime/chibi; p=$1; python3 build.py $p && python3 music_dsl.py $p && python3 $p.py cues && (cd ../$p && python3 tools/mix.py . | tail -1) && nohup python3 $p.py /home/claude/anjaneya-reels/out/$2.mp4 > /tmp/$p.log 2>&1; tail -1 /tmp/$p.log
rm -rf /tmp/lv_$p; mkdir /tmp/lv_$p; cp -r /tmp/jm/tools ../$p/script.json ../$p/data /tmp/lv_$p/; cd /tmp/lv_$p; for k in bg full; do python3 tools/$k.py . >/dev/null 2>&1; mv raw.npy $k.npy; done
python3 - <<'PY'
import numpy as np,json
b=np.load('bg.npy').astype(float);f=np.load('full.npy').astype(float)
if b.shape[0]<8:b=b.T;f=f.T
W=json.load(open('data/words.json'));r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);sr=48000
print([round(r(f[int(s*sr):int(e*sr)]-b[int(s*sr):int(e*sr)])-r(b[int(s*sr):int(e*sr)])) for s,e in [(min(w['s'] for w in W if w['line']==l),max(w['e'] for w in W if w['line']==l)) for l in range(max(w['line'] for w in W)+1)]])
PY
rm -f *.npy
