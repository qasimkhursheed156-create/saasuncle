# SaaS Uncle site v2: real content only, every link goes somewhere.
import os
exec(open(os.path.join(os.environ['SU_SRC'], 'brand.py')).read())

import record as RC
REC = RC.load()   # the one source for every date on the site
CHECKED = RC.day(RC.last(REC, 'site'))

PCSS = '''body{margin:0}
a{color:inherit}a:hover{opacity:0.72}
.wrap{max-width:1200px;margin:0 auto;padding-left:clamp(20px,5cqw,56px);padding-right:clamp(20px,5cqw,56px)}
.sec{padding-top:clamp(56px,8cqw,112px);padding-bottom:clamp(56px,8cqw,112px)}
.mono{font-family:'Geist Mono',ui-monospace,monospace}
.wm{font-weight:600;letter-spacing:-0.04em;line-height:1}
.d1{margin:0;font-size:clamp(44px,8.6cqw,112px);font-weight:600;letter-spacing:-0.055em;line-height:0.96}
.d2{margin:0;font-size:clamp(34px,5cqw,68px);font-weight:600;letter-spacing:-0.05em;line-height:1.02}
.d3{margin:0;font-size:clamp(22px,2.3cqw,30px);font-weight:600;letter-spacing:-0.03em;line-height:1.2}
.lead{margin:0;font-size:clamp(19px,1.9cqw,25px);line-height:1.42;letter-spacing:-0.01em}
.body{margin:0;font-size:clamp(17px,1.4cqw,19px);line-height:1.55}
.cap{margin:0;font-size:16px;line-height:1.45}
.row{display:grid;grid-template-columns:var(--c,280px) minmax(0,1fr);column-gap:40px;align-items:baseline;padding:22px 0;border-top:1px solid #E6E8EC}
.t{width:100%;min-width:640px;border-collapse:separate;border-spacing:0;overflow:clip;border:1px solid #E6E8EC;border-radius:20px;font-size:18px;line-height:1.4}
.t th,.t td{text-align:left;padding:18px 22px;border-bottom:1px solid #E6E8EC;font-weight:400;vertical-align:middle}
.t thead th{font-weight:600;border-bottom:0;background:#0A0B0F;color:#fff}
.t tbody tr:last-child th,.t tbody tr:last-child td{border-bottom:0}
.nv a{display:inline-flex;align-items:center;min-height:44px;text-decoration:none}
.hero{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:40px 64px;align-items:start}
.qlist a{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 16px;align-items:center;padding:20px 0;border-top:1px solid #E6E8EC;text-decoration:none}
.qlist a:hover{opacity:1}.qlist a:hover .qq{text-decoration:underline;text-underline-offset:4px}
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.card{display:flex;flex-direction:column;gap:20px;padding:28px;border:1px solid #E6E8EC;border-radius:24px;background:#fff}
.kv{display:grid;grid-template-columns:104px minmax(0,1fr);gap:4px 16px;padding:14px 0;border-top:1px solid #E6E8EC}
.omt{display:grid;grid-template-columns:44px minmax(0,1fr);gap:14px;padding:18px;border-radius:18px;background:#FFF6ED}
.chg{display:grid;grid-template-columns:150px minmax(0,1.25fr) minmax(0,1fr);gap:8px 36px;padding:22px 0;border-top:1px solid #E6E8EC;align-items:baseline}
.skip{display:grid;grid-template-columns:minmax(0,320px) minmax(0,1fr) auto;gap:6px 36px;padding:22px 0;border-top:1px solid #E6E8EC;align-items:baseline}
.mistakes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
@container (max-width:1040px){.cards,.mistakes{grid-template-columns:1fr}.card{padding:24px}}
@container (max-width:860px){.hero{grid-template-columns:1fr}}
@container (max-width:760px){.row{grid-template-columns:1fr;row-gap:6px}.chg,.skip{grid-template-columns:1fr;gap:6px}.nvcta{display:none !important}.nv{gap:0 18px !important;font-size:17px !important}}'''

def abtn(text, href, bg, fg, border='0'):
    return '<a href="%s" style="display:inline-flex;align-items:center;gap:10px;height:56px;padding:0 24px;border-radius:14px;border:%s;background:%s;color:%s;font-size:18px;font-weight:600;text-decoration:none;white-space:nowrap;box-sizing:border-box">%s%s</a>' % (href, border, bg, fg, text, icon('right', 20, 2.25))
def alink(text, href, col=None):
    return '<a href="%s" style="display:inline-flex;align-items:center;gap:8px;min-height:44px;font-size:18px;font-weight:600;text-decoration:underline;text-decoration-color:%s;text-decoration-thickness:0.11em;text-underline-offset:0.2em">%s</a>' % (href, col or I[500], text)
