import os, re, json, html as H
import markdown

os.chdir(os.environ['SU_SRC'])
g = {'__name__': 'site'}
exec(open('site2.py').read(), g)
OUT = os.environ['SU_OUT']
SRC = os.path.join(os.environ['SU_SRC'], 'content', 'guides')
INK = g['INK']; N = g['N']
RC, REC = g['RC'], g['REC']   # every date comes from src/data/record.json
RJS = open('record.js').read().replace('__REC__', json.dumps(RC.public(REC), separators=(',', ':')))
DATE_ISO = '2026-12-17'
DATE_TXT = '17 December 2026'

POSTS = [
    dict(src='pro-vs-max.md', slug='claude-pro-vs-max',
         title='Claude Pro vs Max (Dec 2026): which plan you actually need',
         h1='Claude Pro vs Max: which plan you actually need',
         desc='Pro, Max or Ultra? Uncle compares price, usage limits, credits and Fable 5.2 access, plus a one-week test to pick the right Claude plan.',
         card='Pro, Max or Ultra. What each costs, what the limits feel like, and a one-week test to settle it.'),
    dict(src='sonnet-vs-opus.md', slug='claude-sonnet-vs-opus',
         title='Claude Sonnet vs Opus (Dec 2026): when Opus 5.6 is worth it',
         h1='Claude Sonnet vs Opus: when the bigger model is worth it',
         desc='Sonnet 5.6 or Opus 5.6? Prices, benchmarks, real build costs, plan limits and a simple way to pick the right Claude model for each task.',
         card='Prices, benchmarks, real build costs and a four-question way to pick a model per task.'),
    dict(src='cursor-vs-claude-code.md', slug='cursor-vs-claude-code',
         title='Cursor vs Claude Code (Dec 2026): which one to pay for',
         h1='Cursor vs Claude Code: which one to pay for',
         desc='Cursor is now Grok Build, and Claude costs extra there. Uncle compares prices, models, workflows and tests to show which coding tool to pay for.',
         card='Cursor is now Grok Build, and Claude costs extra there. Which one to pay for, and what to do with an old plan.'),
    dict(src='claude-team-plan.md', slug='claude-team-plan',
         title='Claude Team plan (Dec 2026): what it costs and who it suits',
         h1='Claude Team plan: what it costs and who it suits',
         desc='Standard and Premium seats, what Team adds over separate Pro accounts, what it leaves out, and a one-month way to try it before you pay for a year.',
         card='Seat prices, what Team adds over separate Pro accounts, and a one-month way to try it.'),
    dict(src='is-claude-pro-worth-it.md', slug='is-claude-pro-worth-it',
         title='Is Claude Pro worth it? (Dec 2026) Free vs Pro, and how to tell',
         h1='Is Claude Pro worth it? Free vs Pro, and how to tell',
         desc='What Claude Pro adds over Free, what it still limits, and a one-week test to tell whether $20 a month is worth it for the way you work.',
         card='What Pro adds over Free, what it still limits, and a one-week test before you pay $20 a month.'),
    dict(src='chatgpt-plus-vs-claude-pro.md', slug='chatgpt-plus-vs-claude-pro',
         title='ChatGPT Plus vs Claude Pro (Dec 2026): which to try first',
         h1='ChatGPT Plus vs Claude Pro: which $20 plan to try first',
         desc='Both cost $20 a month. What each one includes, where each one stops you, and a two-week way to try both before you settle on one.',
         card='Both cost $20 a month. What each includes, where each stops you, and a two-week way to try both.'),
    dict(src='claude-pricing.md', slug='claude-pricing',
         title='Claude pricing (Dec 2026): every plan, and which one to try',
         h1='Claude pricing: every plan, and which one to try',
         desc='Free, Pro, Max, Ultra, Team and Enterprise. What each Claude plan costs, what it adds, and where Uncle would start for 1, 5 or 20 people.',
         card='Every Claude plan in one table, and where Uncle would start for 1, 5 or 20 people.'),
    dict(src='claude-usage-limits.md', slug='claude-usage-limits',
         title='Claude usage limits (Dec 2026): 5-hour and weekly, by plan',
         h1='Claude usage limits: what each plan lets you do',
         desc='How Claude’s 5-hour limit and weekly limit work on Free, Pro, Max, Ultra and Team, what uses them up fastest, and what to try before you pay more.',
         card='The 5-hour limit and the weekly limit on each plan, what uses them up, and what to try before paying more.'),
    dict(src='how-many-tokens-in-claude-pro.md', slug='how-many-tokens-in-claude-pro',
         title='How many tokens in Claude Pro? (Dec 2026) The honest answer',
         h1='How many tokens do you get with Claude Pro?',
         desc='Anthropic publishes no token allowance for Claude Pro. What it publishes instead, what that means for long documents, and how to measure your own use.',
         card='Anthropic publishes no token number for Pro. What it publishes instead, and how to measure your own use.'),
    dict(src='claude-family-plan.md', slug='claude-family-plan',
         title='Claude family plan (Dec 2026): none exists. What to try',
         h1='Claude family plan: there is none, so here is what to try',
         desc='Anthropic has no family plan for Claude. The real options for a household or 2 co-founders: separate accounts or the smallest Team plan, with costs.',
         card='There is no Claude family plan. The real options for a household or 2 co-founders, with what each costs.'),
    dict(src='claude-limit-reset.md', slug='claude-limit-reset',
         title='Claude limit reset (Dec 2026): when each limit refills',
         h1='Claude limit reset: when each limit refills',
         desc='When Claude’s 5-hour limit and weekly limit reset, where to see your own reset time, what a limit reset is, and how to plan a working day around them.',
         card='When the 5-hour limit and the weekly limit refill, where to see your reset time, and how to plan around it.'),
    dict(src='mcp-vs-api.md', slug='mcp-vs-api',
         title='MCP vs API (Dec 2026): which one your team needs',
         h1='MCP vs API: which one your team needs',
         desc='MCP does not replace your API. When to call an API, when to connect an MCP server, what each costs to run, and a one-week way to find out.',
         card='When to call an API, when to connect an MCP server, and what each costs to run.'),
    dict(src='best-mcp-servers.md', slug='best-mcp-servers',
         title='Best MCP servers (Dec 2026): the short list to connect',
         h1='Best MCP servers: the short list worth connecting',
         desc='The official MCP servers worth connecting, who maintains each one, where each lives, what changed in 2026 and how to try one safely in a week.',
         card='The official servers worth connecting, who maintains each, and how to try one safely.'),
    dict(src='best-claude-skills.md', slug='best-claude-skills',
         title='Best Claude skills (Dec 2026): where to start, what to skip',
         h1='Best Claude skills: where to start, and what to skip',
         desc='Which Claude skills to switch on first, how skills differ from projects and connectors, what is safe to install, and how to write the one that pays back.',
         card='Which skills to switch on first, what is safe to install, and how to write your own.'),
    dict(src='notion-vs-obsidian.md', slug='notion-vs-obsidian',
         title='Notion vs Obsidian (Dec 2026): which fits how you work',
         h1='Notion vs Obsidian: which one fits how you work',
         desc='Notion for a team, Obsidian for your own notes. Prices, offline use, who owns the files, what it costs to leave and a one-week way to try both.',
         card='Notion for a team, Obsidian for your own notes. Prices, offline use and the cost of leaving.'),
    dict(src='supabase-vs-firebase.md', slug='supabase-vs-firebase',
         title='Supabase vs Firebase (Dec 2026): which backend to build on',
         h1='Supabase vs Firebase: which backend to build on',
         desc='Supabase for related data and predictable bills, Firebase for mobile apps that work offline. Free limits, real costs, lock-in and a way to test both.',
         card='Supabase for related data and predictable bills, Firebase for offline-first mobile apps.'),
    dict(src='gohighlevel-vs-hubspot.md', slug='gohighlevel-vs-hubspot',
         title='GoHighLevel vs HubSpot (Dec 2026): which fits your business',
         h1='GoHighLevel vs HubSpot: which one fits your business',
         desc='GoHighLevel for agencies, HubSpot for one business. Real prices, usage charges, the Professional jump, what it costs to leave and how to test both.',
         card='GoHighLevel for agencies, HubSpot for one business. Real prices and the cost of leaving.'),
    dict(src='how-to-cancel-chatgpt.md', slug='how-to-cancel-chatgpt',
         title='How to cancel ChatGPT subscription (Dec 2026), step by step',
         h1='How to cancel your ChatGPT subscription',
         desc='Where the cancel button is on the web, iPhone and Android, when billing stops, what you keep, who can get a refund and what to do before you go.',
         card='Where the cancel button is, when billing stops and who can get a refund.'),
    dict(src='how-to-cancel-canva.md', slug='how-to-cancel-canva',
         title='How to cancel Canva subscription (Dec 2026), step by step',
         h1='How to cancel your Canva subscription',
         desc='Where to cancel Canva on the web and on your phone, what happens to your designs and Brand Kit, how to pause instead and what to do if still charged.',
         card='Where to cancel, what happens to your designs, and how to pause instead.'),
    dict(src='how-to-cancel-claude.md', slug='how-to-cancel-claude',
         title='How to cancel Claude subscription (Dec 2026), step by step',
         h1='How to cancel your Claude subscription',
         desc='Where to cancel Claude Pro, Max or Team, when billing stops, what happens to usage credits and limit resets, and who can get a refund.',
         card='Where to cancel, what happens to your credits, and who can get a refund.'),
    dict(src='how-to-cancel-base44.md', slug='how-to-cancel-base44',
         title='How to cancel Base44 subscription (Dec 2026), step by step',
         h1='How to cancel your Base44 subscription',
         desc='Where to cancel Base44 on the web, iPhone and Android, what happens to your live apps and domain, who can get a refund and what to export first.',
         card='Where to cancel, what happens to your live apps, and what to export first.'),
    dict(src='base44-review.md', slug='base44-review',
         title='Base44 review (Dec 2026): what users report and what it costs',
         h1='Base44 review: quick to build, hard to move',
         desc='What people who built with Base44 report, what each plan costs, how credits run out, whether it is safe and what it takes to leave. Sourced and dated.',
         card='What people who built with it report, what each plan costs, and what it takes to leave.'),
    dict(src='claude-code-pricing.md', slug='claude-code-pricing',
         title='Claude Code pricing (Dec 2026): what it really costs',
         h1='Claude Code pricing: what it really costs to code with Claude',
         desc='Claude Code comes with every paid Claude plan. What each plan gives you, what developers really spend, when Max pays off and how to cap the bill.',
         card='No separate price. Which Claude plan to code on, what developers spend and how to cap it.'),
    dict(src='cursor-pricing.md', slug='cursor-pricing',
         title='Cursor pricing (Dec 2026): what Grok Build costs now',
         h1='Cursor pricing: what Grok Build costs now',
         desc='Cursor is now Grok Build. The new plans from $8 a month, why Claude costs extra on them, and why an old Cursor plan is worth keeping.',
         card='The new plans from $8, why Claude now costs extra, and why to keep an old Cursor plan.'),
    dict(src='claude-code-vs-codex.md', slug='claude-code-vs-codex',
         title='Claude Code vs Codex (Dec 2026): which agent to try first',
         h1='Claude Code vs Codex: which coding agent to try first',
         desc='Both start at $20 a month. Where each runs, how the limits work, what a team pays and a one-week test on your own tickets to decide between them.',
         card='Both start at $20. Where each runs, how limits work, and a one-week test to decide.'),
]
HUBS = [('AI assistants', '/ai-assistants/'), ('AI coding tools', '/ai-coding-tools/'), ('MCP servers', '/mcp-servers/'), ('Work software', '/work-software/'), ('Cancel guides', '/cancel/')]
# reverse silo: one upward link in the second body section, anchor = the target's keyword
UPLINK = {
    'claude-code-pricing': ('## If this is you', None),
    'cursor-pricing': ('## If this is you', None),
    'claude-code-vs-codex': ('## If this is you', None),
    'base44-review': ('## If this is you', None),
    'mcp-vs-api': ('## If this is you', None),
    'best-mcp-servers': ('## If this is you', None),
    'best-claude-skills': ('## If this is you', None),
    'notion-vs-obsidian': ('## If this is you', None),
    'supabase-vs-firebase': ('## If this is you', None),
    'gohighlevel-vs-hubspot': ('## If this is you', None),
    'how-to-cancel-chatgpt': ('## If this is you', None),
    'how-to-cancel-canva': ('## If this is you', None),
    'how-to-cancel-base44': ('## If this is you', None),
    'how-to-cancel-claude': ('## If this is you', None),
    'chatgpt-plus-vs-claude-pro': ('## If this is you', None),
    'claude-pricing': ('## If this is you', None),
    'claude-usage-limits': ('## If this is you', None),
    'how-many-tokens-in-claude-pro': ('## If this is you', None),
    'claude-family-plan': ('## If this is you', None),
    'claude-limit-reset': ('## If this is you', None),
    'is-claude-pro-worth-it': ('## If this is you', None),
    'claude-team-plan': ('## If this is you', None),
    'claude-pro-vs-max': ('## What changed this autumn', 'Still deciding which [AI assistant](/ai-assistants/) to pay for in the first place? Uncle keeps those answers on one page.'),
    'claude-sonnet-vs-opus': ('## The four Claude models, in one line each', 'Choosing between Claude and another [AI assistant](/ai-assistants/)? Uncle keeps those answers on one page.'),
    'cursor-vs-claude-code': ('## What happened to Cursor in 2026', 'These two are not the only options. If you are still choosing an [AI coding assistant](/ai-coding-tools/), Uncle keeps the rest of the answers on one page.'),
}
def uplink(md, slug):
    h, sent = UPLINK[slug]
    if sent is None: return md   # this guide carries its own upward link
    m = re.search(re.escape(h) + r'\n\n[^\n]+\n', md)
    assert m, slug
    return md[:m.end()] + '\n' + sent + '\n' + md[m.end():]
