#!/usr/bin/env python3
"""rec4.py SECONDS PROJ... : record every line of PROJ/lines.txt that has no .ok yet (Gemini TTS, one model per project). Runs next to gemini-key.txt; stops cleanly after SECONDS."""
import base64, json, os, subprocess, sys, time, urllib.error, urllib.request
H = os.path.dirname(os.path.abspath(__file__)); end = time.time() + float(sys.argv[1]); M = os.environ.get('MODEL', 'gemini-3.8-flash-tts'); key = open(os.path.join(H, 'gemini-key.txt')).read().strip()
for p in sys.argv[2:]:
    for l in open(f'{H}/{p}/lines.txt', encoding='utf-8').read().strip().split('\n'):
        n, v, spk, gap, dev, rom = l.split('|'); ok = f'{H}/{p}/{n}.ok'; out = f'{H}/reel-voice-{p}-{n}'
        if os.path.exists(ok): continue
        if time.time() > end - 25: print('time up at', p, n); sys.exit()
        body = json.dumps({'contents': [{'role': 'user', 'parts': [{'text': dev}]}], 'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': v}}}}}, ensure_ascii=False).encode()
        for a in range(3):
            try:
                r = json.load(urllib.request.urlopen(urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{M}:generateContent', data=body, headers={'Content-Type': 'application/json', 'x-goog-api-key': key}), timeout=60)); pcm = base64.b64decode(r['candidates'][0]['content']['parts'][0]['inlineData']['data']); open(out + '.pcm', 'wb').write(pcm)
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + ([] if pcm[:4] == b'RIFF' else ['-f', 's16le', '-ar', '24000', '-ac', '1']) + ['-i', out + '.pcm', out + '.wav'], check=True); open(ok, 'w').write(M); print(p, n, 'ok', round(len(pcm) / 48000, 1), 's', flush=True); break
            except urllib.error.HTTPError as e: print(p, n, 'HTTP', e.code, e.read()[:160], flush=True); time.sleep(4); (sys.exit('quota') if e.code == 429 and a == 2 else None)
            except Exception as e: print(p, n, type(e).__name__, flush=True); time.sleep(3)
print('all recorded')
