"""
Adds the templates cut by cut_sheet.py to a category in catalog.json.

  python -I add_templates.py <repo> <cut dir> <category id> "<Category name>" [position]

- Files go to templates/<category id>/<category id>-NNN.webp (+ _thumb.webp), numbered after the
  templates already in that category, so new sheets add to a category instead of replacing it.
- A new category is inserted at [position] (default: last). An existing category keeps its place.
- Difficulty: give it for the whole sheet as the last argument (the prompt decides it), or leave it out
  to estimate from ink coverage, which is rough (simple bold drawings measure 0.11-0.18). Check it.
"""
import json
import os
import shutil
import sys
from datetime import date

from PIL import Image

MAX_BYTES = 400 * 1024
MAX_THUMB_BYTES = 40 * 1024


def difficulty(path):
    img = Image.open(path).getchannel('A')
    small = img.resize((256, round(256 * img.height / img.width)) if img.width >= img.height
                       else (round(256 * img.width / img.height), 256))
    hist = small.histogram()
    ink = sum(hist[128:]) / max(1, sum(hist))
    return 'easy' if ink < 0.20 else 'medium' if ink < 0.30 else 'detailed'


def main():
    repo, src, cat_id, cat_name = sys.argv[1:5]
    position = int(sys.argv[5]) if len(sys.argv) > 5 and sys.argv[5] != '-' else None
    forced = sys.argv[6] if len(sys.argv) > 6 else None
    assert forced in (None, 'easy', 'medium', 'detailed'), forced
    files = sorted(f for f in os.listdir(src) if f.endswith('.webp') and not f.endswith('_thumb.webp'))
    assert files, 'no templates in ' + src

    path = os.path.join(repo, 'catalog.json')
    catalog = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {'version': 1, 'categories': []}
    category = next((c for c in catalog['categories'] if c['id'] == cat_id), None)
    if category is None:
        category = {'id': cat_id, 'name': {'en': cat_name}, 'templates': []}
        cats = catalog['categories']
        cats.insert(len(cats) if position is None else position, category)
    else:
        category['name']['en'] = cat_name

    dest = os.path.join(repo, 'templates', cat_id)
    os.makedirs(dest, exist_ok=True)
    number = max([int(t['id'].rsplit('-', 1)[1]) for t in category['templates']] + [0])
    for f in files:
        number += 1
        tid = f'{cat_id}-{number:03d}'
        image, thumb = os.path.join(src, f), os.path.join(src, f[:-5] + '_thumb.webp')
        assert os.path.getsize(image) <= MAX_BYTES, (f, os.path.getsize(image))
        assert os.path.getsize(thumb) <= MAX_THUMB_BYTES, (thumb, os.path.getsize(thumb))
        shutil.copyfile(image, os.path.join(dest, tid + '.webp'))
        shutil.copyfile(thumb, os.path.join(dest, tid + '_thumb.webp'))
        w, h = Image.open(image).size
        category['templates'].append({
            'id': tid,
            'image': f'templates/{cat_id}/{tid}.webp',
            'thumb': f'templates/{cat_id}/{tid}_thumb.webp',
            'width': w,
            'height': h,
            'difficulty': forced or difficulty(image),
            'added': date.today().isoformat(),
        })

    catalog['updated'] = date.today().isoformat()
    with open(path, 'w', encoding='utf-8', newline='\n') as out:
        json.dump(catalog, out, ensure_ascii=False, indent=2)
        out.write('\n')
    total = sum(len(c['templates']) for c in catalog['categories'])
    print(f'{cat_id}: {len(category["templates"])} templates; catalog has {total} in {len(catalog["categories"])} categories')


if __name__ == '__main__':
    main()
