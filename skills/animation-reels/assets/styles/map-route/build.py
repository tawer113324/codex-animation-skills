#!/usr/bin/env python3
"""map-route: spec.json -> a white 3D city where the route draws itself, the pin drops and the camera pulls back (1080x1920, 4 s).

    python3 build.py <spec.json> [--snap 1.0,3.6]
"""
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'scripts' / 'kit'))
import anim  # noqa: E402

DEFAULTS = {'destination': None, 'minutes': None, 'distance': None, 'unit': 'km', 'locale': 'en',
            'places': None, 'accent': '#2f7cf6', 'seed': 7}
PLACES = {
    'en': ['North Quay', 'Botanic Gardens', 'Market Hall', 'Elm Park', 'The Canal'],
    'ru': ['Набережная', 'Ботанический сад', 'Рынок', 'Сквер', 'Канал'],
}


def check(spec):
    if not isinstance(spec['destination'], str) or not spec['destination'].strip():
        sys.exit('spec: "destination" must name a place')
    for field in ('minutes', 'distance'):
        x = spec[field]
        if type(x) not in (int, float) or not math.isfinite(x) or x <= 0:
            sys.exit(f'spec: "{field}" requires a positive JSON number, e.g. 2.8')
    if spec['unit'] not in ('km', 'mi', 'm'):
        sys.exit('spec: "unit" must be km, mi or m. For Cyrillic units use "locale": "ru".')
    if type(spec['seed']) is not int:
        sys.exit('spec: "seed" needs an integer')
    if not re.fullmatch(r'#[0-9a-fA-F]{6}', spec['accent']):
        sys.exit('spec: "accent" must be a hex colour like "#2f7cf6"')
    if len(spec['destination']) > 26:
        print('note: a destination over ~26 characters makes a wide card; shorten it if the sheet looks cramped')
    if spec['locale'] not in ('en', 'ru'):
        sys.exit('spec: "locale" must be "en" or "ru"')
    places = spec['places'] if spec['places'] is not None else PLACES[spec['locale']]
    if not isinstance(places, list) or not all(isinstance(p, str) for p in places):
        sys.exit('spec: "places" takes a list of street labels')
    spec['places'] = (places + [''] * 5)[:5]


if __name__ == '__main__':
    anim.build(HERE / 'template.html', DEFAULTS, duration=lambda s: 4.0, three=True, check=check)
