"""
Adds or replaces one Drawing Journey chapter in catalog.json.

  python set_chapter.py <repo> <chapter id> "<Title>" <template id> [<template id> ...]

Stages are played in the order given; the last one is the chapter finale. New chapters go to the end
of the journey. Every template id must already be in the catalog. Never reorder or remove stages of a
published chapter: players' progress is stored per template id and the open stage is the first one
without stars, so changes would re-lock or skip drawings.
"""
import json
import os
import sys


def main():
    repo, chapter_id, title, *stages = sys.argv[1:]
    assert len(stages) >= 2, 'a chapter needs at least two stages'
    assert len(set(stages)) == len(stages), 'duplicate stage'
    path = os.path.join(repo, 'catalog.json')
    catalog = json.load(open(path, encoding='utf-8'))
    known = {t['id'] for c in catalog['categories'] for t in c['templates']}
    missing = [s for s in stages if s not in known]
    assert not missing, f'not in the catalog: {missing}'
    used = {s for ch in catalog.get('journey', []) if ch['id'] != chapter_id for s in ch['stages']}
    assert not (used & set(stages)), f'already in another chapter: {sorted(used & set(stages))}'
    journey = catalog.setdefault('journey', [])
    chapter = {'id': chapter_id, 'title': {'en': title}, 'stages': stages}
    for i, ch in enumerate(journey):
        if ch['id'] == chapter_id:
            chapter['title'] = {**ch.get('title', {}), 'en': title}
            journey[i] = chapter
            break
    else:
        journey.append(chapter)
    with open(path, 'w', encoding='utf-8', newline='\n') as out:
        json.dump(catalog, out, ensure_ascii=False, indent=2)
        out.write('\n')
    print(f'{chapter_id}: {len(stages)} stages; journey has {len(journey)} chapters')


if __name__ == '__main__':
    main()
