"""Upload site/dist to the web host over encrypted FTP. Run by .github/workflows/publish.yml.

It only ever touches files it published itself: the list is kept on the server in MANIFEST,
and files from the last publish that no longer exist are removed. Other files are left alone.
"""
import os, subprocess, sys, tempfile
from pathlib import Path
from urllib.parse import quote

DIST = Path(__file__).parent / 'dist'
MANIFEST = 'published-files.txt'
NOT_FOUND = 78  # curl's exit code for a missing remote file


def esc(value):
    return str(value).replace('\\', '\\\\').replace('"', '\\"')


def curl(lines, **kw):
    """Run curl with its options on stdin, so the password never appears in the process list."""
    login = f'user = "{esc(USER + ":" + PASSWORD)}"'
    common = [login, 'ssl-reqd', 'silent', 'show-error', 'connect-timeout = 30', 'retry = 3']
    return subprocess.run(['curl', '-q', '-K', '-'], input='\n'.join(common + lines) + '\n', text=True, **kw)


def upload(pairs, extra=()):
    lines = ['ftp-create-dirs', 'fail-early', *extra]
    for local, remote in pairs:
        lines += [f'upload-file = "{esc(local)}"', f'url = "{BASE}{quote(remote)}"']
    curl(lines, check=True)


def safe(name):
    parts = name.split('/')
    return name and not name.startswith('/') and not any(p in ('', '.', '..') or p.startswith('.') for p in parts)


def main():
    files = sorted(p.relative_to(DIST).as_posix() for p in DIST.rglob('*') if p.is_file() and p.name != '.nojekyll')
    if 'index.html' not in files:
        sys.exit('site/dist has no index.html. Run site/build.py first.')
    if not all(map(safe, files)):
        sys.exit('Refusing to publish hidden or oddly named files.')

    got = curl([f'url = "{BASE}{MANIFEST}"'], capture_output=True)
    if got.returncode not in (0, NOT_FOUND):
        sys.exit(f'Could not connect to the web host: {got.stderr.strip()}')
    before = got.stdout.split('\n') if got.returncode == 0 else []
    stale = sorted(n for n in set(before) - set(files) if safe(n))

    # Record old and new files first, so an interrupted publish can still be tidied up by the next one.
    with tempfile.TemporaryDirectory() as tmp:
        listing = Path(tmp) / MANIFEST
        listing.write_text('\n'.join(sorted(set(files) | set(stale))) + '\n')
        upload([(listing, MANIFEST)])
        # Styles and images go first and the home page last, so visitors never see a half-updated page.
        order = sorted(files, key=lambda n: (n == 'index.html', n.endswith('.html'), n))
        upload([(DIST / n, n) for n in order])
        listing.write_text('\n'.join(files) + '\n')
        upload([(listing, MANIFEST)], [f'quote = "-*DELE {esc(n)}"' for n in stale])
    # Read the home page back over FTP: the host's security filter blocks automated web requests.
    back = curl([f'url = "{BASE}index.html"'], capture_output=True)
    if back.returncode or back.stdout != (DIST / 'index.html').read_text():
        sys.exit('Uploaded, but the home page on the server does not match what was sent.')
    print(f'Published {len(files)} files, removed {len(stale)}. Home page on the server matches.')


if __name__ == '__main__':
    missing = [n for n in ('FTP_SERVER', 'FTP_USERNAME', 'FTP_PASSWORD') if not os.environ.get(n)]
    if missing:
        sys.exit('Missing GitHub secrets: ' + ', '.join(missing))
    USER, PASSWORD = os.environ['FTP_USERNAME'], os.environ['FTP_PASSWORD']
    BASE = f'ftp://{os.environ["FTP_SERVER"]}/'
    main()
