# Anjaneya reel engine — handoff

Everything needed to make the "छाया" (leather shadow-puppet) reels that are already posted on
@anjaneya.app (Instagram/Facebook) and the YouTube channel. Renders, WAVs and word data are NOT here.

## Layout

| Path | What |
|---|---|
| `engine/template/` | One complete reel project (from `pakshi-reel`) minus its `shots.js`, data and renders: `index.html`, `src/` (canvas engine), `tools/capture.mjs` (render), `tools/mix.py` (music + FX mix), `fonts/`, `img/` |
| `engine/template/src/chh.js` | **Chhaya kit**: `tag`, `leatherText`, `lightWords`, `verse`, `ground`, `glowAt`, `redWash`, `strike`, props (`phoneP cotP blanketP sunP moonP chainP potP treeP birdP stairsP keyP windStreaks`), `outro()` (app + store end cards), `answerTags()` |
| `engine/template/src/puppet.js` | `screen()` (lamp-lit cloth), `puppet(fn,{x,y,s,rot,blur,alpha,glow,flip})`, `rod()`, leather primitives (`piece hole holeRow rosette stripe`), `hanumanP`, `moonP` |
| `engine/template/src/puppet3.js` | `humanP(look, pose)` + looks `RAM LAX BRAHMIN MANAV KRISHNA ARJUNA RISHI` (pose: `armF armB eye walk bowDown namaste bless`) |
| `engine/reels/<name>/shots.js` | The shot list of each posted reel (bandhu, sukh, pakshi, seedhi, mati, hawa, milan, anirved, kaal). Some folders also carry the `chh.js`/`puppet3.js` variant that reel used (pakshi: tree with raised crown; seedhi: block stairs) |
| `engine/sounds/` | Original synthesized sound library (`make_sounds.py`, seed 108, no samples/licences) + rendered `beds/*.wav` and `fx/*.wav` |
| `engine/align/` | `tools_align_hi.py` (Hindi forced alignment, pocketsphinx) and `build_data.py` (→ `data/lines.json`, `data/words.json`) |
| `engine/scripts/` | Pending scripts (v5: jambavan, poonch, jaago, tulna, santulan, aatur) + `captions-v4.md` (caption / pin / reply templates) |
| `engine/mac/` | `tts_api.py` (Gemini TTS with `gemini-key.txt`, voice **Achird**, model `gemini-3.8-flash-tts`, −14 LUFS) and `autovoice.sh` |

## Expected local layout (paths are hard-coded)

```
~/faceless-shorts/_sounds/{beds,fx}      <- engine/sounds/beds, engine/sounds/fx
~/faceless-shorts/<name>-reel/           <- copy of engine/template + src/shots.js
~/anj/tools_align_hi.py, ~/anj/build_data.py, ~/anj/data/   <- engine/align/*
```

## Make one reel (the proven pipeline)

1. **Voice** (on the Mac, in `~/Downloads/reel-voice`): `python3 tts_api.py <name> Achird` → `reel-voice-<name>.wav`.
   All 6 v5 voices already exist there (jambavan + poonch re-voiced 7 Dec with problem-first hooks).
2. **Project**: `cp -r engine/template ~/faceless-shorts/<name>-reel`, put `script.txt` (the exact TTS text) and
   `script.json` (`{"title":..,"voice":"Gemini TTS · Achird, Hindi","music":[{"bed":"bansuri","start":0,"fade_in":1.0}]}`),
   copy the wav to `data/narration.wav`.
3. **Align**:
   ```
   ffmpeg -i data/narration.wav -ac 1 -ar 16000 -sample_fmt s16 ~/anj/data/vo16-<name>.wav
   cd ~/anj && uv run -q --with pocketsphinx python tools_align_hi.py <proj>/script.txt data/vo16-<name>.wav data/align-<name>.json
   python3 ~/anj/build_data.py <proj> <proj>/script.txt ~/anj/data/align-<name>.json <proj>/data/narration.wav 1.5
   ```
   English words must be in the EN dict at the top of `tools_align_hi.py` (iPhone/App/Store/Play already are).
4. **Shots**: write `src/shots.js` (see any `engine/reels/*/shots.js`). Time everything to words with
   `W2('word', lineIndex, nth)` (strips punctuation). Lines are the script's lines (0-based). End with
   `outro(add, cue, <line with अंजनेय>, <line with App/Play Store>, '<subtitle>')`.
5. **Check / QA**: `node tools/capture.mjs check` then `node tools/capture.mjs sheet review/all.jpg 1.5 9`
   (one contact sheet, fix, done). `node tools/capture.mjs frames review/f "t1,t2"` for single frames.
6. **Mix**: `node tools/capture.mjs cues && python3 tools/mix.py` → `data/mix.wav`. Target −14 LUFS
   (music `level` is in **dB**, default −32; never 0.x).
7. **Render**: `node tools/capture.mjs video renders/<name>-reel.mp4` (~5 min / 60 s on 4 cores). Chrome is found
   automatically on macOS (`/Applications/Google Chrome.app`) or via `CHROME=`.
8. **Deliver**: re-encode `-c:v libx264 -preset veryfast -crf 22 -pix_fmt yuv420p -c:a copy -movflags +faststart`,
   cover = a strong frame (`-ss <t> -frames:v 1`), push mp4 to `reels/` and cover to `covers/` in this repo
   (raw.githubusercontent URLs are what Metricool pulls).
9. **Schedule (Metricool, blogId 8570708, tz Asia/Calcutta)**: Instagram+Facebook Reel 20:00 (caption, first
   comment = verse line, cover via `videoThumbnailUrl`, `isAiGenerated:true`); YouTube Short 16:00 (title ≤100 chars
   with `#shorts`, `madeForKids:false`, `isAiGeneratedContent:true`, category EDUCATION, no thumbnail).
   Queue currently runs to **14 Dec**; new reels start **15 Dec**, one a day, Hanuman reels on Tue/Sat.

## Style rules learnt (keep)

- **What goes viral: open with a common person's everyday problem** (बंधु/रिपु 1.3k, सुख 1.2k, श्रेय/प्रेय 1.1k views),
  then name it with one verse, three modern examples, one-word comment at the end. Story/fact reels stayed 130–260.
- Hook frame must not be empty at t=0. Small paper tags only, no running captions. Verses light up word-by-word.
- Tags have **no nail dot** (it read as an anusvara). Devanagari digits don't render in NotoDeva → use Jakarta digits.
- Doubles (gold friend / red enemy) = signature of bandhu; strip (शुरू→अंत) = sukh; tree+birds = pakshi.

## Engine v1 plan (to cut token use ~5–10×)

Turn the repeated shot patterns into scene templates (hook-doubles, verse, tag-list, strip, steps, chain-break,
two-answer CTA, outro) driven by a small `reel.json` per reel, and one `make.sh <name>` that runs steps 1–8.
Production runs then only write the JSON + look at one contact sheet.

## Accounts / access

- Metricool brand 8570708 (Instagram anjaneya.app, Facebook page, YouTube channel) via the Metricool connector.
- Gemini key lives only on the Mac in `~/Downloads/reel-voice/gemini-key.txt` (never commit it).
- Mac shell can reach `generativelanguage.googleapis.com` (allow-listed 4 Dec).
