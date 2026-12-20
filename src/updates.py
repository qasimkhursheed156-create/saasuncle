# SaaS Uncle "What changed" page: the desks, the full change log, its feed and /record.json.
import os, re, json, html as H
os.chdir(os.environ['SU_SRC'])
h3 = {'__name__': 'home3'}
exec(open('home3.py').read(), h3)
g, ic, IC, OUT, HUBS, RC, REC = h3['g'], h3['ic'], h3['IC'], h3['OUT'], h3['HUBS'], h3['RC'], h3['REC']
URL = '/updates/'
TITLE = 'What changed: SaaS Uncle'
DESC = 'Every change to a price, a plan or a name that Uncle has logged, what it did to the verdict, and when each topic was last checked.'

XCSS = '''
.hh{display:flex;flex-direction:column;gap:24px;align-items:flex-start;padding-top:48px;padding-bottom:72px}
.hh h1{max-width:960px}.hh .lead{max-width:680px}
.how.ck{padding-top:96px;position:relative}
.how.ck::before{content:"";position:absolute;top:0;left:var(--pad);right:var(--pad);height:1px;background:var(--g100)}
.how.ck h2{margin-bottom:32px}
@media (max-width:599px){.hh{padding-top:24px;padding-bottom:56px;gap:16px}.how.ck{padding-top:56px}.how.ck h2{margin-bottom:24px}}
'''
XJS = '''
(()=>{const d=document,$=s=>d.querySelector(s),$$=s=>[...d.querySelectorAll(s)],rows=$$('#log .chg li'),fcs=$$('#log [data-f]'),sel=$('#log select'),more=$('#log [data-more]'),none=$('#log .none2');let f='all',open=false;
const paint=()=>{let n=0;rows.forEach(r=>{const ok=(f==='all'||r.dataset.k===f)&&(sel.value==='all'||r.dataset.t===sel.value);r.hidden=!ok||(!open&&n>=12);if(ok)n++});
  none.hidden=n>0;more.hidden=n<=12;more.textContent=open?'Show fewer':'Show all '+n+' changes';more.setAttribute('aria-expanded',open)};
fcs.forEach(b=>b.addEventListener('click',()=>{f=b.dataset.f;fcs.forEach(x=>x.setAttribute('aria-pressed',x===b));paint()}));
sel.addEventListener('change',paint);more.addEventListener('click',()=>{open=!open;paint()});
if(/^#c-/.test(location.hash)){open=true}paint();if(open){const t=$(location.hash);t&&t.scrollIntoView()}
$$('[data-cp]').forEach(b=>b.addEventListener('click',()=>{const u=location.origin+location.pathname+b.dataset.cp,l=b.getAttribute('aria-label');
  (navigator.clipboard?navigator.clipboard.writeText(u):Promise.reject()).then(()=>{b.setAttribute('aria-label','Link copied');setTimeout(()=>b.setAttribute('aria-label',l),1600)},()=>prompt('Copy this link',u))}));
})();
'''
CSS = h3['CSS'] + XCSS
JS = open('hub.js').read().replace('__IDX__', json.dumps(h3['idx'], ensure_ascii=False, separators=(',', ':'))) + h3['RJS'] + XJS
logo = g['lockup'](32, 22)

desks = REC['desks']
board = ''.join('<a href="%s"><span class="bn"><b>%s</b><span>%d topics</span></span>%s</a>' % (d['hub'], d['name'], d['topics'], RC.pulse(REC, 'desk:' + k, row=True)) for k, d in desks.items())
twice = ' Checks run twice a day.' if REC['feed'] == 'desks' else ''
steps = [('A desk spots it', 'It compares each answer with the maker\u2019s own pricing page, changelog, help docs and terms.'),
         ('A person approves it', 'Nothing on an answer changes until a person has read the proposed edit and its source.'),
         ('Everything moves together', 'The edit and its log entry go out in one update, and every page takes its date from the same record.')]
