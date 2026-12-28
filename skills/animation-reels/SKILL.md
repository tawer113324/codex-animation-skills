---
name: animation-reels
description: >-
  Create original short 2D and 3D animations, motion graphics, animated charts and narrated MP4 explainers for Reels, Shorts and TikTok. Use for video output from a prompt, data or narration. Создаёт короткие ролики, 2D- и 3D-анимацию, рилсы и видео с озвучкой. Подходит для запросов «анимируй график», «сними рилс», «сделай анимацию по сценарию». Supports English and Russian.
license: MIT. See LICENSE and the bundled font licences.
---

# Animation Reels

**Русский** · Для запроса на русском открой [руководство на русском](references/ru/guide.md) и выбери один стиль по его таблице. Отвечай на языке пользователя. Если для ролика нужен другой язык, соблюдай его отдельно во всех репликах, табличках и субтитрах.

**English** · Follow the workflow below and read the selected English style guide. Match the user's language in chat and the requested video language on screen. For Russian output see the [localization notes](references/ru/guide.md).

Create a finished animation from the user's idea. Match the requested language, story, aspect ratio, duration and audio. Default to a vertical 9:16 MP4 at 30 fps. For a request about capabilities, a storyboard or source code only, answer at that stage.

## Pick a style

Read only the linked guide for the selected style. A name after `$animation-reels`, or a familiar `/style` in the prompt, selects that style. Otherwise choose by the subject and action. Real-world figures and factual claims need accurate input. Keep illustrative data and routes identifiable as examples.

| Name | Best fit |
| --- | --- |
| [ps2](references/ps2.md) | Early-2000s night chase, cars, prompts, comic result |
| [sims](references/sims.md) | Isometric domestic comedy, cutaway rooms and needs |
| [roblox](references/roblox.md) | Blocky action comedy and punchy captions |
| [anthropic](references/anthropic.md) | A continuous horizon across changing worlds |
| [vox](references/vox.md) | Paper maps, raised terrain, yarn and highlights |
| [low-poly](references/low-poly.md) | Retro 3D, expressive silhouettes and pixel signs |
| [minecraft](references/minecraft.md) | A voxel structure assembling block by block |
| [kurzgesagt](references/kurzgesagt.md) | Flat-vector science, planets and labels |
| [dan-koe](references/dan-koe.md) | Monochrome branching line art |
| [minimalistic-graphics](references/minimalistic-graphics.md) | Geometric steps, a dot and a visual reveal |
| [graph](references/graph.md) | A drawn line and a synchronized number |
| [map-route](references/map-route.md) | A route through a schematic 3D city |
| [breakdown](references/breakdown.md) | Labeled exploded view of a product |
| [stick-figure](references/stick-figure.md) | Narrated 2D cartoon, captions, score and effects |
| [zach-d-films](references/zach-d-films.md) | Narrated 3D demonstration with jointed figures and effects. Alias `zach-3d-films` |

Use the look as a starting point for original scenes. Build the requested action, setting, props and cast. A new title on the unrelated sample scene will not tell the user's story.

## Local setup

`<SKILL_DIR>` is the directory containing this file. Resolve scripts from there, including `scripts/` examples in the guides. Run them from the user's workspace, quoting paths. Keep generated files in a project folder outside this skill. Use `python3` when that is the Python 3 executable.

- `python "<SKILL_DIR>/scripts/setup.py" --check` checks the local tools without downloading. A working installation can render offline.
- For a fresh portable copy or missing packages, run `python "<SKILL_DIR>/scripts/setup.py"` once. It uses Python 3.9+, Node.js 18+ with npm, local Chrome or Edge, and FFmpeg. It can fetch the missing browser and encoder. No global PATH edit or Bash is needed. `ANIM_BROWSER` selects `chrome`, `msedge` or `bundled`. Retry a WebGL initialization failure with `GL=swiftshader` set in the process environment.
- Only use `--voice` when local English narration or automatic English word timing is needed. This is a separate download of roughly 1 GB with Python 3.10–3.13. For Russian use compatible narration and word times, or time the captions by hand. With an existing take, `voice PROJECT take.wav --timings words.json` and `render PROJECT --voice-only` work without models. The stick-figure music mix needs only NumPy and SciPy (`setup.py --mix` if missing). Avoid sending text or audio to a paid service without authorization.

## Quick scenes

1. Save a UTF-8 JSON object with the fields in the style guide. Translate every visible label that should be in the requested language, including default text. Set `"locale": "ru"` for Russian map labels. Check long words and Cyrillic in the actual frame.
2. For a different scene copy `assets/styles/<style>/template.html` beside the JSON. Set `"template": "scene.html"` and edit that copy. Keep `__SPEC__` and `__DURATION__`, the local imports, and either the paused `window.__timelines.main` timeline or the `hf-seek` event handler that renders from seconds. The renderer serves only staged resources. Inline any additional trusted project art as data URLs. Preserve physical contact, weight, eye lines and readable silhouettes in 3D shots.
3. Preview the opening, action peak and landing. Inspect the resulting PNGs, fix framing, motion and typography, then render. Example for `{"lines":["Блок за блоком","Домой!"]}` saved as `work/house.json`:

```text
python "<SKILL_DIR>/scripts/reel.py" minecraft work/house.json --snap 0.5,2.1,3.55
python "<SKILL_DIR>/scripts/reel.py" minecraft work/house.json
```

`--check` validates the spec without starting a browser. By default the result is `<stem>.mp4`, `<stem>.sheet.jpg` and, for previews, `<stem>.snaps/`. `out` selects a custom MP4 path relative to the spec or an absolute path. Use a fresh name for an unrelated version. `hold` adds seconds at the end. For a longer story compose multiple shots or retime the scene itself. Quick scenes are silent by default. Mix requested sound to picture and verify it after export.

## Narrated stories

For `stick-figure` or `zach-d-films` use `python "<SKILL_DIR>/scripts/engine.py" init STYLE PROJECT`, then follow that guide for the project files, voice, `stills` and `render`. The examples demonstrate the rigs. Replace their scripts, shot timing and action for the new story. Check the first and last words against the cut. For a picture-only request, `--silent` skips the voice dependencies.

## Delivery

Check the actual exported file for motion, duration, resolution, clipping and requested audio. The red outline on the review sheet marks the approximate unobstructed area, x 100–980 and y 220–1500 at 1080×1920. Inspect a frame near any risky cut separately.

```text
python "<SKILL_DIR>/scripts/reel.py" sheet clip.mp4 review.jpg 6
python "<SKILL_DIR>/scripts/reel.py" still clip.mp4 1.25 frame.png
```

Deliver the requested video and any requested editable sources. Keep intermediate sheets and previews in the workspace unless they are useful to the user.

Adapted from [Artem Novitckii's animation skills](https://github.com/artemnovitckii/claude-animation-skills/tree/e225238a715e5533c0c8f1579eb159a2b849760a). The Vox map uses Natural Earth coastlines and NOAA ETOPO1 relief. Retain the MIT notice and bundled font licences when distributing the sources.