def rows(items, c=280, line=None, label_col=None, text_col=None):
    return '<div style="border-bottom:1px solid %s">%s</div>' % (line or N[100], ''.join(
        '<div class="row" style="--c:%dpx;%s"><div class="d3"%s>%s</div><p class="body" style="color:%s">%s</p></div>'
        % (c, 'border-top-color:%s' % line if line else '', ' style="color:%s"' % label_col if label_col else '', a, text_col or N[700], b) for a, b in items))
def fluid(svg):
    return svg.replace('style="flex:none;', 'style="flex:none;max-width:100%;height:auto;', 1)
def head2(title, lead=None, link=None, dark=False):
    l = '<p class="lead" style="color:%s;max-width:700px">%s</p>' % (N[300] if dark else N[700], lead) if lead else ''
    return '<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:16px 40px"><div style="display:flex;flex-direction:column;gap:16px;min-width:0"><h2 class="d2">%s</h2>%s</div>%s</div>' % (title, l, link or '')

def nav(here=''):
    lk = lambda t, h, k: '<a href="%s"%s>%s</a>' % (h, ' aria-current="page" style="text-decoration:underline;text-underline-offset:6px;text-decoration-thickness:2px"' if k == here else '', t)
    return ''.join([
        '<header class="wrap" style="display:flex;align-items:center;justify-content:space-between;gap:4px 24px;padding-top:20px;padding-bottom:20px;flex-wrap:wrap">',
        '<a href="/" aria-label="SaaS Uncle home" style="text-decoration:none;display:inline-flex;min-height:44px;align-items:center">%s</a>' % lockup(36, 28),
        '<nav class="nv" aria-label="Main" style="display:flex;flex-wrap:wrap;gap:0 30px;font-size:18px;font-weight:500">%s%s%s%s</nav>' % (
            lk('Guides', '/guides/', 'guides'), lk('What changed', '/updates/', 'changed'), lk('Skip list', '/#skip', 'skip'), lk('About', '/about/', 'about')),
        '<a class="nvcta" href="/#answers" style="display:inline-flex;align-items:center;height:48px;padding:0 20px;border-radius:12px;background:%s;color:#fff;font-size:17px;font-weight:600;text-decoration:none;white-space:nowrap">Get the answers</a>' % INK,
        '</header>'])

def footer():
    lk = lambda t, h: '<a href="%s" style="display:flex;align-items:center;min-height:44px;font-size:18px;text-decoration:none">%s</a>' % (h, t)
    return ''.join([
        '<footer class="wrap" style="padding-bottom:56px"><div style="border-top:3px solid %s;padding-top:36px;display:flex;flex-wrap:wrap;gap:32px 64px;justify-content:space-between">' % INK,
        '<div style="flex:1 1 320px;display:flex;flex-direction:column;gap:18px">%s<p class="body" style="color:%s;max-width:400px">We keep up so you can decide. Every answer is dated. Sponsored listings will always be labelled. Uncle is a drawing. The checks are automated, and a person approves every change to an answer.</p></div>' % (lockup(36, 28), N[700]),
        '<nav aria-label="Answers" style="display:flex;flex-direction:column">%s%s%s</nav>' % (lk('Guides', '/guides/'), lk('What changed', '/updates/'), lk('Skip list', '/#skip')),
        '<nav aria-label="Company" style="display:flex;flex-direction:column">%s%s%s</nav>' % (lk('About', '/about/'), lk('How we check', '/about/#check'), lk('How we make money', '/about/#money')),
        '</div><p class="cap" style="color:%s;margin-top:40px;display:flex;flex-wrap:wrap;gap:4px 32px;justify-content:space-between"><span class="mono">2026 SaaS Uncle</span><span>%s</span></p></footer>' % (N[600], RC.footline(REC))])

# ---------------- content ----------------
ANSWERS = [
] + [
    dict(q='Is Claude Max worth it over Pro?', short='Claude Pro or Max?', pick='Stay on Pro', price='$20 a month', mark='good',
         href='/guides/claude-pro-vs-max/',
         why='Pro and Max run the same models and tools. Max only buys more room.',
         catch='Long Claude Code sessions fill the 5-hour window fast, and Fable 5.2 costs extra on Pro.',
         out='Easy. Max bills monthly, so you can step back down at the end of any month.',
         more='Before you upgrade, switch on usage credits for a month. Max costs $80 more than Pro. If your overflow costs less than that, Pro plus credits is cheaper.'),
    dict(q='Claude Sonnet or Opus for my work?', short='Sonnet or Opus?', pick='Opus by default', price='Both on every paid plan', mark='good',
         href='/guides/claude-sonnet-vs-opus/',
         why='Opus handles vague asks and long, multi-step jobs better and often needs fewer turns.',
         catch='It costs twice as much per token and fills your plan\u2019s usage faster.',
         out='Free and instant. Switch models from the menu, or with /model in Claude Code.',
         more='Cheaper per token is not cheaper per job. In one five-build test on the 5.5 models, run before 21 December 2026, Opus finished for $107.67 against Sonnet\u2019s $118.33, and 154 minutes sooner.'),
    dict(q='Cursor or Claude Code for coding?', short='Cursor or Claude Code?', pick='Claude Code', price='On Claude Pro, $20 a month', mark='good',
         href='/guides/cursor-vs-claude-code/',
         why='Your $20 covers Claude\u2019s best coding models. Cursor, now Grok Build, charges extra for Claude on top of $30.',
         catch='Claude Code runs Claude models only and has no tab autocomplete.',
         out='Easy. Claude Pro is monthly, and Claude Code also runs inside VS Code and Grok Build.',
         more='On an old Cursor plan? Check your usage page before you touch the new plans. Switching is permanent, and the old plan cannot come back.'),
]