ld = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'CollectionPage', 'name': 'What changed', 'description': DESC, 'url': 'https://saasuncle.com' + URL, 'dateModified': RC.modified(REC, URL)},
    {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://saasuncle.com/'}, {'@type': 'ListItem', 'position': 2, 'name': 'What changed', 'item': 'https://saasuncle.com' + URL}]}]}

SHELL = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="robots" content="noindex">
<link rel="canonical" href="https://saasuncle.com%(url)s">
%(head)s<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:type" content="website">
<meta property="og:url" content="https://saasuncle.com%(url)s">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/geist.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.className='js'</script>
<script type="application/ld+json">%(ld)s</script>
<style>%(css)s</style>
</head>
<body>
<a class="skipl" href="#main">%(skip)s</a>
<header id="hd"><div class="wrap hd">
<a class="logo" href="/" aria-label="SaaS Uncle home">%(logo)s</a>
<nav class="nv" aria-label="Main">%(nav)s</nav>
<div class="ha">
<button class="sb" data-search aria-label="Search">%(isearch)s<span>Search</span><kbd>/</kbd></button>
<a class="btn sm dk" href="/#answers">Get the answers</a>
<button class="mb" data-menu aria-label="Open menu">%(imenu)s</button>
</div></div></header>

<main id="main">
%(main)s</main>

<footer class="wrap ft"><div class="fi">
<div class="fa"><a class="logo" href="/" aria-label="SaaS Uncle home">%(logo)s</a><p>We keep up so you can decide. Every answer is dated. Sponsored listings will always be labelled. Uncle is a drawing. The checks are automated, and a person approves every change to an answer.</p></div>
<nav aria-label="Topics">%(topics)s</nav>
<nav aria-label="Answers"><a href="/guides/">Guides</a><a href="/updates/">What changed</a><a href="/#skip">Skip list</a></nav>
<nav aria-label="Company"><a href="/about/">About</a><a href="/about/#check">How we check</a><a href="/about/#money">How we make money</a></nav>
</div><p class="cr"><span>2026 SaaS Uncle</span><span>%(foot)s</span></p></footer>

<dialog id="sd" aria-label="Search"><div class="sdi">
<div class="sr">%(isearch)s<input id="sq" type="search" placeholder="Search answers, changes and the skip list" autocomplete="off" aria-controls="sl" aria-label="Search"><button class="x" data-close aria-label="Close search">%(iclose)s</button></div>
<ul id="sl" role="listbox" aria-label="Results"></ul>
<p class="sh2"><kbd>&uarr;</kbd><kbd>&darr;</kbd> to move, <kbd>Enter</kbd> to open, <kbd>Esc</kbd> to close</p>
</div></dialog>
<dialog id="md" aria-label="Menu"><div class="mdi">
<div class="mt"><a class="logo" href="/" aria-label="SaaS Uncle home">%(logo)s</a><button class="x" data-close aria-label="Close menu">%(iclose)s</button></div>
<nav aria-label="Menu">%(nav)s</nav>
<a class="btn" href="/#answers">Get the answers%(iright)s</a>
</div></dialog>
<script>%(js)s</script>
</body>
</html>
'''

def shell(title, desc, url, ld, css, js, main, skip, head=''):
    """The page frame every newer page shares: header, footer, search and menu."""
    nav = ''.join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == url else '', t) for t, h in [('Guides', '/guides/'), ('How it works', '/#tabs'), ('What changed', '/updates/'), ('About', '/about/')])
    page = SHELL % dict(title=H.escape(title), desc=H.escape(desc), url=url, ld=json.dumps(ld, ensure_ascii=False), css=css, js=js, logo=logo, nav=nav, main=main, skip=skip, head=head,
                        isearch=ic(IC['search']), imenu=ic(IC['menu'], 24), iright=ic(IC['right']), iclose=ic(IC['close'], 24), foot=RC.footline(REC),
                        topics=''.join('<a href="%s">%s</a>' % (h, t) for t, h in HUBS))
    txt = re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>', ' ', page, flags=re.S)
    assert not any(c in txt for c in ['\u2014', '\u2013', '!']), 'banned char'
    return h3['glue'](page)

MAIN = '''<section class="wrap hh">
<h1><span class="ln"><span>What changed.</span></span></h1>
<p class="lead">Software changes its prices, its plans and even its name every few weeks. This is the record of what moved, what it did to each verdict, and when every topic was last checked.</p>
<div class="hc">%(stamp)s</div>
%(pulse)s
</section>

<section class="wrap ch" id="desks">
<div class="ct" data-rv><h2>%(ndesks)d desks, one for each topic.</h2>
<p class="lead">Each desk checks its topics against the makers\u2019 own pricing pages, changelogs, help docs and terms.%(twice)s</p>
<p class="wd"><b>How to read the marks.</b> Each mark is one check. A tall dark mark found something. A short grey one found that nothing had moved.</p></div>
<div class="cv"><div class="bd" data-rv>%(board)s</div></div>
</section>

<section class="wrap ch" id="log">
<div class="ct" data-rv><h2>Every change, and what it does to the verdict.</h2>
<p class="lead">A change can flip a pick, leave it standing or go on the watch list. Each one is dated, and it stays here.</p></div>
<div class="cv">
<div class="fl" role="group" aria-label="Filter changes" data-rv><button class="fc" data-f="all" aria-pressed="true">All changes</button><button class="fc" data-f="changed" aria-pressed="false">Verdict changed</button><button class="fc" data-f="watching" aria-pressed="false">Watching</button>
<select aria-label="Filter by topic"><option value="all">All topics</option>%(opts)s</select></div>
<ol class="chg">%(log)s</ol>
<p class="none2" hidden>Nothing logged for that yet.</p>
<button class="more" data-more hidden></button>
</div>
</section>

<section class="wrap how ck"><h2 data-rv>How a change reaches a page</h2><ol>%(steps)s</ol></section>

<section class="wrap end"><div class="et" data-rv><h2>We keep up so you can decide.</h2>
<p class="lead">Every answer gives one recommendation for a stated situation, with the price, the catch and the way out. Each one is dated and checked again.</p>
<p><a class="btn" href="/guides/">See all the answers%(iright)s</a></p></div><div class="bu" data-rv>%(ufull)s</div></section>
''' % dict(iright=ic(IC['right']),
           stamp=RC.stamp(REC, 'site', 'tilt'), pulse=RC.pulse(REC, 'site'), ndesks=len(desks), twice=twice, board=board,
           opts=''.join('<option value="%s">%s</option>' % (k, d['name']) for k, d in desks.items()),
           log=RC.log_items(REC, REC['log'], copy='page', icon=ic(IC['link'], 18), names=h3['NAMES']),
           steps=''.join('<li data-rv style="--d:%dms"><h3><span class="num">%d</span>%s</h3><p>%s</p></li>' % (i * 60, i + 1, t, b) for i, (t, b) in enumerate(steps)),
           ufull=g['ufull'](300, 'good', label='Uncle, standing with his hands in his pockets'))
page = shell(TITLE, DESC, URL, ld, CSS, JS, MAIN, 'Skip to the changes', '<link rel="alternate" type="application/atom+xml" title="SaaS Uncle: what changed" href="/updates/feed.xml">\n')
os.makedirs(OUT + URL, exist_ok=True)
open(OUT + URL + 'index.html', 'w').write(page)

# the feed, for people and tools that want the changes without visiting
x = lambda s: H.escape(H.unescape(s), quote=False)
feed = ['<?xml version="1.0" encoding="utf-8"?>', '<feed xmlns="http://www.w3.org/2005/Atom">', '<title>SaaS Uncle: what changed</title>',
        '<link href="https://saasuncle.com/updates/"/>', '<link rel="self" href="https://saasuncle.com/updates/feed.xml"/>', '<id>https://saasuncle.com/updates/</id>',
        '<updated>%sT00:00:00Z</updated>' % max(e['date'] for e in REC['log']), '<author><name>SaaS Uncle</name></author>']
for e in REC['log']:
    u = 'https://saasuncle.com/updates/#' + RC.eid(REC, e)
    feed.append('<entry><title>%s</title><link href="%s"/><id>%s</id><updated>%sT00:00:00Z</updated><summary>%s. %s</summary></entry>' % (x(e['what']), u, u, e['date'], RC.EFFECT[e['effect']][1], x(e['mean'])))
open(OUT + URL + 'feed.xml', 'w', encoding='utf-8').write('\n'.join(feed + ['</feed>', '']))

# what open pages read to stay in step
open(OUT + '/record.json', 'w', encoding='utf-8').write(json.dumps(RC.public(REC), separators=(',', ':')))
print(URL, len(page), 'log', len(REC['log']))
