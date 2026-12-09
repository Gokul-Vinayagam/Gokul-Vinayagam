"""Shared design tokens and SVG helpers. Standard library only."""
import base64
import json
import os
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1200          # every card is 1200 wide so the README stacks on one grid
PAD = 56          # one inner margin for every card
GAP = 18          # transparent space under each card, so stacked images keep one rhythm

THEMES = {
    'dark': {
        'card': '#121821', 'line': '#232D3A', 'soft': '#18202B',
        'ink': '#E8EDF3', 'ink2': '#B3BECB', 'muted': '#7D8999',
        'accent': '#7AA7FF', 'on_accent': '#0B1220', 'amber': '#F2B35B',
        'heat': ['#1A222D', '#1D3762', '#2B58A3', '#4C84E6', '#9CC0FF'],
    },
    'light': {
        'card': '#F5F7FA', 'line': '#DEE3EA', 'soft': '#ECF0F5',
        'ink': '#0E1621', 'ink2': '#3A4656', 'muted': '#667385',
        'accent': '#2456D3', 'on_accent': '#FFFFFF', 'amber': '#B26A00',
        'heat': ['#E3E8EF', '#C3D4F6', '#86A9EE', '#3E73DD', '#1A45A8'],
    },
}

_metrics = json.load(open(os.path.join(HERE, 'fonts', 'metrics.json')))


def width(text, size, weight=400, tracking=0.0):
    """Rendered width of text in IBM Plex Sans."""
    table = _metrics[str(weight)]
    return sum(table.get(ch, 0.6) for ch in text) * size + tracking * max(len(text) - 1, 0)


def wrap(text, size, max_w, weight=400):
    lines, cur = [], ''
    for word in text.split():
        trial = (cur + ' ' + word).strip()
        if width(trial, size, weight) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def _font(name):
    with open(os.path.join(HERE, 'fonts', name + '.woff2'), 'rb') as fh:
        return base64.b64encode(fh.read()).decode()


def font_css(sans=(400, 500, 600), mono=False):
    css = []
    for w in sans:
        css.append("@font-face{font-family:'Plex';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"
                   % (w, _font('plex-sans-%d' % w)))
    if mono:
        css.append("@font-face{font-family:'PlexMono';font-weight:500;src:url(data:font/woff2;base64,%s) format('woff2')}"
                   % _font('plex-mono-500'))
    css.append("text{font-family:'Plex','IBM Plex Sans','Segoe UI',Helvetica,Arial,sans-serif;font-kerning:normal}")
    css.append('@media (prefers-reduced-motion:reduce){*{animation:none!important}}')
    return ''.join(css)


def esc(s):
    return escape(s, {'"': '&quot;'})


def svg(height, label, body, css='', defs=''):
    h = height + GAP
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img" aria-label="%s">'
            '<title>%s</title><defs>%s<style>%s</style></defs>%s</svg>'
            % (W, h, W, h, esc(label), esc(label), defs, css, body))


def card(t, height):
    return ('<rect x="0.5" y="0.5" width="%d" height="%d" rx="20" fill="%s" stroke="%s"/>'
            % (W - 1, height - 1, t['card'], t['line']))


def text(x, y, s, size, fill, weight=400, anchor='start', extra=''):
    a = '' if anchor == 'start' else ' text-anchor="%s"' % anchor
    return ('<text x="%s" y="%s" font-size="%s" font-weight="%d" fill="%s"%s%s>%s</text>'
            % (_n(x), _n(y), _n(size), weight, fill, a, extra, esc(s)))


def heading(t, title, note=None, y=68):
    out = text(PAD, y, title, 24, t['ink'], 600, extra=' letter-spacing="-0.3"')
    if note:
        out += text(W - PAD, y, note, 15, t['muted'], 400, 'end')
    return out


def _n(v):
    return ('%.2f' % v).rstrip('0').rstrip('.') if isinstance(v, float) else str(v)


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(content)
