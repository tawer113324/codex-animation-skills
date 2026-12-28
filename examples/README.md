# Original scenes · Авторские сцены

[English](../README.md) · [Русский](../README.ru.md)

Run these commands from the repository root after setting up the renderer there. Each JSON file points to its own editable scene. The first four commands render the four stories. The fifth uses English captions for the whale.

Запустите команды из корня репозитория после настройки рендера в этой папке. В каждом JSON указан файл редактируемой сцены. Первые четыре команды создают четыре сюжета, пятая заменяет русские надписи на английские в ролике про кита.

```sh
python skills/animation-reels/scripts/reel.py roblox examples/airmail/spec.json
python skills/animation-reels/scripts/reel.py minecraft examples/beacon/spec.json
python skills/animation-reels/scripts/reel.py kurzgesagt examples/bloom/spec.json
python skills/animation-reels/scripts/reel.py minimalistic-graphics examples/whale/spec.json
python skills/animation-reels/scripts/reel.py minimalistic-graphics examples/whale/spec.en.json
```

## Sound · Звук

[The score generator](music.py) uses oscillators, filtered noise and envelopes. With NumPy, SciPy and FFmpeg on your path, run the commands below. Replace `whale` with `beacon`, `airmail` or `bloom` for the other scores. The English version uses the same whale score with `whale.en.mp4`.

[Генератор музыки](music.py) создаёт ноты, шумы и эффекты по времени действия. Понадобятся NumPy, SciPy и доступная в терминале команда FFmpeg. Для другой сцены замените `whale` на `beacon`, `airmail` или `bloom`. Для английской версии кита используйте тот же звук и видео `whale.en.mp4`.

```sh
python examples/music.py whale examples/whale/score.wav
ffmpeg -i examples/whale/whale.mp4 -i examples/whale/score.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -movflags +faststart examples/whale/with-sound.mp4
```

[Finished videos · Готовые ролики](../docs/media)
