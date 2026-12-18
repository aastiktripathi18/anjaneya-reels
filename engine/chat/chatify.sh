#!/bin/bash
# chatify.sh <name> — render a "chat" reel from an existing <name>-reel work dir (voice + alignment already done).
set -e
N=$1; E=$(cd "$(dirname "$0")" && pwd); SRC=~/faceless-shorts/$N-reel; D=~/faceless-shorts/$N-chat; OUT=$E/../../out
mkdir -p $D/src $D/data $D/renders $D/review
cp -r $SRC/tools $SRC/img $D/; mkdir -p $D/fonts; cp $E/fonts/* $D/fonts/; cp $E/chat.js $D/src/; cp $E/index.html $D/
cp $SRC/data/narration.wav $SRC/data/words.json $SRC/data/lines.json $D/data/
python3 - "$N" "$E" "$D" <<'PY'
import json,sys
n,E,D=sys.argv[1:]; S=json.load(open(f'{E}/specs/all.json')); sp=S[n]; c=dict(S[sp.get('base','_gita')]); c.update({k:v for k,v in sp.items() if k not in('base','msgs')})
r=json.load(open(f'{E}/../reels/{n}/reel.json'))
def fh(o):
  if isinstance(o,dict):
    if isinstance(o.get('hook'),dict) and 't' in o['hook']: return o['hook']['t']
    for v in o.values():
      x=fh(v)
      if x: return x
  if isinstance(o,list):
    for v in o:
      x=fh(v)
      if x: return x
c['hook']={'t':fh(r)}
c['messages']=[dict(line=m[0],side=m[1],**({'ref':m[2]} if m[1]=='shloka' else {'emph':m[2]} if len(m)>2 else {})) for m in sp['msgs']]
c['pad']=1.6; json.dump(c,open(f'{D}/chat.json','w'),ensure_ascii=False,indent=1)
PY
python3 -c "import json;d=json.load(open('$SRC/script.json'));d['music']=[{'bed':'santoor','start':0,'fade_in':0.4}];json.dump(d,open('$D/script.json','w'),ensure_ascii=False)"
cd $D
node tools/capture.mjs check 2>&1 | grep -E "CHECK|rror" 
node tools/capture.mjs sheet review/all.jpg 1.0 9 >/dev/null 2>&1
node tools/capture.mjs cues >/dev/null 2>&1
python3 tools/mix.py | tail -1
timeout 3000 node tools/capture.mjs video renders/$N-chat.mp4 2>&1 | tail -1
ffmpeg -loglevel error -y -i renders/$N-chat.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 192k $OUT/$N-chat.mp4
ffmpeg -loglevel error -y -ss 1.6 -i $OUT/$N-chat.mp4 -frames:v 1 -q:v 3 $OUT/$N-chat-cover.jpg
echo "done $N"
