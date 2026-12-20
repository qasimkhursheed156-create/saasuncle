# SaaS Uncle guides page: every answer by topic, with the topics always in reach.
import os, re, json, html as H
os.chdir(os.environ['SU_SRC'])
u = {'__name__': 'updates'}
exec(open('updates.py').read(), u)
hb = {'__name__': 'hubs'}
exec(open('hubs.py').read().split('\nfor p in PAGES: build(p)')[0], hb)
h3, ic, IC, OUT, RC, REC, LIVE, PAGES, DESK = u['h3'], u['ic'], u['IC'], u['OUT'], u['RC'], u['REC'], hb['LIVE'], hb['PAGES'], hb['DESK']
URL = '/guides/'
ICON = {'ai-assistants': '<path d="M5 6h14v9H9.5L5 19z"/>', 'ai-coding-tools': '<path d="M9 8l-4 4 4 4M15 8l4 4-4 4"/>',
        'mcp-servers': '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.2 10.9l7.6-3.8M8.2 13.1l7.6 3.8"/>',
        'work-software': '<rect x="4" y="5" width="16" height="14" rx="2"/><path d="M4 10h16M10 10v9"/>',
        'cancel': '<path d="M10 5H6a1 1 0 0 0-1 1v12a1 1 0 0 0 1 1h4M14 8l4 4-4 4M18 12H9"/>'}

def card(t, href):
    a = LIVE.get(href)
    if a:
        slug = href.strip('/').split('/')[-1]; at = RC.last(REC, 'guide:' + slug)
        return '<a class="bc" href="%s" data-s="%s"><b>%s</b><span>Uncle says: <strong>%s</strong>, %s</span><span class="bcm"><time datetime="%s" data-c="0" data-ck="guide:%s">Checked %s</time></span></a>' % (
            href, H.escape((t + ' ' + a['pick'] + ' ' + a['q']).lower()), t, a['pick'], a['price'][0].lower() + a['price'][1:], at, slug, RC.day(at))
    return '<div class="bc soon" data-s="%s"><b>%s</b><span>Being written</span></div>' % (H.escape(t.lower()), t)

secs, rail, total = '', '', 0
for p in PAGES:
    k = DESK[p['url']]; items = [it for _, _, its in p['clusters'] for it in its]
    items.sort(key=lambda it: it[1] not in LIVE); n = len(items); done = len([it for it in items if it[1] in LIVE]); total += n
    said = ('%d answered, %d being written.' % (done, n - done)) if done else ('%d being written.' % n)
    secs += '''<section id="%s" data-topic><div class="bth"><h2><a href="%s">%s%s</a></h2><p>%s</p>%s</div><div class="bg">%s</div></section>
''' % (k, p['url'], p['name'], ic(IC['right'], 22), said, RC.pulse(REC, 'desk:' + k, row=True), ''.join(card(t, h) for t, h in items))
    rail += '<a href="#%s">%s<span>%s</span><b>%d</b></a>' % (k, ic(ICON[k]), p['name'], n)
rail = '<a href="#all" aria-current="true">%s<span>All topics</span><b>%d</b></a>' % (ic(IC['menu']), total) + rail

