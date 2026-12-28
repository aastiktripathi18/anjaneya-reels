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
| `engine/scripts/` | Voice texts of the v5 reels + `captions-v4.md` (caption / pin / reply templates) |
| `engine/mac/` | `tts_api.py` (Gemini TTS with `gemini-key.txt`, voice **Achird**, model `gemini-3.8-flash-tts`, −14 LUFS) and `autovoice.sh` |

## Engine v1 (7 Dec 2026) — use this for every new reel

**Read `engine/ENGINE.md`.** A reel is now `engine/reels/<name>/reel.json` (no per-reel JS) and one command:

```
engine/make.sh <name>          # setup + align + check + contact sheet → look at review/all.jpg once
engine/make.sh <name> render   # mix + render + deliver → out/<name>-reel.mp4 + out/<name>-cover.jpg at −14 LUFS
```

First output of v1: **jaago, tulna, santulan, aatur, jambavan, poonch** (reels/ + covers/ in this repo, specs in
engine/reels/<name>/reel.json). The 9 older reels keep their hand-written `shots.js` in engine/reels/.
v1 added: `template/src/engine.js` (runtime + scene templates), `template/src/props.js` (fire, balance, rope, road,
yogi, news, plate, bag, bubble, trophy, clock, heart), Hanuman `tail/wrap/fire` poses, Ravan's 10 heads, Jambavan's
bear head, aligner fix for dropped trailing words, `SOUNDS` env for mix.py, loudness-normalised delivery.

## Publish

Push the mp4 to `reels/` and the cover to `covers/` (raw.githubusercontent URLs are what Metricool pulls).
**Schedule (Metricool, blogId 8570708, tz Asia/Calcutta)**: Instagram+Facebook Reel 20:00 (caption, first
   comment = verse line, cover via `videoThumbnailUrl`, `isAiGenerated:true`); YouTube Short 16:00 (title ≤100 chars
   with `#shorts`, `madeForKids:false`, `isAiGeneratedContent:true`, category EDUCATION, no thumbnail).
   Queue ran to **14 Dec**; the six v1 reels are for **15 Dec** onward, one a day, Hanuman reels on Tue/Sat.

## Style rules learnt (keep)

- **What goes viral: open with a common person's everyday problem** (बंधु/रिपु 1.3k, सुख 1.2k, श्रेय/प्रेय 1.1k views),
  then name it with one verse, three modern examples, one-word comment at the end. Story/fact reels stayed 130–260.
- Hook frame must not be empty at t=0. Small paper tags only, no running captions. Verses light up word-by-word.
- Tags have **no nail dot** (it read as an anusvara). Devanagari digits don't render in NotoDeva → use Jakarta digits.
- Doubles (gold friend / red enemy) = signature of bandhu; strip (शुरू→अंत) = sukh; tree+birds = pakshi.

## Engine v1 plan (done — see above)

Turn the repeated shot patterns into scene templates (hook-doubles, verse, tag-list, strip, steps, chain-break,
two-answer CTA, outro) driven by a small `reel.json` per reel, and one `make.sh <name>` that runs steps 1–8.
Production runs then only write the JSON + look at one contact sheet.

## Accounts / access

- Metricool brand 8570708 (Instagram anjaneya.app, Facebook page, YouTube channel) via the Metricool connector.
- Gemini key lives only on the Mac in `~/Downloads/reel-voice/gemini-key.txt` (never commit it).
- Mac shell can reach `generativelanguage.googleapis.com` (allow-listed 4 Dec).

## Voice check (since 12 Dec 2026)
Gemini TTS sometimes mispronounces words (दिन → "दुन" in tulna; Sanskrit compounds in gussa, irshya, adhura, chinta, waqt; मेघनाद → मेघनाथ in poonch).
Every new voice goes through `mac/audit_voice.py NAME` with gemini-pro-latest **and** gemini-3.8-flash before it is aligned.
Re-take until both are clean. What helps: no style prefix in the TTS text (it gets read out), anusvara written as म् with
pauses (त्रिविधम्… नरकस्येदम्… द्वारम्), and simply re-generating 2–4 takes. Old takes are in `reel-voice/old-voices/`.
Never re-post an old or weak reel — only reels from the current engine whose voice passed this check.

