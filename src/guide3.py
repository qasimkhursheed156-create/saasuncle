# SaaS Uncle article page: the reading experience, in the homepage design system.
import os, re, json, html as H
os.chdir(os.environ['SU_SRC'])
h3 = {'__name__': 'home3'}
exec(open('home3.py').read(), h3)
g, ic, IC, OUT, ANSWERS, HUBS, face, glue = h3['g'], h3['ic'], h3['IC'], h3['OUT'], h3['ANSWERS'], h3['HUBS'], h3['face'], h3['glue']
be = {'__name__': 'be'}
exec(open('blog_export.py').read().split('\nfor p in POSTS:')[0], be)
POSTS, SRC, prep, render, faqs, crumbs, uplink = be['POSTS'], be['SRC'], be['prep'], be['render'], be['faqs'], be['crumbs'], be['uplink']
RC, REC = h3['RC'], h3['REC']   # every date comes from src/data/record.json
LIVE = {a['href']: a for a in ANSWERS}
TICK = ic('<path d="M5 12.5l4.5 4.5L19 7.5"/>', 16, 2.5)
PLUS = ic('<path d="M12 5v14M5 12h14"/>', 24)

def bars(cap, rows, fn=''):
    mx = max(v for _, v, _, _ in rows)
    r = ''.join('<div class="br%s"><span class="bl">%s</span><span class="bt"><i style="--w:%.1f%%"></i></span><span class="bv">%s</span></div>' % (' pk' if pk else '', l, 100.0 * v / mx, t) for l, v, t, pk in rows)
    return '<figure class="bars" data-rv><figcaption>%s</figcaption>%s%s</figure>' % (cap, r, '<p class="fn">%s</p>' % fn if fn else '')
def rng(label, mn, mx, step, val):
    return '<label><span>%s</span><output></output><input type="range" min="%s" max="%s" step="%s" value="%s"></label>' % (label, mn, mx, step, val)

