#!/usr/bin/env bash
# autovoice.sh — voices every script listed in voice-queue.txt that has no audio yet.
# Claude adds names to voice-queue.txt (one per line, e.g. "jaago"); this script runs your tts.sh for each.
#
#   bash autovoice.sh            -> one pass, then exit
#   bash autovoice.sh --watch    -> keep checking every 5 minutes (leave this Terminal window open)
#
# Uses your own tts.sh + gcloud login; nothing is sent anywhere else.
set -uo pipefail
cd "$(dirname "$0")"
VOICE="${VOICE:-Achird}"

pass() {
  [ -f voice-queue.txt ] || return 0
  while IFS= read -r name || [ -n "$name" ]; do
    name="$(echo "$name" | tr -d '[:space:]')"
    [ -z "$name" ] && continue
    case "$name" in \#*) continue;; esac
    if [ ! -f "$name.txt" ]; then echo "[$(date +%H:%M)] skip $name (no $name.txt)"; continue; fi
    if [ -f "reel-voice-$name.wav" ]; then continue; fi
    echo "[$(date +%H:%M)] voicing $name ..."
    if bash tts.sh "$VOICE" "reel-voice-$name" "$name.txt"; then
      echo "[$(date +%H:%M)] done $name"
    else
      echo "[$(date +%H:%M)] FAILED $name — will retry next pass"
      rm -f "reel-voice-$name.wav"
    fi
  done < voice-queue.txt
}

if [ "${1:-}" = "--watch" ]; then
  echo "Watching voice-queue.txt every 5 min. Ctrl+C to stop."
  while true; do pass; sleep 300; done
else
  pass
fi
