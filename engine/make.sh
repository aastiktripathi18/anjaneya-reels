#!/bin/bash
# Anjaneya reel engine v1 — one command per reel.
#   engine/make.sh <name> [steps]      steps (default "build"): setup align check sheet mix video deliver
#     build   = setup align check sheet          → look at <work>/review/all.jpg
#     render  = check mix video deliver          → <out>/<name>-reel.mp4 + <name>-cover.jpg
#     all     = build + render
# Inputs : engine/reels/<name>/reel.json (the shot list) · voice  $VOICE_DIR/reel-voice-<name>.wav · text $VOICE_DIR/<name>.txt
#          (falls back to engine/scripts/<name>.txt). The text must be exactly what was sent to TTS.
# Env    : VOICE_DIR (default ~/Downloads/reel-voice, else /mnt/user-data/uploads/reel-voice) · WORK (default ~/faceless-shorts)
#          OUT (default <repo>/out) · SOUNDS (default <engine>/sounds) · CHROME=/path/to/chrome
set -euo pipefail
NAME=${1:?usage: make.sh <name> [steps]}; shift || true
STEPS=${*:-build}; STEPS=${STEPS//build/setup align check sheet}; STEPS=${STEPS//render/check mix video deliver}; STEPS=${STEPS//all/setup align check sheet mix video deliver}
ENG=$(cd "$(dirname "$0")" && pwd); REPO=$(dirname "$ENG")
WORK=${WORK:-$HOME/faceless-shorts}; P=$WORK/$NAME-reel; OUT=${OUT:-$REPO/out}
if [ -z "${VOICE_DIR:-}" ]; then for d in "$HOME/Downloads/reel-voice" /mnt/user-data/uploads/reel-voice; do [ -d "$d" ] && VOICE_DIR=$d && break; done; fi
REEL=$ENG/reels/$NAME/reel.json
log() { printf '\033[1m[%s] %s\033[0m\n' "$NAME" "$*"; }
need() { command -v "$1" >/dev/null || { echo "missing: $1"; exit 1; }; }
need ffmpeg; need node; need python3
# mix.py reads beds/fx from ~/faceless-shorts/_sounds
export SOUNDS=${SOUNDS:-$ENG/sounds}; mkdir -p "$WORK"

for step in $STEPS; do case $step in
setup)
  log "setup → $P"
  [ -f "$REEL" ] || { echo "no $REEL"; exit 1; }
  mkdir -p "$P/data" "$P/review" "$P/renders"
  # engine files always come fresh from the repo (fixes reach every reel); the reel's own data stays
  cp -R "$ENG/template/." "$P/"; rm -f "$P/script.example.json"
  cp "$REEL" "$P/reel.json"; [ -f "$ENG/reels/$NAME/custom.js" ] && cp "$ENG/reels/$NAME/custom.js" "$P/src/custom.js"
  TXT=$VOICE_DIR/$NAME.txt; [ -f "$TXT" ] || TXT=$ENG/scripts/$NAME.txt
  cp "$TXT" "$P/script.txt"; cp "$VOICE_DIR/reel-voice-$NAME.wav" "$P/data/narration.wav"
  python3 - "$P" <<'EOF'
import json, sys; P = sys.argv[1]; r = json.load(open(f'{P}/reel.json'))
try: s = json.load(open(f'{P}/script.json'))
except Exception: s = {}
s.update({'title': r.get('title', r.get('name', '')), 'voice': 'Gemini TTS · Achird, Hindi', 'music': r.get('music', [{'bed': 'bansuri', 'start': 0, 'fade_in': 1.0}])})
json.dump(s, open(f'{P}/script.json', 'w'), ensure_ascii=False, indent=1)
EOF
  ;;
align)
  log "align (pocketsphinx, Hindi g2p)"
  ffmpeg -v error -y -i "$P/data/narration.wav" -ac 1 -ar 16000 -sample_fmt s16 "$P/data/vo16.wav"
  if [ -f "$P/data/align.json" ] && [ "$P/data/align.json" -nt "$P/script.txt" ] && [ "$P/data/align.json" -nt "$P/data/narration.wav" ]; then echo "  align.json is current"; else
    if python3 -c "import pocketsphinx" 2>/dev/null; then PY="python3"; else need uv; PY="uv run -q --with pocketsphinx python"; fi
    (cd "$ENG/align" && timeout 1500 $PY tools_align_hi.py "$P/script.txt" "$P/data/vo16.wav" "$P/data/align.json" > "$P/review/align.log")
    head -1 "$P/review/align.log"; fi
  python3 "$ENG/align/build_data.py" "$P" "$P/script.txt" "$P/data/align.json" "$P/data/narration.wav" "$(python3 -c "import json;print(json.load(open('$REEL')).get('outro_pad',1.5))")" | sed 's/^/  /'
  ;;
check)
  log "check"; (cd "$P" && timeout 600 node tools/capture.mjs check) > "$P/review/check.txt" 2>&1 || true
  grep -v '^  ' "$P/review/check.txt" | sed 's/^/  /' | tail -40
  grep -q 'CHECK OK' "$P/review/check.txt" || { echo "  ✗ check failed — see $P/review/check.txt"; exit 1; }
  ;;
sheet)
  log "contact sheet"; (cd "$P" && timeout 900 node tools/capture.mjs sheet review/all.jpg "${SHEET_STEP:-1.5}" 9) | sed 's/^/  /'
  ;;
mix)
  log "cues + mix"; (cd "$P" && timeout 600 node tools/capture.mjs cues && python3 tools/mix.py) | sed 's/^/  /'
  ;;
video)
  log "render (30 fps)"; (cd "$P" && timeout 5400 node tools/capture.mjs video "renders/$NAME-reel.mp4") | tail -1 | sed 's/^/  /'
  ;;
deliver)
  log "deliver → $OUT"; mkdir -p "$OUT"
  I=$(ffmpeg -hide_banner -i "$P/data/mix.wav" -af ebur128=framelog=quiet -f null - 2>&1 | awk '/^ +I:/{print $2}' | tail -1)
  G=$(python3 -c "print(round(-14 - float('$I'), 2))")
  ffmpeg -v error -y -i "$P/renders/$NAME-reel.mp4" -c:v libx264 -preset veryfast -crf 22 -pix_fmt yuv420p -af "volume=${G}dB,alimiter=limit=0.89:level=false" -c:a aac -b:a 192k -movflags +faststart "$OUT/$NAME-reel.mp4"
  CT=$(python3 -c "import json;print(json.load(open('$REEL')).get('cover',2.5))")
  ffmpeg -v error -y -ss "$CT" -i "$OUT/$NAME-reel.mp4" -frames:v 1 -q:v 2 "$OUT/$NAME-cover.jpg"
  L2=$(ffmpeg -hide_banner -i "$OUT/$NAME-reel.mp4" -af ebur128=framelog=quiet -f null - 2>&1 | awk '/^ +I:/{print $2}' | tail -1)
  echo "  $OUT/$NAME-reel.mp4  $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/$NAME-reel.mp4") s · $(du -h "$OUT/$NAME-reel.mp4" | cut -f1) · mix ${I} → ${L2} LUFS · cover @ ${CT}s"
  ;;
*) echo "unknown step $step"; exit 1;;
esac; done
