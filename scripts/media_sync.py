"""Upload media files from assets/ to the object store and point the content at them.

Media live in the repo under assets/images/ and assets/videos/, in a folder per page. On the object
store they go into one flat folder: each file is uploaded to
  <S3_PREFIX><filename>
e.g. assets/images/about/archive/blog/<slug>/kickoff-meeting-img_9840.jpg -> static/media/kickoff-meeting-img_9840.jpg
and is then served at
  <PUBLIC_BASE_URL><filename>
e.g. https://id.globalise.nl/hdl:20.500.14722/static/media/kickoff-meeting-img_9840.jpg
Filenames must therefore be unique across all media folders: name files <short page title>-<name>,
in lowercase. upload and rewrite stop if two files share a name.

Commands:
  upload   Upload new or changed media files. Files larger than 64 MB are uploaded in parts.
           Files already on the object store with the same content (MD5) are skipped; a changed file is only overwritten with --overwrite, because
           published URLs are meant to be persistent.
  rewrite  Replace /assets/images/... and /assets/videos/... paths in the Markdown pages and in
           assets/images/image-metadata.yml with the public URL. Only paths whose object exists
           on the object store are rewritten (use --no-verify to skip that check).
  check    List media references that point to files that do not exist locally, and media files
           that no page references.

Options: --dry-run (show what would happen, change nothing), --overwrite (upload only),
         --only FILENAME (upload only: upload just this one file, e.g. to test the settings),
         --no-verify (rewrite only).

Usage:
  pip install boto3
  cp .env.example .env   # and fill in the credentials
  python3 scripts/media_sync.py upload --dry-run
  python3 scripts/media_sync.py upload
  python3 scripts/media_sync.py rewrite --dry-run
  python3 scripts/media_sync.py rewrite

Settings are read from .env in the repo root (or from the environment):
  S3_ENDPOINT_URL        endpoint of the S3-compatible store (leave empty for AWS)
  S3_REGION              region (optional)
  S3_BUCKET              bucket name
  S3_ACCESS_KEY_ID       access key
  S3_SECRET_ACCESS_KEY   secret key
  S3_PREFIX              key prefix, e.g. static/media/
  PUBLIC_BASE_URL        public URL that corresponds to S3_PREFIX,
                         e.g. https://id.globalise.nl/hdl:20.500.14722/static/media/
  S3_ACL                 optional, e.g. public-read (leave empty if the bucket policy makes objects public)
  S3_CACHE_CONTROL       optional, default "public, max-age=31536000, immutable"
"""
import hashlib, mimetypes, os, re, sys
from pathlib import Path
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / 'assets'
MEDIA_DIRS = ['images', 'videos']
MEDIA_EXT = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg', '.avif',
             '.mp4', '.webm', '.mov', '.m4v', '.ogv', '.mp3', '.ogg', '.wav', '.vtt', '.pdf'}
# Files whose media paths are rewritten: all Markdown outside node_modules/.git, plus YAML in assets/
SKIP_DIRS = {'node_modules', '.git'}
# A local media path as it appears in Markdown, HTML or YAML
REF_RE = re.compile(r'/assets/(?:%s)/[^\s)"\'<>\]]+' % '|'.join(MEDIA_DIRS))
mimetypes.add_type('image/webp', '.webp'); mimetypes.add_type('image/avif', '.avif')
mimetypes.add_type('text/vtt', '.vtt'); mimetypes.add_type('video/mp4', '.m4v')


