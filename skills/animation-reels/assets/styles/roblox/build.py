#!/usr/bin/env python3
"""roblox: spec.json -> blocky game people in a bright classroom where the floor turns to lava (1080x1920, 4.4 s).

    python3 build.py <spec.json> [--snap 2.6]
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'scripts' / 'kit'))
import anim  # noqa: E402

DEFAULTS = {
    'lines': ['the floor', 'is', 'LAVA'],
    'oof': 'oof',
    'board': ['NO', 'RUNNING'],
    'hoodie': '#2f6bff',
    'beanie': '#ffc928',
}


def check(spec):
    if not isinstance(spec['lines'], list) or not 1 <= len(spec['lines']) <= 3:
        sys.exit('spec: "lines" takes 1 to 3 short captions; the last one is the big one')
    for line in spec['lines'][:-1]:
        if len(line) > 14:
            print(f'note: "{line}" is over 14 characters; captions in this style are one or two short words')
    if len(spec['lines'][-1]) > 8:
        print('note: the last caption is big; over ~8 characters it runs off the frame')
    board = spec['board']
    if not isinstance(board, list) or len(board) > 2 or any(
        not isinstance(line, str) or not re.fullmatch(r"[A-Za-zА-Яа-яЁё0-9 !?+=-]{0,9}", line) for line in board
    ):
        sys.exit('spec: "board" takes up to 2 lines of up to 9 characters (English or Russian letters, digits, spaces, ! ? + - =)')


if __name__ == '__main__':
    anim.build(HERE / 'template.html', DEFAULTS, duration=lambda s: 4.4, three=True, check=check)
