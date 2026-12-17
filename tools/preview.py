"""Render an action sheet from the shipped PNGs: python3 tools/preview.py (Pillow)."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
IDS = ('snorlax', 'cinnamoroll', 'kirby', 'littleprince')
ACTIONS = [('Idle', 'idle/00'), ('Walk', 'run/02'), ('Drink', 'drink/02'), ('Toilet', 'toilet/03')]


def render():
    avatars = {a['id']: a for a in json.loads((ROOT / 'manifest.json').read_text())['avatars']}
    sheet = Image.new('RGB', (800, 880), '#fbfaf7')
    draw = ImageDraw.Draw(sheet)
    title = ImageFont.load_default(size=25)
    label = ImageFont.load_default(size=19)
    for col, key in enumerate(IDS):
        avatar = avatars[key]
        cx = 100 + col * 200
        draw.text((cx, 24), avatar['name'], fill='#303447', font=title, anchor='mt')
        for row, (action, frame) in enumerate(ACTIONS):
            cy = 145 + row * 202
            draw.ellipse((cx-69, cy-69, cx+69, cy+69), fill='#' + avatar['background'])
            with Image.open(ROOT / key / (frame + '.png')) as im:
                sprite = im.convert('RGBA').resize((176, 176), Image.Resampling.LANCZOS)
            sheet.paste(sprite, (cx-88, cy-93), sprite)
            if col == 0:
                draw.text((18, cy+76), action, fill='#596076', font=label)
    sheet.save(ROOT / 'action-preview.png')

    # Reserve the last row for the unchanged reference character and the new one.
    rows = [('cat','shiba','panda','rabbit'), ('bear','frog','penguin','capybara'),
            ('snorlax','cinnamoroll','kirby'), ('littleprince','kriswu')]
    cast = Image.new('RGB', (960, 1016), '#f9f6ee')
    pen = ImageDraw.Draw(cast)
    pen.text((36,24), 'Avatar Work Pet', font=ImageFont.load_default(size=38), fill='#36384b')
    for row, group in enumerate(rows):
        for col, key in enumerate(group):
            avatar = avatars[key]
            cx = (960 - 222*len(group))//2 + 111 + 222*col
            cy = 175 + 229*row
            pen.ellipse((cx-78,cy-78,cx+78,cy+78), fill='#'+avatar['background'])
            with Image.open(ROOT/key/'idle/00.png') as frame:
                sprite = frame.convert('RGBA').resize((202,202), Image.Resampling.LANCZOS)
            cast.paste(sprite,(cx-101,cy-107),sprite)
            pen.text((cx,cy+85),avatar['name'],anchor='mt',font=title,fill='#36384b')
    cast.save(ROOT / 'cast-preview.png')


if __name__ == '__main__':
    render()