DOC_LINKS = {}

CSS = '''
.prose{max-width:760px;min-width:0}
.prose h2{margin:64px 0 18px;font-size:clamp(28px,3.2cqw,40px);font-weight:600;letter-spacing:-0.04em;line-height:1.1}
.prose h3{margin:36px 0 12px;font-size:clamp(20px,2cqw,24px);font-weight:600;letter-spacing:-0.025em;line-height:1.25}
.prose p,.prose li{font-size:clamp(17px,1.45cqw,19px);line-height:1.6}
.prose p{margin:0 0 18px}
.prose ul,.prose ol{margin:0 0 22px;padding-left:24px}
.prose li{margin:0 0 10px}
.prose a{color:#4B3BFF;text-decoration:underline;text-underline-offset:3px}
.prose strong{font-weight:600}
.prose code{font-family:'Geist Mono',ui-monospace,monospace;font-size:0.9em;background:#F3F4F6;border-radius:6px;padding:2px 6px}
.tw{overflow-x:auto;margin:8px 0 28px;-webkit-overflow-scrolling:touch}
.tw .t{font-size:16px;min-width:560px}
.tw .t th,.tw .t td{padding:14px 18px;vertical-align:top}
.prose .formula{margin:8px 0 24px;padding:20px 24px;border-radius:16px;background:#F3F4F6;font-size:clamp(17px,1.5cqw,20px);font-weight:500;line-height:1.5}
.gl{display:grid;grid-template-columns:minmax(0,760px) 260px;gap:72px;justify-content:space-between;align-items:start}
.toc-d{position:sticky;top:24px;padding-top:56px}
.toc-d ol,.toc-m ol{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:2px}
.toc-d a,.toc-m a{display:block;padding:6px 0;font-size:16px;line-height:1.35;color:#454A5A;text-decoration:none}
.toc-d a:hover,.toc-m a:hover{color:#0A0B0F;opacity:1}
.toc-m{display:none;margin:24px 0 8px;border:1px solid #E6E8EC;border-radius:16px;padding:14px 18px}
.toc-m summary{cursor:pointer;font-weight:600;font-size:17px;min-height:28px}
.toc-m ol{margin-top:8px}
.prose h2{scroll-margin-top:24px}
@container (max-width:1040px){.gl{grid-template-columns:minmax(0,1fr)}.toc-d{display:none}.toc-m{display:block}}
.gcard{display:flex;flex-direction:column;gap:12px;padding:28px;border:1px solid #E6E8EC;border-radius:20px;text-decoration:none}
.gcard:hover{opacity:1;border-color:#0A0B0F}
'''

