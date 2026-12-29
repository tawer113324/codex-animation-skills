"""Offline checks for the skill and the English and Russian guides."""
import ast
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile

repo = Path(__file__).resolve().parents[1]
skill = repo / 'skills' / 'animation-reels'
styles = skill / 'assets' / 'styles'
docs = skill / 'references'
reel = skill / 'scripts' / 'reel.py'
names = sorted(d.name for d in styles.iterdir() if d.is_dir())
assert len(names) == 15
assert 'name: animation-reels' in (skill / 'SKILL.md').read_text('utf8')
assert '$animation-reels' in (skill / 'agents' / 'openai.yaml').read_text('utf8')
for p in skill.rglob('*.py'):
    if not {'.venv', 'node_modules', 'models', 'bin'}.intersection(p.parts):
        ast.parse(p.read_text('utf-8-sig'), filename=str(p))
for p in [repo / 'README.md', repo / 'README.ru.md', repo / 'examples/README.md', skill / 'SKILL.md', *docs.rglob('*.md')]:
    raw = p.read_text('utf8')
    for href in re.findall(r'\]\(([^)]+)\)', re.sub(r'\x60{3}.*?\x60{3}', '', raw, flags=re.S)):
        if '://' in href or href.startswith('#'):
            continue
        assert (p.parent / href.split('#')[0]).exists(), (p, href)


def check(name, spec):
    subprocess.run([sys.executable, '-X', 'utf8', reel, name, spec, '--check'],
                   check=True, stdout=subprocess.DEVNULL)


with tempfile.TemporaryDirectory() as tmp:
    file = Path(tmp) / 'spec.json'
    count = 0
    for folder, index in [(docs, skill / 'SKILL.md'), (docs / 'ru', docs / 'ru' / 'guide.md')]:
        for name in names:
            p = folder / (name + '.md')
            assert p.is_file() and p.name in index.read_text('utf8'), p
            if (styles / name / 'build.py').is_file():
                parts = re.findall(r'\x60{3}json\s*\n(.*?)\n\x60{3}', p.read_text('utf8'), re.S)
                assert parts, p
                spec = json.loads(parts[0])
                file.write_text(json.dumps(spec, ensure_ascii=False), 'utf8')
                check(name, file)
                count += 1
    assert count == 26
examples = repo / 'examples'
media = repo / 'docs' / 'media'
with (repo / 'docs/all-styles.gif').open('rb') as preview:
    signature, width, height = struct.unpack('<6sHH', preview.read(10))
    assert signature == b'GIF89a' and (width, height) == (940, 1056)
pages = {}
for lang in ('README.md', 'README.ru.md'):
    page = (repo / lang).read_text('utf8')
    gifs = re.findall(r'!\[[^\]]*\]\(([^)]+\.gif)\)', page)
    assert gifs == ['docs/all-styles.gif'], (lang, gifs)
    pages[lang] = page
for helper in examples.glob('*.py'):
    ast.parse(helper.read_text('utf8'), filename=str(helper))
titles = {'roblox': 'airmail', 'kurzgesagt': 'bloom', 'minecraft': 'beacon',
          'minimalistic-graphics': 'whale'}
for name in names:
    title = titles.get(name, name)
    folder = examples / title
    if name in ('stick-figure', 'zach-d-films'):
        assert (folder / 'shots.js').stat().st_size > 100, name
    else:
        assert (folder / 'spec.json').is_file(), folder
        for file in folder.glob('spec*.json'):
            spec = json.loads(file.read_text('utf8'))
            template = (folder / spec['template']).read_text('utf8')
            assert '__SPEC__' in template and '__DURATION__' in template, file
            assert 'hf-seek' in template or '__timelines.main' in template, file
            assert (media / spec['out']).is_file(), file
            check(name, file)
    for lang, page in pages.items():
        stem = 'whale.en' if title == 'whale' and lang == 'README.md' else title
        guide = docs / 'ru' if lang == 'README.ru.md' else docs
        rows = [line for line in page.splitlines()
                if re.match(rf'^\s*\|\s*\[{re.escape(name)}\]\(', line)]
        assert len(rows) == 1, (lang, name, 'expected one style row', len(rows))
        links = re.findall(r'\]\(([^)]+)\)', rows[0])
        expected = [f'{guide.relative_to(repo).as_posix()}/{name}.md',
                    f'docs/media/{stem}.mp4', f'docs/media/{stem}.gif', f'examples/{title}']
        assert links == expected, (lang, name, links, expected)
        with (media / (stem + '.mp4')).open('rb') as video:
            assert video.read(8)[4:] == b'ftyp', stem
        with (media / (stem + '.gif')).open('rb') as gif:
            assert gif.read(3) == b'GIF', stem
print('OK: 15 styles, one shared preview, two languages, 26 guide specs and 15 original scenes.')
