# SaaS Uncle hub pages: one per silo, in the homepage design system.
import os, re, json, html as H
os.chdir(os.environ['SU_SRC'])
h3 = {'__name__': 'home3'}
exec(open('home3.py').read(), h3)
g, ic, IC, OUT, ANSWERS, HUBS = h3['g'], h3['ic'], h3['IC'], h3['OUT'], h3['ANSWERS'], h3['HUBS']
RC, REC = h3['RC'], h3['REC']   # every date comes from src/data/record.json
DESK = {d['hub']: k for k, d in REC['desks'].items()}
LIVE = {a['href']: a for a in ANSWERS}
G = lambda s: '/guides/%s/' % s

PAGES = [
 dict(url='/ai-assistants/', name='AI assistants', h1='Which AI assistant to pay for.',
  title='Which AI assistant to pay for: SaaS Uncle',
  desc='ChatGPT, Claude, Perplexity and the rest. Which plan to pay for, which one wins head to head and what to use instead. Every answer is dated.',
  lead='This is where Uncle keeps every answer about ChatGPT, Claude, Perplexity and the rest. Which plan to pay for, which one wins head to head, and what to use instead.',
  clusters=[
   ('Which plan is worth paying for', 'The free plan, the standard plan or the big one. These answers settle how much to pay, and when the upgrade earns its price.',
    [('Is ChatGPT Plus worth it', G('is-chatgpt-plus-worth-it')), ('Claude Pro vs Max', G('claude-pro-vs-max')), ('Claude Team plan', G('claude-team-plan')), ('Is Claude Pro worth it', G('is-claude-pro-worth-it')), ('Claude pricing', G('claude-pricing')), ('Claude usage limits', G('claude-usage-limits')), ('How many tokens in Claude Pro', G('how-many-tokens-in-claude-pro')), ('Claude family plan', G('claude-family-plan')), ('Claude limit reset', G('claude-limit-reset')), ('ChatGPT Plus vs Pro', G('chatgpt-plus-vs-pro')), ('Is ChatGPT Pro worth it', G('is-chatgpt-pro-worth-it')), ('ChatGPT Plus vs Claude Pro', G('chatgpt-plus-vs-claude-pro'))]),
   ('Head to head', 'Two names, one job. Uncle picks one and says who should pick the other.',
    [('ChatGPT vs Claude', G('chatgpt-vs-claude')), ('Claude Sonnet vs Opus', G('claude-sonnet-vs-opus')), ('Perplexity vs ChatGPT', G('perplexity-vs-chatgpt'))]),
   ('What to use instead', 'For when the tool you have stopped fitting, or the price went up.',
    [('ChatGPT alternatives', G('chatgpt-alternatives'))])],
  checks=[('Run a normal week first', 'Note each time you hit a limit. One wall in a busy week is not a pattern.'),
          ('Pay monthly until you are sure', 'A yearly discount only saves money if you stay the year.'),
          ('Check where you signed up', 'A plan bought through a phone app store is billed and cancelled there, and the price can differ from the web price.')]),
 dict(url='/ai-coding-tools/', name='AI coding tools', h1='Which AI coding assistant to pay for.',
  title='Which AI coding assistant to pay for: SaaS Uncle',
  desc='Claude Code, Cursor, Codex and the rest. What each really costs, which one wins head to head and what to use instead. Every answer is dated.',
  lead='This is where Uncle keeps every answer about Claude Code, Cursor, Codex and the rest. What each one really costs, which one wins head to head, and what to use instead.',
  clusters=[
   ('What it really costs', 'The plan price is the start. These answers add up what you pay once the models and the usage are counted.',
    [('Claude Code pricing', G('claude-code-pricing')), ('Cursor pricing', G('cursor-pricing')), ('Codex pricing', G('codex-pricing'))]),
   ('App builders, reviewed', 'You describe the app and the tool builds it. What users report, what it costs and what it takes to leave.',
    [('Base44 review', G('base44-review'))]),
   ('Head to head', 'Two tools, one codebase. Uncle picks one and says who should pick the other.',
    [('Cursor vs Claude Code', G('cursor-vs-claude-code')), ('Claude Code vs Codex', G('claude-code-vs-codex')), ('Gemini CLI vs Claude Code', G('gemini-cli-vs-claude-code'))]),
   ('What to use instead', 'For when the tool you have changed its plans, its price or its name.',
    [('Claude Code alternatives', G('claude-code-alternatives')), ('Cursor alternatives', G('cursor-alternatives')), ('Replit alternatives', G('replit-alternatives')), ('Lovable alternatives', G('lovable-alternatives'))])],
  checks=[('Count the job, not the token', 'A cheaper model that needs more turns can cost more per finished task.'),
          ('Check which models the price includes', 'Some tools bill the best models on top of the plan price.'),
          ('Know what you lose before you switch', 'Old plans are sometimes the better deal, and some cannot be taken back.')]),
 dict(url='/mcp-servers/', name='MCP servers', h1='MCP servers: which ones are worth connecting.',
  title='MCP servers, which ones are worth connecting: SaaS Uncle',
  desc='Straight answers about MCP servers. When to use one over an API, which ones are worth connecting and what to check first. Every answer is dated.',
  lead='There are thousands of MCP servers and most lists only count them. Uncle keeps the answers that pick: which ones are worth connecting, when a plain API is the better call, and what to check before you sign in.',
  clusters=[
   ('MCP, answered', 'What it is for, when a plain API is the better call, and which servers earn a place.',
    [('MCP vs API', G('mcp-vs-api')), ('Best Claude skills', G('best-claude-skills')), ('Best MCP servers', G('best-mcp-servers'))])],
  checks=[('Read what the server can touch', 'An MCP server acts with the access you give it. Check what it can read, write and delete before you connect it.'),
          ('Start with the official one', 'When the company behind a tool publishes its own server, start there. Community servers vary in upkeep.'),
          ('Connect less', 'Every connected server adds tools the model has to sort through. Keep the ones you use this week.')]),
 dict(url='/work-software/', name='Work software', h1='Productivity tools: which ones to pay for.',
  title='Productivity tools, which ones to pay for: SaaS Uncle',
  desc='Straight answers about productivity tools for notes, automation, backends and CRM. Head to head picks and what to use instead. Every answer is dated.',
  lead='Notes, automation, backends and CRM. This is where Uncle keeps the answers for the tools a small team runs on: head to head picks, what each really costs and what it takes to leave.',
  clusters=[
   ('Head to head', 'Two tools, one job. Uncle picks one and says who should pick the other.',
    [('Notion vs Obsidian', G('notion-vs-obsidian')), ('Supabase vs Firebase', G('supabase-vs-firebase')), ('GoHighLevel vs HubSpot', G('gohighlevel-vs-hubspot'))]),
   ('What to use instead', 'For when the tool you have got slow, got expensive or got bought.',
    [('Notion alternatives', G('notion-alternatives')), ('n8n alternatives', G('n8n-alternatives')), ('Zapier alternatives', G('zapier-alternatives'))])],
  checks=[('Test the export first', 'Before you move your notes or your customer list in, check how you would get them out.'),
          ('Price it at next year\u2019s team size', 'Per-seat pricing looks small with 2 people and different with 10.'),
          ('Check what the free plan stops doing', 'Limits on history, automations or records often arrive after you depend on the tool.')]),
 dict(url='/cancel/', name='Cancel guides', h1='How to cancel subscriptions without the runaround.',
  title='How to cancel subscriptions, step by step: SaaS Uncle',
  desc='How to cancel subscriptions for the software you no longer use. Where the button is, what you keep and what to check after. Every guide is dated.',
  lead='Signing up takes one click. Leaving takes a search. Uncle writes the steps for each tool, with a date, so you know they still work, plus what you keep and who can get a refund.',
  clusters=[
   ('AI tools', 'Where the cancel button is, what happens to your chats and apps, and when the billing stops.',
    [('How to cancel ChatGPT subscription', G('how-to-cancel-chatgpt')), ('How to cancel Claude subscription', G('how-to-cancel-claude')), ('How to cancel Base44 subscription', G('how-to-cancel-base44'))]),
   ('Design tools', 'What happens to your designs, your team and your brand kit when the plan ends.',
    [('How to cancel Canva subscription', G('how-to-cancel-canva'))])],
  checks=[('Cancel where you signed up', 'A plan bought through the App Store or Google Play is cancelled there, not on the website.'),
          ('You do not have to wait for the last day', 'Most plans keep running to the end of the period you paid for after you cancel.'),
          ('Keep the confirmation', 'Save the email or take a screenshot. It settles any later charge.')]),
]

