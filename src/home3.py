# SaaS Uncle homepage v3: one interactive answer panel, strict system, light motion.
import os, re, json, html as H
os.chdir(os.environ['SU_SRC'])
g = {'__name__': 'site'}
exec(open('site2.py').read(), g)
I, N, A, INK = g['I'], g['N'], g['A'], g['INK']
ANSWERS, CHANGES, SKIPS = g['ANSWERS'], g['CHANGES'], g['SKIPS']
OUT = os.environ['SU_OUT']
RC, REC = g['RC'], g['REC']   # every date comes from src/data/record.json
NAMES = {a['href'].strip('/').split('/')[-1]: a['short'].rstrip('?') for a in ANSWERS}
ISO = RC.last(REC, 'site'); CHECKED = RC.day(ISO)

def glue(html):
    def f(m):
        t = m.group(0)
        t = re.sub(r'(\$\d[\d,.]*) a (month|year)', '\\1\u00a0a\u00a0\\2', t)
        t = re.sub(r'(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec|November|December)( \d{4})?', lambda d: d.group(0).replace(' ', '\u00a0'), t)
        return t
    html = uncle(html)
    head, body = html.split('<body>', 1)
    body, tail = body.rsplit('<script>', 1)
    return head + '<body>' + re.sub(r'>[^<]+<', f, body) + '<script>' + tail
def ic(p, s=20, w=2):
    return '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (s, s, w, p)
IC = dict(
    right='<path d="M5 12h14M13 6l6 6-6 6"/>', search='<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>',
    menu='<path d="M4 7h16M4 12h16M4 17h16"/>', close='<path d="M6.5 6.5l11 11M17.5 6.5l-11 11"/>',
    link='<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>')

def face(mood='good', sz=56):
    brows = {'good': 'M70 55q12-5 24 0M106 55q12-5 24 0', 'unsure': 'M70 56h24M106 52q12-8 24-3', 'skip': 'M70 56h24M106 56h24'}[mood]
    mouth = {'good': 'M90 108q9 6 20-2', 'unsure': 'M91 110l18-3', 'skip': 'M92 111h16'}[mood]
    sw = 'fill="#fff" stroke="%s" stroke-width="5"' % INK
    eyes = '<path d="M74 75h16M110 75h16" stroke="%s" stroke-width="3.5"/><g class="pu"><path d="M78 75a4 4 0 0 0 8 0z" fill="%s"/><path d="M114 75a4 4 0 0 0 8 0z" fill="%s"/></g>' % (INK, INK, INK)
    body = ''.join([
        '<rect x="80" y="110" width="40" height="40" rx="8" fill="%s"/>' % N[700],
        '<g transform="rotate(-4 100 124)">',
        '<circle cx="62" cy="84" r="8" %s/><circle cx="138" cy="84" r="8" %s/>' % (sw, sw),
        '<rect x="62" y="34" width="76" height="90" rx="34" fill="#fff"/>',
        '<path d="M60 90C66 98 76 102 84 100C90 92 110 92 116 100C124 102 134 98 140 90V130H60Z" fill="%s" clip-path="url(#uh)"/>' % N[300],
        '<rect x="62" y="34" width="76" height="90" rx="34" fill="none" stroke="%s" stroke-width="5"/>' % INK,
        '<path d="M60 70V56C58 34 68 14 90 10C114 3 145 16 142 46V70C140 58 134 51 126 48C112 45 98 44 88 35C82 42 72 46 66 53C62 58 60 64 60 70Z" fill="%s" stroke="%s" stroke-width="5"/>' % (N[300], INK),
        '<path d="M90 33C100 21 116 17 132 25M102 40C111 32 123 30 136 37" stroke="%s" stroke-width="3"/>' % N[500],
        '<circle cx="82" cy="76" r="14" fill="%s" stroke="%s" stroke-width="5"/><circle cx="118" cy="76" r="14" fill="%s" stroke="%s" stroke-width="5"/>' % (I[100], INK, I[100], INK),
        '<path d="M96 74q4-3 8 0" stroke="%s" stroke-width="5"/>' % INK, eyes,
        '<path d="%s" stroke="%s" stroke-width="5"/>' % (brows, INK), '<path d="%s" stroke="%s" stroke-width="4.5"/>' % (mouth, INK), '</g>'])
    return '<span class="face" style="width:%dpx;height:%dpx"><svg width="%d" height="%d" viewBox="42 4 116 116" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s%s</svg></span>' % (sz, sz, sz, sz, g['UDEFS'], body)

