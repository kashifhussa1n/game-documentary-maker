# studio2d engine and scene API

All vector, all code: Skia raster surfaces at 1920×1080. No image assets. Static backgrounds are cached as images.
Source: `studio2d/`. Read a function's code before using it; the signatures below are the map.

## ink2d.py: the drawing core
- Maths and easing: `clamp`, `lerp`, `sm` / `sm5` (smoothstep), `back` (overshoot), `spring`, `kf(t, (t0,v0), (t1,v1), …, ease=sm)` keyframes, `noise(x, seed)` / `noise2`.
- Colour: `rgb`, `col(c, a)`, `mixc(a, b, u)`, `mulc` (multiply).
- `Light(key, shade, rim, ink, d=(dx,dy))`: one scene light that tints every base colour, its shadow, its rim and the ink. Presets in common.py: `LDAY`, `LDUSK`, `LNIGHT`, `LFIRE`, `LINK`, `LSTONE`, `LGOLD`, `LK(flash)`, `black()`.
- Paths: `spl(pts, closed, n)` Catmull-Rom (a point `(x, y, 1)` is a hard corner), `path`, `dev` (deform), `sway` and `breathe` (secondary motion), `chain(*fs)`.
- `Ctx(c, L, outer, lw)`: canvas + light + pass. Characters draw twice: an `'outer'` pass (fat silhouette = the outline) and a `'full'` pass.
- Primitives: `shape(x, pts, fill, sh=shadow, lw, rim, inner, …)` (filled and inked, with cel shadow and rim), `ink(x, pts, w, t0, t1)` (tapered stroke), `tone(x, pts, c, a)` (flat tone patch), `limb_pts`, `ik(a, b, l1, l2)` 2-bone IK, `lock`.
- Layers and effects: `surf`, `layer(draw, scale, blur)`, `put`, `on` (blend), `edge` (rim from an alpha edge), `radial`, `linear`, `glow`, `flame`, `embers`, `smoke`, `shaft` (light shafts).
- `finish(c, s, t, bloom, vig, grain, thr, shake)`: the film look (bloom, vignette, grain).

## film.py: camera and staging
`cam(c, depth, x, y, z, rot)` parallax camera; `drift(t, a, s)` handheld drift (x, y, rot); `flick(t)` fire flicker;
`person(c, L, draw, lights, outer, lw, rimc, rimd, rima)` draws a character in both passes with a rim light;
`cached(key, fn)` memoises static images; `subtitle`.

## Cast (characters are control points only)
- `cast.py`: `warrior(...)` (adult hero, waist up), `warrior_back`, `soldier`, `fist`, `blade(…, hot, chain_to)`, `chain_links`, `SKN` (skin colours, switched by `common.skin('tan'|'ash', u)`), `both`.
- `cast2.py`: `hand_` (curl per finger), `forearm`, `head_side`, `warrior_side`, `walk_pose(u)`, `king`, `ares`, `oracle`, crowds `small_soldier`, `small_barb`.
- `cast3.py`: `simple_head(skin, hair, style, beard, eye, look, mark, …)`, `robed(...)` and named presets (`lysandra`, `callisto`, `calliope`, `athena`, `persephone`, `fury`, `oldman(kind=…)`), `kid(who=…)`, `cronos`, `titan_body`, `hydra_head`, `serpent_neck`, `cyclops`, `harpy`, `owl`, props (`shovel`, `flute`, `pandora_box`, `scroll`).
- `cast_k.py`: the series hero's face model, built from reference study. `STYLE='square'` is the approved "option C" face on the pilot body. common.py swaps `kratos_head` / `kratos_side` into cast, cast2 and sets at import. Backups: `cast_k_*backup.py`.

## Sets (backgrounds)
- `sets.py`: `sky_night`, `cloud`, `column`, `meander`, `hut` / `hut34`, `ground`, `debris`, `amphora`, `cart`, `crag`, `big` / `putbig` (cached big layers). Also shot helpers used in pilot scenes: `at`, `shadow`, `fires`, `burst`, `flash`, `shake`, `bg`, `grade`, `sword`, `star`, `rain`.
- `sets2.py`: `plain` (day plain), `strip` / `row` (parallax strips), `vortex`, `bolt`, `doors`, `temple_front`, `temple_inside`, `floor_close`, `slash`, `streaks`, `ash`, `dust`, `card`, `says` (pilot speaker caption).
- `projects/gow_ch1/common.py` adds: `storm_sky`, `lightning`, `sea`, `storm_cliff`, `ground_rock`, `day`, `inkwash`, `olympus`, `throne`, `desert`, `underworld`, `elysium`, `athens`, `prison`, `house`, `temple_dark`, `map_greece`, `blackness`, `pandora_temple`, `cronos_walk`, `bundle`, `zeus_sil`.

## common.py scene helpers (projects/gow_ch1)
- Timing: `vs(k)` beat start, `wt(k, i)` / `wl(k, i)` word i (global or local), `wf(k, 'word|alt', n, end)` local time of the n-th match, `nw(k, word)` count of matches.
- Staging: `view(t, d, seed, z=(z0,z1), x=(…), y=(…), amp, ease)` → `V`; `with incam(c, V, depth):`; `hero(c, t, X, Y, s, L, kind='front'|'side'|'back', **pose)`; `fig(c, X, Y, s, fn, L)` for any cast function; `blink(t)`.
- Cutting: `seq(c, t, d, T, parts)`, `dissolve(c, t, d, T, A, B, at_, dur)`, `fade(c, a, color)`, `tinted(c, draw, matrix)` (`SEPIA`, `GREY`, `mixm`), `pilot(c, i, t, d, speed, force, text)`.
- Text: `font`, `text_c` (outlined, centred), `wrap`, `pop(c, txt, u, x, y, size, color)` (bouncy label), `pop_words(c, t, k, items)`, `says(c, who, txt, u, dur, color)` speaker caption (colours in `COLS`), `chapter_card`, `legal(c, T)`.
- Output: `frame(T)` → surface, `save(s, path, q=95)` (writes `.tmp.jpg`, then `os.replace`).

## pilotkit.py (the pilot's light and acting helpers)
`from pilotkit import *`: light passes for `person()` (`WARM(f)`, `COLDWARM(f)`, `FLOOR(a, y)`, `SUNL()`, `MOON()`, `FIREUP(f)`, `HALO(x, y, r, f)`), scene lights (`L_DAY`, `L_FIRE(f)`, `L_MOON`, `L_DUST`, `L_TEMPLE`), `flick(t)`, `talk(T, words)` (mouth from word timings) and `hit_shake(t, at)`.

## Pilot scene files (patterns to copy)
- `projects/ghost_of_sparta/ghost.py`: **the quality bar.** Pilot 1 (62 s, 22 shots), its `mix.py` (the original synth kit), and `mk.sh` (one still per shot on a sheet). Read s02, s08, s10, s11, s12, s17 and s20 before writing scenes.
- `projects/ghost_sonnet/scenes.py`: pilot 2, 22 scenes `s01…s22(c, t, d)` with `stills` / `part` / `info` modes. `common.pilot(c, i, …)` replays these, but don't use it for new videos (see pilot_quality.md rule 3).
- `style_test/` (Blender toon test) and `studio2d/film.py` (style test 2): early experiments, kept for reference only.

## Channel-art engine (separate)
`_ext/claude-drawing-skill` (github.com/cloveric/claude-drawing-skill, commit 6af36dc): `lib/cartoon.py` `Cartoon`, a
numpy + Pillow brush-pen cartoon renderer (fill, shade, outline, line, glint, sparkle, letter, note). Used by

