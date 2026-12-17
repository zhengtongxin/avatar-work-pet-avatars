"""Make a local GIF proof of the three activity loops, using the shipped frame times."""
import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
TIMES = {'run': [110]*8, 'drink': [150,180,260,300,170],
         'toilet': [110,110,150,120,110,110,110,150,120,110]}


def render(dest):
    avatars = json.loads((ROOT/'manifest.json').read_text())['avatars']
    changed = [a for a in avatars if a['id'] != 'littleprince']
    font = ImageFont.load_default(size=17)
    header = ImageFont.load_default(size=25)
    frames, delays = [], []
    for action, label in [('run','Walk'), ('drink','Drink'), ('toilet','Toilet break')]:
        times = TIMES[action]
        # Two cycles per action; each GIF frame corresponds to one real animation frame.
        seq = []
        for i in range(len(times)):
            sheet = Image.new('RGB',(648,538),'#faf7f0'); d = ImageDraw.Draw(sheet)
            d.text((18,12),label, font=header,fill='#33374b')
            for n,a in enumerate(changed):
                cx, cy = 81+n%4*162, 116+n//4*161
                d.ellipse((cx-53,cy-53,cx+53,cy+53), fill='#'+a['background'])
                with Image.open(ROOT/a['id']/action/f'{i:02}.png') as frame:
                    pet = frame.convert('RGBA').resize((136,136),Image.Resampling.LANCZOS)
                sheet.paste(pet,(cx-68,cy-72),pet)
                d.text((cx,cy+56),a['name'],font=font,anchor='mt',fill='#393947')
            seq.append(sheet.convert('P', palette=Image.Palette.ADAPTIVE))
        frames.extend(seq*2); delays.extend(times*2)
    frames[0].save(dest,save_all=True,append_images=frames[1:],duration=delays,loop=0)


if __name__ == '__main__':
    render(sys.argv[1])
