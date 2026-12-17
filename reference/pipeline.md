# Pipeline: every stage, its files and commands

Python for everything visual and audio: `studio2d/.venv/Scripts/python.exe`
(packages: skia-python, numpy, Pillow). Call it `PY` below. Run shell scripts in Git Bash.
ffmpeg and ffprobe are on PATH.

Project layout (copy `projects/gow_ch1/` for a new Part):
```
projects/<proj>/
  script.md            shooting script (beats, ON SCREEN notes, narration)
  decisions.md         format, length, voice and legal decisions
  HANDOFF_PROMPT.md    the brief that starts a fresh production session
  PROGRESS.md          single source of truth while producing
  voice/               ElevenLabs takes, word timings, beat_timing.json, character_lines.txt
  build_timeline.py    -> timeline.json + voice_master.wav
  common.py            shared scene helpers, frame(T) dispatcher, cards, captions, lights
  chNN_<name>.py       one file per chapter: beat functions registered in REG
  render.py            stills / part / pull / count
  run_pull.sh          N queue workers
  mix.py               synth score + SFX + ducking -> mix.wav
  master_audio.sh      two-pass loudnorm -> master.wav (-14 LUFS, TP <= -1.5)
  build_srt.py         -> ../../<slug>.srt
  encode.py            frames + master.wav -> ../../<slug>.mp4   (encode.py test N for a quick check)
  contact.py           -> contact_sheet.jpg
  frames/chNN/fNNNNN.jpg   rendered frames (global frame index), frames/all = hard links for ffmpeg
  logs/                worker logs
```

## 1. Research and decisions
- `REPORT.md` (root): the 30 Nov research report (which channels do well, format, tools).
- `projects/gow_ch1/decisions.md`: model and cost rules, series plan (5 Parts plus a 40 s teaser Short each),
  length (Part 1 ≈ 15-20 min), voice plan, legal note. Use `yt-dlp` metadata for view and length numbers; give dates and sources.
- Comparable channels: KinoMakesSense, Historically, New Save File, Suggestive Gaming.

## 2. Script (`script.md`)
Format, as in `projects/gow_ch1/script.md`:
- Header: series, format, story coverage, voices, pace (155 wpm), legal line, visual-note tags.
- `## Hook`: write about 8 hooks and score them (the `uplika:yt-script` skill or `hookscore.py`). Keep the best, plus a backup.
- `## Retention map`: a table of open loops planted, and where each is paid off. Re-hook (⟳) about every 90 s.
- `## CHAPTER N: TITLE (m:ss-m:ss)`, then `**Beat N.M**`, then
  `` `[ON SCREEN: … REUSE x / NEW y / REUSE PILOT sNN …]` `` and the narration. Character lines: `KRATOS: "…"` (under 12 words, original wording, never quotes from the game).