# what changed out there now lives in the record, with every other date
ANSWERS.append(dict(q='Is the Claude Team plan right for my team?', short='Claude Team plan?', pick='Team Standard, monthly first', price='$25 a seat a month', mark='good',
         href='/guides/claude-team-plan/',
         why='It is the same Claude, with one bill, one admin screen and single sign-on.',
         catch='At least 2 seats, card payment only, and no audit logs or SCIM.',
         out='Easy on monthly billing. A yearly plan is paid up front.',
         more='Before you buy seats for everyone, count who would use it every week. An unused seat is the most common waste on a team plan.'))
ANSWERS.append(dict(q='Is Claude Pro worth it over Free?', short='Claude Free or Pro?', pick='Try Pro for one month', price='$20 a month', mark='good',
         href='/guides/is-claude-pro-worth-it/',
         why='Pro is the first plan with Claude Code, Opus and unlimited projects, and it has at least 5 times the usage of Free in each session.',
         catch='Pro still has a 5-hour limit and a weekly limit, and Fable costs extra.',
         out='Easy on monthly billing. The yearly plan is $200 up front.',
         more='Do not pay yearly on day one. You save $40 and give up your exit for 12 months. Prove the habit for a month first.'))
ANSWERS.append(dict(q='ChatGPT Plus or Claude Pro?', short='ChatGPT Plus or Claude Pro?', pick='Try both, a month each', price='$20 a month each', mark='unsure', href='/guides/chatgpt-plus-vs-claude-pro/',
         why='They cost the same and neither locks you in, so a month of each tells you more than any table.',
         catch='Both have a 5-hour limit and a weekly limit, and neither publishes a fixed number of messages.',
         out='Easy. Both bill monthly, so you can stop either at the end of a month.',
         more='Do not run both for a year out of habit. Decide at the end of the second month, and cancel the one you opened less.'))
ANSWERS.append(dict(q='Which Claude plan should I try?', short='Which Claude plan?', pick='Start on the lowest plan that fits', price='$0 to $200 a month', mark='good', href='/guides/claude-pricing/',
         why='Every paid plan runs the same Claude. Higher plans buy more room, not a better model.',
         catch='Every plan has usage limits, and the yearly options are paid up front.',
         out='Easy on monthly billing. Step down or cancel at the end of any month.',
         more='Move up one step at a time, and only after a normal week proves you need to. Skipping a step is how people end up paying for room they never use.'))
ANSWERS.append(dict(q='How do Claude usage limits work?', short='Claude usage limits?', pick='Count a normal week first', price='Limits on every plan', mark='unsure', href='/guides/claude-usage-limits/',
         why='Limits depend on the model, the length of the chat and the size of your files, so only your own week can tell you.',
         catch='Anthropic publishes multiples between plans, not a fixed number of messages.',
         out='Wait for the reset, switch on usage credits, or move up a plan for a month.',
         more='Before paying for a bigger plan, start a new chat more often. A long chat is re-read every time you send a message, and that is what drains a limit fastest.'))
ANSWERS.append(dict(q='How many tokens do you get with Claude Pro?', short='Tokens in Claude Pro?', pick='No fixed number', price='$20 a month', mark='unsure', href='/guides/how-many-tokens-in-claude-pro/',
         why='Pro is sold as usage that refills every 5 hours and every week, not as a token count.',
         catch='You cannot work out in advance how many messages or documents a session will hold.',
         out='If you need a known number of tokens, the API bills per token and Pro does not.',
         more='If someone quotes you an exact token figure for Pro, ask where it came from. Anthropic does not publish one, so it is an estimate from one person’s week.'))
ANSWERS.append(dict(q='Is there a Claude family plan?', short='Claude family plan?', pick='Separate accounts', price='$0 to $20 each a month', mark='good', href='/guides/claude-family-plan/',
         why='Anthropic lists no family plan. Separate accounts keep each person’s chats and memory apart.',
         catch='There is no discount for a second person, and no shared billing unless you take a Team plan.',
         out='Easy. Each account is on its own, so one person stopping changes nothing for the other.',
         more='Do not share one login to save $20. Claude remembers across chats, so two people in one account end up with each other’s context in their answers.'))
