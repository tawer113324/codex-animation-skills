# Animation Reels for Codex

**English** · [Русский](README.ru.md)　 | 　[Styles](#styles) · [Install](#install) · [Example source](examples) · [Skill](skills/animation-reels/SKILL.md)

Describe a scene in English or Russian. Codex animates it in one of 15 styles and renders an MP4 on your computer.

<a name="gallery"></a>

![All 15 animation styles in one looping grid](docs/all-styles.gif)

## Styles

| Style | What it animates | Video with sound · MP4 |
| --- | --- | --- |
| [ps2](skills/animation-reels/references/ps2.md) | Retro driving scenes | [Duck Drift](docs/media/ps2.mp4) · [GIF](docs/media/ps2.gif) · [Code](examples/ps2) |
| [sims](skills/animation-reels/references/sims.md) | Cutaway life simulation | [Disco Nap](docs/media/sims.mp4) · [GIF](docs/media/sims.gif) · [Code](examples/sims) |
| [roblox](skills/animation-reels/references/roblox.md) | Block character comedy | [Paper Airlift](docs/media/airmail.mp4) · [GIF](docs/media/airmail.gif) · [Code](examples/airmail) |
| [anthropic](skills/animation-reels/references/anthropic.md) | Match cuts on a horizon | [Beyond the Horizon](docs/media/anthropic.mp4) · [GIF](docs/media/anthropic.gif) · [Code](examples/anthropic) |
| [vox](skills/animation-reels/references/vox.md) | Paper maps and collage | [Paper Volcano](docs/media/vox.mp4) · [GIF](docs/media/vox.gif) · [Code](examples/vox) |
| [low-poly](skills/animation-reels/references/low-poly.md) | Low-poly stories | [Canyon Flight](docs/media/low-poly.mp4) · [GIF](docs/media/low-poly.gif) · [Code](examples/low-poly) |
| [minecraft](skills/animation-reels/references/minecraft.md) | Voxel builds | [Last Light](docs/media/beacon.mp4) · [GIF](docs/media/beacon.gif) · [Code](examples/beacon) |
| [zach-d-films](skills/animation-reels/references/zach-d-films.md) | Articulated 3D explainers | [Through the Lens](docs/media/zach-d-films.mp4) · [GIF](docs/media/zach-d-films.gif) · [Code](examples/zach-d-films) |
| [kurzgesagt](skills/animation-reels/references/kurzgesagt.md) | Vector explainers | [Cosmic Bloom](docs/media/bloom.mp4) · [GIF](docs/media/bloom.gif) · [Code](examples/bloom) |
| [dan-koe](skills/animation-reels/references/dan-koe.md) | Branching patterns | [Metamorphosis](docs/media/dan-koe.mp4) · [GIF](docs/media/dan-koe.gif) · [Code](examples/dan-koe) |
| [stick-figure](skills/animation-reels/references/stick-figure.md) | Narrated 2D scenes | [Breakfast Hat](docs/media/stick-figure.mp4) · [GIF](docs/media/stick-figure.gif) · [Code](examples/stick-figure) |
| [map-route](skills/animation-reels/references/map-route.md) | City routes | [Night Crossing](docs/media/map-route.mp4) · [GIF](docs/media/map-route.gif) · [Code](examples/map-route) |
| [breakdown](skills/animation-reels/references/breakdown.md) | Exploded products | [Inside a Camera](docs/media/breakdown.mp4) · [GIF](docs/media/breakdown.gif) · [Code](examples/breakdown) |
| [graph](skills/animation-reels/references/graph.md) | Charts and counters | [Elevation Profile](docs/media/graph.mp4) · [GIF](docs/media/graph.gif) · [Code](examples/graph) |
| [minimalistic-graphics](skills/animation-reels/references/minimalistic-graphics.md) | Line and dot motion | [Star Whale](docs/media/whale.en.mp4) · [GIF](docs/media/whale.en.gif) · [Code](examples/whale) |

## Install

Ask Codex to install the skill from this folder.

```text
$skill-installer install https://github.com/tawer113324/codex-animation-skills/tree/main/skills/animation-reels
```

The manual installer needs Python 3.9 or newer. The renderer also needs Node.js 18 or newer with npm. If your system uses `python3`, use it in place of `python`.

**Without Git**, [download the ZIP](https://github.com/tawer113324/codex-animation-skills/archive/refs/heads/main.zip), extract it and open a terminal in the folder containing `install.py`. Run `python install.py`.

**With Git**, run these commands to clone the repository and install the skill.

```sh
git clone --depth 1 https://github.com/tawer113324/codex-animation-skills.git
cd codex-animation-skills
python install.py
```

The installer copies only the skill into `$CODEX_HOME/skills/animation-reels` (default `~/.codex/skills/animation-reels`). It preserves existing installations. Pass `--skills-dir PATH` to choose another parent folder.

After installation, restart Codex so it can discover the skill. Ask it to set up the local renderer once.

```text
$animation-reels Run scripts/setup.py from the installed skill, check WebGL2 and render a two-frame preview of a lighthouse being assembled.
```

Setup installs the JS dependencies locally, finds Chrome or Edge, and can download Chromium and FFmpeg if needed. The default scenes run locally after setup. To check the tools without downloading anything, run `python scripts/setup.py --check` inside the installed skill directory.

## Try it

> $animation-reels roblox A rooftop courier folds a paper plane. It comes back big enough to carry the courier across the city. Give me six seconds, no dialogue and a soft landing.

> $animation-reels graph Animate the number of books I read from January to June using 2, 4, 3, 5, 6, 8. Use Russian month labels and keep the last value on screen for a second.

You can ask for individual frames before rendering. For a new story Codex can replace the sample action, characters and props in a project copy. Keep the installed templates available for the next project.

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

[@tawer113324](https://github.com/tawer113324) adapted [Artem Novitckii’s Claude Animation Skills](https://github.com/artemnovitckii/claude-animation-skills/tree/e225238a715e5533c0c8f1579eb159a2b849760a) with help from [OpenAI Codex](https://github.com/codex).

The port brings the original scene templates and engine examples together in one skill with a Python entry point, bilingual guides, Cyrillic support and new showcases.

[MIT license](LICENSE) · Bundled fonts include their individual licenses. The collage map uses Natural Earth and NOAA ETOPO1 data.