- End sections: Runtime (words → minutes), Title + thumbnail pairs, Teaser Short (9:16, ~40 s), New assets to build (by priority), Lore checks.
- Continuity rules go at the top (Part 1: Kratos is tan with the red tattoo until beat 6.11, chalk-white ash after it).
- The narration is serious myth-telling; humour lives only in the visuals.
- Give the user `narration_for_elevenlabs.txt` (clean narration only, in parts under ElevenLabs' character limit).

## 3. Voice (the user records it; never generate it)
- The user exports ElevenLabs takes (Part 1: voice "William - Young Australian Man", stability 50, similarity 75, v4) into `voice/elevenlabs/el_HH_MM_SS.wav`, with word timings in `.json` (`{"words":[{"w","s","e"}…]}`, seconds within the file).
- Check every take with `voice/transcribe.py` (faster-whisper large-v3-turbo on CUDA, CPU fallback). Compare it with the script, pick takes, and note stumbles and hallucinations (Whisper writes "By the way." on trailing silence; trim it).
- Write `voice/VOICEOVER.md` (which files, in what order, trims, accuracy) and `voice/beat_timing.json`:
  `[{"beat":"0.4","chapter":"COLD OPEN","narration":[…],"character":[…],"file":"vo_1_part1","start":27.08,"end":33.12}, …]`.
  Beats with no narration have no `file`.
- Unvoiced character lines: `voice/character_lines.txt` (`N. WHO: text`), shown on screen with `says()` and a sound accent.

## 4. Timeline (`build_timeline.py` → `timeline.json`, `voice_master.wav`)
Settings at the top: `SRC` (wav → ElevenLabs json), `LIMIT` (trim), `LEAD` 1.2 s, `CARD` 2.7 s card hold before a
chapter's first narration, `CHAR` holds for character lines (2.5-3.6 s), `EXTRA_BEFORE` / `EXTRA_AFTER` breathing room
for music hits, `END_HOLD` 15 s end screen. Each beat is cut midway through the silence between neighbouring beats of
the same file. The read is never time-stretched.
`timeline.json` holds `fps`, `end`, `frames`, `card`, `cards`, and `beats` (each with `vis_start`, `vis_end`, the global word timings `words[{w,s,e}]`, and `line_at` / `line_dur` for character lines).
Part 1: 1064.049 s = 63,843 frames.

## 5. Picture
`common.py` loads the engine, applies the Kratos head swap (cast_k → cast/cast2/sets), loads the timeline and
defines `frame(T)`: chapter card if T is in a card window, otherwise `REG[beat](c, t, d, T)` (t local, d beat length,
T global), then the character-line captions (`LINES`), the legal card, and `finish()` (bloom, vignette, grain, with the look per beat from `LOOK`).

A chapter file:
```python
from common import *
def b121(c, t, d, T):
    V = view(t, d, seed=3, z=(1., 1.08))            # camera drift + slow push
    with incam(c, V, .6): olympus(c, t, *V)          # background at depth .6 (parallax)
    with incam(c, V):
        hero(c, t, 960, 900, .62, LGOLD, kind='front', head=dict(angry=.8))
    pop_words(c, t, '12.1', [('throne', 'GOD OF WAR', 960, 200, 120, '#ffd070')])
REG.update({'12.1': b121})
```
Time everything off the words: `wf(beat, 'word|alt', n)` gives the local time of a word, so `kf(t - wf(k,'blade'), (0,0),(.3,1))` starts a move on the word.
`seq(c, t, d, T, parts)` cuts between sub-shots, and `dissolve(...)` cross-fades. `pilot(c, i, t, d)` replays pilot scene `sNN`.

QA loop for each chapter: `PY render.py stills _cNN <t1> <t2> …` (global seconds) → look at `_cNN/sheet.jpg` → fix → repeat.
Check: on-model faces, skin continuity, hands attached, text readable and inside the frame, the captions don't cover faces, no empty or black frames, motion on every shot (drift at least).

## 6. Render
- **GPU by default** (RTX 4060): `ink2d.surf()` makes OpenGL render targets through a hidden `glfw` window, one context per worker (`glfw` is in `studio2d/.venv`). About 33x faster than the CPU per frame, same look (checked 10 Dec 2026 on 16 frames: mean difference 1-2 levels, only along ink edges). `STUDIO2D_CPU=1` forces the CPU; the GPU cache per worker is `STUDIO2D_VRAM_MB` (default 384). Inverse-filled paths inside a clip break on the GPU (they fill the clip box): use `ink2d.inv_fill()`.
- `PY render.py count`: frames done per chapter.
- `./run_pull.sh 16 [chapters]`: 16 workers claim 12-frame blocks (`frames/claims/bNNNNN`, made with `O_CREAT|O_EXCL`), interleaved across chapters so cheap and expensive chapters mix. Per-frame errors are logged and don't stop a worker: `grep ERROR logs/pull_*.log`.
- Resume after any stop: delete `frames/claims/` and any `*tmp*` frames, then rerun. Finished frames are skipped. Frames are written as `.tmp.jpg` and renamed into place, so a killed worker leaves no half-written frame.
- Speed on this PC: about 65 frames a minute on 16 workers; about 15 h for 64k frames. Don't run `du` over `frames/`; it times out.
- `render.py part I N` (the older static split) still works but leaves workers idle at the end; prefer `pull`.

## 7. Sound
`mix.py` (all synthesized, no samples): 48 kHz stereo buses `MUS` and `FX`.
- Instruments: `strings`, `choir`, `flute`, `pluck`, `horn`, `pad`. Hits: `drum`, `hit`, `clang`, `bell`, `thunder`, `rumble`, `whoosh`, `sizzle`, `chainr`. `verb` reverb, `band` filter.
- Place sounds with `put(bus, W(beat,'word'), sound, g, pan)`, so every hit lands on a word or a visual event.
- Ducking: an envelope from the voice RMS (20 ms, smoothed) pulls music down by up to 70 % and FX by up to 55 % under speech. Mix = music + FX + 0.95·voice, soft-clipped with tanh. It prints the voice-to-bed dB; aim for about +12 dB or more.
- Then `./master_audio.sh` → `master.wav` (Part 1: -14.0 LUFS, -2.0 dBTP).

## 8. Captions, encode, contact sheet
- `PY build_srt.py` → `<slug>.srt`: cues break at sentence ends, ≤ 42 characters a line, ≤ 2 lines, ≤ 6.5 s; character lines carry the speaker's name.
- `PY encode.py test 3000`: a fast check of the pipeline (`_test_encode.mp4`). `PY encode.py`: the full film (it refuses if any frame is missing). It hard-links the frames into `frames/all` (no extra disk space). Settings: libx264 crf 16, preset slow, bt709, full→tv range, AAC 192k 48 kHz stereo, `+faststart`.
- `PY contact.py` → `contact_sheet.jpg` (8 columns, 320×180, one frame every 10 s).

## 9. Verification checklist (do all of it before reporting)
```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,sample_rate,channels:format=duration -of compact OUT.mp4
ffmpeg -hide_banner -nostats -i OUT.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -12      # I ≈ -14, true peak ≤ -1.5
```
- Frame count = duration × 60, 1920×1080, 60/1, audio AAC 48 kHz stereo.
- 3-point sync: pick a visual hit near the start, the middle and the end (Part 1: the bolt flash at 2.85 s vs the thunder, a chapter-card hit, the 11.7 flash). Extract the frames (`ffmpeg -ss T -i OUT.mp4 -frames:v 1`) and compare with the word timings and the master's transient times. Cross-correlate the MP4 audio with `master.wav`: the offset should be 0.
- Look at the contact sheet.
- Report: MP4 and SRT paths, runtime, loudness, beats simplified versus the script and why, audio issues, and the contact sheet.

## 10. Upload kit (per Part)
A title and thumbnail pair from `script.md`, a description with the legal line and chapters (`uplika:yt-chapters`), and the SRT. The teaser Short is 9:16 and about 40 s; it reuses chapter frames, reframed.
