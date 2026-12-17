# The pilot quality bar (binding for every scene)

`ghost_of_sparta_pilot.mp4` (62 s, 22 shots, `projects/ghost_of_sparta/ghost.py`) is the quality
bar the user picked. GoW Part 1 used the same engine and characters but looked clearly worse.
The difference is how the scenes were staged, not the engine. Read this before writing or
reviewing any scene. Open `ghost.py` and copy its patterns.

## What Part 1 did differently (measured 9 Dec 2026)
| | Pilot (the bar) | Part 1 (judged "not that great") |
|---|---|---|
| Shot length | 2.8 s average (21 cuts in 62 s) | 6.0 s average (177 cuts in 1,064 s; 98 beats of about 10.6 s, mostly one composition each) |
| Character size | Hero scale 1.2-2.5 in most shots; faces fill a third of the frame | Median scale 1.0, 22 % of figures at 0.7 or smaller; many wide shots of small figures |
| Reused shots | Each shot drawn for its line | Pilot shots replayed at 0.3-0.6x speed to fill 10 s beats (slow, mushy motion) |
| On-screen text | 2 title cards plus speaker captions | 252 text pops (labels, jokes, captions) |
| Lighting | Every character goes through `person()` with 2-3 light passes plus a coloured rim | Many daylight and flat bright shots with one light |
| Backgrounds | Dark, painted and layered, with depth blur on near and far layers | Bright, flat, often empty |

## The 13 rules
1. **Cut every 2-4 s.** A narration beat of 10 s becomes 3-4 shots (`seq()`), each with its own framing. Never hold one composition longer than about 4 s unless something big moves.
2. **Frame close.** Default to medium (waist up, hero scale 1.3-1.7) and close-ups (head scale 2.3-4). Use at most one wide establishing shot per scene, and give it foreground depth: a blurred column, grass or shoulder at depth 1.1-1.7.
3. **Each shot gets new drawing for its line.** Don't replay pilot shots, and never play any animation slower than 0.85x. To reuse, reuse the function with new staging, lighting and camera.
4. **Light every character with `person()`.** Pass 2-3 light passes, then a rim:
   - a SoftLight colour gradient from the light side (warm fire or sun on one side, cool blue on the other),
   - a Multiply floor darkening (`FLOOR(.6-.8, y)`),
   - an optional radial or flash pass,
   - a rim light (`rimc`, `rimd`, `rima` 0.35-0.6) in the colour of the strongest light.
5. **Mood palettes, not daylight.** Dusk, fire, storm, moonlight or temple gloom. Even day scenes use the darkened `plain(..., 'day')` palette with low bloom (0.15). Bright flat skies looked cheap.
6. **Something always moves on every frame (true 60 fps).** Camera `drift()` plus a slow push (`z` 1.0 → 1.05-1.15), embers, ash, smoke, flame, cloth or beard `sway`, breathing, blinks, and the mouth on the words with `talk()`.
7. **Acting is staged on the words.** Pose and expression changes land on word times (`wt` / `wf`) with `back`/`spring` overshoot: head lifts, eyes widen, brows drop, mouth opens. At least one clear change in expression per shot.
8. **Effects punctuate beats.** Lightning on shouted words, flash plus shake on hits, smear `slash()` on swings, a `dust()` puff on footfalls, sparks on clangs. Each one has a matching sound in `mix.py` on the same frame.
9. **Text is rare.** Use a slammed `card()` only for a number or a title (2-3 per minute at most), and speaker captions (`says()`) only for character lines. No joke labels and no running pop words; the drawing carries the joke.
10. **Darken to the edges.** `finish()` with bloom 0.5 (0.15 in day shots), vignette 0.58, grain 0.024, and a Multiply floor gradient on characters. Bright edges and corners read as cheap.
11. **Contrast in every frame.** One warm and one cool light, a dark background behind a lit subject, and a glow (`glow()`) behind the focal point.
12. **No gore; grief through objects.** Use an empty hand, a toy or a dropped weapon in a close-up insert with slow dust.
13. **Detailed backgrounds in every shot (user-approved 10 Dec 2026).** No plain gradients or bare walls. Build 7 layers: sky (lit clouds, sun/moon, birds), far (hazy mountains, a hill town or temple), mid-far (olive groves, cypresses, ruins), the set with **4-6 props that say who lives or works there**, textured ground (patches, path stones, grass, flowers), a blurred foreground at depth ~1.4, and air (dust motes, embers, rain, ash). Something in the background moves (smoke, cloth, trees, birds). Close and medium shots keep the set behind the actor, softly blurred (`layer(..., blur=2-3)`). Keep it a bit detailed, not busy: characters stay brightest and sharpest; the background is darker and softer behind faces, with the detail at the edges. Apply this to every scene that lacks detail **and** improve scenes that already have some. Reference look: `projects/gow_ch1/v2_stills/detail_house_wide.jpg`, `detail_house_medium.jpg` (code `projects/gow_ch1/detail_example.py`, props `studio2d/village.py`); plan `projects/gow_ch1/DETAIL_PLAN.md`.