SILO = {'how-to-cancel-base44': ('Cancel guides', '/cancel/'), 'claude-code-pricing': ('AI coding tools', '/ai-coding-tools/'), 'cursor-pricing': ('AI coding tools', '/ai-coding-tools/'), 'claude-code-vs-codex': ('AI coding tools', '/ai-coding-tools/'), 'base44-review': ('AI coding tools', '/ai-coding-tools/'), 'mcp-vs-api': ('MCP servers', '/mcp-servers/'), 'best-mcp-servers': ('MCP servers', '/mcp-servers/'), 'best-claude-skills': ('MCP servers', '/mcp-servers/'), 'notion-vs-obsidian': ('Work software', '/work-software/'), 'supabase-vs-firebase': ('Work software', '/work-software/'), 'gohighlevel-vs-hubspot': ('Work software', '/work-software/'), 'how-to-cancel-chatgpt': ('Cancel guides', '/cancel/'), 'how-to-cancel-canva': ('Cancel guides', '/cancel/'), 'how-to-cancel-claude': ('Cancel guides', '/cancel/'), 'chatgpt-plus-vs-claude-pro': ('AI assistants', '/ai-assistants/'), 'claude-pricing': ('AI assistants', '/ai-assistants/'), 'claude-usage-limits': ('AI assistants', '/ai-assistants/'), 'how-many-tokens-in-claude-pro': ('AI assistants', '/ai-assistants/'), 'claude-family-plan': ('AI assistants', '/ai-assistants/'), 'claude-limit-reset': ('AI assistants', '/ai-assistants/'), 'is-claude-pro-worth-it': ('AI assistants', '/ai-assistants/'), 'claude-team-plan': ('AI assistants', '/ai-assistants/'), 'claude-pro-vs-max': ('AI assistants', '/ai-assistants/'), 'claude-sonnet-vs-opus': ('AI assistants', '/ai-assistants/'), 'cursor-vs-claude-code': ('AI coding tools', '/ai-coding-tools/')}
EXTRA = {
 'claude-code-pricing': dict(check='how-to-try-it'),
 'cursor-pricing': dict(check='how-to-try-it'),
 'claude-code-vs-codex': dict(check='how-to-try-it'),
 'base44-review': dict(check='how-to-try-it'),
 'mcp-vs-api': dict(check='how-to-try-it'),
 'best-mcp-servers': dict(check='how-to-try-it'),
 'best-claude-skills': dict(check='how-to-try-it'),
 'notion-vs-obsidian': dict(check='how-to-try-it'),
 'supabase-vs-firebase': dict(check='how-to-try-it'),
 'gohighlevel-vs-hubspot': dict(check='how-to-try-it'),
 'how-to-cancel-chatgpt': dict(check='how-to-cancel'),
 'how-to-cancel-canva': dict(check='how-to-cancel'),
 'how-to-cancel-base44': dict(check='how-to-cancel'),
 'how-to-cancel-claude': dict(check='how-to-cancel'),
 'chatgpt-plus-vs-claude-pro': dict(check='how-to-try-it'),
 'claude-pricing': dict(),
 'claude-usage-limits': dict(check='how-to-try-it'),
 'how-many-tokens-in-claude-pro': dict(check='how-to-try-it'),
 'claude-family-plan': dict(check='how-to-try-it'),
 'claude-limit-reset': dict(check='how-to-try-it'),
 'is-claude-pro-worth-it': dict(
   after={'what-it-costs-the-business': bars('A year of Claude for one person', [('Free', 0, '$0', 0), ('Pro, yearly', 200, '$200', 0), ('Pro, monthly', 240, '$240', 1)], 'US web prices before tax. Uncle\u2019s starting point is in colour.')},
   check='how-to-try-it'),
 'claude-team-plan': dict(
   after={'what-it-costs-the-business': bars('A year for 5 people', [('5 Pro, yearly', 1000, '$1,000', 0), ('5 Pro, monthly', 1200, '$1,200', 0), ('5 Standard seats, yearly', 1200, '$1,200', 1), ('5 Standard seats, monthly', 1500, '$1,500', 0)], 'US web prices before tax. Uncle\u2019s starting point is in colour.')},
   check='how-to-try-it'),
 'claude-pro-vs-max': dict(
   after={'what-each-plan-costs': bars('Price a month', [('Free', 0, '$0', 0), ('Pro', 20, '$20', 1), ('Max', 100, '$100', 0), ('Ultra', 200, '$200', 0)], 'US web prices, paid monthly. Uncle\u2019s pick is in colour.')},
   formula='<div class="tool" data-tool="wait"><h3>Work out your own number</h3>%s%s%s<p class="res" aria-live="polite"></p><p class="fn">Hours a month are counted as 4 weeks. Max costs $80 a month more than Pro.</p></div>' % (
       rng('Times a week the limit stops you', 0, 10, 1, 3), rng('Time lost each time', 0, 3, 0.25, 1), rng('What an hour of your work is worth', 0, 200, 5, 50)),
   check='the-one-week-test'),
 'claude-sonnet-vs-opus': dict(
   after={'the-price-trap-cheaper-per-token-is-not-always-cheaper-per-job': bars('Cost of the same five builds, at API prices', [('Sonnet 5.5', 118.33, '$118.33', 0), ('Opus 5.5', 107.67, '$107.67', 1)], 'Opus also finished in 370 minutes against 524. One tester, five builds, on the 5.5 models.'),
          'the-four-claude-models-in-one-line-each': bars('API price per million output tokens', [('Fable 5.2', 40, '$40', 0), ('Opus 5.6', 20, '$20', 1), ('Sonnet 5.6', 10, '$10', 0), ('Haiku 5.5', 0.5, 'From $0.50', 0)])},
   tool=('a-simple-way-to-pick-every-time', '<div class="tool" data-tool="four"><h3>Try it on the task in front of you</h3><div class="qs">%s</div><p class="res" aria-live="polite"></p></div>' % ''.join(
       '<button type="button" aria-pressed="false"><i>%s</i><span>%s</span></button>' % (TICK, q) for q in [
        'The goal is vague, or it needs a decision before any work', 'It will touch more than a handful of files or systems', 'It will run for a long time without me checking in', 'A mistake would be expensive or embarrassing'])),
   check='test-both-on-your-own-work'),
 'cursor-vs-claude-code': dict(
   after={'what-claude-actually-costs-you-in-each': bars('What a month costs if you use $20 of Claude', [('Claude Code on Claude Pro', 20, '$20', 1), ('Old Cursor Pro plan', 20, '$20', 0), ('Grok Build Premium', 50, '$50', 0)], 'Grok Build Premium is $30 for the plan plus the Claude tokens at API prices.')},
   tool=('what-claude-actually-costs-you-in-each', '<div class="tool" data-tool="claude"><h3>Put in your own Claude use</h3>%s<p class="res" aria-live="polite"></p><p class="fn">Claude Pro has a 5-hour and a weekly limit. Past them you wait, add usage credits or move up a plan.</p></div>' % rng('Claude use at API prices', 10, 300, 10, 20)),
   check='how-to-decide-in-one-week'),
}
VK = [('Good pick', 'k1'), ('Not sure', 'k3'), ('Skip it', 'k2')]