ANSWERS.append(dict(q='When does the Claude limit reset?', short='Claude limit reset?', pick='Check Settings > Usage', price='Every 5 hours and every week', mark='good', href='/guides/claude-limit-reset/',
         why='Your weekly reset time is fixed to your account, so the only reliable answer is the one on your own usage screen.',
         catch='A 5-hour refill does not refill the weekly limit. You need room in both.',
         out='If you cannot wait, usage credits keep you working, or a bigger plan for a month.',
         more='Put your weekly reset time in your calendar. Then you can schedule the heavy job for the day after it, not the day before.'))
ANSWERS.append(dict(q='MCP or API?', short='MCP or API?', pick='Both, for different jobs', price='Free standard, paid in usage', mark='good', href='/guides/mcp-vs-api/',
         why='An API suits a job your code already knows. MCP suits a job where a model has to choose the step.',
         catch='Every connected tool is described to the model on each request, and that is billed as input.',
         out='Easy. An MCP server sits on top of your systems. Disconnect it and nothing underneath changes.',
         more='Do not wrap your whole API and call it an MCP server. Offer a few tools shaped around what people ask for.'))
ANSWERS.append(dict(q='Which MCP servers are worth connecting?', short='Best MCP servers?', pick='Official ones, 2 or 3 at most', price='Mostly free to connect', mark='good', href='/guides/best-mcp-servers/',
         why='The company that owns a tool fixes its own server when the product changes. A community copy depends on spare time.',
         catch='Each server adds tool descriptions the model reads on every request, so more servers means more usage.',
         out='Easy. Disconnect it, then revoke its access in the tool’s own security settings.',
         more='Review connected apps once a quarter. A sign-in stays live until someone revokes it.'))
ANSWERS.append(dict(q='Which Claude skills are worth using?', short='Best Claude skills?', pick='The built-in ones, then one you write', price='Included on every plan', mark='good', href='/guides/best-claude-skills/',
         why='Claude loads a skill when it judges it relevant. A few sharp ones get picked correctly.',
         catch='A skill can contain scripts. One from a stranger is code from a stranger.',
         out='Easy. Switch it off or delete it. Your chats and files are not changed.',
         more='Write the description as the situation it applies to. A vague description is why a good skill never runs.'))
ANSWERS.append(dict(q='What does Claude Code cost?', short='Claude Code pricing?', pick='Claude Pro, then Max only if a week proves it', price='$20 a month', mark='good', href='/guides/claude-code-pricing/',
         why='Claude Code has no price of its own. It comes with every paid Claude plan, on the same usage as chat.',
         catch='Coding uses the limits faster than chat, because the whole session is sent with every request.',
         out='Easy on monthly billing. Max and Ultra are monthly only.',
         more='Clear the session between unrelated jobs. It costs nothing and stretches a plan further than an upgrade.'))
ANSWERS.append(dict(q='What does Cursor cost now?', short='Cursor pricing?', pick='Keep an old plan. New: Plus, then Premium', price='$8 to $30 a month', mark='unsure', href='/guides/cursor-pricing/',
         why='The new Grok Build plans include Grok and Composer models. Claude, GPT and Gemini cost extra.',
         catch='The usage pool is shared with Grok chat, and Claude is billed per token on top.',
         out='Easy to cancel. An old Cursor plan cannot be bought again once you leave it.',
         more='Screenshot your current plan before you touch billing, so you know exactly what you would give up.'))
ANSWERS.append(dict(q='Claude Code or Codex?', short='Claude Code or Codex?', pick='The one you already pay for, then a week of the other', price='$20 a month each', mark='unsure', href='/guides/claude-code-vs-codex/',
         why='Both start at $20 and both include chat. The plan you already have is a free trial of its agent.',
         catch='Neither gives usage in hours. Your own week of work is the only measure.',
         out='Easy for both. Keep project rules in an AGENTS.md file either one can read.',
         more='Write your project instructions once, in a plain file. It outlives every agent you will pay for.'))
ANSWERS.append(dict(q='Notion or Obsidian?', short='Notion or Obsidian?', pick='Notion for a team, Obsidian for yourself', price='$0 to $20 a seat a month', mark='unsure', href='/guides/notion-vs-obsidian/',
         why='Notion is built around sharing. Obsidian is built around owning your files.',
         catch='Notion’s AI sits on the $20 Business plan. Obsidian’s sync across devices is a paid add-on.',
         out='Free from Obsidian, since your notes are already files. From Notion, you export and rebuild databases.',
         more='Write for two weeks before you design a system. More people abandon a notes app over setup than over a missing feature.'))
