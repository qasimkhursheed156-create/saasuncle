# SaaS Uncle brand helpers: palettes, logo lockup, Uncle drawings, stamps.
import json, os, sys

OUT = 'project'
HFILE = 'heights.json'

# ---------- colour ----------
def s2l(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def l2s(x):
    x = max(0.0, min(1.0, x))
    return round((12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055) * 255)
def cbrt(x):
    return x ** (1 / 3) if x >= 0 else -((-x) ** (1 / 3))
def to_lab(h):
    r, g, b = [s2l(int(h[i:i + 2], 16)) for i in (1, 3, 5)]
    l = cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b)
    m = cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b)
    s = cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b)
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)
def to_hex(L, a, b):
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return '#%02X%02X%02X' % (l2s(4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s),
                              l2s(-1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s),
                              l2s(-0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s))
def mix(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))
def scale(base):
    lab = to_lab(base)
    dark = (0.20, lab[1] * 0.45, lab[2] * 0.45)
    out = {500: base.upper()}
    for k, t in ((50, 0.90), (100, 0.80), (200, 0.62), (300, 0.42), (400, 0.20)):
        out[k] = to_hex(*mix(lab, (1.0, 0.0, 0.0), t))
    for k, t in ((600, 0.20), (700, 0.42), (800, 0.64), (900, 0.84)):
        out[k] = to_hex(*mix(lab, dark, t))
    return out
def lum(h):
    r, g, b = [s2l(int(h[i:i + 2], 16)) for i in (1, 3, 5)]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b
def cr(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)
def on(bg, dark):
    best = '#FFFFFF' if cr('#FFFFFF', bg) >= cr(dark, bg) else dark
    return best if cr(best, bg) >= 4.5 else '#000000'

STEPS = (50, 100, 200, 300, 400, 500, 600, 700, 800, 900)
I = {50: '#F1F0FF', 100: '#E3E0FF', 200: '#C8C2FF', 300: '#A69CFF', 400: '#7B6EFF', 500: '#4B3BFF',
     600: '#3A2BDB', 700: '#2C20AD', 800: '#1F167D', 900: '#140E52'}
N = {50: '#F5F6F8', 100: '#E6E8EC', 200: '#D2D5DD', 300: '#B9BDC8', 400: '#8A90A0', 500: '#5A6072',
     600: '#454A5A', 700: '#2A2E3A', 800: '#181B24', 900: '#0A0B0F'}
M, A, R = scale('#16B38A'), scale('#F5A524'), scale('#E5484D')
INK = N[900]
SH1 = '0 1px 2px rgba(10,11,15,0.05), 0 4px 12px rgba(10,11,15,0.05)'
SH2 = '0 2px 6px rgba(10,11,15,0.05), 0 18px 44px rgba(10,11,15,0.10)'
MONO = "font-family:'Geist Mono',ui-monospace,monospace;"

# ---------- shared pieces ----------
U = 'M20 18v15a12 12 0 0 0 24 0v-3'
def mark(sz, bg=None, fg='#fff', label=None):
    aria = 'role="img" aria-label="%s"' % label if label else 'aria-hidden="true"'
    return ('<svg width="%d" height="%d" viewBox="0 0 64 64" %s style="flex:none"><rect width="64" height="64" rx="16" fill="%s"/>'
            '<path d="%s" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round"/><circle cx="44" cy="19" r="4.5" fill="%s"/></svg>'
            % (sz, sz, aria, bg or I[500], U, fg, fg))
def uonly(sz, col, pos=None, dot=None):
    st = 'position:absolute;%s' % pos if pos else 'flex:none'
    return ('<svg aria-hidden="true" width="%d" height="%d" viewBox="0 0 64 64" style="%s"><path d="%s" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
            '<circle cx="44" cy="19" r="4.5" fill="%s"/></svg>' % (sz, sz, st, U, col, dot or col))
def lockup(msz, fsz, color=INK, bg=None, fg='#fff', gap=None):
    return ('<span style="display:inline-flex;align-items:center;gap:%dpx">%s<span class="wm" style="font-size:%dpx;color:%s">saasuncle</span></span>'
            % (gap or round(msz * 0.3), mark(msz, bg, fg), fsz, color))
