"""Import research guides from Google Docs (text) and Google Drive (images) into this repository.

Each guide is listed in scripts/guides.yml (not committed: it holds the Google Doc and folder IDs;
copy scripts/guides.example.yml to start). The script can be rerun as often as needed: every run
replaces the body of the page with the current text of the Google Doc.

For each guide it
  1. downloads the Google Doc as .docx and the files in the guide's Drive image folder (with rclone);
  2. converts the Doc to Markdown with pandoc, and tidies it up for this repository: the Doc's title
     becomes the page title, headings start at ##, Google Docs markup (underlines, bookmarks, empty
     paragraphs) is removed and GLOBALISE is written as Globalise;
  3. replaces each image marker in the text, e.g. [INSERT FIG. 1 : fort-frederik-hendrik], by the image
     and its caption, with the alt text, caption and provenance taken from the image table in the Doc
     (or from an image metadata sheet in the image folder, for Docs that do not use the template);
  4. makes the images web-sized by the rules of resize_images.py (max. 1600 px, JPEG at quality 80, or
     PNG where that is smaller or the guide's keep_png asks for it; files over 400 KB are reported),
     names them <template>-<slug>-<name>.jpg (or .png), uploads new and changed
     images to the object store (settings in .env, as for media_sync.py) and links them in the page by
     their public URL; a changed image replaces the previous version under the same URL;
  5. writes the provenance of each image from the metadata sheet to assets/images/image-metadata.yml
     (the entries of a guide are marked with a comment `# research guide: <template>-<slug>`; other entries are
     left alone);
  6. writes pages/explore/research-guides/<template>-<slug>.md (e.g. theme-mauritius.md; a page that is
     already in the repository, found by its slug <template>-<slug>, keeps its filename), with the author's bio at the end. In the front
     matter, the fields contributors fill in (title, subtitle, summary, authors, hero) come from
     the metadata table in the Doc; the type comes from the guide's template in guides.yml (a
     different type in the Doc is reported); the editorial fields (slug, status, datePublished,
     featured, related) are kept as they are in the repository, except that a theme and a collection
     with the same slug are added to each other's related;
  7. reports what needs an editor's attention: markers that match no image, missing alt text,
     credit or licence, unresolved suggestions and comments in the Doc, references that are not yet
     citation keys, the first mention of VOC, OBP and Nationaal Archief (see STYLEGUIDE.md), bare URLs and "click here" links.

The Doc is a copy of the Globalise Theme/Collection Page Template: the text of the guide, a table with
the page metadata, the author's bio, a table of example images and the table of the contributor's
images (No., source, alt, caption, credit, archival_reference, rights_note). The rows of the image
table are paired with the files in the Drive folder by number first (row No. 3 = the file whose name
starts with 3, e.g. 3_NL-HaNA_1.04.02_10882_0213-groot.jpg or 3.jpg; reported when the file's
identifiers point to another row), and otherwise by the identifiers they share (inventory, scan and
manuscript numbers in the source and archival reference, e.g. 10882_0213); the pairs are printed so
they can be checked, and can be fixed in guides.yml with image_rows. The licence is read from
rights_note (CC0, CC BY 4.0, ...). The hero image is the row whose source is the hero's src in the
metadata table.

The Google Doc is the source of the text until the guide is final. Do not edit the body of an imported
page in the repository: the next import replaces it. Ask the contributor to change the Doc, or set
`frozen: true` for the guide in guides.yml first; frozen guides are skipped. Editorial changes for
consistency with STYLEGUIDE.md (first mentions of VOC, OBP and Nationaal Archief, "the Company") go in
scripts/guide-edits.yml: replacements of text that the import applies after converting the Doc, and
reports when they are already in the Doc or no longer apply.

The import also tidies up headings: empty paragraphs in a heading style are left out, a paragraph in a
heading style (long, or more than one sentence) is imported as text, and a colon at the end of the
title (continued by the subtitle) is left out.

Images are uploaded with Cache-Control "public, max-age=300", because they may still be replaced
(set GUIDES_CACHE_CONTROL in .env to change this). Images that are no longer used stay on the object
store. With --no-upload the images are saved in assets/images/explore/research-guides/<template>-<slug>/ instead
and linked by that path (e.g. without object store credentials); a later run without --no-upload
uploads them and removes the local copies.

Image marker: the template's figure marker, [FIG 3 PLACEHOLDER], places the image whose filename starts
with that number (3_x.jpg, 3.jpg); a "Fig. N." at the start of its caption gets the marker's number. In a
collection, the images without a marker follow the text, in the order of the image table. The hero in the
metadata table may be given by its source, its row in the image table ("No. 2") or its filename.
Headings and paragraphs wholly in curly brackets (the template's placeholders) lose the brackets. Otherwise a paragraph consisting of only a marker in square, curly or angle brackets, optionally
starting with image/figure/afbeelding and a colon, containing the image's filename in the Drive
folder (the extension may be left out), optionally followed by | and a caption:
  [image: fort-frederik-hendrik.jpg]   {fort-frederik-hendrik}   <<Image: map.png | Map of Mauritius>>
A paragraph containing nothing but a filename from the folder also counts. A guide can define its own
pattern in guides.yml (`marker`, a regular expression with a named group `file` and optionally `caption`).

Image metadata sheet (only for Docs without the template's image table): a Google Sheet in the image folder (the first one found, or the one named in
`metadata_sheet`), whose first tab has a header row with the columns of
templates/image-metadata-sheet.csv. One row per image; `file` is the filename in the Drive folder.

Requirements:
  - pandoc 3 (brew install pandoc), and pip install pillow pyyaml boto3
  - the object store settings in .env (see scripts/media_sync.py)
  - rclone with a read-only Google Drive remote, set up once with:
      rclone config create gdrive drive scope=drive.readonly
    (opens the browser to sign in with the Google account that can open the Docs).
    Another remote name can be set with GDRIVE_REMOTE in .env or the environment.

Usage:
  python3 scripts/import_guides.py                 import all guides in guides.yml that are not frozen
  python3 scripts/import_guides.py mauritius       import the guides with this slug (theme and collection)
  python3 scripts/import_guides.py theme-mauritius import one guide (by template and slug)
Options:
  --offline              do not download; use the copies from the previous run (in .cache/guides/)
  --dry-run              show what would change, write and upload nothing
  --no-upload            save the images in the repository instead of uploading them
  --force                also import frozen guides
  --accept-suggestions   include unresolved suggestions in the Doc (default: leave them out)
  --max-size N           maximum width/height of images in px (default 1600)
"""
import csv, datetime, difflib, hashlib, io, json, mimetypes, os, re, shutil, subprocess, sys, unicodedata
from pathlib import Path
from urllib.parse import parse_qs, urlparse

try:
    import yaml
    from PIL import Image, ImageOps
    Image.MAX_IMAGE_PIXELS = 400_000_000   # high-resolution scans from archives
except ImportError:
    sys.exit(f'Missing Python packages for {sys.executable}; install them with:\n'
             f'  {sys.executable} -m pip install pillow pyyaml boto3')

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / 'scripts' / 'guides.yml'
EDITS = ROOT / 'scripts' / 'guide-edits.yml'
CACHE = ROOT / '.cache' / 'guides'
PAGES = ROOT / 'pages' / 'explore' / 'research-guides'
IMAGES = ROOT / 'assets' / 'images' / 'explore' / 'research-guides'
IMAGE_METADATA = ROOT / 'assets' / 'images' / 'image-metadata.yml'
TEMPLATES = {'theme': ROOT / 'templates' / 'theme.md', 'collection': ROOT / 'templates' / 'collection.md'}
RASTER = {'.jpg', '.jpeg', '.png', '.webp', '.tif', '.tiff', '.bmp', '.gif'}
AS_IS = {'.svg'}
METADATA_FIELDS = ['title', 'credit', 'source', 'licence', 'creator', 'date', 'archival_reference',
                   'collection', 'rights_note', 'notes']
