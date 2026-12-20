"""The record: the one source for every date on saasuncle.com.

src/data/record.json holds three things:
  desks   who checks what, and every check they ran (time, findings)
  guides  which desk owns a guide, when it was published, whether an edit is pending
  log     what changed out there (kind "vendor") and what we changed on a page (kind "page")

Every page takes its "Checked" date, its check strip, its change list and its
sitemap date from here, so they cannot disagree. Nothing in this file is typed
into a page by hand.

Use it from the command line:
  python src/record.py show
  python src/record.py check ai-assistants --n 2 --found claude-pro-vs-max=detail --fixing claude-pro-vs-max=yes
  python src/record.py log --effect changed --guide cursor-vs-claude-code --date 2026-12-21 --what "..." --mean "..."
  python src/record.py feed desks

A check is only ever written after the check was really run. Never bump a date
to make a page look fresh.
"""
import argparse, datetime as dt, json, os, sys

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'record.json')
MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
EFFECT = {'changed': ('k1', 'Verdict changed'), 'unchanged': ('k2', 'Verdict holds'), 'watching': ('k3', 'Watching')}
FOUND = ('detail', 'watching', 'verdict', 'failed')   # what a check found on one guide; nothing found is left out
UTC = dt.timezone.utc
KEEP = 120   # checks kept per desk, about 60 days


def when(s):
    return dt.datetime.fromisoformat(s.replace('Z', '+00:00') if 'T' in s else s + 'T00:00:00+00:00')

def day(s):
    d = when(s)
    return '%d %s %d' % (d.day, MON[d.month - 1], d.year)

def utc(s):
    d = when(s)
    return '%s, %02d:%02d UTC' % (day(s), d.hour, d.minute)

def now():
    return dt.datetime.now(UTC).strftime('%Y-%m-%dT%H:%M:00Z')


# ---------------- load, check, save ----------------
def validate(r):
    bad = []
    def need(ok, msg):
        if not ok: bad.append(msg)
    limit = (dt.datetime.now(UTC) + dt.timedelta(hours=1)).strftime('%Y-%m-%dT%H:%M:%SZ')
    need(r.get('feed') in ('manual', 'desks'), 'feed must be manual or desks')
    for k, g in r['guides'].items():
        need(g.get('desk') in r['desks'], 'guide %s: unknown desk' % k)
        need(isinstance(g.get('fixing'), bool), 'guide %s: fixing must be true or false' % k)
        try: when(g['published'])
        except Exception: need(False, 'guide %s: bad published date' % k)
    for k, d in r['desks'].items():
        need(isinstance(d.get('topics'), int) and d.get('hub', '').startswith('/'), 'desk %s: needs topics and hub' % k)
        prev = ''
        for c in d['checks']:
            try: when(c['at'])
            except Exception: need(False, 'desk %s: bad check time %r' % (k, c.get('at'))); continue
            need(c['at'].endswith('Z') and c['at'] <= limit, 'desk %s: check %s is in the future or not UTC' % (k, c['at']))
            need(c['at'] > prev, 'desk %s: checks must be oldest first, no repeats (%s)' % (k, c['at'])); prev = c['at']
            need(isinstance(c.get('n'), int) and c['n'] >= 0, 'desk %s: n must be a count' % k)
            for s, f in c.get('guides', {}).items():
                need(r['guides'].get(s, {}).get('desk') == k, 'desk %s: %s is not one of its guides' % (k, s))
                need(f in FOUND, 'desk %s: %r is not one of %s' % (k, f, FOUND))
    for e in r['log']:
        need(e.get('effect') in EFFECT and e.get('kind') in ('vendor', 'page'), 'log %s: bad effect or kind' % e.get('date'))
        need(e.get('guide') in r['guides'] or e.get('desk') in r['desks'], 'log %s: needs a known guide or desk' % e.get('date'))
        need(bool(e.get('what')) and bool(e.get('mean')), 'log %s: needs what and mean' % e.get('date'))
        need(not any(c in e.get('what', '') + e.get('mean', '') for c in '\u2014\u2013!'), 'log %s: no dashes or exclamation marks' % e.get('date'))
        try: need(when(e['date']).strftime('%Y-%m-%d') <= limit[:10], 'log %s: date is in the future' % e['date'])
        except Exception: need(False, 'log: bad date %r' % e.get('date'))
    if bad: sys.exit('The record is not valid:\n  ' + '\n  '.join(bad))
    return r

def load(path=PATH):
    return validate(json.load(open(path, encoding='utf-8')))

def save(r, path=PATH):
    r['log'].sort(key=lambda e: e['date'], reverse=True)
    for d in r['desks'].values(): d['checks'] = d['checks'][-KEEP:]
    validate(r)
    open(path, 'w', encoding='utf-8').write(json.dumps(r, indent=1, ensure_ascii=False) + '\n')


