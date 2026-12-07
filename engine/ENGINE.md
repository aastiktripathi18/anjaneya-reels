# Anjaneya reel engine v1

A reel is a **`reel.json`** (shots of scene templates + a cast of puppets/props + hanging tags, all timed to the
voice's words). One command turns it into a finished mp4 + cover. No per-reel JavaScript.

```
engine/make.sh <name>            # build  = setup align check sheet   → look at ~/faceless-shorts/<name>-reel/review/all.jpg
engine/make.sh <name> render     # render = check mix video deliver   → out/<name>-reel.mp4 + out/<name>-cover.jpg (−14 LUFS)
engine/make.sh <name> all        # both
```

Inputs: `engine/reels/<name>/reel.json`, the voice `$VOICE_DIR/reel-voice-<name>.wav` and its exact TTS text
`$VOICE_DIR/<name>.txt` (else `engine/scripts/<name>.txt`). `VOICE_DIR` defaults to `~/Downloads/reel-voice`
(Mac) or `/mnt/user-data/uploads/reel-voice` (cloud). Needs ffmpeg, node 22+, Chrome, python3 (numpy, scipy) and
pocketsphinx (auto via `uv` if missing). `SHEET_STEP=2` for long reels. Rendering ≈ 6 min per minute of video on 2 cores.

Setup always copies `engine/template/` fresh into the work folder, so an engine fix reaches every reel on its
next run. Old reels (bandhu, sukh, …) keep their hand-written `shots.js` and are unaffected.

## Production loop (what a batch costs)

1. Write `reel.json` (≈ 10–17 shots; copy the closest existing reel — `jaago`/`tulna`/`santulan` for Gita
   problem-first reels, `aatur`/`jambavan`/`poonch` for Hanuman stories).
2. `make.sh <name>` → read `review/all.jpg` once. Fix in JSON. For one moment: `node tools/capture.mjs frames review/f "12.3,40"`.
3. `make.sh <name> render`. Push `out/*.mp4` → `reels/`, covers → `covers/`. Schedule (HANDOFF → Publish).

## reel.json

```jsonc
{
 "name": "jaago", "title": "…",                   // title → script.json
 "music": [{ "bed": "bansuri", "start": 0, "fade_in": 1.0 }],   // optional (default bansuri). beds: bansuri om damru dawn rain santoor; level in dB (−32)
 "outro": { "sub": "भगवद्गीता · हर श्लोक, अर्थ के साथ" },        // app + store cards, auto on the lines with "अंजनेय" and "App"
 "cover": 4.2,                                     // seconds: the frame used as cover
 "cues": [[0.1, "fire", 0.3]],                     // reel-wide sound cues [anchor, type, gain]
 "custom": false,                                  // true → engine/reels/<name>/custom.js may add scene functions
 "shots": [ … ]
}
```

### Time anchors (everywhere a time goes)
`12.3` · `"L3"` line 3 start · `"L3e"` line 3 end · `"word@3"` first matching word in line 3 · `"word@3#1"` second
match · `">word@3"` word end · any of these `+0.4` / `-0.2`. Lines are the non-empty lines of the script, 0-based.
Punctuation/quotes are ignored; a word that isn't in the line fails `check` with the line's words listed.

### Animated values (any x, y, s, rot, alpha, blur, glow, lamps, heat, red, pose values, prop params)
`0.8` · `{"from": 0, "to": 1, "at": "word@2", "dur": 0.6}` · keyframes `[[0, 0.7], ["छोटी@0", 0.45, 0.6]]`
(hold, then ease to each value at its anchor over its duration). Arrays (e.g. arm angles) and booleans (flip) work.

### Shot
```jsonc
{ "line": 4,            // default start = line 4 start − 0.15 s (first shot always 0)
  "at": "word@4-0.2",   // or an explicit start
  "scene": "stage",     // stage | source | verse | doubles | strip | list | cta
  "note": "…",          // shown by `check`
  "lamps": 0.9, "heat": 0, "tint": 0, "red": 0,   // lamp-lit screen; red = enemy wash
  "ground": false, "shake": ["word@4"],
  "cast":  [ item, … ], // drawn in order; "front": true items go after the ground
  "tags":  [ {"t": "…", "at": "word@4", "x": 540, "y": 420, "size": 56, "red": true, "green": true, "out": anchor, "strike": anchor, "sfx": "pop"|false, "gain": 0.4, "in": null (always on)} ],
  "texts": [ {"t": "आतुर", "at": anchor, "y": 470, "size": 110} ],    // big leather words
  "fx":    [ {"type": "wind"|"glow"|"flash"|"dark", …} ],
  "cues":  [[ "word@4", "thud", 0.5 ]] }
```
Every tag pops with a soft `pop` unless `sfx` says otherwise. Tags have no nail dot; use Jakarta digits (1 2 3).

### Cast item
```jsonc
{ "p": "man", "x": 540, "y": 1360, "s": 0.8, "flip": false, "rot": 0, "alpha": 1, "blur": 0, "glow": 0.5,
  "in": anchor, "out": anchor, "enter": "fade"|"rise"|"pop"|"grow", "inDur": 0.5,
  "pose": { … }, "walk": true, "arc": {"from": [x,y], "to": [x,y], "h": 600, "at": anchor, "dur": 1.2},
  "rod": true, "bob": 5, "halo": {"a": 0.5, "dy": -300, "r": 420}, "shake": [anchor], "front": false }
```
- **People** (`humanP`, origin = pelvis, feet ≈ +420·s): `man krishna arjuna rishi tulsi ram lax brahmin gold red grey
  s1 s2 s3 ravan (10 heads) meghnad rakshas vibhishan jambavan (bear head)`; override colours with `"look": {…}`.
  Pose: `armF/armB [shoulder, elbow]` (radians; −π/2 = up), `eye 0..1`, `bowDown`, `namaste`, `bless`, `walk`.
- **Hanuman** `hanuman` (origin = pelvis, feet +430·s), **vanara** (`hue`). Pose: `gada`, `gadaUp`, `armF/armB`,
  `crouch`, `sit`, `bow`, `jaw`, `eye`, `walk`, `tail` (length, 1–2.8), `wrap` (cloth 0..1), `fire` (0..1).
- **Props**: `phone(lit) cot blanket(col) sun moon chain(n,gap) pot(col) tree bird stairs key waves(col) lanka rock
  mountain army(n) sita ashoka palace(seed,lit,w,h) diya(flame) cloud bear fire(w,h,n,k) balance(tilt,left,right)
  news plate(full) bag bubble(dots) rope(k,w) trophy path(shiny,bend) clock(spin) heart yogi(eye)`.
  Phone in a man's front hand (pose `armF [0.3,-1.6]`): x + 217·s, y − 415·s, phone s ≈ 0.72·s, rot −0.25.
  Sleeping man on a cot: man rot −1.5708, eye 0.1, ≈ (cot.x + 30, cot.y − 55) with s ≈ 0.7·cot.s.

### Scene templates
| scene | params | what it does |
|---|---|---|
| `source` | `who` (krishna/hanuman/tulsi/rishi/jambavan…), `book`, `ref`, `bookAt`, `refAt` | speaker rises in; book + chapter/verse tags; ghanta + riser |
| `verse` | `lines: [li…]` (rows split at "…") **or** `line` + `rows` (+ `skip` n leading words); `who`, `y0`, `size`, `gap` | verse words light up with the voice |
| `doubles` | `gold`, `red`, `merge`, `x,y,s,pose` | bandhu: the man + his gold friend / red enemy doubles |
| `strip` | `from`/`to` (poison nectar grey red or rgb), `y`, `at`, `bead: [a,b]`, `labels` or `strips: […]` | sukh: शुरू→अंत strip with travelling lamp-bead |
| `list` | `items: [{p, t, at, s, labelDy, red, …}]`, `y`, `cols`, `rowGap` | modern examples pop in one by one, each with a label |
| `cta` | `q`, `qAt`, `qSize`, `answers: [{t, at, red, x, y, size}]` | question + "कमेंट करें 👇" (on "कमेंट") + answer tags |
| `stage` | — | just the cast/tags/texts/fx |

All scenes accept `cast`, `tags`, `texts`, `fx`, `cues` on top of what the template adds.

### Style rules (from what performed)
Open on a common person's everyday problem; one verse; 2–3 modern examples; one-word comment. Hook frame never
empty at t=0 (put the cast on screen from 0 and a tag at ~0.15 s). Avoid stretches > 1.5 s with nothing new: keep
people on screen while the voice builds up to the next tagged word.
