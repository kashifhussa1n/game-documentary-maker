# Lessons, bugs and quality rules (read before writing scenes)

## What the user wants (their own words and verdicts)
- **9 Dec 2026 verdict:** the 62 s pilot is "really amazing"; GoW Part 1 is "not that great". Every new scene follows `pilot_quality.md` (2-4 s shots, close framing, layered light, no replayed or slowed pilot shots, few text pops).
- Match the 2D look of Historically ("My Favorite Greek Myths") and KinoMakesSense: true 60 fps with no duplicated frames, whole-body warp, a light pass per shot, constant camera drift, dark painted backgrounds with strong rim light. Study references frame by frame at 60 fps.
- The vector 2D engine (studio2d) beat the Blender toon test and replaced it. Don't go back to Blender or Remotion unless asked.
- The user judges by the finished look. Their earlier channel-art attempts were called "terrible", so show stills early and fix what they point at.
- Narration: the user records it in ElevenLabs (plain text; they disliked the v4 audio-tag version). Never generate voice locally without an explicit request in that conversation. Cost is about 1 ElevenLabs credit per character.
- Everything original: no AI images in videos, no game assets. Character lines are original wording.

## Process lessons
- **Session cost is driven by chat length.** The same Sonnet spent twice the tokens per call in a long chat. Fresh session per chapter batch; hand over through PROGRESS.md. Never continue production past about 200k context.
- **Render with a shared queue, not a static split.** `render.py part I N` left 12 workers idle while 4 ground through the heavy chapters. `pull` mode (12-frame blocks claimed with `O_CREAT|O_EXCL`, interleaved across chapters) keeps all 16 busy.
- Early throughput looks high because chapter-card frames are cheap; estimate from a 20-minute window, not the first 5.
- Log errors per frame and keep going; a watcher can `grep ERROR logs/pull_*.log`. Write frames as `.tmp.jpg` and rename them into place, so killed workers leave nothing half-written.
- `du` over `frames/` (60k files) times out; count with `render.py count` or `ls | wc -l` per chapter.
- `encode.py` relinks `frames/all` every run, so a re-rendered frame never leaves a stale link. It refuses to run with missing frames.
- Test the whole chain early with `encode.py test 3000` (1080p60, A/V offset 0) before the 15-hour render ends.
- Loudness: the synth mix is quiet and peaky. A 9 dB lift plus `alimiter` before a linear two-pass loudnorm hit -14.0 LUFS / -2.0 dBTP with no pumping. Single-pass dynamic loudnorm pumps.
- Whisper writes "By the way." over trailing silence. Trim the take (Part 1: `vo_1_part1` at 318.6 s).
- Whisper on GPU: the a venv with faster-whisper, with the CUDA torch DLLs on the DLL path (see `voice/transcribe.py`). Pass numpy audio, not file paths.

## Drawing and scene bugs found (and the fix)
- Hero face: option C (`cast_k.STYLE='square'`) on the pilot body was approved. The v3/v4 bodies and the round 'v3n' face were rejected; backups live in `studio2d/cast_k_*backup.py`.
- Continuity: the hero is tan with the red tattoo until beat 6.11, then chalk-white ash (`skin('ash')` switches automatically at `vs('6.12')` in `frame`). Kid Kratos: bald, scowling, no tattoo. Deimos: dark hair, red birthmark over one eye (`simple_head(mark=1)`).
- `tone(raw=True)` crashes on 3-tuples (corner flags): strip the flag before passing points.
- A function parameter that shadows a helper (`fist=` vs `fist()`) breaks the helper silently: rename the parameter.
- Eyelid clipping: sort the lid endpoints (`a, b = sorted([o, i])`) or the left eye clips the wrong side.
- A `wf()` word miss prints `WARN no word` and falls back to the middle of the beat. Grep render logs for WARN after writing a chapter.
- Captions (`says`) must not cover faces: keep speakers in the upper two-thirds, or move the caption.
- Text: Impact for pops and cards, Georgia for scrolls. Outline every text (`text_c` ow=10) so it reads on any background.

## Quality checklist per chapter (stills)
1. Every shot moves (drift at least; nothing frozen for more than about 1 s).
2. Faces on-model, hands attached, no limbs crossing the body wrongly.
3. Skin continuity, and the right costume for the era.
4. Text readable at phone size, inside the title-safe area, spelled right.
5. Each music hit or SFX lands on a word or a cut (`W(beat, 'word')` in mix.py).
6. Character-line captions are held 2-2.5 s with a sound accent.
7. Legal card visible at about 0:40.