UDEFS = '<defs><clipPath id="uh"><rect x="62" y="34" width="76" height="90" rx="34"/></clipPath></defs>'
def uhead(mood='good'):
    brows = {'good': 'M70 55q12-5 24 0M106 55q12-5 24 0', 'unsure': 'M70 56h24M106 52q12-8 24-3', 'skip': 'M70 56h24M106 56h24'}[mood]
    mouth = {'good': 'M90 108q9 6 20-2', 'unsure': 'M91 110l18-3', 'skip': 'M92 111h16'}[mood]
    reye = '<circle cx="118" cy="77" r="4" fill="%s"/>' % INK if mood == 'unsure' else '<path d="M110 75h16" stroke="%s" stroke-width="3.5"/><path d="M114 75a4 4 0 0 0 8 0z" fill="%s"/>' % (INK, INK)
    sw = 'fill="#fff" stroke="%s" stroke-width="5"' % INK
    return ''.join([
        '<g transform="rotate(-4 100 124)">',
        '<circle cx="62" cy="84" r="8" %s/><circle cx="138" cy="84" r="8" %s/>' % (sw, sw),
        '<rect x="62" y="34" width="76" height="90" rx="34" fill="#fff"/>',
        '<path d="M60 90C66 98 76 102 84 100C90 92 110 92 116 100C124 102 134 98 140 90V130H60Z" fill="%s" clip-path="url(#uh)"/>' % N[300],
        '<rect x="62" y="34" width="76" height="90" rx="34" fill="none" stroke="%s" stroke-width="5"/>' % INK,
        '<path d="M60 70V56C58 34 68 14 90 10C114 3 145 16 142 46V70C140 58 134 51 126 48C112 45 98 44 88 35C82 42 72 46 66 53C62 58 60 64 60 70Z" fill="%s" stroke="%s" stroke-width="5"/>' % (N[300], INK),
        '<path d="M90 33C100 21 116 17 132 25M102 40C111 32 123 30 136 37" stroke="%s" stroke-width="3"/>' % N[500],
        '<circle cx="82" cy="76" r="14" fill="%s" stroke="%s" stroke-width="5"/><circle cx="118" cy="76" r="14" fill="%s" stroke="%s" stroke-width="5"/>' % (I[100], INK, I[100], INK),
        '<path d="M96 74q4-3 8 0" stroke="%s" stroke-width="5"/>' % INK,
        '<path d="M74 76h16M110 76h16" stroke="%s" stroke-width="3.5"/>' % INK if mood == 'skip' else '<path d="M74 75h16" stroke="%s" stroke-width="3.5"/><path d="M78 75a4 4 0 0 0 8 0z" fill="%s"/>%s' % (INK, INK, reye),
        '<path d="%s" stroke="%s" stroke-width="5"/>' % (brows, INK),
        '<path d="%s" stroke="%s" stroke-width="4.5"/>' % (mouth, INK),
        '</g>'])
def utorso():
    return ''.join([
        '<rect x="80" y="110" width="40" height="40" rx="8" fill="%s"/>' % N[700],
        '<path d="M22 200v-22a40 40 0 0 1 40-40h76a40 40 0 0 1 40 40v22z" fill="%s"/>' % I[500],
        '<path d="M80 138L100 196L120 138Z" fill="%s"/>' % N[700],
        '<path d="M80 138L64 144L86 178L100 196Z" fill="%s"/><path d="M120 138L136 144L114 178L100 196Z" fill="%s"/>' % (I[700], I[700]),
        '<circle cx="72" cy="158" r="3.5" fill="#fff"/>'])
def uncle(sz, mood='good', bust=True, label=None, style=''):
    aria = 'role="img" aria-label="%s"' % label if label else 'aria-hidden="true"'
    return ('<svg width="%d" height="%d" viewBox="%s" fill="none" stroke-linecap="round" stroke-linejoin="round" %s style="flex:none;%s">%s%s%s</svg>'
            % (sz, sz, '0 0 200 200' if bust else '42 4 116 116', aria, style, UDEFS, utorso() if bust else '<rect x="80" y="110" width="40" height="40" rx="8" fill="%s"/>' % N[700], uhead(mood)))