# ---------------- what the pages ask ----------------
def checks(r, key):
    """key is 'site', 'desk:<id>' or 'guide:<slug>'. Returns [(time, found)] oldest first."""
    kind, _, k = key.partition(':')
    if kind == 'guide':
        g = r['guides'][k]
        out = [(c['at'], c.get('guides', {}).get(k, 'none')) for c in r['desks'][g['desk']]['checks']]
        return [c for c in out if c[0] >= g['published'] and c[1] != 'failed']
    ids = [k] if kind == 'desk' else list(r['desks'])
    return sorted((c['at'], 'found' if c['n'] else 'none') for i in ids for c in r['desks'][i]['checks'])

def last(r, key):
    cs = checks(r, key)
    if cs: return cs[-1][0]
    return r['guides'][key[6:]]['published'] if key.startswith('guide:') else r['site']['changed']

def since(r, slug):
    """The day the current verdict was set: publication, or the last verdict change after it."""
    g = r['guides'][slug]
    return max([g['published']] + [e['date'] for e in r['log'] if e.get('guide') == slug and e['effect'] == 'changed' and e['date'] >= g['published']])

def changed(r, slug):
    """The day the page itself last changed. This, not the check date, is what search engines are told."""
    g = r['guides'][slug]
    return max([g['published']] + [e['date'] for e in r['log'] if e.get('guide') == slug and e['kind'] == 'page'])

def desk_of(r, e):
    return e.get('desk') or r['guides'][e['guide']]['desk']

def href(r, e):
    return '/guides/%s/' % e['guide'] if e.get('guide') else r['desks'][e['desk']]['hub']

def entries(r, guide=None, desk=None, kind=None):
    return [e for e in r['log'] if (guide is None or e.get('guide') == guide) and (desk is None or desk_of(r, e) == desk) and (kind is None or e['kind'] == kind)]

def modified(r, path):
    """lastmod for any page."""
    if path.startswith('/guides/') and path.strip('/').split('/')[-1] in r['guides']:
        return max(changed(r, path.strip('/').split('/')[-1]), r['site']['changed'])   # the page template changed too
    days = [r['site']['changed']]
    desk = next((k for k, d in r['desks'].items() if d['hub'] == path), None)
    if path in ('/', '/guides/', '/updates/') or desk:
        days += [e['date'] for e in entries(r, desk=desk)] + [changed(r, s) for s, g in r['guides'].items() if desk in (None, g['desk'])]
    return max(d for d in days if d <= now()[:10])


# ---------------- what the pages show ----------------
def eid(r, e):
    twin = [x for x in r['log'] if x['date'] == e['date']]
    return 'c-' + e['date'] + ('' if e['kind'] == 'vendor' and len([x for x in twin if x['kind'] == 'vendor']) == 1 else '-' + (e.get('guide') or e['desk']))

def stamp(r, key, cls='', ago=1):
    at = last(r, key)
    return '<span class="stamp %s"><time datetime="%s" data-c="%d" data-ck="%s">Checked %s</time></span>' % (cls, at, ago, key, day(at))

def ticks(r, key, n=14):
    cls = {'none': '', 'found': ' class="f"', 'detail': ' class="f"', 'watching': ' class="f"', 'verdict': ' class="v"'}
    return ''.join('<i%s style="--n:%d"></i>' % (cls[f], i) for i, (_, f) in enumerate(checks(r, key)[-n:]))

def pulse(r, key, row=False):
    """The check strip and its sentence. The script on the page redraws it in the reader's own time zone."""
    kind, _, k = key.partition(':'); cs = checks(r, key)
    if row:
        text = utc(cs[-1][0]) if cs else 'No check yet'
    else:
        bits = ['Last check <time datetime="%s">%s</time>.' % (cs[-1][0], utc(cs[-1][0]))] if cs else []
        if kind == 'guide':
            s = since(r, k); n = len([c for c in cs if c[0] >= s])
            if n: bits.append('%d check%s since %s, and the verdict held%s.' % (n, '' if n == 1 else 's', day(s), '' if n == 1 else ' every time'))
            if r['guides'][k]['fixing']: bits.append('<span class="fx">A detail is being updated.</span>')
        elif kind == 'desk':
            bits.append('%d topics watched here.' % r['desks'][k]['topics'])
        else:
            bits.append('%d desks watch %d topics.' % (len(r['desks']), sum(d['topics'] for d in r['desks'].values())))
        text = ' '.join(bits)
        if not text: return ''   # nothing to say yet, as on a guide published since the last check
    return '<%s class="chk" data-pl="%s"%s><span class="tk" aria-hidden="true">%s</span><span class="pt">%s</span></%s>' % (
        'span' if row else 'p', key, ' data-v="row"' if row else '', ticks(r, key), text, 'span' if row else 'p')

