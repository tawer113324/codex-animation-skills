"""Offline checks for the skill and the English and Russian guides."""
import ast
import json
from pathlib import Path
import re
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
for p in [repo / 'README.md', repo / 'README.ru.md', skill / 'SKILL.md', *docs.rglob('*.md')]:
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
scenes = {'airmail': 'roblox', 'bloom': 'kurzgesagt', 'beacon': 'minecraft',
          'whale': 'minimalistic-graphics'}
for title, name in scenes.items():
    folder = repo / 'examples' / title
    for file in folder.glob('spec*.json'):
        spec = json.loads(file.read_text('utf8'))
        template = (folder / spec['template']).read_text('utf8')
        assert '__SPEC__' in template and '__DURATION__' in template and ('hf-seek' in template or '__timelines.main' in template)
        check(name, file)
        video = repo / 'docs' / 'media' / spec['out']
        assert video.read_bytes()[4:8] == b'ftyp', video
        assert video.with_suffix('.gif').read_bytes()[:3] == b'GIF'
print('OK: 15 styles, two languages, 26 guide specs and 4 original scenes.')
