#!/usr/bin/env python3
"""audit_voice.py NAME [WAV] [MODEL] — listen to a TTS take and list mispronounced / skipped / added words.

Runs on the Mac next to gemini-key.txt. Compares the audio with NAME.txt and prints JSON
{"clean": bool, "issues": [{word, heard, problem, severity, t}]}. Run it with two models
(gemini-pro-latest and gemini-3.8-flash) and only accept a take that both call clean (or minor);
when they disagree, settle it with a word-for-word transcription of that stretch.
"""
import base64, json, os, subprocess, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
name = sys.argv[1]; wav = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, f"reel-voice-{name}.wav")
model = sys.argv[3] if len(sys.argv) > 3 else "gemini-pro-latest"
key = open(os.path.join(HERE, "gemini-key.txt")).read().strip()
text = open(os.path.join(HERE, f"{name}.txt"), encoding="utf-8").read().strip()
mp3 = f"/tmp/audit-{name}.mp3"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ac", "1", "-b:a", "96k", mp3], check=True)
prompt = f"""You are a strict native Hindi speaker checking a TTS voice-over for a devotional Instagram reel before it is published.
Reference script (exactly what should be spoken):
<<<
{text}
>>>
Listen to the whole audio carefully, word by word. Report every word that a Hindi listener would notice as WRONG:
- wrong vowel or vowel length (e.g. दिन said as "dun"/"deen"), wrong consonant, nasalisation lost/added,
- English/foreign accent on a Hindi word, unnatural schwa, wrong stress that changes the word,
- Sanskrit words mangled, words skipped, repeated or added.
Do NOT flag normal Hindi schwa deletion or normal regional variation. If the audio is clean say so.
Return ONLY JSON: {{"clean": bool, "issues": [{{"word": "...", "heard": "...", "problem": "...", "severity": "clear"|"minor", "t": 0}}]}}"""
body = json.dumps({"contents": [{"role": "user", "parts": [{"inlineData": {"mimeType": "audio/mp3", "data": base64.b64encode(open(mp3, "rb").read()).decode()}}, {"text": prompt}]}],
                   "generationConfig": {"responseMimeType": "application/json", "temperature": 0}}).encode()
r = json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", data=body,
        headers={"Content-Type": "application/json", "x-goog-api-key": key}), timeout=170))
print(r["candidates"][0]["content"]["parts"][-1]["text"])