XCSS = '''
.hh{display:flex;flex-direction:column;gap:24px;align-items:flex-start;padding-top:48px;padding-bottom:72px}
.hh h1{max-width:960px}.hh .lead{max-width:680px}
.ql>:first-child{border-top:0}
.ql .nx{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:16px;align-items:center;padding:16px 0;border-top:1px solid var(--g100);color:var(--g600)}
.ql .nx b{font-size:22px;font-weight:600;letter-spacing:-.025em}.ql .nx span{font-size:16px;white-space:nowrap}
.ql.pl{border-color:var(--g200);box-shadow:none}
.how.ck{padding-top:96px;position:relative}.how.ck::before{content:"";position:absolute;top:0;left:var(--pad);right:var(--pad);height:1px;background:var(--g100)}.how.ck h2{margin-bottom:32px}
@media (max-width:599px){.hh{padding-top:24px;padding-bottom:56px;gap:16px}.how.ck{padding-top:56px}.how.ck h2{margin-bottom:24px}.ql .nx{grid-template-columns:1fr;gap:2px}.ql .nx b,.ql b{font-size:18px}}
'''
CSS = h3['CSS'] + XCSS
idx = h3['idx']
JS = open('hub.js').read().replace('__IDX__', json.dumps(idx, ensure_ascii=False, separators=(',', ':'))) + h3['RJS']
nav = ''.join('<a href="%s">%s</a>' % (h, t) for t, h in [('Guides', '/guides/'), ('How it works', '/#tabs'), ('What changed', '/updates/'), ('About', '/about/')])
logo = g['lockup'](32, 22)