def sections(body):
    parts = re.split(r'(?=<h2 id=")', body)
    return parts[0], parts[1:]
def sid(s): return re.match(r'<h2 id="([^"]+)"', s).group(1)

def build(p):
    slug = p['slug']; path = '/guides/%s/' % slug; ans = LIVE[path]; ex = EXTRA[slug]
    md = uplink(prep(open(os.path.join(SRC, p['src'])).read()), slug)
    assert not [c for c in ['\u2014', '\u2013', '!'] if c in md]
    words = len(re.findall(r'\w+', md)); mins = max(1, round(words / 230))
    fq = faqs(md)
    body = render(md)
    body = body.replace('<div class="tw"><table class="t">', '<div class="tw" tabindex="0"><table>')
    for w, k in VK:
        body = re.sub(r'<td>%s(\.| |,)' % w, r'<td><b class="vk %s">%s</b>\1' % (k, w), body)
    if 'formula' in ex:
        body, n = re.subn(r'<p class="formula">.*?</p>', lambda m: ex['formula'], body); assert n == 1
    pre, secs = sections(body)
    es = RC.entries(REC, guide=slug); pub = REC['guides'][slug]['published']
    first = '<li class="pub" data-d="%s" data-rv><time datetime="%s">%s</time><p class="what">This answer was first published.</p><p class="mean"><b class="vk k1">First verdict.</b> %s, %s</p></li>' % (pub[:10], pub, RC.day(pub), ans['pick'], ans['price'][0].lower() + ans['price'][1:])
    secs.append('<h2 id="history">What changed in this answer</h2><p>Every change to this page, and every change out there that touched the verdict. Newest first.</p><ol class="chg nc">%s%s%s</ol><p><a class="all" href="/updates/">See every change on the site</a></p>' % (
        RC.log_items(REC, [e for e in es if e['date'] >= pub], link=False), first, RC.log_items(REC, [e for e in es if e['date'] < pub], link=False)))
    out = []
    for s in secs:
        i = sid(s)
        s = re.sub(r'<h2 id="([^"]+)">(.*?)</h2>', lambda m: '<h2 id="%s">%s<button class="hx" data-cp="#%s" aria-label="Copy link to this section">%s</button></h2>' % (m.group(1), m.group(2), m.group(1), ic(IC['link'], 18)), s, count=1)
        if i == 'the-short-answer':
            inner = s.split('</h2>', 1)[1]
            rows = re.findall(r'<p><strong>(Why|The catch|The way out)[^<]*</strong>\s*(.*?)</p>', inner, flags=re.S)
            assert len(rows) == 3, slug
            inner = re.sub(r'<p><strong>(?:Why|The catch|The way out)[^<]*</strong>.*?</p>\s*', '', inner, flags=re.S)
            inner = re.sub(r'<p>(Checked against.*?)</p>', r'<p class="src">\1</p>', inner, flags=re.S)
            k = inner.rfind('<p class="src">')
            dl = '<dl>%s</dl><p class="note"><b>One more thing from Uncle.</b> %s</p>' % (''.join('<div><dt>%s</dt><dd>%s</dd></div>' % r for r in rows), ans['more'])
            inner = inner[:k] + dl + inner[k:]
            s = '<h2 id="the-short-answer" class="vh">The short answer</h2><div class="vd"><div class="ph">%s<div><p class="q">%s</p><p class="pr"><span class="pick"><span>%s</span></span> <span class="price">%s</span></p></div></div>%s</div>' % (
                face(ans['mark']), ans['q'], ans['pick'], ans['price'], inner)
        if i == ex.get('check'):
            def ck(m):
                items = re.findall(r'<li>(.*?)</li>', m.group(1), flags=re.S)
                return '<ol class="ck">%s</ol><p class="ckn" aria-live="polite"></p>' % ''.join('<li><label><input type="checkbox"><i>%s</i><span>%s</span></label></li>' % (TICK, re.sub(r'^<p>|</p>$', '', t.strip())) for t in items)
            s, n = re.subn(r'<ol>(.*?)</ol>', ck, s, count=1, flags=re.S); assert n == 1, slug
        if i == 'you-can-ignore-these':
            s = s.replace('<ul>', '<ul class="ig">', 1)
        if i == 'questions-people-ask':
            head, rest = s.split('</h2>', 1)
            qs = re.split(r'<h3 id="[^"]*">', rest)[1:]
            det = ''.join('<details%s><summary>%s%s</summary><div>%s</div></details>' % (' open' if n == 0 else '', q.split('</h3>', 1)[0], PLUS, q.split('</h3>', 1)[1].strip()) for n, q in enumerate(qs))
            s = head + '</h2><div class="faq">%s</div>' % det
        if 'tool' in ex and ex['tool'][0] == i: s += ex['tool'][1]
        if i in ex.get('after', {}): s += ex['after'][i]
        out.append(s)
    body = pre + ''.join(out)
    heads = [(sid(s), H.unescape(re.sub('<[^>]+>', '', re.search(r'<h2[^>]*>(.*?)(?:<button|</h2>)', s, flags=re.S).group(1)))) for s in out]
    toc = ''.join('<li><a href="#%s">%s</a></li>' % (i, H.escape(t)) for i, t in heads)
    toc2 = ''.join('<a href="#%s">%s</a>' % (i, H.escape(t)) for i, t in heads)
    hub = SILO[slug]
    others = sorted([o for o in POSTS if o is not p], key=lambda o: SILO[o['slug']] != hub)
    nxt = ''.join('<a href="/guides/%s/"><span><b>%s</b><span>Uncle says: <strong>%s</strong>, %s</span></span>%s</a>' % (
        o['slug'], LIVE['/guides/%s/' % o['slug']]['q'], LIVE['/guides/%s/' % o['slug']]['pick'], LIVE['/guides/%s/' % o['slug']]['price'][0].lower() + LIVE['/guides/%s/' % o['slug']]['price'][1:], ic(IC['right'], 24)) for o in others)
    graph = [{'@type': 'Article', 'headline': p['h1'], 'description': p['desc'], 'datePublished': REC['guides'][slug]['published'], 'dateModified': RC.changed(REC, slug),
              'author': {'@type': 'Organization', 'name': 'SaaS Uncle', 'url': 'https://saasuncle.com/'}, 'publisher': {'@type': 'Organization', 'name': 'SaaS Uncle', 'url': 'https://saasuncle.com/'},
              'mainEntityOfPage': 'https://saasuncle.com' + path},
             crumbs([('Home', '/'), (hub[0], hub[1]), (p['h1'], path)])]
    if fq: graph.append({'@type': 'FAQPage', 'mainEntity': fq})
    nav = ''.join('<a href="%s">%s</a>' % (h, t) for t, h in [('Guides', '/guides/'), ('How it works', '/#tabs'), ('What changed', '/updates/'), ('About', '/about/')])
    logo = g['lockup'](32, 22)
    page = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="robots" content="noindex">