def footline(r):
    at = last(r, 'site')
    return 'Last check <time datetime="%s" data-lc>%s</time>. <a href="/updates/">See what changed</a>' % (at, utc(at))

def log_items(r, es, copy=None, link=True, icon='', names=None):
    """Change rows, in the same markup everywhere. copy is None, 'home' or 'page'.
    names maps a guide to its short name, so a page edit says which page it was."""
    out = []
    for i, e in enumerate(es):
        i_d = eid(r, e); k, label = EFFECT[e['effect']]
        why = ' <a class="nw" href="%s">%s</a>' % (href(r, e), 'See the page' if e['kind'] == 'page' else 'Read why') if link else ''
        btn = '' if not copy else '<button class="cp ico" data-%s="#%s" aria-label="Copy link to this change">%s</button>' % ('copy' if copy == 'home' else 'cp', i_d, icon)
        out.append('<li id="%s" data-k="%s" data-t="%s" data-d="%s" data-rv style="--d:%dms"><time datetime="%s">%s</time><p class="what">%s</p><p class="mean"><b class="vk %s">%s.</b> %s%s</p>%s</li>' % (
            i_d, e['effect'], desk_of(r, e), e.get('added', e['date']), min(i, 3) * 60, e['date'], day(e['date']), ('<b>%s.</b> ' % names[e['guide']] if names and e['kind'] == 'page' and e.get('guide') in names else '') + e['what'], k, label, e['mean'], why, btn))
    return ''.join(out)

def public(r):
    """What the pages read while they are open: /record.json."""
    return {'feed': r['feed'],
            'desks': {k: {'topics': d['topics'], 'runs': d['runs'], 'checks': d['checks'][-14:]} for k, d in r['desks'].items()},
            'guides': {k: {'desk': g['desk'], 'published': g['published'], 'fixing': g['fixing'], 'since': since(r, k)} for k, g in r['guides'].items()}}


# ---------------- command line ----------------
def main():
    ap = argparse.ArgumentParser(description='Read or change the record that dates every page.')
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('show', help='print where every desk and guide stands')
    c = sub.add_parser('check', help='write down a check that was just run')
    c.add_argument('desk'); c.add_argument('--at', default=None, help='UTC time, default now')
    c.add_argument('--n', type=int, default=0, help='how many findings the run logged')
    c.add_argument('--found', nargs='*', default=[], metavar='guide=detail|watching|verdict|failed')
    c.add_argument('--fixing', nargs='*', default=[], metavar='guide=yes|no', help='is an approved or proposed edit still waiting')
    l = sub.add_parser('log', help='add a change to the log')
    l.add_argument('--date', default=None); l.add_argument('--kind', default='vendor', choices=['vendor', 'page'])
    l.add_argument('--effect', required=True, choices=list(EFFECT)); l.add_argument('--guide'); l.add_argument('--desk')
    l.add_argument('--what', required=True); l.add_argument('--mean', required=True)
    f = sub.add_parser('feed', help='say whether desks write their checks here on their own'); f.add_argument('mode', choices=['manual', 'desks'])
    a = ap.parse_args(); r = load()
    if a.cmd == 'show':
        print('feed: %s   site last checked: %s' % (r['feed'], utc(last(r, 'site'))))
        for k, d in r['desks'].items(): print('  desk  %-16s %2d topics  %3d checks  last %s' % (k, d['topics'], len(d['checks']), utc(last(r, 'desk:' + k))))
        for k, g in r['guides'].items(): print('  guide %-24s checked %s  changed %s  verdict since %s%s' % (k, utc(last(r, 'guide:' + k)), day(changed(r, k)), day(since(r, k)), '  (edit pending)' if g['fixing'] else ''))
        print('  log   %d entries, newest %s' % (len(r['log']), day(r['log'][0]['date']) if r['log'] else 'none'))
        return
    if a.cmd == 'check':
        if a.desk not in r['desks']: sys.exit('Unknown desk. Pick one of: ' + ', '.join(r['desks']))
        entry = {'at': a.at or now(), 'n': a.n}
        found = dict(x.split('=', 1) for x in a.found)
        if found: entry['guides'] = found
        r['desks'][a.desk]['checks'].append(entry)
        for x in a.fixing:
            s, v = x.split('=', 1)
            if s not in r['guides']: sys.exit('Unknown guide: ' + s)
            r['guides'][s]['fixing'] = v.lower() in ('yes', 'true', '1')
    if a.cmd == 'log':
        e = {'date': a.date or now()[:10], 'kind': a.kind, 'effect': a.effect, 'what': a.what, 'mean': a.mean, 'added': now()[:10]}
        if a.guide: e['guide'] = a.guide
        if a.desk: e['desk'] = a.desk
        r['log'].append(e)
    if a.cmd == 'feed':
        r['feed'] = a.mode
    save(r); print('Saved. Push to main and every page picks it up.')

if __name__ == '__main__':
    main()
