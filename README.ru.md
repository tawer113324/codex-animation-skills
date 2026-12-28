# Animation Reels для Codex

[English](README.md) · **Русский**　 | 　[Установка](#установка) · [Стили](#стили) · [Исходники примеров](examples) · [Руководство](skills/animation-reels/references/ru/guide.md)

Один скилл для коротких роликов в 2D и 3D. Опишите сцену по-русски или по-английски, выберите один из 15 стилей и получите MP4 на своём компьютере. Сцену, субтитры и время каждого действия можно менять.

| Воздушная почта | Маяк на закате | Космический цветок | Звёздный кит |
| :---: | :---: | :---: | :---: |
| [![Курьер летит на бумажном самолётике](docs/media/airmail.gif)](docs/media/airmail.mp4) | [![На скале вырастает маяк](docs/media/beacon.gif)](docs/media/beacon.mp4) | [![Из кометы распускается цветок](docs/media/bloom.gif)](docs/media/bloom.mp4) | [![Звёзды складываются в кита](docs/media/whale.gif)](docs/media/whale.mp4) |
| [MP4](docs/media/airmail.mp4) · [Сцена](examples/airmail) | [MP4](docs/media/beacon.mp4) · [Сцена](examples/beacon) | [MP4](docs/media/bloom.mp4) · [Сцена](examples/bloom) | [RU](docs/media/whale.mp4) · [EN](docs/media/whale.en.mp4) · [Сцена](examples/whale) |

Все четыре истории и [музыка к ним](examples/music.py) созданы для этого репозитория. Превью зациклены с ключевого момента. Откройте MP4, чтобы посмотреть ролик со звуком в разрешении 1080 × 1920.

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

Тринадцать коротких шаблонов выводят видео без звука с частотой 30 кадров/с. Для двух стилей с диктором [engine.py](skills/animation-reels/scripts/engine.py) принимает запись и временные метки слов. Локальные модели синтеза и распознавания рассчитаны на английский. Для них нужны Python 3.10–3.13 и около 1 ГБ загрузок через `setup.py --voice`. Для русской озвучки используйте запись и [разметку по словам в секундах](skills/animation-reels/references/ru/stick-figure.md). Все четыре примера можно собрать без платных сервисов.

Команда `python tests/check.py` локально проверяет ссылки, языковые версии руководств и параметры примеров.

## Авторы и лицензия

В основе — [Claude Animation Skills Артёма Новитцкого](https://github.com/artemnovitckii/claude-animation-skills/tree/e225238a715e5533c0c8f1579eb159a2b849760a). Внутри скилла сохранены исходные шаблоны и учебные проекты. В адаптации для Codex они объединены в один скилл с запуском через Python, русскими и английскими руководствами, поддержкой кириллицы и новой подборкой роликов.

[Лицензия MIT](LICENSE). Шрифты поставляются с собственными лицензиями. Для карты в коллаже использованы данные Natural Earth и NOAA ETOPO1.
