# Game Documentary Maker

Animated story documentaries about video games. **Every frame is drawn in code**: characters, backgrounds, camera moves.

## See what you get

<img src="media/demo.gif" width="480" alt="A scene made with this skill">

<img src="media/frames.jpg" width="900" alt="Frames from a documentary made with this skill">

<sub>Fan-made sample based on God of War. Not affiliated with Sony or Santa Monica Studio.</sub>

## What's inside
- Research and script workflow
- A 2D animation engine (`studio2d/`)
- An example short in `examples/`
- Pipeline notes for voice timing, score, SFX, captions and the final encode (`reference/`)

## What it runs on
- **Renders in code: Python + Skia**
- FFmpeg for the final video
- ElevenLabs (or your own recording) for narration

## How to use it

1. Download this repo (**Code > Download ZIP**, or `git clone`).
2. Open the folder in [Claude Code](https://claude.com/claude-code), or copy it into `.claude/skills/game-documentary-maker/` in your own project.
3. Run the setup:
```bash
pip install -r requirements.txt
```
4. Ask Claude something like:
> Make a 60 second animated story video about the origin of <game character>.

It's a whole kit and not a single prompt file: the code, rules and lessons ship together, so your Claude starts from a pipeline that has already made videos.

## License

Code and docs are [MIT](LICENSE). Sample media, reference frames and third-party assets belong to their respective owners and are not covered by it.
