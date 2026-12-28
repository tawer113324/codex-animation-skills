# Stick-figure explainer

Start with a visual question. Cut to the common belief, then the turn, increasingly clear demonstrations and a payoff that answers the first question. For a 38–40 second English reel, try 110–120 words. Measure the actual take in the requested language. Verify factual claims and label theories as such.

## Start a project

Use [engine.py](../scripts/engine.py) from the skill folder, or supply its absolute path. Choose a new project directory in the workspace. All example commands use `work/story` relative to the calling directory.

```text
python scripts/engine.py init stick-figure work/story
```

This copies the [editable example](../assets/styles/stick-figure/engine/template) into the project with empty script and caption data. Replace the pirate shots and music cues for an original reel. To inspect the 37-second worked example as authored, use `--example` in a separate project. Its included voice and captions work with `render --voice-only` without any model downloads.

## Voice and timing

Write `script.json` as a UTF-8 array with one sentence per entry. Pick one route.

- **Existing narration and word times, any language.** Run `python scripts/engine.py voice work/story take.wav --timings words.json`. The timing file is a JSON array, for example `[{"w":"Как","s":0,"e":0.23,"line":0},{"w":"так?","s":0.23,"e":0.62,"line":0}]`. Times are seconds relative to the untrimmed recording. `line` is optional. For Russian use a compatible recording and verified word times. If timing by hand, check against the audio. `--no-align` imports a recording alone and leaves any existing captions unchanged.
- **Local English.** `python scripts/setup.py --voice` installs the optional voice models and mixing dependencies. `python scripts/engine.py voice work/story kokoro --speaker am_michael --speed 1.12 --trim` synthesizes a take. Replace `kokoro` and its options with a file path for automatic English alignment of a recording. Optional `captions.json` substitutions such as `{"twenty five":"25"}` apply before automatic alignment.
- **Optional paid ElevenLabs.** Only on the user's explicit request and authorization to send this script and use credits, use `elevenlabs` as the voice source with `ELEVENLABS_API_KEY` in the environment. Avoid exposing keys or packaging secrets. For non-English narration use `--no-align` first and then supply verified times without repeating the paid synthesis.

The tool writes `audio/vo.wav`. With timings, inspect `audio/words_new.json`, `web/words.js` and `web/warp.js`. For another take with identical words, the original `audio/words_ref.json` anchors retime shots and sound cues automatically. If the script changes use `voice ... --reset-reference`, then retime the shots and cues yourself. To import timings for the current take, omit the source argument.

## Direct the animation

- Rewrite `web/shots.js`. Each setup uses `SHOTS.push({start, end, tr, draw(ctx, lt, t) {...}})` with absolute reference seconds, local time `lt` and outgoing transition `'whip'` or `'cut'`. Start the action on frame one. Cover the full timeline continuously. Try 10–12 setups of 2–4 seconds and hold the explanatory action longer.
- Use `web/lib.js` for `kf`, easing, shapes and text. In `web/chars.js`, `drawStick` handles big white heads, faces, hats and arm IK. Add environments and props to `web/env.js` or include another script in `web/index.html` before the shots. Use saturated colors, ink outlines, contact shadows, slow push-ins and handheld drift. Accentuate impactful moments with a burst, shake and flash.
- `web/main.js` composites motion blur, vignette and grain. Captions are one or two lowercase words in white with a dark outline. Keep faces and key props out of y 1250–1420 and within x 100–980, y 220–1500 on the 1080×1920 canvas.
- Edit `audio.py` against the reference times. Place short effects with `place(sfx, effect, at, gain)`. Try gain 0.38, listen to the result and keep the playful plucked score ducked under the narration. With a recorded take, use `python scripts/setup.py --mix` if NumPy or SciPy is missing. This skips model downloads.

## Review and export

```text
python scripts/engine.py stills work/story 1.5,4.2,9.0
python scripts/engine.py render work/story --seconds 2 --voice-only
python scripts/engine.py render work/story
```

Check the JPEGs in `stills/`, one busy moment per setup. Check sync at the hook and last word. Full render uses the optional audio dependencies, mixes music and effects and writes `work/story/story.mp4` at 30 fps. Use `--voice-only` to skip the mix, `--silent` for the picture alone, `--workers 1` for low memory or `--remix` after audio-only edits that preserve timing. A short render writes a separate preview.