XCSS = '''
.bhh{display:flex;align-items:center;gap:16px}.br{padding-bottom:0}.bh{padding-top:32px;padding-bottom:40px;gap:16px}.bh h1{font-size:40px;letter-spacing:-.035em;line-height:1.08}.bs{display:flex;align-items:center;gap:12px;height:56px;padding:0 16px;border:1px solid var(--ink);border-radius:var(--r2);width:100%;max-width:560px;color:var(--g600)}
.bs input{flex:1;min-width:0;border:0;outline:0;background:none;font:inherit;color:var(--ink)}.bs:focus-within{outline:3px solid #A69CFF;outline-offset:2px}
.br{display:grid;grid-template-columns:232px minmax(0,1fr);gap:64px;align-items:start;padding-bottom:96px}
.tr{position:sticky;top:96px;display:flex;flex-direction:column;gap:2px}
.tr a{display:flex;align-items:center;gap:12px;min-height:44px;padding:0 12px;border-radius:var(--r1);font-size:16px;color:var(--g700);text-decoration:none;transition:background var(--fast),color var(--fast)}
.tr a:hover{color:var(--ink);background:var(--g50)}.tr a[aria-current=true]{background:var(--g50);color:var(--ink);font-weight:600}
.tr b{margin-left:auto;font-weight:400;color:var(--g600)}
.bl{display:flex;flex-direction:column;gap:64px;min-width:0}
.bth{display:flex;flex-wrap:wrap;align-items:center;gap:6px 20px;margin-bottom:20px}
.bth h2{font-size:28px;letter-spacing:-.03em;line-height:1.15}.bth h2 a{display:inline-flex;align-items:center;gap:8px;text-decoration:none}.bth h2 a:hover{text-decoration:underline;text-underline-offset:5px;text-decoration-thickness:2px}
.bth h2 svg{transition:transform var(--fast) var(--out)}.bth h2 a:hover svg{transform:translateX(4px)}
.bth p{font-size:16px;color:var(--g600)}.bth .chk{margin-left:auto;flex-wrap:nowrap;align-items:center;gap:12px}.bth .chk .pt{flex:none}.bth .chk .tk{margin-top:0}
.bg{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px}
.bc{display:flex;flex-direction:column;gap:6px;padding:16px 18px;border:1px solid var(--ink);border-radius:var(--r2);text-decoration:none;min-height:120px;transition:transform var(--fast) var(--out)}
.bc b{font-size:18px;font-weight:600;letter-spacing:-.02em;line-height:1.25}.bc span{font-size:16px;line-height:1.4;color:var(--g600)}.bc strong{font-weight:600;color:var(--ink)}
.bc .bcm{margin-top:auto;padding-top:8px;font:500 14px/1 "Geist Mono",ui-monospace,monospace;color:var(--g600)}
a.bc:hover{transform:translateY(-2px)}a.bc:hover b{text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:2px}
.bc.soon{border-color:transparent;background:var(--g50);min-height:0}.bc.soon b{font-weight:500;color:var(--g700)}
@media (max-width:959px){.br{grid-template-columns:minmax(0,1fr);gap:32px}
.tr{position:static;flex-direction:row;overflow-x:auto;gap:4px;margin:0 calc(var(--pad)*-1);padding:0 var(--pad) 4px;scrollbar-width:none}.tr::-webkit-scrollbar{display:none}
.tr a{flex:none;white-space:nowrap}.tr b{margin-left:0}}
@media (max-width:599px){.bh h1{font-size:28px;letter-spacing:-.03em}.bl{gap:48px}.bth h2{font-size:22px}.bth .chk{margin-left:0;flex-basis:100%}.bg{grid-template-columns:minmax(0,1fr);gap:8px}.bc{min-height:0}}
'''
XJS = '''
(()=>{const d=document,$$=(s,r=d)=>[...r.querySelectorAll(s)],q=d.querySelector('.bs input'),secs=$$('[data-topic]'),links=$$('.tr a'),none=d.querySelector('.bl .none2');let cur='all';
const paint=()=>{const w=q.value.toLowerCase().trim().split(/\\s+/).filter(Boolean);let n=0;
  secs.forEach(s=>{let m=0;$$('.bc',s).forEach(c=>{const ok=w.every(x=>c.dataset.s.includes(x));c.hidden=!ok;if(ok)m++});s.hidden=!(cur==='all'||s.id===cur)||!m;if(!s.hidden)n+=m});
  none.hidden=n>0;links.forEach(a=>a.setAttribute('aria-current',a.hash==='#'+cur))};
const go=h=>{cur=secs.some(s=>'#'+s.id===h)?h.slice(1):'all';paint()};
links.forEach(a=>a.addEventListener('click',e=>{e.preventDefault();q.value='';go(a.hash);history.replaceState(null,'',cur==='all'?location.pathname:a.hash);
  a.scrollIntoView({block:'nearest',inline:'center'});if(d.querySelector('.br').getBoundingClientRect().top<0)d.querySelector('.br').scrollIntoView()}));
q.addEventListener('input',()=>{if(q.value.trim())cur='all';paint()});addEventListener('hashchange',()=>{q.value='';go(location.hash)});go(location.hash)})();
'''
MAIN = '''<section class="wrap hh bh">
<div class="bhh">%s<h1><span class="ln"><span>Every answer, by topic.</span></span></h1></div>
<p class="lead">Pick a topic, or type the name of a tool or a plan. Each answer gives one recommendation for a stated situation, with the price, the catch and the way out.</p>
<label class="bs">%s<input type="search" placeholder="Search %d topics" autocomplete="off" aria-label="Search topics"></label>
</section>
<div class="wrap br">
<nav class="tr" aria-label="Topics">%s</nav>
<div class="bl">
%s<p class="none2" hidden>Uncle has no answer for that yet. Try a tool or a plan name.</p>
</div>
</div>
<section class="wrap end"><div class="et" data-rv><h2>We keep up so you can decide.</h2>
<p class="lead">Every answer gives one recommendation for a stated situation, with the price, the catch and the way out. Each one is dated and checked again.</p>
<p><a class="btn" href="/updates/">See what changed%s</a></p></div><div class="bu" data-rv>%s</div></section>
''' % (h3['face']('good', 56), ic(IC['search']), total, rail, secs, ic(IC['right']), u['g']['ufull'](300, 'good', label='Uncle, standing with his hands in his pockets'))
ld = {'@context': 'https://schema.org', '@graph': [{'@type': 'CollectionPage', 'name': 'Guides', 'url': 'https://saasuncle.com/guides/', 'dateModified': RC.modified(REC, URL)},
      {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://saasuncle.com/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Guides', 'item': 'https://saasuncle.com/guides/'}]}]}
JS = open('hub.js').read().replace('__IDX__', json.dumps(h3['idx'], ensure_ascii=False, separators=(',', ':'))) + h3['RJS'] + XJS
page = u['shell']('Guides: every answer by topic, from SaaS Uncle', 'Short, dated answers to the software questions people ask most: which plan, which model, which tool. Browse them by topic.', URL, ld, u['CSS'] + XCSS, JS, MAIN, 'Skip to the answers')
open(OUT + URL + 'index.html', 'w').write(page)
print(URL, len(page), 'topics', total)
