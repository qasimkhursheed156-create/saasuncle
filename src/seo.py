"""Last build step. One place for everything a search engine reads.

Runs over the finished _site folder, so no template can drift:
- sets the robots tag on every page (index, except the 404 page and any hub
  that has no published guide yet, which stays noindex until it has one)
- adds the share image and social tags
- adds the image and logo to structured data
- rewrites sitemap.xml so it lists exactly the indexable pages
- writes the IndexNow key file
- stops the build if an indexable page breaks a basic rule
"""
import os, re, sys, json, glob
SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(SRC), '_site')
SITE = 'https://saasuncle.com'
IMG = SITE + '/og.png'
LOGO = SITE + '/logo.png'
INDEXNOW = '7c1e4b9a2f6d4e0b8a35d9c61f20e7ab'
HUBS = ['/ai-assistants/', '/ai-coding-tools/', '/mcp-servers/', '/work-software/', '/cancel/']
NOINDEX = '<meta name="robots" content="noindex">'
INDEX = '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">'
SOCIAL = ('<meta property="og:image" content="%s">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
          '<meta property="og:image:alt" content="SaaS Uncle. We keep up so you can decide.">\n<meta property="og:site_name" content="SaaS Uncle">\n<meta property="og:locale" content="en_US">\n'
          '<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="%s">\n'
          '<link rel="alternate" type="application/atom+xml" title="SaaS Uncle: what changed" href="/updates/feed.xml">\n') % (IMG, IMG)

def url_of(f):
    rel = os.path.relpath(f, OUT).replace(os.sep, '/')
    return '/' + rel[:-len('index.html')] if rel.endswith('index.html') else '/' + rel

def fix_ld(m):
    d = json.loads(m.group(1))
    for x in d.get('@graph', [d]):
        if x.get('@type') == 'Article':
            x['image'] = IMG
            x['publisher']['logo'] = {'@type': 'ImageObject', 'url': LOGO, 'width': 512, 'height': 512}
        if x.get('@type') == 'Organization':
            x['logo'] = LOGO
        if x.get('@type') == 'WebSite':
            x['publisher'] = {'@type': 'Organization', 'name': 'SaaS Uncle', 'url': SITE + '/'}
    return '<script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False)

pages, errs, seen_t, seen_d = {}, [], {}, {}
for f in sorted(glob.glob(OUT + '/**/*.html', recursive=True)):
    u = url_of(f)
    t = open(f, encoding='utf-8').read()
    if t.count(NOINDEX) != 1: errs.append('%s: expected one robots tag from the template' % u)
    thin = u in HUBS and not re.search(r'href="/guides/[a-z0-9-]+/"', t)
    idx = u != '/404.html' and not thin
    t = t.replace(NOINDEX, INDEX if idx else '<meta name="robots" content="noindex,follow">')
    m = re.search(r'<meta property="og:url" content="[^"]*">\n', t)
    if not m: errs.append('%s: no og:url' % u)
    else: t = t[:m.end()] + SOCIAL + t[m.end():]
    t = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix_ld, t, count=1, flags=re.S)
    open(f, 'w', encoding='utf-8').write(t)
    pages[u] = idx
    if not idx: continue
    g = lambda p: (re.search(p, t, re.S) or [None, ''])[1]
    title, desc, canon = g(r'<title>(.*?)</title>'), g(r'<meta name="description" content="(.*?)"'), g(r'<link rel="canonical" href="(.*?)"')
    if not 15 <= len(title) <= 65: errs.append('%s: title is %d characters (15 to 65)' % (u, len(title)))
    if not 70 <= len(desc) <= 160: errs.append('%s: description is %d characters (70 to 160)' % (u, len(desc)))
    if canon != SITE + u: errs.append('%s: canonical is %s' % (u, canon))
    if len(re.findall(r'<h1[ >]', t)) != 1: errs.append('%s: needs exactly one h1' % u)
    if '<html lang="en">' not in t: errs.append('%s: no lang' % u)
    if title in seen_t: errs.append('%s: same title as %s' % (u, seen_t[title]))
    if desc in seen_d: errs.append('%s: same description as %s' % (u, seen_d[desc]))
    seen_t[title], seen_d[desc] = u, u
    for h in set(re.findall(r'href="(/[^"#?]*)', t)):
        p = os.path.join(OUT, h.lstrip('/'))
        if not (os.path.isfile(p) or os.path.isfile(os.path.join(p, 'index.html'))): errs.append('%s: broken link to %s' % (u, h))

sm = open(OUT + '/sitemap.xml', encoding='utf-8').read()
rows = re.findall(r'  <url><loc>%s(/[^<]*)</loc>.*?</url>\n' % re.escape(SITE), sm)
for u in rows:
    if not pages.get(u): sm = re.sub(r'  <url><loc>%s</loc>.*?</url>\n' % re.escape(SITE + u), '', sm)
for u, idx in pages.items():
    if idx and u not in rows: errs.append('%s: indexable but not in the sitemap' % u)
open(OUT + '/sitemap.xml', 'w', encoding='utf-8').write(sm)
open(OUT + '/%s.txt' % INDEXNOW, 'w').write(INDEXNOW)
open(OUT + '/.nojekyll', 'w').write('')
for f in ('og.png', 'logo.png'):
    if not os.path.isfile(os.path.join(OUT, f)): errs.append('missing /%s' % f)
if errs:
    print('SEO check failed:\n  ' + '\n  '.join(errs)); sys.exit(1)
print('seo: %d indexable, %d held back (%s)' % (sum(pages.values()), len(pages) - sum(pages.values()), ', '.join(u for u, i in pages.items() if not i)))
