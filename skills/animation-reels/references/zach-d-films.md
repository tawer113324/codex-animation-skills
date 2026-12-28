# 3D cartoon explainer

`zach-d-films` and `zach-3d-films` select the same [three.js engine](../assets/styles/zach-d-films/engine). The worked example has nine shots over 29.49 seconds and no recording. Use the format to create original scenes with procedural characters, props and effects.

## Project and voice

Use [engine.py](../scripts/engine.py) from the skill folder or supply its absolute path. Choose a new workspace directory. The renderer resolves shared modules without junctions or symlinks.

```text
python scripts/engine.py init zach-d-films work/story
```

Use the requested script or draft a question, a misconception, a turn, examples, the mechanism and a payoff. For 30 seconds in English, try 70–90 words. Verify the claims. Write UTF-8 `script.json` as a list of sentences. Time the edit to the actual voice.

- **Existing narration, any language.** `python scripts/engine.py voice work/story take.wav --timings words.json` accepts a JSON array such as `[{"w":"Что","s":0.1,"e":0.3},{"w":"если?","s":0.3,"e":0.7}]` with seconds relative to the recording. Use a suitable voice and checked timings for Russian. `--no-align` imports audio alone for manual caption work.
- **Local English.** `python scripts/setup.py --voice` installs the optional models for narration and timing. Then run `python scripts/engine.py voice work/story kokoro --speaker am_michael --speed 1.12`. Other voices include `af_heart`, `am_adam` and `bm_george`. For automatic English alignment of a recording replace the voice and options with the file path.
- **Optional paid ElevenLabs.** Only if the user requests this service and authorizes sending the script and using credits, use `elevenlabs` as the voice source with `ELEVENLABS_API_KEY` in the environment. Keep secrets out of the project and logs. For non-English narration use `--no-align` first and supply the timings separately.

The CLI writes `audio/vo.wav`. With timings, inspect `audio/vo.words.json` and replace the example `CAPTIONS` and `DURATION` in `src/shots.js` with the declarations in `audio/captions.js`. For timings generated after recording, omit the voice source when running `voice ... --timings words.json`. Set `FADES` to a short dip around the narrative turn or `[]`. Keep captions to 1–3 words, white and bold.

## Build the shots

- In `src/shots.js`, plan a cut on a caption beat every 2–4 seconds. Hold the mechanism shot longest. Replace the example shots and set continuous `{start, end, build}` entries in `SHOTS` through `DURATION`. Each `build({makeStage})` returns `{scene, camera, update(t)}`. The update receives shot-local seconds and may return `{dof, bloom, exposure}`. Compute transforms from time so seeking works even midway through the action. The example archer needs extra logic to initialize the release pose.
- `src/human.js` provides `makeHuman(outfit)`, `standArmor(kind)`, `setMouth(0..1)`, `lerpPose(a,b,t)` and `setPose` with joint rotations. Pose pelvis, spine, chest, neck, head and paired shoulders, elbows, wrists, hips, knees and ankles, for example `lSh`, `rEl` and `lWr`. Use `standPose` and `STAND` in `shots.js` as neutral references. Keep body, props and contact points in proportion.
- `src/anim.js` provides `kf`, easing, `range`, `cam(fov)`, `place(camera, pos, look)`, `shake` and two-bone `ikArm`. At fov 34 the 9:16 frame spans about 19° horizontally. Follow close behind fast objects to keep them in view. Keep faces and focal props clear of the caption band around y 950–1030 on the 720×1280 stage.
- Add props in `src/props.js` as functions returning `THREE.Group`. The example includes armor, a shield, a sword, a bow, projectiles, `glowSprite`, `sparks`, `streak` and `rippleOverlay`. `surfaceHit` in `shots.js` finds mesh contact. A red force ripple needs one surface, so add an invisible shadowless disc for multi-part targets. Sparks are glowing points. Give debris its own meshes.
- `src/textures.js` and `src/materials.js` provide scratched steel, fabric, chain mail, skin and wood. `src/main.js` handles `window.renderAt(t)`, a bright blue studio sky, soft lighting, depth of field, grading and bloom. Use slow motion, a brief shake and localized effects for the key impact.

## Review and export

```text
python scripts/engine.py stills work/story 1.5,6.8,14
python scripts/engine.py render work/story --silent --seconds 1
python scripts/engine.py render work/story
```

Inspect the PNGs in `stills/` for each setup. If WebGL fails, set the process environment variable `GL` to `swiftshader` and retry. The silent picture is 720×1280. With narration, the final `work/story/story.mp4` uses Lanczos upscaling to 1080×1920, H.264 at 30 fps and normalized AAC. Use `--remix` only when the picture timing is unchanged. Check the first and final spoken beats and ensure the last line fits.
