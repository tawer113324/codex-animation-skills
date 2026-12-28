# Animation Reels for Codex

**English** · [Русский](README.ru.md)　 | 　[Gallery](#gallery) · [Install](#install) · [Styles](#styles) · [Example source](examples) · [Skill](skills/animation-reels/SKILL.md)

One Codex skill for short 2D and 3D animations. Describe a shot in English or Russian, choose one of 15 styles, and get an MP4 rendered on your machine. The scene, timing and captions stay editable.

## Gallery

Open a preview to watch the 1080 × 1920 MP4 with sound. Each style name links to its guide, and each Scene link opens the editable source. All 15 animations and their scores were created for this collection.

### Game-inspired stories

| [roblox](skills/animation-reels/references/roblox.md) | [ps2](skills/animation-reels/references/ps2.md) | [sims](skills/animation-reels/references/sims.md) |
| :---: | :---: | :---: |
| [![Paper Airlift](docs/media/airmail.gif)](docs/media/airmail.mp4) | [![Duck Drift](docs/media/ps2.gif)](docs/media/ps2.mp4) | [![Disco Nap](docs/media/sims.gif)](docs/media/sims.mp4) |
| **Paper Airlift**<br>[MP4](docs/media/airmail.mp4) · [Scene](examples/airmail) | **Duck Drift**<br>[MP4](docs/media/ps2.mp4) · [Scene](examples/ps2) | **Disco Nap**<br>[MP4](docs/media/sims.mp4) · [Scene](examples/sims) |

### Worlds and landscapes

| [minecraft](skills/animation-reels/references/minecraft.md) | [low-poly](skills/animation-reels/references/low-poly.md) | [anthropic](skills/animation-reels/references/anthropic.md) |
| :---: | :---: | :---: |
| [![Last Light](docs/media/beacon.gif)](docs/media/beacon.mp4) | [![Canyon Flight](docs/media/low-poly.gif)](docs/media/low-poly.mp4) | [![Beyond the Horizon](docs/media/anthropic.gif)](docs/media/anthropic.mp4) |
| **Last Light**<br>[MP4](docs/media/beacon.mp4) · [Scene](examples/beacon) | **Canyon Flight**<br>[MP4](docs/media/low-poly.mp4) · [Scene](examples/low-poly) | **Beyond the Horizon**<br>[MP4](docs/media/anthropic.mp4) · [Scene](examples/anthropic) |

### Maps and objects

| [vox](skills/animation-reels/references/vox.md) | [map-route](skills/animation-reels/references/map-route.md) | [breakdown](skills/animation-reels/references/breakdown.md) |
| :---: | :---: | :---: |
| [![Paper Volcano](docs/media/vox.gif)](docs/media/vox.mp4) | [![Night Crossing](docs/media/map-route.gif)](docs/media/map-route.mp4) | [![Inside a Camera](docs/media/breakdown.gif)](docs/media/breakdown.mp4) |
| **Paper Volcano**<br>[MP4](docs/media/vox.mp4) · [Scene](examples/vox) | **Night Crossing**<br>[MP4](docs/media/map-route.mp4) · [Scene](examples/map-route) | **Inside a Camera**<br>[MP4](docs/media/breakdown.mp4) · [Scene](examples/breakdown) |

### Characters

| [kurzgesagt](skills/animation-reels/references/kurzgesagt.md) | [stick-figure](skills/animation-reels/references/stick-figure.md) | [zach-d-films](skills/animation-reels/references/zach-d-films.md) |
| :---: | :---: | :---: |
| [![Cosmic Bloom](docs/media/bloom.gif)](docs/media/bloom.mp4) | [![Breakfast Hat](docs/media/stick-figure.gif)](docs/media/stick-figure.mp4) | [![Through the Lens](docs/media/zach-d-films.gif)](docs/media/zach-d-films.mp4) |
| **Cosmic Bloom**<br>[MP4](docs/media/bloom.mp4) · [Scene](examples/bloom) | **Breakfast Hat**<br>[MP4](docs/media/stick-figure.mp4) · [Scene](examples/stick-figure) | **Through the Lens**<br>[MP4](docs/media/zach-d-films.mp4) · [Scene](examples/zach-d-films) |

### Lines and data

| [dan-koe](skills/animation-reels/references/dan-koe.md) | [minimalistic-graphics](skills/animation-reels/references/minimalistic-graphics.md) | [graph](skills/animation-reels/references/graph.md) |
| :---: | :---: | :---: |
| [![Metamorphosis](docs/media/dan-koe.gif)](docs/media/dan-koe.mp4) | [![Star Whale](docs/media/whale.en.gif)](docs/media/whale.en.mp4) | [![Elevation Profile](docs/media/graph.gif)](docs/media/graph.mp4) |
| **Metamorphosis**<br>[MP4](docs/media/dan-koe.mp4) · [Scene](examples/dan-koe) | **Star Whale**<br>[MP4](docs/media/whale.en.mp4) · [Scene](examples/whale) | **Elevation Profile**<br>[MP4](docs/media/graph.mp4) · [Scene](examples/graph) |

## Install

Ask Codex to install the skill from this folder.

```text
$skill-installer install https://github.com/tawer113324/codex-animation-skills/tree/main/skills/animation-reels
```

You can also install from a checkout. You'll need Git, Python 3.9 or newer, Node.js 18 or newer, and npm. On systems with `python3`, use that command in place of `python`.

```sh
git clone --depth 1 https://github.com/tawer113324/codex-animation-skills.git
cd codex-animation-skills
python install.py
```

The installer copies only the skill into `$CODEX_HOME/skills/animation-reels` (default `~/.codex/skills/animation-reels`). It preserves existing installations. Pass `--skills-dir PATH` to choose another parent folder.

Restart Codex so it can discover the skill. For either installation method, ask it to set up the local renderer once.

```text
$animation-reels Run scripts/setup.py from the installed skill, check WebGL2 and render a two-frame preview of a lighthouse being assembled.
```

Setup installs the JS dependencies locally, finds Chrome or Edge, and can download Chromium and FFmpeg if needed. The default scenes run locally after setup. To check the tools without downloading anything, run `python scripts/setup.py --check` inside the installed skill directory.

## Try it

> $animation-reels roblox A rooftop courier folds a paper plane. It comes back big enough to carry the courier across the city. Give me six seconds, no dialogue and a soft landing.

> $animation-reels graph Animate the number of books I read from January to June using 2, 4, 3, 5, 6, 8. Use Russian month labels and keep the last value on screen for a second.

You can ask for individual frames before rendering. For a new story Codex can replace the sample action, characters and props in a project copy. Keep the installed templates available for the next project.

## Styles

| Style | What it animates | Style | What it animates |
| --- | --- | --- | --- |
| [roblox](skills/animation-reels/references/roblox.md) | Block character comedy | [minecraft](skills/animation-reels/references/minecraft.md) | Voxel builds |
| [ps2](skills/animation-reels/references/ps2.md) | Retro driving scenes | [sims](skills/animation-reels/references/sims.md) | Cutaway life simulation |
| [low-poly](skills/animation-reels/references/low-poly.md) | Low-poly stories | [anthropic](skills/animation-reels/references/anthropic.md) | Match cuts on a horizon |
| [vox](skills/animation-reels/references/vox.md) | Paper maps and collage | [kurzgesagt](skills/animation-reels/references/kurzgesagt.md) | Vector explainers |
| [dan-koe](skills/animation-reels/references/dan-koe.md) | Branching patterns | [minimalistic-graphics](skills/animation-reels/references/minimalistic-graphics.md) | Line and dot motion |
| [graph](skills/animation-reels/references/graph.md) | Charts and counters | [map-route](skills/animation-reels/references/map-route.md) | City routes |
| [breakdown](skills/animation-reels/references/breakdown.md) | Exploded products | [stick-figure](skills/animation-reels/references/stick-figure.md) | Narrated 2D scenes |
| [zach-d-films](skills/animation-reels/references/zach-d-films.md) | Articulated 3D explainers | | |

## Reproduce the demos

Run these commands at the repository root to prepare a separate local renderer and rebuild one scene. The result appears beside the JSON. The files under `docs/media` stay untouched.

```sh
python skills/animation-reels/scripts/setup.py
python skills/animation-reels/scripts/reel.py roblox examples/airmail/spec.json --snap 0.4,3.8,5.8
python skills/animation-reels/scripts/reel.py roblox examples/airmail/spec.json
```

Use `minecraft examples/beacon/spec.json` for the lighthouse, `kurzgesagt examples/bloom/spec.json` for the flower, and `minimalistic-graphics examples/whale/spec.en.json` for the whale. Switch to [spec.json](examples/whale/spec.json) for the Russian version. The [example guide](examples/README.md) includes sound mixing commands.

The 13 short-scene builders export silent video at 30 fps. For the two narrated styles, [engine.py](skills/animation-reels/scripts/engine.py) accepts audio and word timings. Optional local English TTS and alignment require Python 3.10–3.13 and roughly 1 GB of model downloads via `setup.py --voice`. For Russian narration, provide a recording and [timings in seconds](skills/animation-reels/references/ru/stick-figure.md). No paid service is required for the examples.

Run `python tests/check.py` for offline checks of the bilingual guides, example specs and links.

## Credits

Adapted for Codex from [Artem Novitckii’s Claude Animation Skills](https://github.com/artemnovitckii/claude-animation-skills/tree/e225238a715e5533c0c8f1579eb159a2b849760a). The original scene templates and engine examples remain part of the skill. This port combines them into one Codex skill with a Python entry point, bilingual guides, Cyrillic support and new showcases.

[MIT license](LICENSE) · Bundled fonts include their individual licenses. The collage map uses Natural Earth and NOAA ETOPO1 data.
