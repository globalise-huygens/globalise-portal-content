"""Make the images that are already on the object store web-sized, under new names.

Published object store URLs are persistent and browsers cache them for a year, so a published
image is never overwritten. Instead, for every image URL in the pages and in
assets/images/image-metadata.yml, this script:
  1. downloads the image into the folder of the page that uses it,
     e.g. assets/images/about/archive/blog/<slug>/, with -web added to its name;
  2. resizes it with scripts/resize_images.py (at most 1600 px, the smaller of JPEG and PNG);
  3. if that makes it at least 100 KB smaller, points the content at the local file, e.g.
     /assets/images/about/archive/blog/<slug>/<name>-web.jpg; otherwise it removes the download
     and the content keeps the old URL.
Then upload the new files and point the content at their URLs, as for any new image:

  python3 scripts/resize_published_images.py --dry-run   # what would change, changes nothing
  python3 scripts/resize_published_images.py
  python3 scripts/media_sync.py upload
  python3 scripts/media_sync.py rewrite
  then delete the local -web files; media files are never committed (see CONTRIBUTING.md)

The old files stay on the object store, so links to them keep working.

Options:
  --dry-run          download and resize in memory only; nothing is saved or changed
  --keep-png NAME,NAME
                     keep these files (object store filenames) as PNG, scaled down; otherwise a
                     PNG becomes a JPEG when that is smaller, which blurs small text in
                     screenshots, charts and logos
  --skip NAME,NAME   leave these files (object store filenames) as they are, e.g. screenshots
  --max PIXELS       longest side, default 1600
  --min-saving KB    replace an image only when that saves at least this much, default 100: every
                     replacement is a new URL, and small savings are not worth that

Requires Pillow (pip install Pillow). Downloading needs no credentials; uploading does.
"""
import re, sys, urllib.request
from pathlib import Path
from urllib.parse import unquote

from media_sync import ASSETS, ROOT, content_files, load_env, setting
from resize_images import IMAGE_EXT, MAX_SIDE, kb, name, resize

DEFAULT_BASE_URL = 'https://id.globalise.nl/hdl:20.500.14722/static/media/'


def published_images(base_url):
    """{object store filename: (URLs as written in the content, files that use it)}"""
    url_re = re.compile(re.escape(base_url) + r'[^\s)"\'<>\]]+')
    images = {}
    for f in content_files():
        for url in url_re.findall(f.read_text()):
            filename = unquote(url[len(base_url):])
            if Path(filename).suffix.lower() in IMAGE_EXT:
                urls, files = images.setdefault(filename, (set(), []))
                urls.add(url)
                if f not in files: files.append(f)
    return images


def folder_for(files):
    """The folder of the first page that uses the image, as for new images."""
    pages = ROOT / 'pages'
    for f in files:
        if f.is_relative_to(pages): return ASSETS / 'images' / f.relative_to(pages).with_suffix('')
    return ASSETS / 'images' / 'image-metadata'


def download(url, path):
    with urllib.request.urlopen(url) as response: path.write_bytes(response.read())


def remove_empty_folders(folder):
    while folder != ASSETS / 'images' and folder.is_dir() and not any(folder.iterdir()):
        folder.rmdir(); folder = folder.parent


def replace_urls(urls, local_path, dry_run):
    local = '/assets/' + local_path.relative_to(ASSETS).as_posix()
    for f in content_files():
        text = f.read_text(); new = text
        for url in urls: new = new.replace(url, local)
        if new != text:
            print(f'    {"would point" if dry_run else "pointed"} {f.relative_to(ROOT)} at {local}')
            if not dry_run: f.write_text(new)


if __name__ == '__main__':
    load_env()
    args = sys.argv[1:]
    dry_run = '--dry-run' in args
    keep_png = set(args[args.index('--keep-png') + 1].split(',')) if '--keep-png' in args else set()
    skip = set(args[args.index('--skip') + 1].split(',')) if '--skip' in args else set()
    max_side = int(args[args.index('--max') + 1]) if '--max' in args else MAX_SIDE
    min_saving = int(args[args.index('--min-saving') + 1]) * 1024 if '--min-saving' in args else 100 * 1024
    base_url = setting('PUBLIC_BASE_URL', required=False, default=DEFAULT_BASE_URL).rstrip('/') + '/'

    images = published_images(base_url)
    counts = {'resized': 0, 'already fine': 0, 'skipped': 0}
    for filename, (urls, files) in sorted(images.items()):
        if filename in skip: counts['skipped'] += 1; continue
        folder = folder_for(files)
        download_path = folder / f'{Path(filename).stem}-web{Path(filename).suffix}'
        if download_path.exists() or download_path.with_suffix('.jpg').exists():
            print(f'SKIPPED  {name(download_path)} already exists'); counts['skipped'] += 1; continue
        folder.mkdir(parents=True, exist_ok=True)
        download(sorted(urls)[0], download_path)
        result = resize(download_path, max_side, filename in keep_png, dry_run, min_saving)
        if result is None or dry_run:
            download_path.unlink()
            remove_empty_folders(folder)
        if result is None:
            counts['already fine'] += 1
        else:
            counts['resized'] += 1
            replace_urls(urls, result, dry_run)
    print(', '.join(f'{v} {k}' for k, v in counts.items()) + f' of {len(images)} images'
          + (' (dry run)' if dry_run else ''))