## Shot recipe (copy from ghost.py, e.g. s02, s08, s11)
```python
def shot(c, t, T):
    hx, hy, hr = drift(t, .9, SEED); z = 1.04 + .05 * t               # handheld drift + push
    <background at parallax depth .1-.6 via cam(c, depth, hx, hy, z, hr)>
    <atmosphere: shafts, smoke, embers behind>
    L = Light(key, shade, rim, ink, light_dir, rim_a, flick(t))        # scene light, flickering if fire
    c.save(); cam(c, 1., hx, hy, z, hr); c.translate(X, Y); c.scale(S, S)  # S = 1.3-2.5
    person(c, L, lambda x: warrior(x, t, ..., head=dict(turn=kf(...), nod=kf(...),
           angry=kf(...), lid=kf(...), o=talk(T, 'bNN'))),
           [(full(linear(... warm side → cool side)), skia.BlendMode.kSoftLight, .9),
            FLOOR(.7, 500)], rimc='#ff9a50', rimd=(-6, 4), rima=.45, outer=8, lw=3.9)
    c.restore()
    <foreground: blurred flames or shoulder at depth 1.1-1.7, embers in front>
    <effect on a word: bolt/flash/slash/card, with a sound in mix.py on the same time>
```

## Process that produced the pilot
1. **Script first, in short beats.** 150-170 words a minute, one image per sentence. Speaker lines short and original.
2. **Voice and timings before picture.** Every shot length and every action is keyed to `timing.json` word times. Never time-stretch the voice.
3. **Shot list = cut list.** Write the start time of every shot and its sync points (word or SFX times) before writing code. Aim for 2-4 s shots.
4. **Write all shots, then one still at 60 % of each shot.** Put them on one contact sheet (`mk.sh`), look at every frame, and list every problem: cropping, hidden faces, flat light, overexposure, wrong pose, text covering faces.
5. **Fix everything in one batch, re-check only the changed shots** (two frames each, at 30 % and 85 %).
6. **Render, then check motion.** A 60 fps duplicate-frame test, plus frame strips of the action shots (walk, fight, chains). Fix what reads badly in motion (heads leaving frame, enemies not reacting, dead eyes) and re-render only those frames.
7. **Sound last, timed to the same cut list.** Synth score per shot, SFX on the sync points, ducking under the voice, then a Whisper check that every line is understood over the music. Limiter, then -14 to -15 LUFS with true peak at or below -1.5 dBTP.

## Model and session
The pilot scenes were written by Opus. Use Opus (high effort) for shot lists and scene code.
Sonnet is fine for mechanical work: rendering, re-timing, mixing, encoding and fixing listed bugs.
Work in short fresh sessions, a few chapters at a time, handing over through `PROGRESS.md`.
