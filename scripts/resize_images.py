"""Make images in assets/images/ web-sized before they are uploaded to the object store.

Browsers download an image exactly as it is on the object store, so a photo of 5000 px and several
MB is downloaded in full, even where the page shows it 720 px wide. Run this script after adding
images under assets/images/ and before scripts/media_sync.py upload.

For each JPEG, PNG or WebP image the script:
  - scales it down so its longest side is at most 1600 px (--max to change this);
  - saves it as JPEG at quality 80, without camera data such as GPS location. A PNG or WebP without
    transparency is saved as JPEG or PNG, whichever is smaller: photos and artworks become .jpg,
    flat graphics usually stay .png. When the extension changes, the paths to the image in the
    Markdown pages and in assets/images/image-metadata.yml are updated;
  - keeps an image with transparency as PNG, and leaves GIF and SVG alone.
An image is only re-saved when it is scaled down or becomes at least 10% smaller, so the script can
be run more than once. Aim for files under 400 KB; the script lists the ones that are still larger.

Screenshots with small text can get blurry edges as JPEG: keep them PNG with --keep-png.

Usage:
  pip install Pillow
  python3 scripts/resize_images.py --dry-run         # show what would happen, change nothing
  python3 scripts/resize_images.py                   # all images in assets/images/
  python3 scripts/resize_images.py assets/images/about/archive/blog/<slug>/<file>.jpg
Options: --dry-run, --max PIXELS (default 1600), --keep-png.
"""
import io, sys
from pathlib import Path
from urllib.parse import unquote

from media_sync import ASSETS, REF_RE, ROOT, content_files, media_files, rel

try: from PIL import Image, ImageOps
except ImportError: sys.exit('Pillow is not installed: pip install Pillow')

MAX_SIDE = 1600
JPEG_QUALITY = 80
TARGET_BYTES = 400 * 1024
MIN_SAVING = 0.1  # re-save an image that needs no scaling only if this makes it at least 10% smaller
JPEG_EXT = {'.jpg', '.jpeg'}
IMAGE_EXT = JPEG_EXT | {'.png', '.webp'}


def open_image(path):
    image = Image.open(path)
    image.load()
    return ImageOps.exif_transpose(image)  # turn photos the right way up before the camera data goes


def has_transparency(image):
    if image.mode in ('RGBA', 'LA') or (image.mode == 'P' and 'transparency' in image.info):
        return image.convert('RGBA').getchannel('A').getextrema()[0] < 255
    return False


def encode(image, image_format):
    out = io.BytesIO()
    icc = image.info.get('icc_profile')
    if image_format == 'JPEG':
        image.convert('RGB').save(out, 'JPEG', quality=JPEG_QUALITY, optimize=True, progressive=True,
                                  icc_profile=icc)
    else:
        image.save(out, 'PNG', optimize=True, icc_profile=icc)
    return out.getvalue()


def smallest_version(image, path, keep_png):
    """The smallest of the formats this image may have, and the path that goes with it."""
    if path.suffix.lower() in JPEG_EXT: formats = ['JPEG']
    elif keep_png or has_transparency(image): formats = ['PNG']
    else: formats = ['JPEG', 'PNG']
    data, image_format = min(((encode(image, f), f) for f in formats), key=lambda version: len(version[0]))
    suffix = '.jpg' if image_format == 'JPEG' else '.png'
    same_format = path.suffix.lower() in (JPEG_EXT if image_format == 'JPEG' else {'.png'})
    return data, path if same_format else path.with_suffix(suffix)


def resize(path, max_side, keep_png, dry_run, min_saving=0):
    """Scale down and re-save one image; returns its path after saving, or None if it was left alone.

    With min_saving (bytes), an image is only re-saved when that makes it at least this much smaller.
    """
    image = open_image(path)
    old_size, old_bytes = image.size, path.stat().st_size
    scale = max_side / max(image.size)
    if scale < 1:
        image = image.resize((round(image.width * scale), round(image.height * scale)), Image.LANCZOS)
    data, target = smallest_version(image, path, keep_png)
    saving = old_bytes - len(data)
    if min_saving and saving < min_saving:
        return None
    if scale >= 1 and saving < old_bytes * MIN_SAVING:
        if old_bytes > TARGET_BYTES:
            hint = 'it has transparency, so it stays PNG' if has_transparency(image) else 'consider cropping it'
            print(f'LARGE    {name(path)} ({kb(old_bytes)}): {hint}')
        return None
    if target != path and target.exists():
        print(f'SKIPPED  {name(path)}: {name(target)} already exists'); return None
    print(f'{"WOULD SAVE" if dry_run else "SAVE"}  {name(path)} {old_size[0]}×{old_size[1]} {kb(old_bytes)}'
          f' -> {name(target)} {image.width}×{image.height} {kb(len(data))}'
          + (' (still large)' if len(data) > TARGET_BYTES else ''))
    if not dry_run:
        target.write_bytes(data)
        if target != path: path.unlink()
    return target


def update_paths(renames, dry_run):
    """Point /assets/... paths in the content at the renamed files."""
    new_by_old = {'/assets/' + rel(old): '/assets/' + rel(new) for old, new in renames}
    for f in content_files():
        text = f.read_text()
        new = REF_RE.sub(lambda m: new_by_old.get(unquote(m.group(0)), m.group(0)), text)
        if new != text:
            print(f'{"WOULD UPDATE" if dry_run else "UPDATE"}  {f.relative_to(ROOT)}')
            if not dry_run: f.write_text(new)


def name(path):
    return 'assets/' + rel(path)


def kb(n):
    return f'{n / 1024 / 1024:.1f} MB' if n >= 1024 * 1024 else f'{n // 1024} KB'


if __name__ == '__main__':
    args = sys.argv[1:]
    dry_run, keep_png = '--dry-run' in args, '--keep-png' in args
    max_side = MAX_SIDE
    if '--max' in args:
        i = args.index('--max'); max_side = int(args[i + 1]); del args[i:i + 2]
    paths = [Path(a).resolve() for a in args if not a.startswith('--')]
    if any(not p.is_relative_to(ASSETS / 'images') for p in paths):
        sys.exit('Give images under assets/images/')
    files = [p for p in (paths or media_files()) if p.suffix.lower() in IMAGE_EXT]
    renames = [(p, new) for p in files if (new := resize(p, max_side, keep_png, dry_run)) and new != p]
    if renames: update_paths(renames, dry_run)
    print(f'{len(files)} images checked' + (' (dry run)' if dry_run else ''))
