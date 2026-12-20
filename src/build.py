"""Build saasuncle.com into _site/. Run: python src/build.py

Order matters: blog_export writes the shared pages (guides list, about, 404,
sitemap, robots), guide3 writes the article pages, hubs writes the homepage
and the hub pages after them so the search index sees the final articles,
updates writes the change log page, its feed and /record.json.
"""
import os, runpy, shutil, sys

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('SU_OUT') or os.path.join(os.path.dirname(SRC), '_site')
os.environ['SU_SRC'], os.environ['SU_OUT'] = SRC, OUT
sys.path.insert(0, SRC)   # so every step can import record.py, the one source for dates

shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(os.path.join(SRC, 'static'), OUT)
for step in ('blog_export.py', 'guide3.py', 'hubs.py', 'updates.py', 'browse.py', 'seo.py'):
    runpy.run_path(os.path.join(SRC, step), run_name='build')

pages = [os.path.join(r, f) for r, _, fs in os.walk(OUT) for f in fs if f.endswith('.html')]
bad = []
for p in pages:
    t = open(p, encoding='utf-8').read()
    import re
    for href in set(re.findall(r'href="(/[^"#?]*)', t)):
        target = OUT + href + ('index.html' if href.endswith('/') else '')
        if not os.path.exists(target):
            bad.append((os.path.relpath(p, OUT), href))
if bad:
    sys.exit('Broken internal links: %s' % bad)
print('Built %d pages into %s' % (len(pages), OUT))
