# Animation Reels для Codex

[English](README.md) · **Русский**　 | 　[Стили](#стили) · [Установка](#установка) · [Исходники примеров](examples) · [Руководство](skills/animation-reels/references/ru/guide.md)

Опишите сцену по-русски или по-английски. Codex соберёт ролик в одном из 15 стилей и сохранит MP4 на вашем компьютере.

<a name="галерея"></a>

![Все 15 стилей анимации в одной сетке](docs/all-styles.gif)

## Стили

| Стиль | Для чего подходит | Ролик со звуком · MP4 |
| --- | --- | --- |
| [ps2](skills/animation-reels/references/ru/ps2.md) | Ретропогоня | [Утиный дрифт](docs/media/ps2.mp4) · [GIF](docs/media/ps2.gif) · [Код](examples/ps2) |
| [sims](skills/animation-reels/references/ru/sims.md) | Дом в разрезе | [Сонная дискотека](docs/media/sims.mp4) · [GIF](docs/media/sims.gif) · [Код](examples/sims) |
| [roblox](skills/animation-reels/references/ru/roblox.md) | Комедия с блочными героями | [Воздушная почта](docs/media/airmail.mp4) · [GIF](docs/media/airmail.gif) · [Код](examples/airmail) |
| [anthropic](skills/animation-reels/references/ru/anthropic.md) | Смена миров на одном горизонте | [За горизонт](docs/media/anthropic.mp4) · [GIF](docs/media/anthropic.gif) · [Код](examples/anthropic) |
| [vox](skills/animation-reels/references/ru/vox.md) | Бумажный коллаж | [Бумажный вулкан](docs/media/vox.mp4) · [GIF](docs/media/vox.gif) · [Код](examples/vox) |
| [low-poly](skills/animation-reels/references/ru/low-poly.md) | Полигональная 3D-сцена | [Полёт над каньоном](docs/media/low-poly.mp4) · [GIF](docs/media/low-poly.gif) · [Код](examples/low-poly) |
| [minecraft](skills/animation-reels/references/ru/minecraft.md) | Постройка из блоков | [Маяк на закате](docs/media/beacon.mp4) · [GIF](docs/media/beacon.gif) · [Код](examples/beacon) |
| [zach-d-films](skills/animation-reels/references/ru/zach-d-films.md) | 3D-история с диктором | [Удар в объектив](docs/media/zach-d-films.mp4) · [GIF](docs/media/zach-d-films.gif) · [Код](examples/zach-d-films) |
| [kurzgesagt](skills/animation-reels/references/ru/kurzgesagt.md) | Векторная иллюстрация | [Космический цветок](docs/media/bloom.mp4) · [GIF](docs/media/bloom.gif) · [Код](examples/bloom) |
| [dan-koe](skills/animation-reels/references/ru/dan-koe.md) | Ветвящийся узор | [Метаморфоза](docs/media/dan-koe.mp4) · [GIF](docs/media/dan-koe.gif) · [Код](examples/dan-koe) |
| [stick-figure](skills/animation-reels/references/ru/stick-figure.md) | Рисованная история с диктором | [Завтрак на голове](docs/media/stick-figure.mp4) · [GIF](docs/media/stick-figure.gif) · [Код](examples/stick-figure) |
| [map-route](skills/animation-reels/references/ru/map-route.md) | Маршрут по городу | [Ночная переправа](docs/media/map-route.mp4) · [GIF](docs/media/map-route.gif) · [Код](examples/map-route) |
| [breakdown](skills/animation-reels/references/ru/breakdown.md) | Устройство в разборе | [Камера в разборе](docs/media/breakdown.mp4) · [GIF](docs/media/breakdown.gif) · [Код](examples/breakdown) |
| [graph](skills/animation-reels/references/ru/graph.md) | График со счётчиком | [Набор высоты](docs/media/graph.mp4) · [GIF](docs/media/graph.gif) · [Код](examples/graph) |
| [minimalistic-graphics](skills/animation-reels/references/ru/minimalistic-graphics.md) | Анимация линий и точек | [Звёздный кит](docs/media/whale.mp4) · [GIF](docs/media/whale.gif) · [Код](examples/whale) |

## Установка

Попросите Codex установить скилл по ссылке на его папку.

```text
$skill-installer установи https://github.com/tawer113324/codex-animation-skills/tree/main/skills/animation-reels
```

Для ручной установки нужен Python 3.9 или новее, а для рендера ещё и Node.js 18 или новее с npm. Если интерпретатор запускается командой `python3`, используйте её вместо `python`.

**Без Git** скачайте [ZIP-архив](https://github.com/tawer113324/codex-animation-skills/archive/refs/heads/main.zip), распакуйте его и откройте терминал в папке с файлом `install.py`. Выполните `python install.py`.

**Если Git уже установлен**, выполните эти команды для загрузки репозитория и установки скилла.

```sh
git clone --depth 1 https://github.com/tawer113324/codex-animation-skills.git
cd codex-animation-skills
python install.py
```

Установщик копирует только скилл в `$CODEX_HOME/skills/animation-reels`. Путь по умолчанию — `~/.codex/skills/animation-reels`. Существующие файлы сохраняются. Чтобы выбрать другую родительскую папку, передайте `--skills-dir ПУТЬ`.

Перезапустите Codex, чтобы он увидел новый скилл. После любого из способов установки попросите его один раз настроить рендер.

```text
$animation-reels Запусти scripts/setup.py из установленного скилла, проверь WebGL2 и покажи два кадра сборки маяка из блоков.
```

Установщик размещает зависимости JavaScript в папке скилла, находит Chrome или Edge и при необходимости скачивает Chromium и FFmpeg. После настройки базовые сцены можно собирать локально. Команда `python scripts/setup.py --check` из папки скилла проверяет инструменты без загрузок.

## Попробуйте

> $animation-reels roblox Курьер на крыше запускает бумажный самолётик. Он возвращается таким огромным, что курьер улетает на нём над городом. Шесть секунд, без диалогов, с мягкой посадкой на крыло.

> $animation-reels graph Покажи, сколько книг я прочитал с января по июнь. По месяцам у меня 2, 4, 3, 5, 6 и 8 книг. Подпиши месяцы по-русски и задержи итоговое число на секунду.

Можно попросить показать несколько кадров перед рендером. Для нового сюжета Codex меняет действия, персонажей и реквизит в копии шаблона. Исходные шаблоны остаются для следующих проектов.

## Как повторить примеры

Из корня репозитория можно подготовить отдельный рендер и собрать одну из сцен. Результат появится рядом с JSON. Демо в `docs/media` останутся на месте.

```sh
python skills/animation-reels/scripts/setup.py
python skills/animation-reels/scripts/reel.py minimalistic-graphics examples/whale/spec.json --snap 0.6,2.4,3.8
python skills/animation-reels/scripts/reel.py minimalistic-graphics examples/whale/spec.json
```

Для маяка используйте `minecraft examples/beacon/spec.json`, для цветка — `kurzgesagt examples/bloom/spec.json`, для курьера — `roblox examples/airmail/spec.json`. У «Звёздного кита» есть [английская версия](examples/whale/spec.en.json). Команды для добавления звука собраны в [руководстве к примерам](examples/README.md).

Тринадцать коротких шаблонов выводят видео без звука с частотой 30 кадров/с. Для двух стилей с диктором [engine.py](skills/animation-reels/scripts/engine.py) принимает запись и временные метки слов. Локальные модели синтеза и распознавания рассчитаны на английский. Для них нужны Python 3.10–3.13 и около 1 ГБ загрузок через `setup.py --voice`. Для русской озвучки используйте запись и [разметку по словам в секундах](skills/animation-reels/references/ru/stick-figure.md). Все примеры можно собрать без платных сервисов.

Команда `python tests/check.py` локально проверяет ссылки, языковые версии руководств и параметры примеров.

## Авторы и лицензия

[@tawer113324](https://github.com/tawer113324) адаптировал [Claude Animation Skills Артёма Новитцкого](https://github.com/artemnovitckii/claude-animation-skills/tree/e225238a715e5533c0c8f1579eb159a2b849760a) с помощью [OpenAI Codex](https://github.com/codex).

Исходные шаблоны сцен и учебные проекты собраны в один скилл с запуском через Python. В нём появились русские и английские руководства, поддержка кириллицы и новая подборка роликов.

[Лицензия MIT](LICENSE). Шрифты поставляются с собственными лицензиями. Для карты в коллаже использованы данные Natural Earth и NOAA ETOPO1.
