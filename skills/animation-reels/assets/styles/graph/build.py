#!/usr/bin/env python3
"""graph: spec.json -> a smooth line graph that draws itself while one number counts up (1080x1920, 4 s).

    python3 build.py <spec.json> [--snap 1.5,3.2]
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'scripts' / 'kit'))
import anim  # noqa: E402

DEFAULTS = {'label': '', 'values': None, 'labels': [], 'final': None, 'prefix': '', 'suffix': '', 'decimals': 0, 'dark': False, 'locale': 'auto'}


def check(spec):
    v = spec['values']
    if spec['locale'] not in ('auto', 'ru', 'en'):
        sys.exit('spec: "locale" must be auto, ru or en')
    if not isinstance(v, list) or len(v) < 2 or not all(type(x) in (int, float) and math.isfinite(x) and x >= 0 for x in v):
        sys.exit('spec: "values" needs 2 or more numbers, all 0 or above')
    if not isinstance(spec['labels'], list) or len(spec['labels']) > len(v):
        sys.exit('spec: "labels" takes at most one label per value')
    final = spec['final']
    if final is not None and (type(final) not in (int, float) or not math.isfinite(final) or final < 0):
        sys.exit('spec: "final" must be a nonnegative number')
    if v[-1] == 0 and spec['final'] not in (0, None):
        sys.exit('spec: cannot scale a zero endpoint to a nonzero final value')
    if type(spec['decimals']) is not int or not 0 <= spec['decimals'] <= 20:
        sys.exit('spec: decimals must be an integer from 0 to 20')
    if max(v) <= 0:
        sys.exit('spec: at least one value must be above 0')


if __name__ == '__main__':
    anim.build(HERE / 'template.html', DEFAULTS, duration=lambda s: 4.0, check=check)
