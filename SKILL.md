---
name: game-story-video
description: Make a long-form animated "game story" documentary for a YouTube channel, from research and script through the ElevenLabs voice timeline, 2D Skia vector animation (studio2d engine), synthesized score and SFX, captions and the final 1080p60 encode, plus thumbnails. Use for any new Part (GoW Part 2-5 or another game), for resuming a render, fixing a chapter, remixing audio, or making a teaser Short, thumbnail.
---

# Game story video pipeline

This skill is the written-down version of the system that produced
`ghost_of_sparta_pilot.mp4`, `ghost_of_sparta_sonnet.mp4` and
`gow_part1_ghost_of_sparta.mp4`. The code is the pipeline; these notes say
how to drive it and what was learned the hard way.

**Quality bar: `ghost_of_sparta_pilot.mp4`.** The user judged it far better than Part 1,
which used the same engine. The difference is scene staging: short shots, close framing,
layered light, no replayed or slowed shots, little text. Every scene must meet
`reference/pilot_quality.md`; when it conflicts with anything else here, it wins.

Read in this order before doing anything:
1. This file (rules and the overall flow).
1b. `reference/pilot_quality.md`: the 13 scene rules (13 = detailed backgrounds in every shot), shot recipe and process. **Required before any scene work.**
2. `reference/pipeline.md`: every stage with exact commands and file formats.
3. `reference/engine_api.md`: the studio2d drawing engine and `common.py` helpers.
4. `reference/lessons.md`: bugs, fixes and quality rules. Read it before writing scenes.
5. `reference/channel_art.md`: only for banners, profile pictures and thumbnails.
6. The project's `PROGRESS.md`: the single source of truth for any project in flight.

## Hard rules (the user set these; never break them)
- **No TTS or voiceover generation of any kind** (no Qwen, Kokoro, ElevenLabs regeneration)
  unless the user asks for it in that conversation. The user records the narration in ElevenLabs
  and hands over WAVs. If audio is missing, leave a silent gap and report it.
- **No AI image or video generation in the videos.** No game footage, game music, game
  logos or game audio. Every frame is vector-drawn in code; all music and SFX are synthesized in code.
  (Channel art is different: the user may generate it in ChatGPT or Higgsfield; see channel_art.md.)
- Legal card in every video, and in the description:
  "Unofficial fan retelling. Not affiliated with Sony Interactive Entertainment or Santa Monica Studio."
  (Swap in the right publisher and studio for another game.)
- **Everything stays on D:.** C: is almost full. Venvs, model caches and frames all go on D:.
- Close nothing of the user's. Run long jobs in the background and resume them; never kill the user's processes.
- Don't commit or push unless asked. The local git repo in `this folder` is for snapshots.
- Keep the user's email and personal details out of every request to an outside service.

## Deliverable spec (every long video)
- `<slug>.mp4`: 1920×1080, 60 fps (true 60: no duplicated frames),
  H.264 crf 16 yuv420p bt709, AAC 192k 48 kHz stereo, **-14 LUFS integrated, true peak ≤ -1.5 dBTP**, `+faststart`.
- `<slug>.srt`: from word timings, ≤ 42 characters a line, ≤ 2 lines, speaker labels for character lines.
- `projects/<proj>/contact_sheet.jpg`: one frame every 10 s.
- Verified with ffprobe, ebur128 and a 3-point A/V sync check before reporting.

## The flow (details in reference/pipeline.md)
1. **Research and decide**: series split, length and voice plan (`decisions.md`, `REPORT.md`). Part 1s get 3-12× the views of their sequels, so every Part 1 must stand alone. Target 15-20 min.
2. **Script** (`script.md`): beats `N.M` grouped into chapters; each has an `[ON SCREEN: …]` note tagged `REUSE:` / `NEW:` / `REUSE PILOT sNN`, plus its narration. Include the hook (scored), a retention map of open loops and payoffs, a re-hook about every 90 s, chapter cards every 1.5-2 min, a runtime line, title/thumbnail pairs, a teaser Short, a new-assets list and lore checks. The narration stays serious; the jokes live in the visuals.
3. **Voice**: the user records it in ElevenLabs. Check the takes with faster-whisper (`voice/transcribe.py`), choose takes, write `voice/VOICEOVER.md` and `voice/beat_timing.json` (beat → file, start, end).
4. **Timeline** (`build_timeline.py`): global times for every beat, card holds, unvoiced character-line holds and the end screen → `timeline.json` + `voice_master.wav`. Never time-stretch the voice; only insert silence.
5. **Picture**: first write a cut list per chapter (shot start times, framing, sync words), with shots of 2-4 s, so a 10 s beat becomes 3-4 shots through `seq()`. Then one file per chapter (`chNN_name.py`) that registers `REG['beat'] = fn(c, t, d, T)`; shared helpers go in `common.py`, and the pilot's light and acting helpers are in `studio2d/pilotkit.py` (`WARM`, `FLOOR`, `MOON`, `SUNL`, `FIREUP`, `HALO`, `talk`, `hit_shake`, `L_*`). Never replay pilot shots through `pilot()` and never play any animation below 0.85x. Render one still at 60 % of every shot onto a sheet, look at every frame, fix everything, then re-check the changed shots.
6. **Render**: `render.py pull` with 16 workers through `run_pull.sh` (resumable, queue-based). Plan on about 15 h for an 18-min film on this PC.
7. **Sound**: `mix.py` (synth score + SFX + ducking under the voice) → `mix.wav` → a two-pass loudnorm (`master_audio.sh`) → `master.wav`.
8. **Captions**: `build_srt.py`. **Encode**: `encode.py`. **Contact sheet**: `contact.py`.
9. **Verify and report** (checklist in pipeline.md).

## Working style that gave the best results
- Fresh, short sessions; hand over through `PROGRESS.md` and a one-page brief (see `projects/gow_ch1/HANDOFF_PROMPT.md`, a model brief). Chat length drives cost more than the model does.
- Opus (high effort) for the script, cut lists and all scene code: the pilot's scenes were written by Opus, and the Part 1 scenes that missed the bar were not held to these rules. Sonnet is for mechanical work: rendering, re-timing, mixing, encoding and fixing bugs that are already listed.
- Text on screen is rare: at most 2-3 slammed cards a minute (numbers, titles) plus speaker captions. Part 1's 252 pop labels made it look busy and cheap.
- Stills before frames: `render.py stills OUT t1 t2 …` makes a labelled sheet. Look at every sheet yourself: characters on-model, continuity (e.g. skin colour), readable text, nothing cropped, nothing floating.
- Build a new asset once, in `studio2d/` or `common.py`, so later Parts reuse it.
- Write `PROGRESS.md` after each milestone: done, rendering, frame counts, problems, next step, how to resume.

## Where things are
See `README.md` for the folder map. The main working project is
`projects/gow_ch1/`; copy its structure for a new Part (`projects/gow_ch2/`, …).