def load_env():
    env = ROOT / '.env'
    if env.exists():
        for line in env.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith('#') or '=' not in line: continue
            k, v = line.split('=', 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def setting(name, required=True, default=''):
    v = os.environ.get(name, default)
    if required and not v: sys.exit(f'Missing setting {name} (add it to .env)')
    return v


def media_files():
    for d in MEDIA_DIRS:
        for p in sorted((ASSETS / d).rglob('*')):
            if p.is_file() and p.suffix.lower() in MEDIA_EXT: yield p


def rel(p):  # path relative to assets/, with forward slashes
    return p.relative_to(ASSETS).as_posix()


def content_files():
    for p in sorted(ROOT.rglob('*')):
        if not p.is_file() or SKIP_DIRS & set(p.relative_to(ROOT).parts): continue
        if p.suffix == '.md' or (p.suffix in {'.yml', '.yaml'} and p.is_relative_to(ASSETS)): yield p


def media_refs(text):
    """(match, relpath) for every local media path in text; links to other files are ignored."""
    for m in REF_RE.finditer(text):
        r = unquote(m.group(0))[len('/assets/'):]
        if Path(r).suffix.lower() in MEDIA_EXT: yield m, r


def public_url(relpath):
    return setting('PUBLIC_BASE_URL').rstrip('/') + '/' + quote(Path(relpath).name)


def key_for(relpath):
    prefix = setting('S3_PREFIX', required=False)
    return (prefix.rstrip('/') + '/' if prefix else '') + Path(relpath).name


def require_unique_names():
    """The object store is flat, so two media files with the same name (ignoring case) would overwrite each other."""
    seen = {}
    for p in media_files(): seen.setdefault(p.name.lower(), []).append(rel(p))
    dups = {n: ps for n, ps in seen.items() if len(ps) > 1}
    if dups:
        sys.exit('Media filenames must be unique; rename these files first:\n' +
                 '\n'.join(f'  {n}: ' + ', '.join(ps) for n, ps in dups.items()))


def client():
    try: import boto3
    except ImportError: sys.exit('boto3 is not installed: pip install boto3')
    endpoint = setting('S3_ENDPOINT_URL', required=False)
    if endpoint and '://' not in endpoint: endpoint = 'https://' + endpoint
    return boto3.client('s3', endpoint_url=endpoint or None,
                        region_name=setting('S3_REGION', required=False) or None,
                        aws_access_key_id=setting('S3_ACCESS_KEY_ID'),
                        aws_secret_access_key=setting('S3_SECRET_ACCESS_KEY'))


PART_SIZE = 64 * 1024 * 1024  # files larger than this are uploaded in parts of this size


def file_md5(path):
    h = hashlib.md5()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(8 * 1024 * 1024), b''): h.update(chunk)
    return h.hexdigest()


def remote_md5(s3, bucket, key):
    """MD5 of the object as stored, or None if it does not exist.

    Uploads by this script store the MD5 in the object's metadata (x-amz-meta-md5), because the
    ETag of an object uploaded in parts is not an MD5. For older single-part uploads the ETag is used.
    """
    from botocore.exceptions import ClientError
    try: head = s3.head_object(Bucket=bucket, Key=key)
    except ClientError as e:
        if e.response['Error']['Code'] in ('404', 'NoSuchKey', 'NotFound'): return None
        raise
    return head.get('Metadata', {}).get('md5') or head['ETag'].strip('"')


class Progress:
    def __init__(self, size): self.size, self.done, self.shown = size, 0, -1
    def __call__(self, n):
        self.done += n
        pct = self.done * 100 // self.size
        if pct // 10 != self.shown // 10 or pct == 100:
            self.shown = pct; print(f'    {pct}%', flush=True)


