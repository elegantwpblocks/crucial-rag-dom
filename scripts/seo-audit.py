"""Static SEO + a11y audit of the built site.  Usage: npm run build && python3 scripts/seo-audit.py
Checks every prerendered page: <title>, meta description, one <h1>, canonical, og:image, img alt, heading order,
valid JSON-LD, and that every internal link points at a real page."""
import glob, json, os, re, sys
from html.parser import HTMLParser
ROOT = '.next/server/app'
pages = {}
for f in glob.glob(f'{ROOT}/**/*.html', recursive=True):
    rel = f[len(ROOT):-5]; rel = rel[:-6] if rel.endswith('/index') else rel
    if rel.endswith('_not-found') or rel.endswith('/_global-error'): continue
    pages[rel or '/'] = f
class P(HTMLParser):
    def __init__(s): super().__init__(); s.h = []; s.imgs = []; s.links = []; s.meta = {}; s.title = ''; s._t = False; s.ld = []; s._ld = False; s.canon = None; s.lang = None; s.ids = []
    def handle_starttag(s, t, a):
        a = dict(a)
        if t == 'html': s.lang = a.get('lang')
        if t == 'title': s._t = True
        if t == 'meta': s.meta[a.get('name') or a.get('property')] = a.get('content', '')
        if t == 'link' and a.get('rel') == 'canonical': s.canon = a.get('href')
        if t in ('h1', 'h2', 'h3', 'h4'): s.h.append(int(t[1]))
        if t == 'img': s.imgs.append(a)
        if t == 'a' and a.get('href'): s.links.append(a['href'])
        if t == 'script' and a.get('type') == 'application/ld+json': s._ld = True; s.ld.append('')
        if a.get('id'): s.ids.append(a['id'])
    def handle_endtag(s, t):
        if t == 'title': s._t = False
        if t == 'script': s._ld = False
    def handle_data(s, d):
        if s._t: s.title += d
        if s._ld: s.ld[-1] += d
issues = []; ok = 0
def bad(page, msg): issues.append(f'{page}: {msg}')
for page, f in sorted(pages.items()):
    p = P(); p.feed(open(f, encoding='utf8').read()); n0 = len(issues)
    if 'noindex' in p.meta.get('robots', ''): ok += 1; continue  # intentionally hidden pages
    d = p.meta.get('description', '')
    if not p.title.strip(): bad(page, 'missing <title>')
    elif len(p.title) > 70: bad(page, f'title {len(p.title)} chars (>70)')
    if not d: bad(page, 'missing meta description')
    elif not 50 <= len(d) <= 175: bad(page, f'description {len(d)} chars (want 50-175)')
    if p.h.count(1) != 1: bad(page, f'{p.h.count(1)} <h1> (want exactly 1)')
    if any(b - a > 1 for a, b in zip(p.h, p.h[1:])): bad(page, 'heading level skipped')
    exp = 'https://www.divimise.com' + ('' if page == '/' else page)
    if not p.canon: bad(page, 'missing canonical')
    elif p.canon.rstrip('/') != exp.rstrip('/') and 'motion-lab' not in page: bad(page, f'canonical {p.canon} != {exp}')
    if not p.meta.get('og:image'): bad(page, 'missing og:image')
    if not p.lang: bad(page, 'missing html lang')
    for i in p.imgs:
        if 'alt' not in i: bad(page, f"img without alt: {i.get('src', '')[:50]}")
    for j in p.ld:
        try: json.loads(j)
        except Exception: bad(page, 'invalid JSON-LD')
    for l in set(p.links):
        if l.startswith(('http', 'mailto:', 'tel:', '#', '/_next', '/images', '/gifs')) or re.search(r'\.(png|jpg|xml|ico|webm|gif|txt)$', l): continue
        path = l.split('#')[0].split('?')[0].rstrip('/') or '/'
        if path not in pages: bad(page, f'broken internal link {l}')
    if len(issues) == n0: ok += 1
print(f'{len(pages)} pages audited, {ok} clean, {len(issues)} issue(s)')
for i in issues: print(' -', i)
sys.exit(1 if issues else 0)