ANSWERS.append(dict(q='Supabase or Firebase?', short='Supabase or Firebase?', pick='Supabase for web, Firebase for offline mobile', price='$0, then $25 a month or pay as you go', mark='unsure', href='/guides/supabase-vs-firebase/',
         why='Related data is one query in Postgres. In Firestore the same screen can take many reads, and each is billed.',
         catch='Supabase free projects pause after 1 week idle. Firebase’s bill has no flat ceiling.',
         out='From Supabase, a standard Postgres export. From Firebase, a rewrite of your data model.',
         more='Decide who writes the security rules before launch. Most leaks on either come from rules left open in development.'))
ANSWERS.append(dict(q='GoHighLevel or HubSpot?', short='GoHighLevel or HubSpot?', pick='GoHighLevel for agencies, HubSpot for one business', price='$0 to $800 a month', mark='unsure', href='/guides/gohighlevel-vs-hubspot/',
         why='GoHighLevel is built around one account per client. HubSpot is built around one company’s pipeline.',
         catch='GoHighLevel adds usage charges. HubSpot’s automation sits on Professional, with a $3,000 onboarding fee.',
         out='Contacts export from both. Workflows and sequences have to be rebuilt.',
         more='Write your follow-up messages before you choose the software. No tool fixes a lead nobody replied to.'))
ANSWERS.append(dict(q='How do I cancel ChatGPT?', short='Cancel ChatGPT?', pick='Settings, then Billing', price='Access runs to the period end', mark='good', href='/guides/how-to-cancel-chatgpt/',
         why='App subscriptions are billed by Apple or Google, so the website cannot cancel them.',
         catch='Cancel at least 24 hours before the billing date. Cancelling does not refund what you paid.',
         out='You can subscribe again at any time. Cancelling does not delete your account.',
         more='Export what you want to keep before the paid period ends.'))
ANSWERS.append(dict(q='How do I cancel Canva?', short='Cancel Canva?', pick='Settings, Billing, Cancel plan', price='Or pause for up to 3 months', mark='good', href='/guides/how-to-cancel-canva/',
         why='A Canva plan belongs to a team, so it can sit in a different team or account from the one you are in.',
         catch='The older Canva Teams plan cannot be bought again once cancelled.',
         out='Pause instead. Monthly plans, and annual plans close to renewal, pause for up to 3 months with no charge.',
         more='Download final copies of client work before the paid period ends.'))
ANSWERS.append(dict(q='How do I cancel Claude?', short='Cancel Claude?', pick='Settings, then Billing', price='Access runs to the period end', mark='good', href='/guides/how-to-cancel-claude/',
         why='A plan bought in a phone app is billed by Apple or Google and has to be cancelled there.',
         catch='Bought usage credits are not refunded when you cancel, and only work again with a paid plan.',
         out='You can subscribe again whenever you like.',
         more='Spend your usage credits and limit resets before the plan ends.'))
ANSWERS.append(dict(q='How do I cancel Base44?', short='Cancel Base44?', pick='Workspace settings, Plan & Subscriptions', price='Access runs to the period end', mark='good', href='/guides/how-to-cancel-base44/',
         why='A Base44 plan belongs to a workspace, and only the workspace owner can cancel it.',
         catch='The Free plan keeps 5 apps published and has no custom domain, so live apps can go offline.',
         out='Select Keep my plan at any time before the plan ends.',
         more='Cancel early. The terms let Base44 try the renewal charge up to 3 weeks ahead, and the plan still runs to the end.'))
ANSWERS.append(dict(q='Is Base44 worth it?', short='Base44, worth it?', pick='Try it for a first version', price='$0, then from $16 a month billed yearly', mark='unsure', href='/guides/base44-review/',
         why='People who published their builds describe a usable first version in about 10 minutes.',
         catch='Repairs use credits too, and some features looked finished when they were not.',
         out='Code and data export, but the database, login and integrations have to be rebuilt.',
         more='When the AI says a feature is done, use it once as a customer would before anyone pays you.'))
CHANGES = [(RC.day(e['date']), e['what'], e['effect'], e['mean'], RC.href(REC, e)) for e in RC.entries(REC, kind='vendor')]

SKIPS = [
    ('Max 20x', 'It was renamed Ultra on 30 October. Any guide still selling it is out of date.', '/guides/claude-pro-vs-max/'),
    ('Two Pro accounts', 'Your history ends up split in two, and it breaks the usage policy. Max is the honest route.', '/guides/claude-pro-vs-max/'),
    ('Sonnet at max effort', 'It burns tokens for little gain. If a task needs that much thinking, use Opus.', '/guides/claude-sonnet-vs-opus/'),
    ('Cursor price tables from before October', 'They show Claude included at $20. The new plans charge for it separately.', '/guides/cursor-vs-claude-code/'),
]

def verdict_chip(kind):
    col = {'changed': (I[500], '#fff', 'Verdict changed'), 'unchanged': (N[100], N[800], 'Verdict holds'), 'watching': (A[100], A[800], 'Watching')}[kind]
    return '<span style="display:inline-block;background:%s;color:%s;font-size:15px;font-weight:600;padding:4px 10px;border-radius:8px;white-space:nowrap">%s</span>' % col