def upload(dry_run, overwrite, only=None):
    from boto3.s3.transfer import TransferConfig
    require_unique_names()
    s3, bucket = client(), setting('S3_BUCKET')
    acl = setting('S3_ACL', required=False)
    cache = setting('S3_CACHE_CONTROL', required=False, default='public, max-age=31536000, immutable')
    config = TransferConfig(multipart_threshold=PART_SIZE, multipart_chunksize=PART_SIZE)
    counts = {'uploaded': 0, 'unchanged': 0, 'changed, skipped': 0}
    files = [p for p in media_files() if only is None or p.name == only]
    if only and not files: sys.exit(f'No media file named {only}')
    for p in files:
        r, size = rel(p), p.stat().st_size
        key, md5 = key_for(r), file_md5(p)
        remote = remote_md5(s3, bucket, key)
        if remote == md5: counts['unchanged'] += 1; continue
        if remote is not None and not overwrite:
            print(f'CHANGED  {key} differs from the local file; not overwritten (use --overwrite)')
            counts['changed, skipped'] += 1; continue
        ctype = mimetypes.guess_type(p.name)[0] or 'application/octet-stream'
        print(f'{"WOULD UPLOAD" if dry_run else "UPLOAD"}  {r} -> s3://{bucket}/{key} ({ctype}, {size / 1024 / 1024:.1f} MB)', flush=True)
        if not dry_run:
            extra = {'ContentType': ctype, 'CacheControl': cache, 'Metadata': {'md5': md5}}
            if acl: extra['ACL'] = acl
            s3.upload_file(str(p), bucket, key, ExtraArgs=extra, Config=config,
                           Callback=Progress(size) if size > PART_SIZE else None)
            if remote_md5(s3, bucket, key) != md5: sys.exit(f'Upload of {key} could not be verified')
        counts['uploaded'] += 1
    print(', '.join(f'{v} {k}' for k, v in counts.items()) + (' (dry run)' if dry_run else ''))


def rewrite(dry_run, verify):
    require_unique_names()
    if verify: s3, bucket = client(), setting('S3_BUCKET')
    exists = {}  # relpath -> bool, so each object is checked once

    def on_store(r):
        if r not in exists:
            if not (ASSETS / r).is_file(): exists[r] = False
            elif not verify: exists[r] = True
            else: exists[r] = remote_md5(s3, bucket, key_for(r)) is not None
        return exists[r]

    total = 0; missing = set()
    for f in content_files():
        text = f.read_text()
        def sub(m):
            nonlocal total
            r = unquote(m.group(0))[len('/assets/'):]
            if Path(r).suffix.lower() not in MEDIA_EXT: return m.group(0)
            if not on_store(r): missing.add((f.relative_to(ROOT).as_posix(), m.group(0))); return m.group(0)
            total += 1
            return public_url(r)
        new = REF_RE.sub(sub, text)
        if new != text:
            n = len(list(media_refs(text))) - len(list(media_refs(new)))
            print(f'{"WOULD UPDATE" if dry_run else "UPDATE"}  {f.relative_to(ROOT)} ({n} paths)')
            if not dry_run: f.write_text(new)
    for f, ref in sorted(missing):
        print(f'NOT REWRITTEN  {f}: {ref} (file not found locally{"" if not verify else " or not on the object store"})')
    print(f'{total} paths rewritten, {len(missing)} left as they were' + (' (dry run)' if dry_run else ''))


def check():
    seen = {}
    for p in media_files(): seen.setdefault(p.name.lower(), []).append(rel(p))
    referenced = set(); problems = 0
    for n, ps in seen.items():
        if len(ps) > 1: print(f'DUPLICATE {n}: ' + ', '.join(ps)); problems += 1
    for f in content_files():
        for m, r in media_refs(f.read_text()):
            referenced.add(r)
            if not (ASSETS / r).is_file():
                print(f'MISSING   {f.relative_to(ROOT)}: {m.group(0)}'); problems += 1
    for p in media_files():
        if rel(p) not in referenced: print(f'UNUSED    assets/{rel(p)}'); problems += 1
    print(f'{problems} problems')


if __name__ == '__main__':
    load_env()
    args = sys.argv[1:]
    cmd = args[0] if args else ''
    if cmd == 'upload':
        only = args[args.index('--only') + 1] if '--only' in args else None
        upload('--dry-run' in args, '--overwrite' in args, only)
    elif cmd == 'rewrite': rewrite('--dry-run' in args, '--no-verify' not in args)
    elif cmd == 'check': check()
    else: sys.exit(__doc__)
