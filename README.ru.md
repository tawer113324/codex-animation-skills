# Animation Reels для Codex

[English](README.md) · **Русский**　 | 　[Галерея](#галерея) · [Установка](#установка) · [Стили](#стили) · [Исходники примеров](examples) · [Руководство](skills/animation-reels/references/ru/guide.md)

Один скилл для коротких роликов в 2D и 3D. Опишите сцену по-русски или по-английски, выберите один из 15 стилей и получите MP4 на своём компьютере. Сцену, субтитры и время каждого действия можно менять.

## Галерея

Нажмите на превью, чтобы открыть MP4 со звуком в разрешении 1080 × 1920. Название режима ведёт к инструкции, а ссылка «Сцена» открывает исходник. Все 15 роликов и музыка созданы для этой подборки.

### Игровые сцены

| [roblox](skills/animation-reels/references/ru/roblox.md) | [ps2](skills/animation-reels/references/ru/ps2.md) | [sims](skills/animation-reels/references/ru/sims.md) |
| :---: | :---: | :---: |
| [![Воздушная почта](docs/media/airmail.gif)](docs/media/airmail.mp4) | [![Утиный дрифт](docs/media/ps2.gif)](docs/media/ps2.mp4) | [![Сонная дискотека](docs/media/sims.gif)](docs/media/sims.mp4) |
| **Воздушная почта**<br>[MP4](docs/media/airmail.mp4) · [Сцена](examples/airmail) | **Утиный дрифт**<br>[MP4](docs/media/ps2.mp4) · [Сцена](examples/ps2) | **Сонная дискотека**<br>[MP4](docs/media/sims.mp4) · [Сцена](examples/sims) |

### Миры и пейзажи

| [minecraft](skills/animation-reels/references/ru/minecraft.md) | [low-poly](skills/animation-reels/references/ru/low-poly.md) | [anthropic](skills/animation-reels/references/ru/anthropic.md) |
| :---: | :---: | :---: |
| [![Маяк на закате](docs/media/beacon.gif)](docs/media/beacon.mp4) | [![Полёт над каньоном](docs/media/low-poly.gif)](docs/media/low-poly.mp4) | [![За горизонт](docs/media/anthropic.gif)](docs/media/anthropic.mp4) |
| **Маяк на закате**<br>[MP4](docs/media/beacon.mp4) · [Сцена](examples/beacon) | **Полёт над каньоном**<br>[MP4](docs/media/low-poly.mp4) · [Сцена](examples/low-poly) | **За горизонт**<br>[MP4](docs/media/anthropic.mp4) · [Сцена](examples/anthropic) |

### Карты и устройства

| [vox](skills/animation-reels/references/ru/vox.md) | [map-route](skills/animation-reels/references/ru/map-route.md) | [breakdown](skills/animation-reels/references/ru/breakdown.md) |
| :---: | :---: | :---: |
| [![Бумажный вулкан](docs/media/vox.gif)](docs/media/vox.mp4) | [![Ночная переправа](docs/media/map-route.gif)](docs/media/map-route.mp4) | [![Камера в разборе](docs/media/breakdown.gif)](docs/media/breakdown.mp4) |
| **Бумажный вулкан**<br>[MP4](docs/media/vox.mp4) · [Сцена](examples/vox) | **Ночная переправа**<br>[MP4](docs/media/map-route.mp4) · [Сцена](examples/map-route) | **Камера в разборе**<br>[MP4](docs/media/breakdown.mp4) · [Сцена](examples/breakdown) |

### Персонажи

| [kurzgesagt](skills/animation-reels/references/ru/kurzgesagt.md) | [stick-figure](skills/animation-reels/references/ru/stick-figure.md) | [zach-d-films](skills/animation-reels/references/ru/zach-d-films.md) |
| :---: | :---: | :---: |
| [![Космический цветок](docs/media/bloom.gif)](docs/media/bloom.mp4) | [![Завтрак на голове](docs/media/stick-figure.gif)](docs/media/stick-figure.mp4) | [![Удар в объектив](docs/media/zach-d-films.gif)](docs/media/zach-d-films.mp4) |
| **Космический цветок**<br>[MP4](docs/media/bloom.mp4) · [Сцена](examples/bloom) | **Завтрак на голове**<br>[MP4](docs/media/stick-figure.mp4) · [Сцена](examples/stick-figure) | **Удар в объектив**<br>[MP4](docs/media/zach-d-films.mp4) · [Сцена](examples/zach-d-films) |

### Линии и данные

| [dan-koe](skills/animation-reels/references/ru/dan-koe.md) | [minimalistic-graphics](skills/animation-reels/references/ru/minimalistic-graphics.md) | [graph](skills/animation-reels/references/ru/graph.md) |
| :---: | :---: | :---: |
| [![Метаморфоза](docs/media/dan-koe.gif)](docs/media/dan-koe.mp4) | [![Звёздный кит](docs/media/whale.gif)](docs/media/whale.mp4) | [![Набор высоты](docs/media/graph.gif)](docs/media/graph.mp4) |
| **Метаморфоза**<br>[MP4](docs/media/dan-koe.mp4) · [Сцена](examples/dan-koe) | **Звёздный кит**<br>[MP4](docs/media/whale.mp4) · [Сцена](examples/whale) | **Набор высоты**<br>[MP4](docs/media/graph.mp4) · [Сцена](examples/graph) |

## Установка

Попросите Codex установить скилл по ссылке на его папку.

```text
$skill-installer установи https://github.com/tawer113324/codex-animation-skills/tree/main/skills/animation-reels
```

Можно установить вручную. Понадобятся Git, Python 3.9 или новее, Node.js 18 или новее и npm. Если интерпретатор запускается командой `python3`, используйте её вместо `python`.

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

## Стили

| Стиль | Что можно сделать | Стиль | Что можно сделать |
| --- | --- | --- | --- |
| [roblox](skills/animation-reels/references/ru/roblox.md) | Комедию с блочными героями | [minecraft](skills/animation-reels/references/ru/minecraft.md) | Постройку из блоков |
| [ps2](skills/animation-reels/references/ru/ps2.md) | Ретропогоню | [sims](skills/animation-reels/references/ru/sims.md) | Бытовую сцену в разрезе дома |
| [low-poly](skills/animation-reels/references/ru/low-poly.md) | Историю с простыми 3D-моделями | [anthropic](skills/animation-reels/references/ru/anthropic.md) | Смену миров на общем горизонте |
| [vox](skills/animation-reels/references/ru/vox.md) | Коллаж из бумаги и карт | [kurzgesagt](skills/animation-reels/references/ru/kurzgesagt.md) | Векторную иллюстрацию |
| [dan-koe](skills/animation-reels/references/ru/dan-koe.md) | Ветвящийся узор | [minimalistic-graphics](skills/animation-reels/references/ru/minimalistic-graphics.md) | Анимацию линий и точек |
| [graph](skills/animation-reels/references/ru/graph.md) | График со счётчиком | [map-route](skills/animation-reels/references/ru/map-route.md) | Маршрут по городу |
| [breakdown](skills/animation-reels/references/ru/breakdown.md) | Разбор устройства по слоям | [stick-figure](skills/animation-reels/references/ru/stick-figure.md) | Рисованную историю с диктором |
| [zach-d-films](skills/animation-reels/references/ru/zach-d-films.md) | 3D-ролик с озвучкой и движением персонажей | | |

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

В основе — [Claude Animation Skills Артёма Новитцкого](https://github.com/artemnovitckii/claude-animation-skills/tree/e225238a715e5533c0c8f1579eb159a2b849760a). Внутри скилла сохранены исходные шаблоны и учебные проекты. В адаптации для Codex они объединены в один скилл с запуском через Python, русскими и английскими руководствами, поддержкой кириллицы и новой подборкой роликов.

[Лицензия MIT](LICENSE). Шрифты поставляются с собственными лицензиями. Для карты в коллаже использованы данные Natural Earth и NOAA ETOPO1.