DEFAULT_MARKER = (r'^\s*(?:\[+|\{+|<<|<)\s*(?:(?:insert|add|image|img|figure|fig|afbeelding|foto|picture)\.?\s*)*'
                  r'(?:\d+[a-z]?\s*[:.]\s*|:\s*)?(?P<file>[^|\]}>]+?)\s*(?:\|\s*(?P<caption>[^\]}>]*?)\s*)?(?:\]+|\}+|>>|>)\s*$')
# The template's figure marker, [FIG 1 PLACEHOLDER]: the image whose filename starts with the number (1_x.jpg, 1.jpg)
FIG_MARKER = re.compile(r'^\s*\[\s*fig(?:ure)?\.?\s*(?P<file>\d+[a-z]?)\s+placeholder\s*\]\s*$', re.I)


class Report:
    def __init__(self, slug): self.slug, self.items = slug, []
    def warn(self, msg): self.items.append(msg)
    def show(self):
        print(f'\n[{self.slug}] ' + ('nothing to check' if not self.items else f'{len(self.items)} points to check:'))
        for m in self.items: print('  - ' + m)


# ---------------------------------------------------------------- settings and download

def load_env():
    env = ROOT / '.env'
    if env.exists():
        for line in env.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                k, v = line.split('=', 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def find_tool(name, candidates):
    for c in candidates + [shutil.which(name)]:
        if not c or not Path(c).is_file(): continue
        try: subprocess.run([c, '--version'], capture_output=True, check=True)
        except (OSError, subprocess.CalledProcessError): continue  # e.g. a binary for another CPU
        return c
    sys.exit(f'{name} not found or not working; install it (brew install {name})')


def google_id(value, kind):
    """Accept a bare ID or a Google Docs/Drive URL."""
    if not value: return None
    m = re.search(r'/(?:d|folders)/([\w-]{10,})', value) or re.search(r'[?&]id=([\w-]{10,})', value)
    if m: return m.group(1)
    if re.fullmatch(r'[\w-]{10,}', value): return value
    sys.exit(f'Cannot read a Google {kind} ID from {value!r}')


def download(guide, rclone):
    remote = os.environ.get('GDRIVE_REMOTE', 'gdrive').rstrip(':') + ':'
    base = CACHE / guide['slug']
    doc_dir, img_dir = base / 'doc', base / 'drive'
    for d in (doc_dir, img_dir):
        shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    run = lambda args: subprocess.run([rclone, *args], check=True)
    print(f'[{guide["slug"]}] downloading the Doc', flush=True)
    run(['backend', 'copyid', remote, google_id(guide['doc'], 'Doc'), str(doc_dir) + '/',
         '--drive-export-formats', 'docx'])
    if guide.get('images'):
        print(f'[{guide["slug"]}] downloading the image folder', flush=True)
        # Google Sheets are exported as CSV (first tab); other Google files cannot be and are skipped
        run(['copy', remote, str(img_dir), '--drive-root-folder-id', google_id(guide['images'], 'Drive folder'),
             '--max-depth', '1', '--drive-export-formats', 'csv'])


def cached_files(slug):
    base = CACHE / slug
    docs = sorted((base / 'doc').glob('*.docx'))
    if not docs: sys.exit(f'[{slug}] no downloaded Doc in {base / "doc"}; run without --offline')
    drive = sorted(p for p in (base / 'drive').glob('*') if p.is_file()) if (base / 'drive').is_dir() else []
    return docs[0], drive


# ---------------------------------------------------------------- pandoc AST helpers

def stringify(x):
    if isinstance(x, list): return ''.join(stringify(i) for i in x)
    if not isinstance(x, dict): return ''
    t, c = x.get('t'), x.get('c')
    if t == 'Str': return c
    if t in ('Space', 'SoftBreak', 'LineBreak'): return ' '
    if t in ('Code', 'Math', 'RawInline'): return c[1]
    if t in ('Span', 'Link', 'Image', 'Quoted', 'Cite'): return stringify(c[1])
    if t == 'Note': return ''
    if t in ('Para', 'Plain'): return stringify(c)
    if t == 'Header': return stringify(c[2])
    if isinstance(c, list): return stringify(c)
    return ''


def inlines_from_text(text):
    out = []
    for i, word in enumerate(re.split(r'(\s+)', text)):
        if not word: continue
        out.append({'t': 'Space'} if word.isspace() else {'t': 'Str', 'c': word})
    return out


def walk(x, fn):
    """Apply fn bottom-up to every element; fn returns a replacement element, a list (spliced into
    the parent list) or None (keep)."""
    if isinstance(x, list):
        out = []
        for item in x:
            item = walk(item, fn)
            r = fn(item) if isinstance(item, dict) and 't' in item else None
            if r is None: out.append(item)
            elif isinstance(r, list): out.extend(r)
            else: out.append(r)
        return out
    if isinstance(x, dict):
        return {k: walk(v, fn) for k, v in x.items()}
    return x


def clean_markup(blocks, report):
    """Remove what Google Docs adds and the portal does not use."""
    fixes = {'GLOBALISE': 0}

    def fn(el):
        t, c = el['t'], el.get('c')
        if t in ('Span', 'Div'): return c[1]                     # bookmarks, styles: keep the content
        if t == 'Underline': return c                             # underlined links and text
        if t == 'Str':
            s = c.replace(' ', ' ')
            n = len(re.findall(r'\bGLOBALISE\b', s)); fixes['GLOBALISE'] += n
            s = re.sub(r'\bGLOBALISE\b', 'Globalise', s)
            if s != c: return inlines_from_text(s) if ' ' in s else {'t': 'Str', 'c': s}
        if t == 'Link':
            url = c[2][0]
            u = urlparse(url)
            if u.netloc.endswith('google.com') and u.path == '/url' and 'q' in parse_qs(u.query):
                c[2][0] = parse_qs(u.query)['q'][0]               # Google redirect links
            if u.netloc.endswith('safelinks.protection.outlook.com') and 'url' in parse_qs(u.query):
                c[2][0] = parse_qs(u.query)['url'][0]             # Outlook "safe links"
            if '#heading=' in url or url.startswith('#'):
                report.warn(f'internal link to a heading in the Doc ("{stringify(c[1])}"): link to the heading on the page instead')
        if t == 'Header':                                         # no bold/italic around whole headings
            inl = c[2]
            while len(inl) == 1 and inl[0]['t'] in ('Strong', 'Emph'): inl = inl[0]['c']
            c[2] = inl
            text = stringify(inl).strip()
            if not text: return []                                # empty paragraphs in a heading style
            if len(text) > 150 or (text.endswith('.') and re.search(r'\.\s+[A-Z]', text)):   # a paragraph in a heading style
                report.warn(f'paragraph in a heading style in the Doc, imported as text: "{text[:60]}..." '
                            f'(ask the contributor to use the Normal text style)')
                return {'t': 'Para', 'c': inl}
        if t in ('Para', 'Plain'):                                # drop trailing line breaks and empty paragraphs
            while c and c[-1]['t'] in ('LineBreak', 'SoftBreak', 'Space'): c.pop()
            if not stringify(c).strip() and not any(i['t'] in ('Image', 'Note') for i in c): return []
        return None

    blocks = walk(blocks, fn)
    # A short paragraph in bold only (e.g. "Related literature") is a heading
    levels = [b['c'][0] for b in blocks if b['t'] == 'Header']
    for i, b in enumerate(blocks):
        if b['t'] == 'Para' and len(b['c']) == 1 and b['c'][0]['t'] == 'Strong':
            text = stringify(b).strip()
            if 0 < len(text) <= 80 and not text.endswith(('.', ':')):
                blocks[i] = {'t': 'Header', 'c': [max(levels) if levels else 2, ['', [], []], b['c'][0]['c']]}
    if fixes['GLOBALISE']: report.warn(f'GLOBALISE written as Globalise ({fixes["GLOBALISE"]}×); ask the contributor to change the Doc as well')
    return blocks


def take_title(doc, report):
    """Title and subtitle: from the Doc's Title/Subtitle paragraphs, or from a single leading level-1 heading."""
    meta, blocks = doc['meta'], doc['blocks']
    title = stringify(meta['title']['c']).strip() if 'title' in meta else ''
    subtitle = stringify(meta['subtitle']['c']).strip() if 'subtitle' in meta else ''
    h1 = [i for i, b in enumerate(blocks) if b['t'] == 'Header' and b['c'][0] == 1]
    if not title and h1 == [0]:
        title = stringify(blocks[0]).strip(); blocks = blocks[1:]
    if not title: report.warn('no title found in the Doc (use the Title style, or one Heading 1 at the top)')
    return title, subtitle, blocks


def unwrap_braces(blocks):
    """Headings and paragraphs wholly in curly brackets (the template's placeholders, filled in): without them."""
    def strs(x):
        if isinstance(x, dict):
            if x.get('t') == 'Str': yield x
            else: yield from strs(x.get('c'))
        elif isinstance(x, list):
            for i in x: yield from strs(i)
    for b in blocks:
        if b['t'] not in ('Header', 'Para', 'Plain'): continue
        text = stringify(b).strip()
        if not (text.startswith('{') and text.endswith('}')) or '{' in text[1:-1] or '}' in text[1:-1]: continue
        found = list(strs(b['c'][2] if b['t'] == 'Header' else b['c']))
        if not found or not found[0]['c'].startswith('{') or not found[-1]['c'].endswith('}'): continue
        found[0]['c'] = found[0]['c'][1:]
        found[-1]['c'] = found[-1]['c'][:-1]
    return blocks


def fix_headings(blocks):
    """Headings start at ## (the page title is #) and do not skip levels."""
    levels = [b['c'][0] for b in blocks if b['t'] == 'Header']
    if not levels: return blocks
    shift = 2 - min(levels)
    prev = 1
    for b in blocks:
        if b['t'] != 'Header': continue
        lvl = min(b['c'][0] + shift, prev + 1, 6)
        b['c'][0] = prev = lvl
    return blocks


# ---------------------------------------------------------------- the Globalise Doc template
# Contributors fill in a copy of the Theme/Collection Page Template: the text of the guide, then a table
# with the page metadata (title, subtitle, summary, type, authors, hero, ...), the author's bio, a table
# of example images and the table with their own images (No., source, alt, caption, credit,
# archival_reference, rights_note).

def cell_text(blocks):
    return re.sub(r'\s+', ' ', ' '.join(stringify(b) for b in blocks)).strip()


def table_rows(tbl):
    """Rows of a pandoc table as lists of cells (each a list of blocks)."""
    c = tbl['c']
    rows = list(c[3][1])
    for body in c[4]: rows += body[2] + body[3]
    rows += c[5][1]
    return [[cell[4] for cell in row[1]] for row in rows]


def key_of(text):
    m = re.match(r'[a-z_]+', text.strip().lower())
    return m.group(0) if m else ''


def is_metadata_table(b):
    return b['t'] == 'Table' and {'title', 'summary'} <= {key_of(cell_text(r[0])) for r in table_rows(b) if r}


def is_image_table(b):
    if b['t'] != 'Table': return False
    rows = table_rows(b)
    return bool(rows) and {'alt', 'caption'} <= {key_of(cell_text(c)) for c in rows[0]}


BLANK = re.compile(r'^(leave (this|it) blank|n/?a|-|–)?$', re.I)
# The sources of the template's example images: a table after "these ... are examples" that still holds
# one of them is the template's; otherwise the contributor filled in the examples table
TEMPLATE_EXAMPLES = re.compile(r'inventory:4000/0650|4\.VELH_112\b|rijksmuseum\.nl/200229767', re.I)


def parse_template(blocks, report, authors=()):
    """Split a Doc made from the template into its parts; None if the Doc does not use the template."""
    i = next((i for i, b in enumerate(blocks) if is_metadata_table(b)), None)
    if i is None: return None
    fields, hero = {}, {}
    for row in table_rows(blocks[i]):
        if len(row) < 2: continue
        k = key_of(cell_text(row[0]))
        nested = [b for b in row[1] if b['t'] == 'Table']
        if k == 'hero' and nested:
            r = table_rows(nested[0])
            if len(r) >= 2: hero = {key_of(cell_text(a)): cell_text(v) for a, v in zip(r[0], r[1])}
        elif k:
            v = cell_text(row[1])
            if not BLANK.match(v): fields[k] = v
    hero = {k: v for k, v in hero.items() if not BLANK.match(v)}

    # The guide's text: before the metadata table, without the template's instructions and the title
    body = blocks[:i]
    if body and body[0]['t'] == 'Header' and re.search(r'template', stringify(body[0]), re.I):
        j = 1   # the template's instructions; the text of the guide may start before its first heading
        while j < len(body) and body[j]['t'] != 'Header' and \
                re.match(r'\s*the (collection )?template includes', stringify(body[j]), re.I): j += 1
        body = body[j:]
    if body and body[0]['t'] in ('Para', 'Plain') and fields.get('title') and \
            stringify(body[0]).strip().lower().startswith(fields['title'].lower()) and len(stringify(body[0])) < 200:
        notes = [i for i in body[0]['c'] if i['t'] == 'Note']
        if notes: report.warn(f'the title has a footnote, which has no place on the page: "{cell_text(notes[0]["c"])[:120]}"')
        body = body[1:]   # the title (with the subtitle) as a paragraph, as in the metadata table
    if body and not any(b['t'] == 'Header' for b in body):
        # No heading styles: paragraphs wholly in bold are the headings
        def bold_only(b):
            c = [i for i in b['c'] if i['t'] not in ('Note', 'Space', 'SoftBreak')]
            return b['t'] in ('Para', 'Plain') and c and all(i['t'] == 'Strong' for i in c) and len(stringify(b)) < 200
        promoted = [{'t': 'Header', 'c': [2, ['', [], []], [x for i in b['c'] for x in (i['c'] if i['t'] == 'Strong' else [i])]]}
                    if bold_only(b) else b for b in body]
        if promoted != body: report.warn('the Doc uses bold text instead of heading styles: bold paragraphs are imported as headings')
        body = promoted
    if body and body[0]['t'] == 'Header' and body[0]['c'][0] == 1:
        h = stringify(body[0]).strip()
        if h.startswith('{') and h.endswith('}'): h = h[1:-1].strip()   # a template placeholder, filled in
        if not fields.get('title'): fields['title'] = h
        elif h.lower() != fields['title'].lower():
            report.warn(f'first heading "{h}" differs from the title in the metadata table ("{fields["title"]}")')
        body = body[1:]
    # The author's name under the title (the collection template): it is in the front matter, as for themes
    names = [a.strip() for a in re.split(r',|;|\band\b|&', fields.get('authors', ''))] if fields.get('authors') else list(authors)
    norm = lambda t: re.sub(r'[^a-z]', '', t.lower())
    if body and body[0]['t'] in ('Header', 'Para', 'Plain'):
        line = norm(stringify(body[0]))
        if line and line in {norm(a) for a in names} | {norm(' '.join(names))}: body = body[1:]

    # After it: the author's bio, then the image tables (the one after "these ... are examples" is skipped)
    bio, rows, prev = [], [], None
    instructions = re.compile(r'^(author.?s bio|please provide|these .*examples|fill in)', re.I)
    for b in blocks[i + 1:]:
        if is_image_table(b):
            after_examples = prev and re.search(r'example', stringify(prev), re.I)
            if after_examples and not TEMPLATE_EXAMPLES.search(stringify(b)):
                report.warn('the image details are in the table of examples; read from there')
            if not after_examples or not TEMPLATE_EXAMPLES.search(stringify(b)):
                t = table_rows(b)
                keys = [key_of(cell_text(c)) for c in t[0]]
                for r in t[1:]:
                    row = {k: cell_text(c) for k, c in zip(keys, r) if k}
                    if any(v for k, v in row.items() if k != 'no'): rows.append(row)
        elif b['t'] in ('Para', 'Plain') and instructions.match(stringify(b).strip()):
            pass
        elif not rows and b['t'] != 'Table':
            bio.append(b)
        prev = b
    for r in rows:
        r['no'] = r.get('no', '').rstrip('.')
        rights = r.get('rights_note', '')
        m = re.search(r'\bCC[ -]?(?:0|BY(?:[ -](?:SA|NC|ND))*(?: ?\d\.\d)?)\b|public domain', rights, re.I)
        if m:
            lic = re.sub(r'^CC[ -]?', 'CC ', m.group(0).upper().replace('-', ' ')).replace('CC 0', 'CC0')
            r['licence'] = 'Public Domain' if lic.startswith('PUBLIC') else lic
            if re.fullmatch(r'\s*CC[ -]?0\.?\s*', rights, re.I): r['rights_note'] = ''
        r.setdefault('title', r.get('caption', ''))
    return {'fields': fields, 'hero': hero, 'rows': rows, 'bio': bio, 'body': body}


def match_rows(rows, images, guide, hero_source, report):
    """Pair image table rows with Drive files: first by figure number (row No. 3 = the file whose name
    starts with 3, e.g. 3_x.jpg or 3.jpg), then by the identifiers they share (inventory and scan
    numbers, manuscript and catalogue IDs). guides.yml can fix pairs with image_rows: {filename: No.}."""
    norm = lambda t: re.sub(r'[^a-z0-9]', '', t.lower())
    def tokens(row):
        text = row.get('source', '') + ' ' + row.get('archival_reference', '')
        return {t.lower() for t in re.findall(r'[A-Za-z0-9]+', text) if len(t) >= 3 and any(ch.isdigit() for ch in t)}
    score = lambda r, f: sum(len(t) for t in tokens(rows[r]) if t in norm(f.stem))
    number = lambda text: (re.match(r'\s*(?:fig(?:ure)?\.?\s*)?(\d+)(?![0-9a-z])', text or '', re.I) or [None, None])[1]
    pairs, free_rows, free_files = {}, list(range(len(rows))), list(images)
    for fname, no in (guide.get('image_rows') or {}).items():
        f = resolve(str(fname), images)
        r = next((k for k in free_rows if rows[k].get('no') == str(no).rstrip('.')), None)
        if f is None or r is None: report.warn(f'image_rows in guides.yml: {fname} or row {no} not found'); continue
        pairs[f] = rows[r]; free_rows.remove(r); free_files.remove(f)
    for r in list(free_rows):
        n = number(rows[r].get('no'))
        hits = [f for f in free_files if number(f.stem) == n] if n else []
        if len(hits) != 1: continue
        f = hits[0]
        best = max(range(len(rows)), key=lambda k: score(k, f))
        if best != r and score(best, f) > score(r, f):
            report.warn(f'{f.name} is paired with image table row {rows[r].get("no")} by its number, but its identifiers '
                        f'match row {rows[best].get("no")} ("{rows[best].get("caption", "")[:50]}"): check the image table '
                        f'(or fix the pair with image_rows in guides.yml)')
        pairs[f] = rows[r]; free_rows.remove(r); free_files.remove(f)
    scored = sorted(((score(r, f), r, f.name, f) for r in free_rows for f in free_files), reverse=True)
    for points, r, _, f in scored:
        if points and r in free_rows and f in free_files:
            pairs[f] = rows[r]; free_rows.remove(r); free_files.remove(f)
    for f, row in pairs.items():
        print(f'[{guide["slug"]}] image {f.name}  =  table row {row.get("no", "?")}: {row.get("caption", "")[:70]}')
    for r in free_rows: report.warn(f'image table row {rows[r].get("no", "?")} ("{rows[r].get("caption", "")[:50]}") matches no file in the image folder (see image_rows in guides.yml)')
    hero = None
    if hero_source:
        hero = next((f for f, row in pairs.items() if norm(row.get('source', '')) == norm(hero_source)), None)
        if hero is None:   # a row of the image table ("2", "No. 2", "[No.2] ...") or a filename
            n = re.match(r'\s*\[?\s*(?:no\.?\s*|fig(?:ure)?\.?\s*)?(\d+)\b', hero_source, re.I)
            if n: hero = next((f for f, row in pairs.items() if number(row.get('no')) == n.group(1)), None)
        if hero is None: hero = resolve(re.sub(r'^\s*\[[^\]]*\]\s*', '', hero_source), images)
    if hero is None:   # otherwise the image called hero (its filename, or its row in the image table), or the only image
        named = [f for f in images if f.stem.strip().lower() == 'hero'] or \
                [f for f, row in pairs.items() if re.search(r'\bhero\b', f'{row.get("no", "")} {row.get("caption", "")}', re.I)]
        if len(named) == 1: hero, why = named[0], 'the image called hero'
        elif len(images) == 1: hero, why = images[0], 'the only image in the folder'
        if hero is not None:
            print(f'[{guide["slug"]}] hero image: {hero.name} ({why})')
            if hero_source: report.warn(f'hero image: no file matches the hero source in the metadata table; {hero.name} is used, {why}')
    if hero is None and hero_source: report.warn('hero image: no file in the image folder matches the hero source in the metadata table')
    return {f.name.lower(): row for f, row in pairs.items()}, hero


# ---------------------------------------------------------------- images

def safe_name(text):
    text = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-') or 'image'


def output_name(slug, source_name):
    stem = safe_name(Path(source_name).stem)
    if len(stem) > 60: stem = stem[:60].rsplit('-', 1)[0]
    if not stem.startswith(slug + '-') and stem != slug: stem = f'{slug}-{stem}'
    return stem


def convert_image(src, dest_stem, max_size, report, keep_png=False):
    """Return (bytes, extension) of the image as it should be stored, web-sized by the rules of
    resize_images.py: JPEG at its quality, or PNG where that is smaller, for transparency, or (keep_png)
    for a screenshot whose small text would get blurry edges as JPEG."""
    import resize_images as rs
    ext = src.suffix.lower()
    if ext in AS_IS: return src.read_bytes(), ext
    if ext not in RASTER:
        report.warn(f'{src.name}: file type {ext} not supported; convert it to JPEG'); return None, None
    with Image.open(src) as im:
        if im.format == 'JPEG': im.draft('RGB', (max_size, max_size))
        im = ImageOps.exif_transpose(im)
        im.thumbnail((max_size, max_size), Image.LANCZOS)
        data, path = rs.smallest_version(im, src, keep_png)
    ext = '.jpg' if path.suffix.lower() in rs.JPEG_EXT else '.png'
    if ext == '.png' and rs.has_transparency(im): report.warn(f'{src.name}: has transparency, kept as PNG')
    if len(data) > rs.TARGET_BYTES:
        report.warn(f'{src.name}: {len(data) // 1024} KB after resizing (aim for under {rs.TARGET_BYTES // 1024} KB): '
                    f'crop it, or lower the size with --max-size')
    return data, ext


def read_sheet(drive_files, guide, report):
    """Rows of the image metadata sheet, keyed by lowercase filename (and stem)."""
    csvs = [p for p in drive_files if p.suffix.lower() == '.csv']
    if guide.get('metadata_sheet'):
        csvs = [p for p in csvs if p.stem == Path(guide['metadata_sheet']).stem]
    if not csvs:
        if any(p.suffix.lower() in RASTER | AS_IS for p in drive_files):
            report.warn('no image metadata sheet in the image folder (see templates/image-metadata-sheet.csv)')
        return {}
    if len(csvs) > 1: report.warn(f'several sheets in the image folder; used {csvs[0].name} (set metadata_sheet)')
    rows = {}
    with open(csvs[0], newline='', encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            row = {(k or '').strip().lower().replace(' ', '_'): (v or '').strip() for k, v in row.items()}
            if row.get('file'):
                rows[row['file'].lower()] = row; rows.setdefault(Path(row['file']).stem.lower(), row)
    return rows


def resolve(name, images):
    """Find a Drive image by filename, with or without extension, ignoring case."""
    name = name.strip().strip('"\'“”‘’').strip()
    low = name.lower()
    for p in images:
        if p.name.lower() == low: return p
    hits = [p for p in images if p.stem.lower() == low or p.stem.lower() == Path(low).stem]
    if hits: return hits[0] if len(hits) == 1 else None
    # A marker that gives only the start of the filename: [image 1] for "Image 1 - Amock.jpg"
    hits = [p for p in images if re.match(re.escape(low) + r'(?![a-z0-9])', p.stem.lower())]
    return hits[0] if len(hits) == 1 else None


def place_images(blocks, guide, drive_files, max_size, base, report, template=None):
    """Replace image markers by the images; return the new blocks, the images to store
    (filename -> bytes), their image-metadata.yml entries and the URL of the hero image.
    Images are referenced at base/<filename>. Image metadata comes from the image table in the Doc
    (template) or else from a metadata sheet in the image folder."""
    slug = guide['slug']
    images = [p for p in drive_files if p.suffix.lower() in RASTER | AS_IS]
    hero = None
    if template and template['rows']:
        sheet, hero = match_rows(template['rows'], images, guide, template['hero'].get('src'), report)
        row = sheet.get(hero.name.lower(), {}) if hero else {}
        for k in ('alt', 'caption', 'credit', 'source', 'licence'):   # hero details left empty in the metadata table: from its row
            value = re.sub(r'^\s*fig(?:ure)?\.?\s*\d+\.?\s*', '', row.get(k, ''), flags=re.I) if k == 'caption' else row.get(k, '')
            if value and not template['hero'].get(k): template['hero'][k] = value
    else:
        sheet = read_sheet(drive_files, guide, report)
    marker = re.compile(guide.get('marker') or DEFAULT_MARKER, re.I)
    by_name = {p.name.lower(): p for p in images}
    used, outputs = {}, {}   # Drive path -> output filename; output filename -> bytes
    captions = {}            # Drive path -> caption used on the page
    keep = guide.get('keep_png') or []   # true, or the filenames of screenshots to keep as PNG
    keep_png = lambda src: keep is True or any(resolve(str(k), [src]) for k in (keep if isinstance(keep, list) else []))

    def add(src, stem):
        if src in used: return used[src]
        data, ext = convert_image(src, stem, max_size, report, keep_png(src))
        if data is None: return None
        used[src] = stem + ext; outputs[stem + ext] = data
        return used[src]

    def image_blocks(src, row, marker_caption, fig=None, show_caption=True):
        fname = add(src, output_name(slug, src.name))
        if not fname: return None
        alt = row.get('alt', '')
        caption = row.get('caption') or (marker_caption or '').strip()
        if fig:   # the caption's figure number is the marker's: "Fig. 3." under [FIG 2 PLACEHOLDER] becomes "Fig. 2."
            caption = re.sub(r'^(\s*fig(?:ure)?\.?\s*)\d+[a-z]?', lambda m: m.group(1) + fig, caption, flags=re.I)
        captions[src] = caption
        if not alt: report.warn(f'{src.name}: no alt text (column alt in the metadata sheet)')
        if not row: report.warn(f'{src.name}: not in the metadata sheet (credit, licence and source are required)')
        else:
            for k in ('credit', 'licence'):
                if not row.get(k): report.warn(f'{src.name}: no {k} in the metadata sheet')
        img = {'t': 'Image', 'c': [['', [], []], inlines_from_text(alt), [f'{base}/{fname}', '']]}
        out = [{'t': 'Para', 'c': [img]}]
        if caption and show_caption: out.append({'t': 'Para', 'c': [{'t': 'Emph', 'c': inlines_from_text(caption)}]})
        return out

    new = []
    for b in blocks:
        if b['t'] in ('Para', 'Plain') and not any(i['t'] in ('Image', 'Note') for i in b['c']):
            text = stringify(b).strip()
            fig = FIG_MARKER.match(text) if len(text) < 300 else None
            m = fig or (marker.match(text) if len(text) < 300 else None)
            name = m.group('file') if m else (text if text.lower() in by_name else None)
            if name:
                src = resolve(name, images)
                if src is None and fig:   # no file starts with the number: the file paired with that row of the image table
                    hits = [p for p in images if re.match(r'\s*(\d+)', (sheet.get(p.name.lower()) or {}).get('no', '') or '')
                            and re.match(r'\s*(\d+)', sheet[p.name.lower()]['no']).group(1) == fig.group('file')]
                    if len(hits) == 1: src = hits[0]
                if src:
                    row = sheet.get(src.name.lower()) or sheet.get(src.stem.lower()) or {}
                    out = image_blocks(src, row, m.groupdict().get('caption') if m else None, fig and fig.group('file'))
                    if out: new.extend(out); continue
                elif m and not (text.startswith('{') and text.endswith('}')):   # {text}: a template placeholder, unwrapped below
                    report.warn(f'image marker "{text}" matches no file in the image folder; left in the text')
        new.append(b)

    # A collection shows its images: those without a marker go at the end of the text, in the order of the image
    # table. Pages of one item (2a_x.jpg, 2b_x.jpg) go together under their row, with the caption after the last.
    if guide.get('template') == 'collection':
        item = lambda p: (re.match(r'(\d+)[a-z]?(?![0-9a-z])', p.stem.lower()) or [None, None])[1]
        groups = {}
        for p in images:
            if p in used: continue
            row = sheet.get(p.name.lower())
            if row: groups.setdefault(('row', row.get('no', '')), {'row': row, 'files': []})['files'].append(p)
        for g in groups.values():   # the other pages of an item that is in the table
            n = item(g['files'][0])
            if n: g['files'] += [p for p in images if p not in used and item(p) == n and p not in g['files']
                                 and p.name.lower() not in sheet]
        def order(g):
            n = re.match(r'\d+', g['row'].get('no', ''))
            return int(n.group(0)) if n else 10**6
        for g in sorted(groups.values(), key=order):
            files = sorted(g['files'], key=lambda p: p.name)
            for k, src in enumerate(files):
                sheet.setdefault(src.name.lower(), g['row'])
                out = image_blocks(src, g['row'], None, show_caption=k == len(files) - 1)
                if out: new.extend(out)

    # Images pasted into the Doc itself (not via a marker)
    n = 0
    def embedded(el):
        nonlocal n
        if el['t'] != 'Image' or el['c'][2][0].startswith(base): return None
        src = Path(el['c'][2][0])
        if not src.is_file(): return None
        if guide.get('ignore_embedded'): return []
        n += 1
        fname = add(src, f'{slug}-embedded-{n:02d}')
        if not fname: return None
        el['c'][2] = [f'{base}/{fname}', '']
        report.warn(f'image pasted into the Doc saved as {fname}: ask for the original in the image folder, a marker and a metadata row')
        if not stringify(el['c'][1]).strip(): report.warn(f'{fname}: no alt text')
        return el
    new = walk(new, embedded)

    new = [b for b in new if not (b['t'] in ('Para', 'Plain') and not b['c'])]   # paragraphs left empty by ignore_embedded
    for p in images:
        if p not in used and p != hero: report.warn(f'{p.name} is in the image folder but not used in the text (no marker)')
    hero_url = None
    if hero:
        fname = add(hero, output_name(slug, hero.name))
        if fname: hero_url = f'{base}/{fname}'

    entries = []
    for src, fname in used.items():
        if src == hero and not captions.get(src): continue           # the hero's metadata is in the front matter
        row = sheet.get(src.name.lower()) or sheet.get(src.stem.lower()) or {}
        entry = {'id': Path(fname).stem, 'file': f'{base}/{fname}'}
        entry.update({k: row.get(k, '') for k in METADATA_FIELDS})
        if not entry['title']: entry['title'] = captions.get(src, '')
        entries.append(entry)
    return new, outputs, entries, hero_url


def media_sync():
    sys.path.insert(0, str(ROOT / 'scripts'))
    import media_sync as ms
    return ms


def store_images(slug, outputs, upload, dry_run):
    """Upload the images to the object store, or (--no-upload) save them in the assets folder."""
    local_dir = IMAGES / slug
    if upload:
        ms = media_sync()
        s3, bucket = ms.client(), ms.setting('S3_BUCKET')
        acl = ms.setting('S3_ACL', required=False)
        # Draft images are overwritten when the contributor changes them, so they must not be cached for long
        cache = os.environ.get('GUIDES_CACHE_CONTROL') or 'public, max-age=300'
        counts = {'uploaded': 0, 'unchanged': 0}
        for fname, data in sorted(outputs.items()):
            key, md5 = ms.key_for(fname), hashlib.md5(data).hexdigest()
            remote = ms.remote_md5(s3, bucket, key)
            if remote == md5: counts['unchanged'] += 1; continue
            print(f'[{slug}] {"would upload" if dry_run else "uploading"} {fname} -> s3://{bucket}/{key}'
                  + (' (replaces the previous version)' if remote else ''), flush=True)
            counts['uploaded'] += 1
            if dry_run: continue
            ctype = mimetypes.guess_type(fname)[0] or 'application/octet-stream'
            extra = {'ACL': acl} if acl else {}
            s3.put_object(Bucket=bucket, Key=key, Body=data, ContentType=ctype, CacheControl=cache,
                          Metadata={'md5': md5}, **extra)
            if ms.remote_md5(s3, bucket, key) != md5: sys.exit(f'Upload of {key} could not be verified')
        print(f'[{slug}] images: {counts["uploaded"]} {"to upload" if dry_run else "uploaded"}, {counts["unchanged"]} unchanged on the object store')
        if local_dir.is_dir() and not dry_run:                    # copies left by an earlier --no-upload run
            shutil.rmtree(local_dir); print(f'[{slug}] removed local copies in {local_dir.relative_to(ROOT)}')
        return
    if dry_run:
        if outputs: print(f'[{slug}] would write {len(outputs)} images to {local_dir.relative_to(ROOT)}')
        return
    local_dir.mkdir(parents=True, exist_ok=True)
    for f in local_dir.iterdir():                                 # remove images no longer used
        if f.is_file() and f.name not in outputs: f.unlink()
    for fname, data in outputs.items():
        dest = local_dir / fname
        if not dest.exists() or dest.read_bytes() != data: dest.write_bytes(data)


def check_unique(slug, outputs):
    """The object store is flat: no other page may use an image with the same filename."""
    owned = f'  # research guide: {slug}\n'
    others = set()
    text = IMAGE_METADATA.read_text() if IMAGE_METADATA.exists() else ''
    for item in re.split(r'(?m)^(?=- )', text):
        if owned not in item:
            others.update(m.lower() for m in re.findall(r'([^/\s"\']+\.[A-Za-z0-9]{2,4})"?\s*$', item, re.M))
    for p in (ROOT / 'assets').rglob('*'):
        if p.is_file() and not p.is_relative_to(IMAGES / slug): others.add(p.name.lower())
    clash = sorted(f for f in outputs if f.lower() in others)
    if clash: sys.exit(f'[{slug}] these image names are already used elsewhere; rename the files in Drive: ' + ', '.join(clash))


def update_image_metadata(slug, entries, dry_run):
    """Replace this guide's entries in image-metadata.yml; other entries are left exactly as they are."""
    owned = f'  # research guide: {slug}\n'   # marks the entries this script manages
    text = IMAGE_METADATA.read_text() if IMAGE_METADATA.exists() else ''
    parts = re.split(r'(?m)^(?=- )', text)
    head, items = (parts[0], parts[1:]) if parts and not parts[0].startswith('- ') else ('', parts)
    kept = [i for i in items if owned not in i]
    q = lambda v: json.dumps(v, ensure_ascii=False)
    new = ['\n'.join([f'- id: {q(e["id"])}', owned.rstrip('\n')] + [f'  {k}: {q(v)}' for k, v in e.items() if k != 'id']) + '\n\n'
           for e in sorted(entries, key=lambda e: e['id'])]
    kept = [i if i.endswith('\n\n') else i.rstrip('\n') + '\n\n' for i in kept]
    result = (head + ''.join(kept) + ''.join(new)).rstrip('\n') + '\n'
    yaml.safe_load(result)  # never write a file that does not parse
    if result != text:
        print(f'[{slug}] {"would update" if dry_run else "updating"} {IMAGE_METADATA.relative_to(ROOT)} ({len(entries)} entries)')
        if not dry_run: IMAGE_METADATA.write_text(result)


# ---------------------------------------------------------------- checks on the text

def apply_edits(name, markdown, report):
    """The editorial changes for this page in guide-edits.yml, applied to the text of the Doc."""
    edits = (yaml.safe_load(EDITS.read_text()) or {}).get(name) or [] if EDITS.exists() else []
    applied = 0
    for e in edits:
        old, new = e['old'], e['new']
        n = markdown.count(old)
        if n == 1:
            markdown = markdown.replace(old, new); applied += 1
        elif n > 1:
            report.warn(f'{EDITS.name}: "{old[:60]}" occurs {n}× on the page; not applied (give more context)')
        elif new in markdown:
            report.warn(f'{EDITS.name}: "{new[:60]}" is already in the Doc; this edit can be removed')
        else:
            report.warn(f'{EDITS.name}: "{old[:60]}" is no longer in the Doc; check the page and update the edit')
    if applied: print(f'[{name}] applied {applied} of {len(edits)} edits from {EDITS.relative_to(ROOT)}')
    return markdown


def running_text(markdown):
    """The running text of a page, as STYLEGUIDE.md counts first mentions: without headings, images,
    captions, footnotes, the literature section, comments, URLs and archival references (NL-HaNA, VOC, ...)."""
    lines, skip = [], False
    for line in markdown.splitlines():
        if line.startswith('#'):
            skip = bool(re.search(r'literature|reading|references|bibliograph|archives$|about the author', line, re.I))
            continue
        if skip or line.startswith(('![', '[^', '    ')) or re.fullmatch(r'\*[^*].*\*', line.strip()): continue
        lines.append(line)
    text = re.sub(r'<!--.*?-->', '', '\n'.join(lines), flags=re.S)
    text = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', text)            # links: their label only
    text = re.sub(r'<https?://[^>]*>|https?://\S+|\*', '', text)
    return re.sub(r'NL-HaNA[,_ ]+VOC', 'NL-HaNA', text)


def check_names(markdown, report):
    """The names that STYLEGUIDE.md fixes: the OBP, the VOC and the Nationaal Archief, in full at first mention."""
    text = running_text(markdown)
    names = (('VOC', r'\bVOC\b|Dutch East India Company', r'Dutch East India Company \(VOC\)', 'Dutch East India Company (VOC)'),
             ('OBP', r'\bOBP\b|Overgekomen [Bb]rieven', r'Overgekomen Brieven en Papieren \(OBP; in English the Copied Letters series\)',
              '*Overgekomen Brieven en Papieren* (OBP; in English the Copied Letters series)'),
             ('Nationaal Archief', r'Nationaal Archief|Dutch National Archives|National Archives of the Netherlands',
              r'Nationaal Archief \(Dutch National Archives[);]', 'Nationaal Archief (Dutch National Archives)'))
    for name, pattern, ok, full in names:
        m = re.search(pattern, text)
        if name == 'VOC' and not re.search(r'\bVOC\b', text): continue   # "Dutch East India Company" alone is fine
        if m and not re.match(ok, text[m.start():]):
            report.warn(f'first mention of {name} should read "{full}" (style guide): "...{text[m.start():m.start() + 60]}..."')
    for m in re.finditer(r'(?<!\()Dutch National Archives(?!\))|National Archives of the Netherlands|[Oo]vergekomen brieven en papieren'
                         r'|\bthe company\b|\bVOC-(?!related)(?=[a-z])', text):
        report.warn(f'style guide: "{m.group(0)}" in "...{text[max(0, m.start() - 30):m.end() + 30]}..."')


def check_text(blocks, markdown, report):
    check_names(markdown, report)

    def links(x):   # in running text only: not in notes, and not in the literature section (see below)
        if isinstance(x, list):
            for i in x: links(i)
        elif isinstance(x, dict) and x.get('t') == 'Note': return
        elif isinstance(x, dict) and x.get('t') == 'Link':
            label, url = stringify(x['c'][1]).strip(), x['c'][2][0]
            if label.rstrip('/') == url.rstrip('/') or label.startswith('http'):
                report.warn(f'bare URL in the text: {url} (give the link a description)')
            if label.lower() in ('here', 'click here', 'link', 'this link', 'hier'):
                report.warn(f'link text "{label}": use descriptive link text ({url})')
        elif isinstance(x, dict) and x.get('t') == 'Str' and re.match(r'https?://', x['c']):
            report.warn(f'URL in the text that is not a link: {x["c"]}')
        elif isinstance(x, dict):
            for v in x.values(): links(v)
    section = None
    for b in blocks:
        if b['t'] == 'Header': section = stringify(b).lower()
        if not (section and re.search(r'literature|reading|references|bibliograph|about the author', section)): links(b)
    for m in sorted(set(re.findall(r'\\\[([^\]\n]{3,80})\\\]', markdown))):
        report.warn(f'placeholder left in the text: [{m}]')

    for b in blocks:
        if b['t'] == 'Header':
            words = stringify(b).split()
            if len(words) >= 3 and sum(w[:1].isupper() for w in words[1:]) == len(words) - 1:
                report.warn(f'heading in Title Case, use sentence case: "{" ".join(words)}"')
            if re.search(r'\(\d+\s*[-–]\s*\d+\)\s*$', ' '.join(words)):
                report.warn(f'heading ends with what looks like a word count from the template: "{" ".join(words)}"')

    section, typed = None, 0
    for b in blocks:
        if b['t'] == 'Header': section = stringify(b).lower(); continue
        if section and re.search(r'literature|reading|references|bibliograph', section):
            if b['t'] in ('BulletList', 'OrderedList'):
                items = b['c'] if b['t'] == 'BulletList' else b['c'][1]
                typed += sum(1 for it in items if '@' not in stringify(it) and re.search(r'\b1[5-9]\d\d|20\d\d\b', stringify(it)))
            elif b['t'] == 'Para' and '@' not in stringify(b) and re.search(r'\b(1[5-9]|20)\d\d\b', stringify(b)) \
                    and re.search(r'^[^.]{2,60}\.', stringify(b)):
                typed += 1
    if typed: report.warn(f'{typed} references typed out in full: add them to references.bib and cite them as [@Key] (style guide §16)')
    prose = '\n'.join(l for l in markdown.splitlines() if not l.startswith(('*', '![', '[^')))   # not captions, images, notes
    found = re.findall(r'\(\s*[A-Z][\w-]+(?: et al\.)? \d{4}[a-z]?(?:[,:] ?\d+[-–]?\d*)?\s*\)', prose)
    if found: report.warn('author-date references in the text, cite them as [@Key]: ' + ', '.join(sorted(set(found))[:5]))


# ---------------------------------------------------------------- the page

def front_matter_of(text):
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    return (m.group(0), yaml.safe_load(m.group(1)) or {}) if m else ('', {})


HERO_KEYS = ['src', 'alt', 'caption', 'credit', 'source', 'licence']
FM_KEYS = ['title', 'subtitle', 'summary', 'type', 'slug', 'status', 'authors', 'datePublished',
           'dateUpdated', 'featured', 'hero', 'related']


def render_front_matter(v):
    """Front matter in the layout of the templates; keys the templates do not have are kept at the end."""
    q = lambda x: json.dumps(x, ensure_ascii=False)
    hero = v.get('hero') or {}
    lines = ['---'] + [f'{k}: {q(v.get(k) or "")}' for k in ('title', 'subtitle', 'summary', 'type', 'slug', 'status')]
    lines += ['', f'authors: {q(v.get("authors") or [])}', f'datePublished: {q(v.get("datePublished") or "")}',
              f'dateUpdated: {q(v.get("dateUpdated") or "")}', '', f'featured: {"true" if v.get("featured") else "false"}',
              '', 'hero:'] + [f'  {k}: {q(hero.get(k) or "")}' for k in HERO_KEYS]
    lines += ['', f'related: {q(v.get("related") or [])}']
    extra = {k: x for k, x in v.items() if k not in FM_KEYS}
    if extra: lines += [yaml.safe_dump(extra, allow_unicode=True, sort_keys=False).rstrip()]
    return '\n'.join(lines + ['---', ''])


def front_matter_values(guide, existing, doc, hero_url, report):
    """Fields that contributors fill in (title, subtitle, summary, authors, hero) come from the Doc;
    the type from the template in guides.yml (default theme), whatever the Doc says; the editorial
    fields (slug, status, dates, featured, related) from the page in the repository."""
    fields, hero = doc.get('fields', {}), doc.get('hero', {})
    kind = guide.get('template', 'theme')
    doc_kind = fields.get('type', '').strip().lower()
    if doc_kind and doc_kind != kind:
        report.warn(f'the Doc gives type "{doc_kind}"; the page is a {kind} (template in guides.yml)')
    _, template = front_matter_of(TEMPLATES[kind].read_text())
    authors = [a.strip() for a in re.split(r',|;|\band\b|&', fields['authors'])] if fields.get('authors') else None
    title = fields.get('title') or existing.get('title') or ''
    if title.rstrip().endswith(':'):   # "Between Church and Colony:", continued by the subtitle
        title = title.rstrip().rstrip(':').rstrip()
        report.warn(f'the colon at the end of the title is left out ("{title}"); the subtitle follows it on the page')
    v = dict(existing)
    v.update({
        'title': title,
        'subtitle': fields.get('subtitle') or existing.get('subtitle') or '',
        'summary': fields.get('summary') or existing.get('summary') or guide.get('summary') or template.get('summary', ''),
        'type': kind,
        'slug': existing.get('slug') or guide['slug'],
        'status': existing.get('status') or 'draft',
        'authors': [a for a in authors if a] if authors else existing.get('authors') or guide.get('authors') or [],
        'datePublished': existing.get('datePublished') or '',
        'featured': existing.get('featured', fields.get('featured', '').lower() == 'true'),
        'related': (existing.get('related') or []) + [s for s in guide.get('partners', []) if s not in (existing.get('related') or [])],
    })
    old_hero = existing.get('hero') or {}
    v['hero'] = {k: (hero_url if k == 'src' else hero.get(k)) or old_hero.get(k, '') for k in HERO_KEYS}
    return v


def import_guide(guide, pandoc, args):
    slug = guide['slug']
    report = Report(slug)
    docx, drive_files = cached_files(slug)
    work = CACHE / slug / 'media'
    shutil.rmtree(work, ignore_errors=True)

    def to_ast(track):
        out = subprocess.run([pandoc, str(docx), '-f', 'docx', '-t', 'json', f'--track-changes={track}',
                              f'--extract-media={work}'], capture_output=True, text=True, check=True)
        return json.loads(out.stdout)

    # Suggestions and comments that are still open in the Doc
    pending = {'insertion': 0, 'deletion': 0, 'comment-start': 0}
    def count(el):
        if el['t'] == 'Span':
            for cls in el['c'][0][1]:
                if cls in pending: pending[cls] += 1
        return None
    walk(to_ast('all')['blocks'], count)
    if pending['insertion'] or pending['deletion']:
        report.warn(f'{pending["insertion"] + pending["deletion"]} unresolved suggestions in the Doc '
                    f'({"included" if args["accept"] else "left out"}); ask the contributor to accept or reject them')
    if pending['comment-start']: report.warn(f'{pending["comment-start"]} comments in the Doc (not imported)')

    doc = to_ast('accept' if args['accept'] else 'reject')
    template = parse_template(doc['blocks'], report, guide.get('authors') or ())
    if template:
        blocks, docmeta = template['body'], template
        if not template['fields'].get('title'): report.warn('no title in the metadata table of the Doc')
    else:
        title, subtitle, blocks = take_title(doc, report)
        docmeta = {'fields': {'title': title, 'subtitle': subtitle}, 'hero': {}}
    blocks = clean_markup(blocks, report)
    blocks = fix_headings(blocks)
    if args['upload']: base = media_sync().setting('PUBLIC_BASE_URL').rstrip('/')
    else: base = '/' + (IMAGES / slug).relative_to(ROOT).as_posix()
    blocks, outputs, entries, hero_url = place_images(blocks, guide, drive_files, args['max_size'], base, report, template)
    blocks = unwrap_braces(blocks)
    if template and template['bio']:
        bio = clean_markup(template['bio'], report)
        for b in bio:   # a bio in bold only: plain text
            if b['t'] == 'Para' and len(b['c']) == 1 and b['c'][0]['t'] == 'Strong': b['c'] = b['c'][0]['c']
        blocks += [{'t': 'Header', 'c': [2, ['', [], []], inlines_from_text('About the author')]}] + bio
    check_unique(slug, outputs)
    store_images(slug, outputs, args['upload'], args['dry_run'])

    out = subprocess.run([pandoc, '-f', 'json', '-t', 'gfm+footnotes', '--wrap=none'],
                         input=json.dumps({**doc, 'meta': {}, 'blocks': blocks}), capture_output=True, text=True, check=True)
    body = out.stdout
    body = re.sub(r'\\\[([^\]\n]*?@[A-Za-z][^\]\n]*?)\\\]', r'[\1]', body)   # citation keys typed in the Doc: [@Key]
    body = re.sub(r'[ \t]+$', '', body, flags=re.M)
    body = re.sub(r'\n{3,}', '\n\n', body).strip() + '\n'
    body = apply_edits(slug, body, report)
    check_text(blocks, body, report)

    page = PAGES / f'{slug}.md'
    today = datetime.date.today().isoformat()
    old = page.read_text() if page.exists() else ''
    fm_text, existing = front_matter_of(old)
    if old and not fm_text: sys.exit(f'{page.relative_to(ROOT)} has no front matter; fix it first')
    values = front_matter_values(guide, existing, docmeta, hero_url, report)
    values['dateUpdated'] = existing.get('dateUpdated') or today
    text = f'{render_front_matter(values)}\n# {values["title"]}\n\n{body}'
    if old and text != old:   # something changed: update the date
        values['dateUpdated'] = today
        text = f'{render_front_matter(values)}\n# {values["title"]}\n\n{body}'
    if values['hero'].get('src') and not (values['hero'].get('alt') and values['hero'].get('licence')):
        report.warn('hero image: alt text or licence missing in the metadata table')

    if text == old:
        print(f'[{slug}] {page.relative_to(ROOT)} unchanged')
    elif args['dry_run']:
        print(f'[{slug}] would {"update" if old else "create"} {page.relative_to(ROOT)}:')
        sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), text.splitlines(True), 'repository', 'Google Doc', n=1))
    else:
        page.write_text(text)
        print(f'[{slug}] {"updated" if old else "created"} {page.relative_to(ROOT)}')
    update_image_metadata(slug, entries, args['dry_run'])
    report.show()