def head(title, desc, path, ld, og_type='article'):
    return '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="robots" content="noindex">
<link rel="canonical" href="https://saasuncle.com%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:type" content="%s">
<meta property="og:url" content="https://saasuncle.com%s">
<meta name="theme-color" content="#0A0B0F">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
<script type="application/ld+json">%s</script>
<style>
%s
%s
html{scroll-behavior:smooth}
input:focus-visible,button:focus-visible,a:focus-visible{outline:3px solid #A69CFF;outline-offset:2px}
@media (prefers-reduced-motion: reduce){html{scroll-behavior:auto}}
</style>
</head>
''' % (H.escape(title), H.escape(desc), path, H.escape(title), H.escape(desc), og_type, path,
       json.dumps(ld, ensure_ascii=False), g['PCSS'], CSS)

def links(html):
    return html

def page(title, desc, path, ld, inner, og_type='article', navkey='guides'):
    body = inner if navkey is None else g['nav'](navkey) + inner + g['footer']()
    return head(title, desc, path, ld, og_type) + '''<body>
<div style="container-type: inline-size; background: #FFFFFF; color: %s; font-family: 'Geist', system-ui, sans-serif">
%s
</div>
<script>%s</script>
</body>
</html>
''' % (INK, body, RJS)

def prep(md):
    md = md.replace('\r', '')
    md = md.split('\n## Research notes')[0]
    lines = md.split('\n')
    lines = lines[1:]  # drop H1, rendered separately
    md = '\n'.join(lines).lstrip()
    for k, v in DOC_LINKS.items():
        md = md.replace(k, v)
    md = re.sub(r'```latex\n.*?```', '<p class="formula">If hours waiting each month × your hourly value is more than $80, pick Max.</p>', md, flags=re.S)
    md = re.sub(r'^\*\*(.+?\?)\*\*\\\n', r'### \1\n\n', md, flags=re.M)
    md = md.replace('\\\n', '\n')
    return md

def render(md):
    html = markdown.markdown(md, extensions=['tables', 'sane_lists', 'toc'])
    html = html.replace('<table>', '<div class="tw"><table class="t">').replace('</table>', '</table></div>')
    html = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" rel="noopener" target="_blank"', html)
    return html

def faqs(md):
    out = []
    for m in re.finditer(r'^### ([^\n]+\?)\n\n(.+?)(?=\n\n### |\n\n## |\Z)', md, flags=re.M | re.S):
        q = m.group(1).strip()
        a = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', m.group(2).strip())
        a = re.sub(r'[*_`]', '', a)
        out.append({'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}})
    return out

def crumbs(items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': 'https://saasuncle.com' + u} for i, (n, u) in enumerate(items)]}

for p in POSTS:
    md = uplink(prep(open(os.path.join(SRC, p['src'])).read()), p['slug'])
    bad = [c for c in ['\u2014', '\u2013', '!'] if c in md.replace('<!--', '')]
    assert not bad, (p['slug'], bad)
    path = '/guides/%s/' % p['slug']
    graph = [
        {'@type': 'Article', 'headline': p['h1'], 'description': p['desc'], 'datePublished': DATE_ISO,
         'dateModified': DATE_ISO, 'author': {'@type': 'Organization', 'name': 'SaaS Uncle', 'url': 'https://saasuncle.com/'},
         'publisher': {'@type': 'Organization', 'name': 'SaaS Uncle', 'url': 'https://saasuncle.com/'},
         'mainEntityOfPage': 'https://saasuncle.com' + path},
        crumbs([('Home', '/'), ('Guides', '/guides/'), (p['h1'], path)]),
    ]
    fq = faqs(md)
    if fq:
        graph.append({'@type': 'FAQPage', 'mainEntity': fq})
    ld = {'@context': 'https://schema.org', '@graph': graph}
    others = ''.join('<li><a href="/guides/%s/">%s</a></li>' % (o['slug'], H.escape(o['h1'])) for o in POSTS if o is not p)
    body = render(md)
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    toc = ''.join('<li><a href="#%s">%s</a></li>' % (i, t) for i, t in heads)
    ans = [a for a in g['ANSWERS'] if a['href'] == path][0]
    k = body.find('<h2', 5)
    body = body[:k] + '<div style="margin:8px 0 32px">' + g['one_more'](ans['more']) + '</div>\n' + body[k:]
    inner = '''<main class="wrap" style="padding-top:clamp(16px,3cqw,40px);padding-bottom:clamp(56px,8cqw,120px)">
<nav aria-label="Breadcrumb" class="cap" style="color:%s;margin-bottom:20px"><a href="/" style="text-decoration:none">Home</a> / <a href="/guides/" style="text-decoration:none">Guides</a></nav>
<article>
<h1 class="d2" style="max-width:920px">%s</h1>
<div style="display:flex;flex-wrap:wrap;align-items:center;gap:12px 20px;margin:24px 0 8px">%s<p class="cap" style="color:%s">Prices are US web prices before tax.</p></div>
<div class="gl">
<div class="prose">
<details class="toc-m"><summary>On this page</summary><ol>%s</ol></details>
%s
</div>
<aside class="toc-d" aria-label="On this page"><p class="cap" style="font-weight:600;margin-bottom:10px">On this page</p><ol>%s</ol></aside>
</div>
</article>
</main>
''' % (N[600], H.escape(p['h1']), g['stamp']('Checked ' + g['CHECKED']), N[600], toc, body, toc)
    os.makedirs(OUT + path, exist_ok=True)
    open(OUT + path + 'index.html', 'w').write(page(p['title'], p['desc'], path, ld, inner))
    print('wrote', path, len(fq), 'faqs')

pickof = {a['href']: a['pick'] for a in g['ANSWERS']}
cards = ''.join('''<a class="gcard" href="/guides/%s/"><span class="d3">%s</span><span class="body" style="color:%s">%s</span><span style="font-size:22px;font-weight:600;letter-spacing:-0.03em">%s</span><span class="cap mono" style="color:%s;margin-top:auto"><time datetime="%s" data-c="0" data-ck="guide:%s">Checked %s</time></span></a>''' % (
    p['slug'], H.escape(p['h1']), N[700], H.escape(p['card']), g['hl'](pickof['/guides/%s/' % p['slug']]), N[600], RC.last(REC, 'guide:' + p['slug']), p['slug'], RC.day(RC.last(REC, 'guide:' + p['slug']))) for p in POSTS)
idx = '''<main class="wrap" style="padding-top:clamp(24px,4cqw,56px);padding-bottom:clamp(56px,8cqw,120px)">
<h1 class="d2">Guides</h1>
<p class="lead" style="color:%s;max-width:680px;margin:20px 0 48px">One question, one answer, dated. Uncle checks the prices and plans so you can decide in one read.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px">%s</div>
<h2 class="d3" style="margin:72px 0 8px">Browse by topic</h2>
<div style="display:flex;flex-direction:column;border-bottom:1px solid #E6E8EC">%s</div>
</main>
''' % (N[700], cards, ''.join('<a href="%s" style="display:flex;align-items:center;min-height:56px;border-top:1px solid #E6E8EC;font-size:20px;font-weight:600;letter-spacing:-0.02em;text-decoration:none">%s</a>' % (h, t) for t, h in HUBS))
os.makedirs(OUT + '/guides', exist_ok=True); os.makedirs(OUT + '/about', exist_ok=True)
ld = {'@context': 'https://schema.org', '@graph': [crumbs([('Home', '/'), ('Guides', '/guides/')])]}
open(OUT + '/guides/index.html', 'w').write(page('Guides: SaaS Uncle', 'Short, dated answers to the software questions people ask most: which plan, which model, which tool.', '/guides/', ld, idx, 'website', 'guides'))

home_ld = {'@context': 'https://schema.org', '@graph': [{'@type': 'WebSite', 'name': 'SaaS Uncle', 'url': 'https://saasuncle.com/'}, {'@type': 'Organization', 'name': 'SaaS Uncle', 'url': 'https://saasuncle.com/', 'logo': 'https://saasuncle.com/favicon.svg'}]}
open(OUT + '/index.html', 'w').write(page('SaaS Uncle: dated answers on which plan, model or tool to pay for', 'Which plan, which model, which tool. One dated answer, the catch, the way out, and the mistake Uncle would avoid if he were you.', '/', home_ld, g['home'], 'website', None))
open(OUT + '/about/index.html', 'w').write(page('About SaaS Uncle: how we check and how we make money', 'Why SaaS Uncle exists, who Uncle is, how every answer is checked and dated, and how we make money.', '/about/', {'@context': 'https://schema.org', '@graph': [crumbs([('Home', '/'), ('About', '/about/')])]}, g['about'], 'website', None))
open(OUT + '/404.html', 'w').write(page('Page not found: SaaS Uncle', 'This page has moved or never existed.', '/404', {'@context': 'https://schema.org', '@graph': []}, g['nf'], 'website', None))
urls = ['/', '/about/', '/guides/', '/updates/'] + [h for t, h in HUBS] + ['/guides/%s/' % p['slug'] for p in POSTS]
open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join('  <url><loc>https://saasuncle.com%s</loc><lastmod>%s</lastmod></url>\n' % (u, RC.modified(REC, u)) for u in urls) + '</urlset>\n')
open(OUT + '/robots.txt', 'w').write('User-agent: *\nDisallow:\n\nSitemap: https://saasuncle.com/sitemap.xml\n')
print(sorted(os.path.relpath(os.path.join(r, f), OUT) for r, _, fs in os.walk(OUT) for f in fs))