def ufull(h, mood='good', label=None, style=''):
    aria = 'role="img" aria-label="%s"' % label if label else 'aria-hidden="true"'
    body = ''.join([
        '<path d="M64 300H122L116 462H72Z" fill="%s"/><path d="M118 300H176L186 462H142Z" fill="%s"/>' % (N[700], N[700]),
        '<rect x="56" y="456" width="66" height="26" rx="13" fill="#fff" stroke="%s" stroke-width="5"/><rect x="136" y="456" width="66" height="26" rx="13" fill="#fff" stroke="%s" stroke-width="5"/>' % (INK, INK),
        '<path d="M58 178H182V312a10 10 0 0 1-10 10H68a10 10 0 0 1-10-10Z" fill="%s"/>' % I[500],
        '<g transform="translate(20 0)">%s</g>' % utorso(),
        '<path d="M120 196V322" stroke="%s" stroke-width="4"/><circle cx="120" cy="222" r="4.5" fill="%s"/>' % (I[700], I[800]),
        '<path d="M52 170C34 214 40 262 70 286" stroke="%s" stroke-width="30"/><path d="M188 170C206 214 200 262 170 286" stroke="%s" stroke-width="30"/>' % (I[600], I[600]),
        '<path d="M58 280l34 8M182 280l-34 8" stroke="%s" stroke-width="5"/>' % I[800],
        '<g transform="translate(120 124) scale(1.14) translate(-100 -124)">%s</g>' % uhead(mood)])
    return ('<svg width="%d" height="%d" viewBox="0 0 240 500" fill="none" stroke-linecap="round" stroke-linejoin="round" %s style="flex:none;%s">%s%s</svg>'
            % (round(h * 240 / 500), h, aria, style, UDEFS, body))
def avatar(sz, mood='good', bg=None):
    return '<span style="flex:none;display:block;width:%dpx;height:%dpx;border-radius:50%%;overflow:hidden;background:%s">%s</span>' % (sz, sz, bg or N[100], uncle(sz, mood, False))
ICONS = {
    'search': '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>',
    'check': '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    'star': '<path d="m12 3.5 2.6 5.4 5.9.8-4.3 4.1 1.1 5.8L12 16.8l-5.3 2.8 1.1-5.8-4.3-4.1 5.9-.8z"/>',
    'grid': '<rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.5"/>',
    'compare': '<rect x="4" y="5" width="6.5" height="14" rx="1.5"/><rect x="13.5" y="5" width="6.5" height="14" rx="1.5"/>',
    'tag': '<path d="M4 12.5V5a1 1 0 0 1 1-1h7.5L20 11.5 12.5 19z"/><circle cx="8.5" cy="8.5" r="1.25"/>',
    'arrow': '<path d="M8 16 17 7M9.5 7H17v7.5"/>',
    'bookmark': '<path d="M7 4h10v16l-5-4-5 4z"/>',
    'filter': '<path d="M4 7h16M7 12h10M10 17h4"/>',
    'chat': '<path d="M5 5h14v10h-8l-4 4v-4H5z"/>',
    'right': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'cross': '<path d="M6.5 6.5l11 11M17.5 6.5l-11 11"/>',
    'minus': '<path d="M6 12h12"/>',
}
def icon(name, sz=20, sw=2, label=None):
    aria = 'role="img" aria-label="%s"' % label if label else 'aria-hidden="true"'
    return ('<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" %s style="flex:none">%s</svg>'
            % (sz, sz, sw, aria, ICONS[name]))