def sig(mood='good', sz=22):
    return face(mood, sz).replace('class="face"', 'class="sg"', 1)
def uncle(html):
    """Uncle is the face of the brand, subtly: a small face wherever he speaks, with the expression of his read."""
    html = html.replace('<span>Uncle says: ', '<span class="us">' + sig() + 'Uncle says: ')
    for w, k, m in (('Good pick', 'k1', 'good'), ('Not sure', 'k3', 'unsure'), ('Skip it', 'k2', 'skip')):
        html = html.replace('<b class="vk %s">%s</b>' % (k, w), '<b class="vk %s fv">%s%s</b>' % (k, sig(m, 20), w))
    html = html.replace('<h3><span class="sk">', '<h3>' + sig('skip') + '<span class="sk">')
    html = html.replace('<p class="none2" hidden>', '<p class="none2" hidden>' + sig('unsure'))
    html = html.replace('<li class="none">Uncle has no answer', '<li class="none">' + sig('unsure') + 'Uncle has no answer')
    html = html.replace('<button id="rb" class="off" aria-haspopup="dialog"><span>', '<button id="rb" class="off" aria-haspopup="dialog">' + sig() + '<span>')
    return html
def stamp(cls='', ago=1, key='site'):
    return RC.stamp(REC, key, cls, ago)

slug = lambda a: a['href'].strip('/').split('/')[-1]
tabs = ''.join('<button role="tab" id="t-%s" aria-controls="%s" aria-selected="%s" tabindex="%s">%s</button>' % (
    slug(a), slug(a), 'true' if i == 0 else 'false', '0' if i == 0 else '-1', a['short']) for i, a in enumerate(ANSWERS[:3]))
def panel(i, a):
    row = lambda k, v: '<div><dt>%s</dt><dd>%s</dd></div>' % (k, v)
    return ''.join([
        '<div role="tabpanel" id="%s" aria-labelledby="t-%s"%s>' % (slug(a), slug(a), '' if i == 0 else ' hidden'),
        '<div class="ph">%s<div><p class="q">%s</p><p class="pr"><span class="pick"><span>%s</span></span> <span class="price">%s</span></p></div></div>' % (face(a['mark']), a['q'], a['pick'], a['price']),
        '<dl>%s%s%s</dl>' % (row('Why', a['why']), row('The catch', a['catch']), row('The way out', a['out'])),
        '<p class="note"><b>One more thing from Uncle.</b> %s</p>' % a['more'],
        '<div class="pf"><a class="go" href="%s">Read the full answer%s</a><button class="cp" data-copy="#%s" aria-label="Copy link to this answer">%s<span>Copy link</span></button>%s</div>' % (a['href'], ic(IC['right']), slug(a), ic(IC['link'], 18), stamp('', 0, 'guide:' + slug(a))),
        '</div>'])
panels = ''.join(panel(i, a) for i, a in enumerate(ANSWERS[:3]))

