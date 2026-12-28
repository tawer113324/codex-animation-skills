# Original scenes · Авторские сцены

[English](../README.md) · [Русский](../README.ru.md)

## Rendering · Рендеринг

Run these commands from the repository root. Set up the renderer once and choose any example. Each of the 13 short scenes has a local HTML file, an editable JSON spec and a silent MP4 output next to it. The route and elevation profile are fictional.

Выполняйте команды из корня репозитория. Один раз настройте рендер и выберите любой пример. У каждой из 13 коротких сцен есть свой HTML и редактируемый JSON. Рядом с ними появится MP4 без звука. Маршрут и профиль высоты вымышлены.

```sh
python skills/animation-reels/scripts/setup.py
```

```sh
python skills/animation-reels/scripts/reel.py roblox examples/airmail/spec.json
python skills/animation-reels/scripts/reel.py ps2 examples/ps2/spec.json
python skills/animation-reels/scripts/reel.py sims examples/sims/spec.json
python skills/animation-reels/scripts/reel.py minecraft examples/beacon/spec.json
python skills/animation-reels/scripts/reel.py low-poly examples/low-poly/spec.json
python skills/animation-reels/scripts/reel.py anthropic examples/anthropic/spec.json
python skills/animation-reels/scripts/reel.py vox examples/vox/spec.json
python skills/animation-reels/scripts/reel.py map-route examples/map-route/spec.json
python skills/animation-reels/scripts/reel.py breakdown examples/breakdown/spec.json
python skills/animation-reels/scripts/reel.py kurzgesagt examples/bloom/spec.json
python skills/animation-reels/scripts/reel.py dan-koe examples/dan-koe/spec.json
python skills/animation-reels/scripts/reel.py minimalistic-graphics examples/whale/spec.json
python skills/animation-reels/scripts/reel.py graph examples/graph/spec.json
python skills/animation-reels/scripts/reel.py minimalistic-graphics examples/whale/spec.en.json
```

### Character projects · Проекты с персонажами

These two examples use the story engines in silent mode. The helper creates a new project under `work/`, installs its custom `shots.js` and renders `silent.mp4` at 1080 × 1920. If the folder exists, it uses a numbered folder.

В этих двух примерах движки работают без диктора. Скрипт создаёт проект в `work/`, подставляет авторский `shots.js` и рендерит `silent.mp4` в разрешении 1080 × 1920. Если папка занята, скрипт добавляет номер к её имени.

```sh
python examples/render_rig.py stick-figure
python examples/render_rig.py zach-d-films
```

## Sound · Звук

[The score generator](music.py) uses oscillators, filtered noise and envelopes. With NumPy, SciPy and FFmpeg on your path, run the commands below. Replace `whale` with `beacon`, `airmail` or `bloom` for the other scores. The English version uses the same whale score with `whale.en.mp4`.

[Генератор музыки](music.py) создаёт ноты, шумы и эффекты по времени действия. Понадобятся NumPy, SciPy и доступная в терминале команда FFmpeg. Для другой сцены замените `whale` на `beacon`, `airmail` или `bloom`. Для английской версии кита используйте тот же звук и видео `whale.en.mp4`.

```sh
python examples/music.py whale examples/whale/score.wav
ffmpeg -i examples/whale/whale.mp4 -i examples/whale/score.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -movflags +faststart examples/whale/with-sound.mp4
```

For the remaining scenes, pass the style and duration in seconds to [sound.py](sound.py). Match the audio to the silent movie from the selected project. The example below mixes the retro racing scene.

Для остальных сцен передайте в [sound.py](sound.py) название режима и длительность в секундах. Сведите дорожку с видео из выбранного проекта. Пример ниже добавляет звук к ретрогонке.

```sh
python examples/sound.py ps2 examples/ps2/score.wav 4.4
ffmpeg -i examples/ps2/ps2.mp4 -i examples/ps2/score.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -movflags +faststart examples/ps2/with-sound.mp4
```

| Style · Режим | Seconds · Секунды |
| --- | ---: |
| `ps2` | 4.4 |
| `sims` | 4.4 |
| `low-poly` | 4.8 |
| `anthropic` | 4.4 |
| `vox` | 4.4 |
| `map-route` | 4.6 |
| `breakdown` | 4.2 |
| `stick-figure` | 5 |
| `zach-d-films` | 5 |
| `dan-koe` | 4 |
| `graph` | 4 |

[Finished videos · Готовые ролики](../docs/media)