def btn(text, bg, fg, cap, border='0', disabled=False, ring=None, small=False):
    h, c, fs = (48, 34, 16) if small else (56, 40, 17)
    extra = 'outline:4px solid %s;outline-offset:2px;' % ring if ring else ''
    return ('<button type="button"%s style="display:inline-flex;align-items:center;gap:14px;height:%dpx;padding:0 %dpx 0 22px;border-radius:16px;border:%s;background:%s;color:%s;font:inherit;font-size:%dpx;font-weight:600;white-space:nowrap;%s">'
            '<span>%s</span><span style="display:flex;align-items:center;justify-content:center;width:%dpx;height:%dpx;border-radius:10px;background:%s">%s</span></button>'
            % (' disabled' if disabled else '', h, (h - c) // 2, border, bg, fg, fs, extra, text, c, c, cap, icon('right', 20)))
def tag(text, sc, ic=None):
    if ic:
        return ('<span style="display:inline-flex;align-items:stretch;height:36px;border-radius:10px;overflow:hidden;font-size:16px;font-weight:500;color:%s;white-space:nowrap">'
                '<span style="display:flex;align-items:center;justify-content:center;width:36px;background:%s">%s</span>'
                '<span style="display:flex;align-items:center;padding:0 12px;background:%s">%s</span></span>'
                % (sc[800], sc[200], icon(ic, 18, 2.25), sc[50], text))
    return ('<span style="display:inline-flex;align-items:center;height:36px;padding:0 12px;border-radius:10px;background:%s;color:%s;font-size:16px;font-weight:500;white-space:nowrap">%s</span>'
            % (sc[100], sc[800], text))
def header(title, lead):
    return '<div style="display:flex;flex-direction:column;gap:22px"><h1>%s</h1><p class="lead" style="max-width:780px">%s</p></div>' % (title, lead)
def sec(title, inner, gap=24):
    return '<div style="display:flex;flex-direction:column;gap:%dpx"><h2>%s</h2>%s</div>' % (gap, title, inner)
def grid(cols, inner, gap=16, extra=''):
    c = cols if isinstance(cols, str) else 'repeat(%d,minmax(0,1fr))' % cols
    return '<div style="display:grid;grid-template-columns:%s;gap:%dpx;%s">%s</div>' % (c, gap, extra, inner)
def caps(cols, items, gap=16):
    return grid(cols, ''.join('<p class="cap">%s</p>' % t for t in items), gap)
def note(t, w=820):
    return '<p class="cap" style="font-size:18px;max-width:%dpx">%s</p>' % (w, t)
def well(inner, pad=20, extra=''):
    return '<div style="background:%s;border-radius:32px;padding:%dpx;%s">%s</div>' % (N[50], pad, extra, inner)
def raised(inner, pad=28, extra=''):
    return '<div style="background:#fff;border-radius:20px;padding:%dpx;box-shadow:%s;%s">%s</div>' % (pad, SH1, extra, inner)

def hl(text, bg=None, fg='#fff'):
    return '<span style="display:inline-block;background:%s;color:%s;padding:0 0.16em;border-radius:0.1em;transform:rotate(-0.8deg)">%s</span>' % (bg or I[500], fg, text)
def strike(text, col=None):
    return '<span style="text-decoration:line-through;text-decoration-color:%s;text-decoration-thickness:0.11em;color:%s">%s</span>' % (R[500], col or N[500], text)
def under(text, col=None):
    return '<span style="text-decoration:underline;text-decoration-color:%s;text-decoration-thickness:0.11em;text-underline-offset:0.2em">%s</span>' % (col or I[500], text)
def stamp(text, state='fresh', rot=-1.5, dark=False):
    b = {'fresh': '1.5px solid %s' % ('#fff' if dark else INK), 'ageing': '1.5px solid %s' % N[400], 'stale': '1.5px dashed %s' % N[400]}[state]
    c = {'fresh': '#fff' if dark else INK, 'ageing': N[600], 'stale': N[500]}[state]
    return '<span class="mono" style="display:inline-block;font-size:16px;font-weight:500;line-height:1;padding:8px 11px;border-radius:7px;border:%s;color:%s;transform:rotate(%sdeg);white-space:nowrap">%s</span>' % (b, c, rot, text)
def vmark(kind):
    if kind == 'good':
        return '<span style="font-weight:600">%s</span>' % hl('Good pick')
    if kind == 'unsure':
        return '<span style="font-weight:600">%s</span>' % hl('Not sure', A[200], A[900])
    return '<span style="display:inline-flex;align-items:center;gap:6px;font-weight:600;color:%s">%sSkip it</span>' % (R[700], icon('cross', 18, 2.5))
def aside(text, mood='good', dark=False):
    return '<div style="display:flex;align-items:flex-end;gap:12px">%s<div style="background:%s;color:%s;border-radius:18px 18px 18px 4px;padding:14px 18px;font-size:18px;line-height:1.4">%s</div></div>' % (avatar(48, mood, N[200]), N[800] if dark else N[50], '#fff' if dark else INK, text)
def ledger(rows, lw=280, big=False):
    out = ''
    for a, b in rows:
        out += ('<div style="display:grid;grid-template-columns:%dpx minmax(0,1fr);column-gap:36px;align-items:baseline;padding:%dpx 0;border-top:1px solid %s"><div style="font-size:22px;font-weight:600;letter-spacing:-0.02em;line-height:1.25">%s</div><div style="font-size:%dpx;line-height:1.4;letter-spacing:%s;color:%s">%s</div></div>'
                % (lw, 24 if big else 18, N[100], a, 28 if big else 19, '-0.02em' if big else '0', INK if big else N[700], b))
    return '<div style="border-bottom:1px solid %s">%s</div>' % (N[100], out)
def the_field(cols, rws, pick, maybes, dark=False, gap=6):
    cells = ''
    for i in range(cols * rws):
        c = I[500] if i == pick else (N[400] if i in maybes else (N[700] if dark else N[100]))
        cells += '<div style="aspect-ratio:1;border-radius:22%%;background:%s"></div>' % c
    return '<div aria-hidden="true" style="display:grid;grid-template-columns:repeat(%d,minmax(0,1fr));gap:%dpx">%s</div>' % (cols, gap, cells)
def legend(dark=False):
    items = [(N[700] if dark else N[100], 'Everything out there'), (N[400], 'Worth a look'), (I[500], 'The pick')]
    return '<div style="display:flex;gap:28px;font-size:16px;color:%s">%s</div>' % (N[300] if dark else N[600], ''.join('<span style="display:inline-flex;align-items:center;gap:8px"><span style="width:14px;height:14px;border-radius:4px;background:%s"></span>%s</span>' % (c, t) for c, t in items))
def btn2(text, bg, fg, border='0', ic='right'):
    return '<button type="button" style="display:inline-flex;align-items:center;gap:10px;height:56px;padding:0 24px;border-radius:14px;border:%s;background:%s;color:%s;font:inherit;font-size:18px;font-weight:600;white-space:nowrap">%s%s</button>' % (border, bg, fg, text, icon(ic, 20, 2.25))
def ruled(inner, gap=24):
    return '<div style="border-top:3px solid %s;padding-top:28px;display:flex;flex-direction:column;gap:%dpx">%s</div>' % (INK, gap, inner)
def twocol(at, ax, bt, bx):
    col = lambda ic, sc, t, x: '<div style="border-top:3px solid %s;padding-top:22px;display:flex;flex-direction:column;gap:12px"><h3 style="display:flex;align-items:center;gap:10px"><span style="color:%s;display:flex">%s</span>%s</h3><p class="body">%s</p></div>' % (INK, sc[600], icon(ic, 24, 2.5), t, x)
    return grid(2, col('check', M, at, ax) + col('cross', R, bt, bx), 40)
def points(items, cols=4):
    return grid(cols, ''.join('<p style="border-top:3px solid %s;padding-top:18px;font-size:18px;line-height:1.5">%s</p>' % (INK, t) for t in items), 28)
def bigword(w, t, extra=''):
    return '<div style="border-top:3px solid %s;padding-top:22px;display:flex;flex-direction:column;gap:10px"><div style="font-size:44px;font-weight:600;letter-spacing:-0.04em;line-height:1">%s</div><p class="body">%s</p>%s</div>' % (INK, w, t, extra)

CSS = '''body{margin:0}
a{color:inherit}
h1{margin:0;font-size:92px;font-weight:600;letter-spacing:-0.05em;line-height:0.98}
h2{margin:0;font-size:36px;font-weight:600;letter-spacing:-0.035em;line-height:1.12}
h3{margin:0;font-size:24px;font-weight:600;letter-spacing:-0.02em;line-height:1.25}
p{margin:0}
button,input{font:inherit}
.lead{font-size:24px;line-height:1.4;letter-spacing:-0.01em;color:#5A6072}
.body{font-size:19px;line-height:1.5;color:#454A5A}
.cap{font-size:16px;line-height:1.45;color:#5A6072}
.mono{font-family:'Geist Mono',ui-monospace,monospace}
.wm{font-weight:600;letter-spacing:-0.04em;line-height:1}
.tile{border-radius:24px;display:flex;align-items:center;justify-content:center}
.t{width:100%;border-collapse:separate;border-spacing:0;overflow:clip;border:1px solid #E6E8EC;border-radius:24px;font-size:18px;line-height:1.4}
.t th,.t td{text-align:left;padding:18px 24px;border-bottom:1px solid #E6E8EC;font-weight:400;vertical-align:top}
.t thead th{font-weight:600;border-bottom:0}
.t tbody tr:last-child th,.t tbody tr:last-child td{border-bottom:0}'''

def doc(title, body, H):
    return '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>SaaS Uncle brand kit: %s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
%s
</style>
</helmet>
<div style="width: 1280px; height: %dpx; box-sizing: border-box; padding: 72px; background: #FFFFFF; color: %s; font-family: 'Geist', system-ui, sans-serif; display: flex; flex-direction: column; gap: 72px">
%s
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1280,"height":%d}}'>
class Component extends DCLogic {
renderVals() {
return {};
}
}
</script>
</body>
</html>
''' % (title, CSS, H, INK, body, H)