def one_more(text, dark=False):
    return '<div class="omt"><div style="width:44px;height:44px">%s</div><div style="display:flex;flex-direction:column;gap:4px"><p class="cap" style="font-weight:600;color:%s">One more thing from Uncle</p><p class="body" style="color:%s">%s</p></div></div>' % (avatar(44, 'good', '#FFFFFF'), A[800], N[800], text)

def answer_card(a):
    kv = lambda k, v: '<div class="kv"><span class="cap" style="font-weight:600;color:%s">%s</span><span class="cap" style="color:%s;font-size:17px">%s</span></div>' % (N[800], k, N[700], v)
    return ''.join([
        '<article class="card">',
        '<p class="body" style="color:%s">%s</p>' % (N[600], a['q']),
        '<div style="display:flex;flex-direction:column;gap:10px"><p style="margin:0;font-size:clamp(32px,3.4cqw,42px);font-weight:600;letter-spacing:-0.045em;line-height:1.05">%s</p><p class="cap mono" style="color:%s">%s</p></div>' % (hl(a['pick']), N[600], a['price']),
        '<div style="border-bottom:1px solid %s">%s%s%s</div>' % (N[100], kv('Why', a['why']), kv('The catch', a['catch']), kv('The way out', a['out'])),
        one_more(a['more']),
        '<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;margin-top:auto">%s%s</div>' % (alink('Read the full answer', a['href']), stamp('Checked ' + CHECKED, rot=-1.5)),
        '</article>'])

# ---------------- home ----------------
qlist = ''.join('<a href="%s"><span style="display:flex;flex-direction:column;gap:6px;min-width:0"><span class="qq" style="font-size:clamp(19px,1.8cqw,22px);font-weight:600;letter-spacing:-0.02em">%s</span><span class="cap" style="color:%s">Uncle says: <span style="font-weight:600;color:%s">%s</span></span></span><span style="display:flex;color:%s">%s</span></a>' % (
    a['href'], a['short'], N[600], INK, a['pick'], I[500], icon('right', 24)) for a in ANSWERS)

chgrows = ''.join('<div class="chg"><span class="cap mono" style="color:%s">%s</span><p class="body" style="color:%s">%s</p><div style="display:flex;flex-direction:column;gap:8px;align-items:flex-start"><span>%s</span><p class="cap" style="color:%s">%s <a href="%s" style="color:%s">Read why</a></p></div></div>' % (
    N[600], d, N[800], what, verdict_chip(k), N[700], mean, href, I[600]) for d, what, k, mean, href in CHANGES)

skiprows = ''.join('<div class="skip"><div class="d3">%s</div><p class="body" style="color:%s">%s</p><a href="%s" class="cap" style="color:%s;white-space:nowrap">Details</a></div>' % (
    strike(t), N[700], why, href, I[600]) for t, why, href in SKIPS)

mistakes = [
    ('Upgrading after one bad day', 'One wall in a busy week is not a pattern. Track a normal week of limits before you pay $80 more a month.'),
    ('Picking by the price per token', 'The cheap model can cost more per finished job. Count the job, not the token.'),
    ('Leaving a plan you cannot get back', 'Old plans are often the better deal. Check what you would lose before you switch.'),
]