## Style v2 (17 Dec 2026) — why and what
Data (IG, 3–16 Dec): the reels that did well (bandhu, seedhi, sukh, mati, 5 AM — older hand-built shots.js) had a 35–39 % 3-second
skip rate and 14–26 s average watch. The reel.json reels (v5+) had 50–66 % skip and 6–7 s watch. Same puppets; the differences:
reel.json shots had **zoom 0 / punch 0 (a dead-still camera)** and opened on a **static hook card**; the music sat at −32 dB and every
effect was low-passed at 5 kHz.
v2 is on by default for every reel.json (set `"style": "v1"` to get the old look):
- camera: push-in (0.09, verse 0.05) + punch on every cut + lateral drift + a kick on every tag / hook line; shot 0 starts on a
  pull-out reveal (`reveal`, default 0.28); camera centres on the cast (override with `cam`, `zoom`, `punch`, `pan`)
- hook: no card — lines slam in one after another over the moving scene, last line in gold (`drawHookV2`)
- atmosphere (src/atmos.js): drifting smoke, dust motes in the lamp light, lamp gusts, film grain; puppets sway/breathe on their
  rods (`sway: false` to stop one); per shot `atmos: 0..1`
- sound (tools/mix.py, V2): boom+shimmer at 0:00, swipe on every cut, the reel's bed lifted to −29 dB (was −32), tanpura under the
  verse. **No dholak** — the owner asked for it to be removed (18 Dec 2026); `dholak()` is still in mix.py but not used; voice gets low-cut, presence lift, 2.5:1 compression and
  a short room; effects up to 9 kHz. Music sits ~10 dB under the voice in the gaps (was ~18).

## Chat format "कृष्ण से चैट" (18 Dec 2026) — RETIRED 19 Dec
FLOPPED: parinam-chat on IG after 16 h = 71 views, 72.6% 3-s skip (worst ever). Owner: avoid this style. Back to shadow-puppet v2 + strong hooks from 19 Dec. Kept for reference only.
Owner first liked it; reels from 18 Dec were briefly in this format (parinam … bahas, files reels/<name>-chat.mp4, covers/<name>-chat-cover.jpg).
- Engine: engine/chat/ (chat.js canvas renderer, index.html, fonts/, specs/all.json). `engine/chat/chatify.sh <name>` builds ~/faceless-shorts/<name>-chat from an already-aligned <name>-reel (needs data/narration.wav, words.json, lines.json) and writes out/<name>-chat.mp4 (−14 LUFS) + cover.
- Structure: 2 AM lock screen + notification = hook (from reel.json hook.t), the viewer's first line types as a quick-reply; lines 0–1 = "me" bubbles typed live; then contact bubbles with karaoke word reveal; verse = gold shloka card (Tiro font, ghanta); line 5 = forward ask; line 6 = app link-card with an app screenshot; follow pill at the end.
- specs/all.json per reel: base `_gita` (कृष्ण, peacock-feather avatar, scr-player.png) or `_hanuman` (हनुमान जी, gada avatar, scr-japalive.png); msgs = [line, side(me|k|shloka|app), emph-map or shloka ref].
- Sound: santoor bed, ping at 0, key taps while typing, swipe on send, pop on reply, ghanta on shloka, shimmer on app card. No dholak.
- Owner asked to keep trying new styles in between — alternate an experimental format every few days.

## Chibi story films (Dec 2026)
Code: engine/chibi. Runs from /home/claude/anime/chibi with the `_*.py` files beside build.py.
1. `prep.sh PROJ` (voices -> timing), 2. write `_PROJ.py` with `S(...)` shots, 3. `sheetd.sh PROJ` (stills sheet), 4. `mk.sh PROJ OUT` (music, mix, render).
`_props.py` holds the shared cast (Karna, Hanuman, Sheru, Narad...), places and props. `land()` in build.py makes the 16:9 long video.
