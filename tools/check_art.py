"""Check that every manifest entry can be downloaded by Avatar Work Pet (Pillow)."""
import json
import re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
COUNTS = dict(idle=1, hello=5, sleep=5, stretch=4, jump=5, shake=5, toilet=10,
              run=8, drink=5, offwork=8)
expected = {f'{action}/{i:02d}.png' for action, n in COUNTS.items() for i in range(n)}
avatars = json.loads((ROOT / 'manifest.json').read_text())['avatars']
assert len({a['id'] for a in avatars}) == len(avatars) <= 60
for a in avatars:
    assert re.fullmatch('[a-z0-9-]{1,32}', a['id']) and a['id'] != 'photo', a
    assert re.fullmatch('[a-fA-F0-9]{6}', a['background']), a
    assert len(set(a['symbols'])) == len(a['symbols']) == 6, a
    folder = ROOT / a['id']
    paths = {p.relative_to(folder).as_posix() for p in folder.rglob('*.png')}
    assert paths == expected, (a['id'], paths ^ expected)
    for path in sorted(paths):
        png = folder / path
        assert png.stat().st_size <= 400_000, png
        with Image.open(png) as im:
            assert im.format == 'PNG' and im.size == (256, 256), png
            assert im.convert('RGBA').getchannel('A').getextrema() == (0, 255), png
print(f'Validated {len(avatars)} avatars, {len(avatars) * len(expected)} frames.')
