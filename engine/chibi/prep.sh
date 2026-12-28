# prep.sh proj : lines.txt + wavs -> narration, words, roman
p=$1; D=/mnt/user-data/uploads/reel-voice; E=/home/claude/anjaneya-reels/engine/align; mkdir -p ../$p/data; [ -d ../$p/tools ] || cp -r ../papa/tools ../$p/; cp ../papa/voiceproc.py ../$p/; cd ../$p
cut -d'|' -f5 $D/$p/lines.txt > script.txt; cut -d'|' -f6 $D/$p/lines.txt > roman.txt
python3 voiceproc.py $D data "$(cut -d'|' -f3 $D/$p/lines.txt | paste -sd,)" "$(cut -d'|' -f4 $D/$p/lines.txt | paste -sd,)" $(cut -d'|' -f1 $D/$p/lines.txt | sed "s/.*/reel-voice-$p-&.wav/") > vp.log
ffmpeg -y -loglevel error -i data/narration.wav -ar 16000 -ac 1 data/vo16.wav; python3 $E/tools_align_hi.py script.txt data/vo16.wav data/align.json > align.log 2>&1 || tail -3 align.log
python3 $E/build_data.py . script.txt data/align.json data/narration.wav 0 | tail -1
python3 - <<'PY'
import json;W=json.load(open('data/words.json'));R=[l.split() for l in open('roman.txt').read().strip().split('\n')];T=json.load(open('data/timing.json'))
for l in range(len(R)):
    w=[x for x in W if x['line']==l]; bad='' if len(w)==len(R[l]) else 'BAD %d/%d '%(len(w),len(R[l]))
    print(bad+str(l),T['spk'][l],T['starts'][l],T['ends'][l],' '.join(f"{i}:{r}@{x['s']:.1f}" for i,(r,x) in enumerate(zip(R[l],w))))
PY