def row(t, href):
    a = LIVE.get(href)
    if a:
        return '<a href="%s"><span><b>%s</b><span>Uncle says: <strong>%s</strong>, %s</span></span>%s</a>' % (href, t, a['pick'], a['price'][0].lower() + a['price'][1:], ic(IC['right'], 24))
    return '<div class="nx"><b>%s</b><span>Being written</span></div>' % t

def build(p):
    secs = ''
    for i, (h2, lead, items) in enumerate(p['clusters']):
        items = sorted(items, key=lambda it: it[1] not in LIVE)  # live first
        live = any(it[1] in LIVE for it in items)
        secs += '''<section class="wrap ch"><div class="ct" data-rv><h2>%s</h2><p class="lead">%s</p></div>
<div class="cv"><div class="ql%s" data-rv>%s</div></div></section>
''' % (h2, lead, '' if live else ' pl', ''.join(row(t, h) for t, h in items))
    es = RC.entries(REC, desk=DESK[p['url']])[:3]
    if es:
        secs += '''<section class="wrap ch"><div class="ct" data-rv><h2>The latest changes here.</h2><p class="lead">Each change is logged with what it does to the verdict.</p></div>
<div class="cv"><ol class="chg nc">%s</ol><p><a class="all" href="/updates/">See the full record</a></p></div></section>
''' % RC.log_items(REC, es, names=h3['NAMES'])
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': p['h1'].rstrip('.'), 'description': p['desc'], 'url': 'https://saasuncle.com' + p['url'], 'dateModified': RC.modified(REC, p['url'])},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://saasuncle.com/'}, {'@type': 'ListItem', 'position': 2, 'name': p['name'], 'item': 'https://saasuncle.com' + p['url']}]}]}
    page = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="robots" content="noindex">
<link rel="canonical" href="https://saasuncle.com%(url)s">
<meta property="og:title" content="%(title)s">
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
<a class="skipl" href="#main">Skip to the answers</a>
<header id="hd"><div class="wrap hd">
<a class="logo" href="/" aria-label="SaaS Uncle home">%(logo)s</a>
<nav class="nv" aria-label="Main">%(nav)s</nav>
<div class="ha">
<button class="sb" data-search aria-label="Search">%(isearch)s<span>Search</span><kbd>/</kbd></button>
<a class="btn sm dk" href="/#answers">Get the answers</a>
<button class="mb" data-menu aria-label="Open menu">%(imenu)s</button>
</div></div></header>

<main id="main">
<section class="wrap hh">
<h1><span class="ln"><span>%(h1)s</span></span></h1>
<p class="lead">%(lead)s</p>
<div class="hc">%(stamp)s</div>
%(pulse)s
</section>
%(secs)s
<section class="wrap how ck"><h2 data-rv>Three checks before you pay</h2><ol>%(checks)s</ol></section>

<section class="wrap end"><div class="et" data-rv><h2>We keep up so you can decide.</h2>
<p class="lead">Every answer gives one recommendation for a stated situation, with the price, the catch and the way out. Each one is dated and checked again.</p>
<p><a class="btn" href="/guides/">See all the answers%(iright)s</a></p></div><div class="bu" data-rv>%(ufull)s</div></section>
</main>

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
''' % dict(title=H.escape(p['title']), desc=H.escape(p['desc']), url=p['url'], ld=json.dumps(ld, ensure_ascii=False), css=CSS, js=JS, logo=logo, nav=nav,
           isearch=ic(IC['search']), imenu=ic(IC['menu'], 24), iright=ic(IC['right']), iclose=ic(IC['close'], 24),
           h1=p['h1'], lead=p['lead'], stamp=RC.stamp(REC, 'desk:' + DESK[p['url']], 'tilt'), pulse=RC.pulse(REC, 'desk:' + DESK[p['url']]), foot=RC.footline(REC), secs=secs,
           checks=''.join('<li data-rv style="--d:%dms"><h3><span class="num">%d</span>%s</h3><p>%s</p></li>' % (i * 60, i + 1, t, b) for i, (t, b) in enumerate(p['checks'])),
           ufull=g['ufull'](300, 'good', label='Uncle, standing with his hands in his pockets'),
           topics=''.join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == p['url'] else '', t) for t, h in HUBS))
    txt = re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>', ' ', page, flags=re.S)
    assert not any(c in txt for c in ['\u2014', '\u2013', '!']), 'banned char'
    page = h3['glue'](page)
    os.makedirs(OUT + p['url'], exist_ok=True)
    open(OUT + p['url'] + 'index.html', 'w').write(page)
    print(p['url'], len(page))
for p in PAGES: build(p)
