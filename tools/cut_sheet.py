"""
Cuts an AI line-art sheet (black lines on a plain white background, even grid) into tracing templates.

  python -I cut_sheet.py <sheet image> <out dir> [COLSxROWS]

For each cell:
1. Grey level becomes ink: white paper turns fully transparent, black lines fully opaque, anti-aliased
   edges stay smooth. Lines are drawn in near-black (#1A1A1A).
2. Specks smaller than MIN_PART pixels (JPEG noise, stray dots) are removed.
3. The drawing is cropped to its lines with a small margin and scaled so the longer side is TARGET px
   (upscaled with Lanczos and the alpha re-sharpened, so lines stay crisp).
4. Saved as lossless WebP `NN.webp` plus a 256 px thumbnail `NN_thumb.webp`.

Without COLSxROWS the grid is found from the empty gaps between drawings.
"""
import io
import os
import sys

from PIL import Image, ImageFilter

TARGET = 1536
THUMB = 256
MARGIN = 0.04          # of the longer side, added around the lines
PAPER = 225            # grey above this is paper
LINE = 70              # grey below this is solid ink
MIN_PART = 40          # pixels at sheet resolution
INK_RGB = (0x1A, 0x1A, 0x1A)


def runs(flags, min_gap):
    """Index ranges where flags is True, split by gaps of at least min_gap False values."""
    out, start, gap, end = [], None, 0, 0
    for i, f in enumerate(flags):
        if f:
            if start is None:
                start = i
            gap = 0
            end = i
        elif start is not None:
            gap += 1
            if gap >= min_gap:
                out.append((start, end + 1))
                start, gap = None, 0
    if start is not None:
        out.append((start, end + 1))
    return out


def cells(gray):
    """Boxes of the drawings, found from rows and columns with no ink."""
    w, h = gray.size
    px = gray.load()
    row_has = [any(px[x, y] < PAPER for x in range(0, w, 2)) for y in range(h)]
    result = []
    for top, bottom in runs(row_has, 12):
        if bottom - top < 60:
            continue
        col_has = [any(px[x, y] < PAPER for y in range(top, bottom, 2)) for x in range(w)]
        for left, right in runs(col_has, 12):
            if right - left > 60:
                result.append((left, top, right, bottom))
    return result


def ink_alpha(gray):
    """Alpha channel from grey: paper → 0, lines → 255, smooth in between."""
    span = PAPER - LINE
    return gray.point(lambda v: 0 if v >= PAPER else 255 if v <= LINE else round((PAPER - v) * 255 / span))


def drop_specks(alpha):
    """Removes connected ink parts smaller than MIN_PART pixels."""
    w, h = alpha.size
    px = alpha.load()
    seen = bytearray(w * h)
    for y in range(h):
        for x in range(w):
            if px[x, y] < 60 or seen[y * w + x]:
                continue
            comp, stack = [], [(x, y)]
            seen[y * w + x] = 1
            while stack:
                cx, cy = stack.pop()
                comp.append((cx, cy))
                for nx in (cx - 1, cx, cx + 1):
                    for ny in (cy - 1, cy, cy + 1):
                        if 0 <= nx < w and 0 <= ny < h and not seen[ny * w + nx] and px[nx, ny] >= 60:
                            seen[ny * w + nx] = 1
                            stack.append((nx, ny))
            if len(comp) < MIN_PART:
                for cx, cy in comp:
                    px[cx, cy] = 0
                    # Soft edge pixels around the speck go too.
                    for nx in (cx - 1, cx, cx + 1):
                        for ny in (cy - 1, cy, cy + 1):
                            if 0 <= nx < w and 0 <= ny < h and px[nx, ny] < 60:
                                px[nx, ny] = 0
    return alpha


def template(cell_gray):
    alpha = drop_specks(ink_alpha(cell_gray))
    box = alpha.point(lambda a: 255 if a > 30 else 0).getbbox()
    if box is None:
        return None
    alpha = alpha.crop(box)
    pad = round(max(alpha.size) * MARGIN)
    padded = Image.new('L', (alpha.width + 2 * pad, alpha.height + 2 * pad), 0)
    padded.paste(alpha, (pad, pad))
    scale = TARGET / max(padded.size)
    size = (max(1, round(padded.width * scale)), max(1, round(padded.height * scale)))
    alpha = padded.resize(size, Image.LANCZOS)
    if scale > 1:
        # Upscaling blurs the lines; a contrast curve on alpha makes them crisp again.
        alpha = alpha.filter(ImageFilter.GaussianBlur(scale * 0.25)).point(
            lambda a: 0 if a < 60 else 255 if a > 170 else round((a - 60) * 255 / 110))
    img = Image.new('RGBA', size, INK_RGB + (0,))
    img.putalpha(alpha)
    return img


def thumbnail(img):
    """Lines on white, fitted into THUMB × THUMB (thumbnails are shown on white cards)."""
    scale = THUMB / max(img.size)
    small = img.resize((max(1, round(img.width * scale)), max(1, round(img.height * scale))), Image.LANCZOS)
    canvas = Image.new('RGBA', (THUMB, THUMB), (255, 255, 255, 255))
    canvas.alpha_composite(small, ((THUMB - small.width) // 2, (THUMB - small.height) // 2))
    return canvas.convert('RGB')


def save_webp(img, path, **kwargs):
    buf = io.BytesIO()
    img.save(buf, 'WEBP', **kwargs)
    open(path, 'wb').write(buf.getvalue())
    return buf.tell()


def main():
    sheet = Image.open(sys.argv[1]).convert('L')
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 3:
        cols, rows = map(int, sys.argv[3].lower().split('x'))
        cw, ch = sheet.width / cols, sheet.height / rows
        inset = 0.02  # skip grid lines or borders the generator may draw at cell edges
        boxes = [(round((c + inset) * cw), round((r + inset) * ch), round((c + 1 - inset) * cw), round((r + 1 - inset) * ch))
                 for r in range(rows) for c in range(cols)]
    else:
        boxes = cells(sheet)
    print(len(boxes), 'drawings found')
    n = 0
    for box in boxes:
        img = template(sheet.crop(box))
        if img is None:
            print('empty cell', box)
            continue
        n += 1
        size = save_webp(img, os.path.join(out, f'{n:02d}.webp'), lossless=True, method=6)
        tsize = save_webp(thumbnail(img), os.path.join(out, f'{n:02d}_thumb.webp'), quality=85, method=6)
        print(f'{n:02d}', box, img.size, f'{size // 1024} KB', f'thumb {tsize // 1024} KB')


if __name__ == '__main__':
    main()