<link rel="canonical" href="https://saasuncle.com%(path)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:type" content="article">
<meta property="og:url" content="https://saasuncle.com%(path)s">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/geist.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.className='js'</script>
<script type="application/ld+json">%(ld)s</script>
<style>%(css)s</style>
</head>
<body>
<a class="skipl" href="#main">Skip to the answer</a>
<header id="hd"><div class="wrap hd">
<a class="logo" href="/" aria-label="SaaS Uncle home">%(logo)s</a>
<nav class="nv" aria-label="Main">%(nav)s</nav>
<div class="ha">
<button class="sb" data-search aria-label="Search">%(isearch)s<span>Search</span><kbd>/</kbd></button>
<a class="btn sm dk" href="/#answers">Get the answers</a>
<button class="mb" data-menu aria-label="Open menu">%(imenu)s</button>
</div></div><div id="pg" aria-hidden="true"></div></header>

<main id="main"><article>
<header class="wrap ah" data-guide="%(slug)s">
<h1>%(h1)s</h1>
<p class="lead">%(card)s</p>
<div class="am">%(stamp)s<span>%(mins)d min read</span><span>US web prices before tax</span></div>
%(pulse)s
</header>
<div class="wrap art">
<nav class="rail" aria-label="On this page"><ol>%(toc)s</ol></nav>
<div class="prose">
%(body)s
<div class="sh"><p>Know someone still deciding?</p><div><button class="bt2" data-cp="">%(ilink)s<span>Copy link</span></button><button class="bt2" data-share>Share</button></div></div>
</div>
<aside class="side" aria-label="Uncle\u2019s pick">%(face)s<p class="pick"><span>%(pick)s</span></p><p class="price">%(price)s</p><button class="cp" data-cp="">%(ilink)s<span>Copy link</span></button></aside>
</div>
</article>