def main():
    load_env()
    argv = sys.argv[1:]
    if '-h' in argv or '--help' in argv: sys.exit(__doc__)
    args = {'offline': '--offline' in argv, 'dry_run': '--dry-run' in argv, 'force': '--force' in argv,
            'accept': '--accept-suggestions' in argv, 'upload': '--no-upload' not in argv, 'max_size': 1600}
    if '--max-size' in argv: args['max_size'] = int(argv[argv.index('--max-size') + 1])
    slugs = [a for i, a in enumerate(argv) if not a.startswith('--') and (i == 0 or argv[i - 1] != '--max-size')]

    if not MANIFEST.exists(): sys.exit(f'{MANIFEST.relative_to(ROOT)} not found; copy scripts/guides.example.yml to start')
    guides = yaml.safe_load(MANIFEST.read_text()) or []
    existing_pages = {front_matter_of(f.read_text())[1].get('slug'): f.stem for f in PAGES.glob('*.md')}
    for g in guides:
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', str(g.get('slug', ''))): sys.exit(f'Invalid slug: {g.get("slug")!r}')
        if g.get('template', 'theme') not in TEMPLATES: sys.exit(f'[{g["slug"]}] template must be theme or collection')
        if not g.get('doc'): sys.exit(f'[{g["slug"]}] no doc')
        # From here on the guide is known by the name of its page: the filename of the page in the repository
        # whose slug is <template>-<slug> (pages that are already published keep their name), else
        # <template>-<slug> (theme-mauritius, collection-mauritius). It is also the prefix of its images and the
        # name of its cache folder.
        g['name'], g['slug'] = g['slug'], existing_pages.get(f'{g.get("template", "theme")}-{g["slug"]}',
                                                             f'{g.get("template", "theme")}-{g["slug"]}')
    # A theme and a collection with the same slug link to each other (in related)
    known = set(existing_pages) | {f'{g.get("template", "theme")}-{g["name"]}' for g in guides}
    for g in guides:
        g['partners'] = [f'{t}-{g["name"]}' for t in TEMPLATES
                         if t != g.get('template', 'theme') and f'{t}-{g["name"]}' in known]
    seen = set()
    for g in guides:
        if g['slug'] in seen: sys.exit(f'{g["slug"]} is in guides.yml twice (the same slug and template)')
        seen.add(g['slug'])
    unknown = set(slugs) - {g['slug'] for g in guides} - {g['name'] for g in guides}
    if unknown: sys.exit('Not in guides.yml: ' + ', '.join(sorted(unknown)))
    selected = [g for g in guides if not slugs or g['slug'] in slugs or g['name'] in slugs]

    pandoc = find_tool('pandoc', ['/opt/homebrew/bin/pandoc', '/usr/local/bin/pandoc'])
    rclone = None if args['offline'] else find_tool('rclone', ['/opt/homebrew/bin/rclone', '/usr/local/bin/rclone'])
    for g in selected:
        if g.get('frozen') and not args['force']:
            print(f'[{g["slug"]}] frozen, skipped (edit the page in the repository, or use --force)'); continue
        if not args['offline']: download(g, rclone)
        import_guide(g, pandoc, args)


if __name__ == '__main__':
    main()