chip = {'changed': ('k1', 'Verdict changed'), 'unchanged': ('k2', 'Verdict holds'), 'watching': ('k3', 'Watching')}
def isod(d):
    dd, m, y = d.split(); return '%s-%02d-%02d' % (y, ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'].index(m) + 1, int(dd))
chg = RC.log_items(REC, RC.entries(REC, kind='vendor'), copy='home', icon=ic(IC['link'], 18))
skip = ''.join('<li data-rv style="--d:%dms"><h3><span class="sk">%s</span></h3><p>%s</p><a href="%s">Details<span class="vh"> on %s</span></a></li>' % (i * 60, t, why, href, t) for i, (t, why, href) in enumerate(SKIPS))
mistakes = [
    ('Upgrading after one bad day', 'One wall in a busy week is not a pattern. Track a normal week before you pay $80 more a month.'),
    ('Picking by the price per token', 'The cheap model can cost more per finished job. Count the job, not the token.'),
    ('Leaving a plan you cannot get back', 'Old plans are often the better deal. Check what you would lose before you switch.')]
trust = [
    ('Every answer is dated', 'If we have not checked in 90 days, the page says so.'),
    ('Money cannot buy a pick', 'Any sponsor will be labelled and kept apart from the verdict.'),
    ('Corrections stay up', 'When Uncle gets one wrong, the fix is dated and stays on the page.'),
    ('The way out comes first', 'Every pick says what it costs to leave, before you sign up.')]

steps = [
    ('Start with a question', 'Which plan, which model, which tool. We cover the ones that eat an evening.'),
    ('We do the reading', 'Pricing pages, changelogs, help docs, terms and what real users report. Then we check again within 30 days.'),
    ('You get a recommendation', 'One recommendation for your situation, with the price, the catch and the way out. It is dated, so you know how fresh it is.')]
mock = ['Pro vs Max, a 2025 guide', 'Is Max worth it? 214 replies', 'Best AI plans, sponsored', 'Pricing', 'I tried every plan, video', 'Usage limits explained',
        'Max 20x review', 'Hit my limit again', 'Top 10 AI tools', 'Plan calculator', 'Pricing, cached copy', 'Reply 87 of 214']
HUBS = [('AI assistants', '/ai-assistants/'), ('AI coding tools', '/ai-coding-tools/'), ('MCP servers', '/mcp-servers/'), ('Work software', '/work-software/'), ('Cancel guides', '/cancel/')]
# search index: guides, guide sections, changes, skip list
idx = []
for t, h in HUBS:
    idx.append([t, 'Every answer on this topic', h, 'Topic'])
idx.append(['What changed', 'Every change, and when each topic was last checked', '/updates/', 'Topic'])
for a in ANSWERS:
    idx.append([a['q'], 'Uncle says: ' + a['pick'], a['href'], 'Guide'])
for a in ANSWERS:
    t = open(OUT + a['href'] + 'index.html').read()
    for i, h in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', t):
        h = H.unescape(re.sub('<[^>]+>', '', h))
        if h not in ('The short answer', 'You can ignore these', 'Questions people ask', 'What users say', 'More short answers from Uncle'):
            idx.append([h, a['short'], a['href'] + '#' + i, 'In a guide'])
for d, what, k, mean, href in CHANGES:
    idx.append([what, d + ' · ' + chip[k][1], '/#c-' + isod(d), 'Change'])
for t, why, href in SKIPS:
    idx.append([t, 'Skip list: ' + why, href, 'Skip'])

CSS = open('home3.css').read().replace('INK', INK).replace('I500', I[500]).replace('I100', I[100]).replace('I600', I[600]) \
    .replace('N50', N[50]).replace('N100', N[100]).replace('N200', N[200]).replace('N300', N[300]).replace('N400', N[400]) \
    .replace('N600', N[600]).replace('N700', N[700]).replace('A100', A[100]).replace('A800', A[800])
CSS += open('record.css').read()
RJS = open('record.js').read().replace('__REC__', json.dumps(RC.public(REC), separators=(',', ':')))
JS = open('home3.js').read().replace('__IDX__', json.dumps(idx, ensure_ascii=False, separators=(',', ':'))) + RJS

nav = ''.join('<a href="%s">%s</a>' % (h, t) for t, h in [('Guides', '/guides/'), ('How it works', '#tabs'), ('What changed', '#changed'), ('About', '/about/')])
desc = 'SaaS Uncle is a directory of straight answers about software. One recommendation for your situation, the price, the catch and the way out. Every answer is dated and checked again.'
ld = {'@context': 'https://schema.org', '@graph': [{'@type': 'WebSite', 'name': 'SaaS Uncle', 'url': 'https://saasuncle.com/'}, {'@type': 'Organization', 'name': 'SaaS Uncle', 'url': 'https://saasuncle.com/', 'logo': 'https://saasuncle.com/favicon.svg'}]}

page = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SaaS Uncle: software recommendations for your situation</title>
<meta name="description" content="%(desc)s">
<meta name="robots" content="noindex">
<link rel="canonical" href="https://saasuncle.com/">
<meta property="og:title" content="SaaS Uncle: software recommendations for your situation">
<meta property="og:description" content="%(desc)s">
<meta property="og:type" content="website">
<meta property="og:url" content="https://saasuncle.com/">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/geist.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.className='js'</script>
<script type="application/ld+json">%(ld)s</script>
<style>%(css)s</style>
</head>
<body>
<a class="skipl" href="#main">Skip to the answers</a>
<header id="hd"><div class="wrap hd">
<a class="logo" href="/" aria-label="SaaS Uncle home">%(logo)s</a>
<nav class="nv" aria-label="Main">%(nav)s</nav>
<div class="ha">
<button class="sb" data-search aria-label="Search">%(isearch)s<span>Search</span><kbd>/</kbd></button>
<a class="btn sm dk" href="#answers">Get the answers</a>
<button class="mb" data-menu aria-label="Open menu">%(imenu)s</button>
</div></div></header>

<main id="main">
<section class="wrap hero">
<div class="hl">
<h1><span class="ln"><span>We recommend</span></span> <span class="ln"><span>software for</span></span> <span class="ln"><span>your situation.</span></span></h1>
<p class="lead">SaaS Uncle is a directory of straight answers about software. For questions like which plan, which model or which tool, you get a recommendation based on your situation and requirements, with the price, the catch and the way out. Every answer is dated and checked again.</p>
<div class="hc"><a class="btn" href="/guides/">See the answers%(iright)s</a>%(stamp_hero)s</div>
%(pulse)s
</div>
<div class="panel" id="answers" data-swipe>
<div class="tabs" role="tablist" aria-label="Three real answers. Pick a question.">%(tabs)s</div>
%(panels)s
</div>
</section>

<section class="wrap how" aria-label="How it works"><ol>%(steps)s</ol></section>

<section class="wrap ch" id="tabs">
<div class="ct" data-rv><h2>You open one tab to check a price. An hour later you have twelve.</h2>
<p class="lead">Reviews, forum threads, a video, a pricing page that may be old. Everyone has an opinion and no two of them agree.</p>
<p class="wd"><b>What Uncle does.</b> He reads all of it and gives you one recommendation, with the price, the catch and the way out.</p></div>
<div class="cv">
<div class="bw" data-rv aria-hidden="true"><div class="tbs">%(mock)s</div><p class="bwn">12 tabs. 1 hour. No answer.</p></div>
<div class="arrow" data-rv aria-hidden="true">%(idown)s</div>
<div class="ql" data-rv>%(qlist)s</div>
</div>
</section>

<section class="wrap ch" id="changed">
<div class="ct" data-rv><h2>The page you trusted was written before the price changed.</h2>
<p class="lead">Software changes its prices, its plans and even its name every few weeks. Most comparison pages never go back to fix it.</p>
<p class="wd"><b>What Uncle does.</b> Every answer shows the day it was checked. Every change is logged, with what it does to the verdict.</p></div>
<div class="cv">
<div class="cmp" data-rv>
<div class="old"><h3>What an old page still says</h3><p class="big">Cursor Pro, $20 a month</p><p>Claude models included in the price.</p><p class="foot">No date on the page</p></div>
<div class="new"><h3>What is true today</h3><p class="big">Grok Build Premium, $30 a month</p><p>Renamed on 30 November. Claude is billed on top.</p><p class="foot">%(stamp_plain)s</p></div>
</div>
<div class="fl" role="group" aria-label="Filter changes" data-rv><button class="fc" data-f="all" aria-pressed="true">All changes</button><button class="fc" data-f="changed" aria-pressed="false">Verdict changed</button><button class="fc" data-f="watching" aria-pressed="false">Watching</button></div>
<ol class="chg">%(chg)s</ol>
<button class="more" data-more hidden>Show all %(nchg)d changes</button>
<p><a class="all" href="/updates/">See the full record</a></p>
</div>
</section>

<section class="wrap ch" id="skip">
<div class="ct" data-rv><h2>Half the options were never worth your evening.</h2>
<p class="lead">Renamed plans, workarounds that break the rules, settings that burn money. They fill the search results and eat your time.</p>
<p class="wd"><b>What Uncle does.</b> He keeps a skip list, with a fair reason for each one, so you can stop reading about them.</p></div>
<div class="cv"><ul class="skip">%(skip)s</ul></div>
</section>

<section class="band" id="catch"><div class="wrap ch">
<div class="ct"><div data-rv><h2>Nobody mentions the catch until after you pay.</h2>
<p class="lead">Uncle has paid for the plan he never used, signed the yearly deal he could not leave, and moved to the tool that got bought a month later.</p>
<p class="wd"><b>What Uncle does.</b> Every answer ends with one more thing: the mistake he would avoid if he were you.</p>
<p><a class="btn wh" href="/about/">How we check every answer%(iright)s</a></p></div></div>
<div class="cv"><div class="mh" data-rv>%(face)s<h3>Three mistakes he sees most</h3></div><ul class="mis">%(mis)s</ul></div>
</div></section>

<section class="wrap ch" id="trust">
<div class="ct" data-rv><h2>Who pays for this? Today, nobody.</h2>
<p class="lead">There are no sponsors and no paid links on the site yet. If that changes, they will be labelled and kept apart from the verdict.</p></div>
<div class="cv"><ul class="trust">%(trust)s</ul></div>
</section>

<section class="wrap end"><div class="et" data-rv><h2>We keep up so you can decide.</h2>
<p class="lead">Start with a question you have this week. Each answer takes a minute to read and leaves the decision with you.</p>
<p><a class="btn" href="/guides/">Read the answers%(iright)s</a></p></div><div class="bu" data-rv>%(ufull)s</div></section>
</main>

<footer class="wrap ft"><div class="fi">
<div class="fa"><a class="logo" href="/" aria-label="SaaS Uncle home">%(logo)s</a><p>We keep up so you can decide. Every answer is dated. Sponsored listings will always be labelled. Uncle is a drawing. The checks are automated, and a person approves every change to an answer.</p></div>
<nav aria-label="Topics">%(topics)s</nav>
<nav aria-label="Answers"><a href="/guides/">Guides</a><a href="/updates/">What changed</a><a href="#skip">Skip list</a></nav>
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
<a class="btn" href="#answers">Get the answers%(iright)s</a>
</div></dialog>
<div class="vh" aria-live="polite" id="live"></div>
<script>%(js)s</script>
</body>
</html>
''' % dict(pulse=RC.pulse(REC, 'site'), foot=RC.footline(REC), topics=''.join('<a href="%s">%s</a>' % (h, t) for t, h in HUBS), desc=desc, ld=json.dumps(ld), css=CSS, js=JS, logo=g['lockup'](32, 22), nav=nav, tabs=tabs, panels=panels, chg=chg, nchg=len(CHANGES), skip=skip,
           isearch=ic(IC['search']), imenu=ic(IC['menu'], 24), iright=ic(IC['right']), iclose=ic(IC['close'], 24), stamp_hero=stamp('tilt'), face=face('good', 56), stamp_plain=stamp('', 0), idown=ic('<path d="M12 5v14M6 13l6 6 6-6"/>', 28),
           steps=''.join('<li data-rv style="--d:%dms"><h3><span class="num">%d</span>%s</h3><p>%s</p></li>' % (i * 60, i + 1, t, b) for i, (t, b) in enumerate(steps)),
           mock=''.join('<span style="--d:%dms">%s</span>' % (200 + i * 45, t) for i, t in enumerate(mock)),
           qlist=''.join('<a href="%s"><span><b>%s</b><span>Uncle says: <strong>%s</strong>, %s</span></span>%s</a>' % (a['href'], a['short'], a['pick'], a['price'][0].lower() + a['price'][1:], ic(IC['right'], 24)) for a in ANSWERS),
           ufull=g['ufull'](300, 'good', label='Uncle, standing with his hands in his pockets'),
           mis=''.join('<li data-rv style="--d:%dms"><h3>%s</h3><p>%s</p></li>' % (i * 60, t, b) for i, (t, b) in enumerate(mistakes)),
           trust=''.join('<li data-rv style="--d:%dms"><h3>%s</h3><p>%s</p></li>' % (i * 60, t, b) for i, (t, b) in enumerate(trust)))

# inline style attrs from lockup use fixed sizes; fine. Guard the writing rules.
txt = re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>', ' ', page, flags=re.S)
assert not any(c in txt for c in ['\u2014', '\u2013', '!']), 'banned char'
page = glue(page)
open(OUT + '/index.html', 'w').write(page)
os.makedirs(OUT + '/fonts', exist_ok=True)
import shutil
shutil.copy('static/fonts/geist.woff2', OUT + '/fonts/geist.woff2')
shutil.copy('static/fonts/geist-mono.woff2', OUT + '/fonts/geist-mono.woff2')
print('html', len(page), 'css', len(CSS), 'js', len(JS), 'idx', len(idx))