home = ''.join([
    nav(),
    '<section class="wrap" style="padding-top:clamp(20px,4cqw,56px);padding-bottom:clamp(48px,7cqw,96px)"><div class="hero">',
    '<div style="display:flex;flex-direction:column;gap:clamp(20px,3cqw,32px)">',
    '<h1 class="d1">We keep up so you can decide.</h1>',
    '<p class="lead" style="color:%s;max-width:560px">Which plan, which model, which tool. One dated answer, the catch, the way out, and the mistake Uncle would avoid if he were you.</p>' % N[700],
    '<div style="display:flex;flex-wrap:wrap;align-items:center;gap:16px 24px">%s%s</div></div>' % (abtn('Read this week\u2019s answers', '#answers', I[500], '#fff'), stamp('Checked ' + CHECKED)),
    '<div style="border:1px solid %s;border-radius:28px;padding:clamp(22px,2.4cqw,32px);background:%s">' % (N[100], N[50]),
    '<div style="display:flex;align-items:center;gap:14px;margin-bottom:8px">%s<div><p class="body" style="font-weight:600">Answered this week</p><p class="cap" style="color:%s">Tap a question for the full answer</p></div></div>' % (avatar(52, 'good', '#FFFFFF'), N[600]),
    '<div class="qlist" style="border-bottom:1px solid %s">%s</div>' % (N[100], qlist),
    '<p class="cap" style="color:%s;margin-top:16px">More categories are on the way. Each one gets the same treatment: one pick, dated.</p>' % N[600],
    '</div></div></section>',

    '<section class="wrap" id="answers" style="padding-bottom:clamp(56px,8cqw,112px);display:flex;flex-direction:column;gap:36px">',
    head2('Short answers', 'One question, one pick. The reason, the catch and the way out sit under it, plus the thing Uncle wishes someone had told him.', alink('All guides', '/guides/')),
    '<div class="cards">%s</div></section>' % ''.join(answer_card(a) for a in ANSWERS),

    '<section style="background:%s"><div class="wrap sec" id="changed" style="display:flex;flex-direction:column;gap:32px">' % N[50],
    head2('What changed lately', 'Prices and plans move. Every change is dated, and each one says what it does to the verdict.'),
    '<div style="border-bottom:1px solid %s">%s</div></div></section>' % (N[100], chgrows),

    '<section class="wrap sec" id="skip" style="display:flex;flex-direction:column;gap:32px">',
    head2('You can ignore these', 'Half of deciding is knowing what to stop reading about. Each one gets a fair reason, and none gets a dig.'),
    '<div style="border-bottom:1px solid %s">%s</div></section>' % (N[100], skiprows),

    '<section style="background:%s;color:#fff"><div class="wrap" style="display:flex;flex-wrap:wrap;gap:24px 72px;align-items:flex-end;padding-top:clamp(56px,8cqw,104px)">' % INK,
    '<div style="flex:1 1 220px;display:flex;justify-content:center;align-self:flex-end">%s</div>' % fluid(ufull(400, 'good', label='Uncle, standing with his hands in his pockets')),
    '<div style="flex:999 1 520px;min-width:0;display:flex;flex-direction:column;gap:24px;padding-bottom:clamp(56px,8cqw,104px)"><h2 class="d2">Why Uncle tells you more than you asked</h2>',
    '<p class="lead" style="color:%s;max-width:660px">He is not showing off. He has paid for the plan he never used, signed the yearly deal he could not leave, and moved to the tool that got bought a month later. He would rather you skip those.</p>' % N[300],
    '<p style="margin:0;font-size:clamp(24px,2.8cqw,36px);font-weight:600;letter-spacing:-0.035em;line-height:1.2;max-width:660px">\u201cYou asked which plan. Here is which plan, and the one thing to check before you pay.\u201d</p>',
    '<div>%s</div></div></div></section>' % abtn('How we check every answer', '/about/', '#fff', INK),

    '<section class="wrap sec" style="display:flex;flex-direction:column;gap:32px">',
    head2('Three mistakes Uncle keeps seeing', 'They cost real money, and every guide is written to steer you round them.'),
    '<div class="mistakes">%s</div></section>' % ''.join('<div style="border-top:3px solid %s;padding-top:22px;display:flex;flex-direction:column;gap:12px"><h3 class="d3">%s</h3><p class="body" style="color:%s">%s</p></div>' % (INK, t, N[700], b) for t, b in mistakes),

    '<section class="wrap" style="padding-bottom:clamp(56px,8cqw,112px);display:flex;flex-direction:column;gap:32px">',
    head2('Why you can trust the pick'),
    rows([('Every answer is dated', 'You always know how old the advice is. If we have not checked in 90 days, the page says so.'),
          ('Money cannot buy a pick', 'If we ever take sponsors, they will be labelled and kept apart from the verdict.'),
          ('Corrections stay up', 'When Uncle gets one wrong, the fix is dated and stays on the page.'),
          ('The way out comes first', 'Every pick tells you what it costs to leave, before you sign up.')], 340),
    '</section>',
    footer(),
])

