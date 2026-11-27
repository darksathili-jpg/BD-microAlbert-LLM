from pathlib import Path
from PIL import Image

folder = Path('10_livraison/pilote')
for page, ids in [(9, (2, 4)), (10, (1, 2, 3, 4)), (11, (1, 2, 3, 4)), (12, (1, 2, 3, 4))]:
    src = folder / 'archives-imagegen' / f'P{page:02}.png'
    if not src.exists():
        continue
    with Image.open(src) as sheet:
        for idx, panel in enumerate(ids):
            dst = folder / 'assets' / f'P{page:02}C{panel}.png'
            if dst.exists():
                continue
            w, h = sheet.size
            cols, rows = 2, len(ids) // 2
            x, y = idx % cols, idx // cols
            box = (x*w//cols+3, y*h//rows+3, (x+1)*w//cols-3, (y+1)*h//rows-3)
            sheet.crop(box).save(dst)
            print(f'{src.name} -> {dst.name}, crop={box}')
