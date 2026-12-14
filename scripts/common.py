"""Shared executive design tokens and seamless SVG helpers. Standard library only."""
import base64
import json
import os
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1200
PAD = 40
GAP = 8

THEMES = {
    'dark': {
        'bg': '#0D1117',
        'surface': '#161B22',
        'soft': '#21262D',
        'line': '#30363D',
        'hairline': '#21262D',
        'ink': '#F0F6FC',
        'ink2': '#C9D1D9',
        'muted': '#8B949E',
        'accent': '#58A6FF',
        'accent_soft': '#1F6FEB',
        'on_accent': '#0D1117',
        'btn_primary_bg': '#F0F6FC',
        'btn_primary_ink': '#0D1117',
        'emerald': '#3FB950',
        'amber': '#D29922',
        'heat': ['#161B22', '#172B4D', '#1F498A', '#3B7DDD', '#79B8FF'],
        'portrait_opacity': (0.22, 0.48, 0.78, 1.0),
    },
    'light': {
        'bg': '#FFFFFF',
        'surface': '#F6F8FA',
        'soft': '#EAEEF2',
        'line': '#D0D7DE',
        'hairline': '#E5EBF1',
        'ink': '#0D1117',
        'ink2': '#32383F',
        'muted': '#656D76',
        'accent': '#0969DA',
        'accent_soft': '#0550AE',
        'on_accent': '#FFFFFF',
        'btn_primary_bg': '#0D1117',
        'btn_primary_ink': '#FFFFFF',
        'emerald': '#1A7F37',
        'amber': '#9A6700',
        'heat': ['#EBEDF0', '#D4E4FF', '#8CB8FF', '#3B7DDD', '#0969DA'],
        'portrait_opacity': (0.38, 0.62, 0.85, 1.0),
    },
}

with open(os.path.join(HERE, 'fonts', 'metrics.json'), 'r', encoding='utf-8') as _fh:
    _metrics = json.load(_fh)


def width(text_str, size, weight=400, tracking=0.0):
    """Rendered width of text in IBM Plex Sans."""
    table = _metrics[str(weight)]
    return sum(table.get(ch, 0.58) for ch in text_str) * size + tracking * max(len(text_str) - 1, 0)


def wrap(text_str, size, max_w, weight=400):
    """Word-wrap text within max_w pixels."""
    lines, cur = [], ''
    for word in text_str.split():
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
    """Embedded base64 @font-face declarations and reduced-motion guard."""
    css = []
    for w in sans:
        css.append(
            "@font-face{font-family:'Plex';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"
            % (w, _font('plex-sans-%d' % w))
        )
    if mono:
        css.append(
            "@font-face{font-family:'PlexMono';font-weight:500;src:url(data:font/woff2;base64,%s) format('woff2')}"
            % _font('plex-mono-500')
        )
    css.append("text{font-family:'Plex','IBM Plex Sans','Segoe UI',Helvetica,Arial,sans-serif;font-kerning:normal}")
    css.append(".mono{font-family:'PlexMono','IBM Plex Mono',Menlo,Consolas,monospace}")
    css.append('@media (prefers-reduced-motion:reduce){*{animation:none!important}}')
    return ''.join(css)


def esc(s):
    return escape(s, {'"': '&quot;'})


def _n(v):
    return ('%.2f' % v).rstrip('0').rstrip('.') if isinstance(v, float) else str(v)


def svg(height, label, body, css='', defs='', width_px=W, gap=GAP):
    h = height + gap
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img" aria-label="%s">'
        '<title>%s</title><defs>%s<style>%s</style></defs>%s</svg>'
        % (width_px, h, width_px, h, esc(label), esc(label), defs, css, body)
    )


def text(x, y, s, size, fill, weight=400, anchor='start', extra=''):
    a = '' if anchor == 'start' else ' text-anchor="%s"' % anchor
    return (
        '<text x="%s" y="%s" font-size="%s" font-weight="%d" fill="%s"%s%s>%s</text>'
        % (_n(x), _n(y), _n(size), weight, fill, a, extra, esc(s))
    )


def mono_text(x, y, s, size, fill, anchor='start', cls='', extra=''):
    a = '' if anchor == 'start' else ' text-anchor="%s"' % anchor
    c = 'mono %s' % cls if cls else 'mono'
    return (
        '<text class="%s" x="%s" y="%s" font-size="%s" font-weight="500" fill="%s"%s%s>%s</text>'
        % (c, _n(x), _n(y), _n(size), fill, a, extra, esc(s))
    )


def corner_ticks(x, y, w, h, color, size=10, sw=1.2, opacity=0.55):
    """Architectural L-shaped registration brackets around a viewport."""
    x2, y2 = x + w, y + h
    d = (
        'M%s %s L%s %s L%s %s '
        'M%s %s L%s %s L%s %s '
        'M%s %s L%s %s L%s %s '
        'M%s %s L%s %s L%s %s'
        % (
            _n(x), _n(y + size), _n(x), _n(y), _n(x + size), _n(y),
            _n(x2 - size), _n(y), _n(x2), _n(y), _n(x2), _n(y + size),
            _n(x), _n(y2 - size), _n(x), _n(y2), _n(x + size), _n(y2),
            _n(x2 - size), _n(y2), _n(x2), _n(y2), _n(x2), _n(y2 - size),
        )
    )
    return '<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-opacity="%s" stroke-linecap="square"/>' % (
        d, color, _n(sw), _n(opacity)
    )


def section_header(t, index, title, note=None, y=34):
    """Luxury framed architectural section header etched natively onto the GitHub canvas."""
    bw, bh = 36, 22
    by = y - 16
    out = [
        '<rect x="0.5" y="%.1f" width="%d" height="%d" rx="6" fill="%s" stroke="%s"/>' % (by, bw, bh, t['surface'], t['line']),
        '<rect x="0.5" y="%.1f" width="3" height="%d" rx="1.5" fill="%s"/>' % (by + 4, bh - 8, t['accent']),
        mono_text(20, y - 0.5, index, 12, t['accent'], 'middle', extra=' style="letter-spacing:0.6px"'),
        text(50, y, title, 18.5, t['ink'], 600, extra=' letter-spacing="-0.25"'),
    ]
    if note:
        out.append(text(W, y, note, 13.5, t['muted'], 400, 'end'))
    out.append('<line x1="0" x2="%d" y1="%d" y2="%d" stroke="%s"/>' % (W, y + 17, y + 17, t['line']))
    return ''.join(out)


def write(path, content):
    if path.endswith('.svg'):
        import xml.etree.ElementTree as ET
        ET.fromstring(content)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(content)