# ---------------- about ----------------
about = ''.join([
    nav('about'),
    '<section class="wrap" style="padding-top:clamp(20px,4cqw,56px);padding-bottom:clamp(48px,7cqw,96px);display:flex;flex-direction:column;gap:clamp(24px,3.5cqw,48px)">',
    '<h1 class="d1">Someone has to keep up.</h1>',
    '<p style="margin:0;font-size:clamp(22px,2.7cqw,36px);font-weight:500;letter-spacing:-0.03em;line-height:1.28;max-width:960px">You open one tab to check if a plan is worth it. An hour later you have a dozen tabs open, half of them out of date, and no answer. That hour is why SaaS Uncle exists.</p></section>',

    '<section style="background:%s;color:#fff"><div class="wrap sec" style="display:flex;flex-direction:column;gap:28px">' % INK,
    '<h2 class="d2" style="max-width:1000px">Too much choice is the problem now. The cure is someone you trust naming one.</h2>',
    '<p class="lead" style="color:%s;max-width:760px">Tools change their prices, plans and even their names every few weeks. Most comparison pages are paid for, undated or both. So people stall, or pick the loudest one and find out later.</p></div></section>' % N[300],

    '<section style="background:%s"><div class="wrap" style="display:flex;flex-wrap:wrap;gap:24px 72px;align-items:flex-end;padding-top:clamp(56px,8cqw,104px)">' % N[50],
    '<div style="flex:1 1 220px;display:flex;justify-content:center;align-self:flex-end">%s</div>' % fluid(ufull(440, 'good', label='Uncle, standing with his hands in his pockets')),
    '<div style="flex:999 1 520px;min-width:0;display:flex;flex-direction:column;gap:28px;padding-bottom:clamp(56px,8cqw,104px)">',
    head2('Meet Uncle', 'Uncle is a drawing. The checks are automated, and a person approves every change to an answer. He is the standard we hold ourselves to: the relative who knows the field, has nothing to sell and tells you straight.'),
    rows([('Cool about it', 'He has watched enough software come and go to stay calm about all of it.'),
          ('Accurate', 'Every price he quotes has a source and a date. If he is not sure, he says so.'),
          ('More than you asked', 'He tells you the mistake he made, so you can skip it. That is care, not showing off.'),
          ('Never unkind', 'He will say when he would skip a tool. He will not sneer at it, or at you for having chosen it.')], 260, N[200]),
    '</div></div></section>',

    '<section class="wrap sec" id="check" style="display:flex;flex-direction:column;gap:32px">',
    head2('How we check', 'Four steps, the same for every answer, every time.'),
    rows([('Read the source', 'We read the pricing page, the changelog, the help docs and the terms. Then we read what people who use it are saying.'),
          ('Date it', 'Every answer shows the day we last checked it.'),
          ('Check again', 'Each answer is checked again within 30 days. After 90 days without a check, the page says it is stale.'),
          ('Say what moved', 'When something changes we log it, and we say whether it changes the verdict.')], 300),
    '<div style="display:flex;flex-wrap:wrap;gap:20px 40px;align-items:center">%s%s</div></section>' % (stamp('Checked ' + CHECKED, 'fresh'), '<p class="cap" style="color:%s">This is what a fresh answer looks like.</p>' % N[600]),

    '<section class="wrap" id="money" style="padding-bottom:clamp(56px,8cqw,112px);display:flex;flex-direction:column;gap:32px">',
    head2('How we make money', 'You should know who pays for this before you trust a word of it.'),
    rows([('Today', 'Nobody. There are no sponsors and no paid links on the site yet.'),
          ('Later, maybe', 'Sponsored listings and links that pay us if you sign up. Both will be labelled, and kept apart from the verdict.'),
          ('What money will never buy', 'A pick, a kinder verdict, or a place off the skip list.')], 300),
    '</section>',

    '<section style="background:%s;color:#fff"><div class="wrap sec" style="display:flex;flex-direction:column;gap:32px">' % INK,
    head2('What Uncle will never do'),
    rows([('Sell a pick', 'No vendor can pay to be the answer.'), ('Hide a date', 'If the advice is old, the page says so.'),
          ('Take a dig', 'He reports what a tool did. He leaves the adjectives out.'), ('Bury a correction', 'When he is wrong, the fix is dated and stays where you can see it.')], 300, N[700], '#fff', N[300]),
    '</div></section>',

    '<section class="wrap sec" id="wrong" style="display:flex;flex-direction:column;gap:28px">',
    head2('Uncle got it wrong', 'Every correction goes here, newest first, with the date. They stay up for good.'),
    '<div style="border:1px dashed %s;border-radius:20px;padding:28px"><p class="body" style="color:%s">No corrections yet. The first answers went up on 17 December 2026.</p></div></section>' % (N[300], N[700]),

    '<section class="wrap" style="padding-bottom:clamp(56px,8cqw,112px)"><div style="border-top:3px solid %s;padding-top:36px;display:flex;flex-wrap:wrap;gap:28px 64px;align-items:flex-end;justify-content:space-between">' % INK,
    '<div style="flex:999 1 520px;min-width:0"><h2 class="d2">Start with a question you have this week.</h2><p class="lead" style="margin-top:16px;color:%s;max-width:680px">Each answer takes a minute to read and names one pick.</p></div>' % N[700],
    '<div>%s</div></div></section>' % abtn('Read the answers', '/#answers', I[500], '#fff'),
    footer(),
])

nf = ''.join([nav(), '<section class="wrap" style="padding-top:clamp(28px,5cqw,72px);padding-bottom:clamp(56px,8cqw,120px);display:flex;flex-wrap:wrap;gap:40px 72px;align-items:flex-end"><div style="flex:999 1 480px;min-width:0;display:flex;flex-direction:column;gap:24px"><h1 class="d1">Uncle cannot find that page.</h1><p class="lead" style="color:%s;max-width:620px">It may have moved, or the link was wrong. The answers are all on the homepage.</p><div>%s</div></div><div style="flex:1 1 240px;display:flex;justify-content:center">%s</div></section>' % (N[700], abtn('Go to the answers', '/#answers', INK, '#fff'), fluid(uncle(300, 'unsure', label='Uncle, unsure'))), footer()])
