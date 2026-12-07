#!/usr/bin/env python3
"""tts_api.py — same job as tts.sh, but with a Gemini API key instead of a gcloud login,
so Claude can run it from the Mac-side shell without you.

  python3 tts_api.py NAME [VOICE] [MODEL]
    reads  NAME.txt
    writes reel-voice-NAME.wav and reel-voice-NAME.mp3 (−14 LUFS), like tts.sh

The key is read from gemini-key.txt in this folder (one line, nothing else). It never leaves this Mac
except in the request to Google's Gemini API.
"""
import base64, json, os, subprocess, sys, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
name = sys.argv[1]
voice = sys.argv[2] if len(sys.argv) > 2 else "Achird"
models = [sys.argv[3]] if len(sys.argv) > 3 else ["gemini-3.8-flash-tts", "gemini-2.5-flash-preview-tts", "gemini-2.5-pro-preview-tts"]
key = open(os.path.join(HERE, "gemini-key.txt")).read().strip()
text = open(os.path.join(HERE, f"{name}.txt"), encoding="utf-8").read().strip()
body = json.dumps({
    "contents": [{"role": "user", "parts": [{"text": text}]}],
    "generationConfig": {"responseModalities": ["AUDIO"],
                         "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}},
}, ensure_ascii=False).encode("utf-8")

raw, last_err = None, ""
for m in models:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent"
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json; charset=utf-8", "x-goog-api-key": key})
    try:
        with urllib.request.urlopen(req, timeout=170) as r:
            resp = json.load(r)
        part = resp["candidates"][0]["content"]["parts"][0]["inlineData"]
        raw = base64.b64decode(part["data"]); print(f"model {m}: {part.get('mimeType')}"); break
    except urllib.error.HTTPError as e:
        last_err = f"{m}: HTTP {e.code} {e.read()[:300]!r}"
    except Exception as e:  # noqa
        last_err = f"{m}: {e}"
if raw is None:
    sys.exit("No audio. Last error: " + last_err)

out = os.path.join(HERE, f"reel-voice-{name}")
pcm = out + ".pcm"; open(pcm, "wb").write(raw)
if raw[:4] == b"RIFF":
    os.replace(pcm, out + ".wav")
else:
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", pcm, out + ".wav"], check=True); os.remove(pcm)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out + ".wav", "-af", "loudnorm=I=-14:TP=-1:LRA=11", "-ar", "48000", "-c:a", "libmp3lame", "-b:a", "192k", out + ".mp3"], check=True)
dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out + ".wav"], capture_output=True, text=True).stdout.strip()
print(f"Done: {out}.wav ({dur} s)")