<section class="wrap nxt"><h2 data-rv>Next question</h2><div class="ql" data-rv>%(nxt)s</div></section>
<section class="band"><div class="wrap cta"><h2 data-rv>Every answer on %(hubl)s, in one place.</h2><div data-rv><a class="btn wh" href="/guides/">See all the answers%(iright)s</a></div></div></section>
</main>

<footer class="wrap ft"><div class="fi" style="border-top:0">
<div class="fa"><a class="logo" href="/" aria-label="SaaS Uncle home">%(logo)s</a><p>We keep up so you can decide. Every answer is dated. Sponsored listings will always be labelled. Uncle is a drawing. The checks are automated, and a person approves every change to an answer.</p></div>
<nav aria-label="Topics">%(topics)s</nav>
<nav aria-label="Answers"><a href="/guides/">Guides</a><a href="/updates/">What changed</a><a href="/#skip">Skip list</a></nav>
<nav aria-label="Company"><a href="/about/">About</a><a href="/about/#check">How we check</a><a href="/about/#money">How we make money</a></nav>
</div><p class="cr"><span>2026 SaaS Uncle</span><span>%(foot)s</span></p></footer>

<button id="rb" class="off" aria-haspopup="dialog"><span>On this page</span><b>0%%</b></button>
<dialog id="td" aria-label="On this page"><div class="tdi"><div class="mt">On this page<button class="x" data-close aria-label="Close">%(iclose)s</button></div>%(toc2)s</div></dialog>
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
''' % dict(title=H.escape(p['title']), desc=H.escape(p['desc']), path=path, ld=json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False), css=CSS, js=JS,
           logo=logo, nav=nav, isearch=ic(IC['search']), imenu=ic(IC['menu'], 24), iright=ic(IC['right']), iclose=ic(IC['close'], 24), ilink=ic(IC['link'], 18),
           h1=H.escape(p['h1']), card=H.escape(p['card']), slug=slug, stamp=RC.stamp(REC, 'guide:' + slug), pulse=RC.pulse(REC, 'guide:' + slug), foot=RC.footline(REC), mins=mins, toc=toc, toc2=toc2, body=body,
           face=face(ans['mark'], 56), pick=ans['pick'], price=ans['price'], nxt=nxt, hubl=hub[0][0].lower() + hub[0][1:] if not hub[0].startswith('AI') else hub[0],
           topics=''.join('<a href="%s">%s</a>' % (h, t) for t, h in HUBS))
    txt = re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>', ' ', page, flags=re.S)
    assert not any(c in txt for c in ['\u2014', '\u2013', '!']), 'banned char'
    open(OUT + path + 'index.html', 'w').write(glue(page))
    print(path, len(page), mins, 'min', len(heads), 'sections')

CSS = h3['CSS'] + open('guide.css').read()
JS = open('hub.js').read().replace('__IDX__', json.dumps(h3['idx'], ensure_ascii=False, separators=(',', ':'))) + open('guide_extra.js').read() + h3['RJS']
for p in POSTS: build(p)
