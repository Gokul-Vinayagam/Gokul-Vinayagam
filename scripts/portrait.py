"""Dual-theme photo-derived code portrait renderer. Standard library only.

Dark theme  -> Crisp White Code Face on transparent dark canvas.
Light theme -> Crisp Black Code Face on transparent light canvas.
Cross-browser SVG transitions operate strictly on <text> and <g> elements.
"""
import json
import os
from common import esc


def render_portrait(root, t, mode, px, py, fs=5.85):
    """Render theme-matched portrait SVG group + CSS animations + scan beam."""
    portrait_path = os.path.join(root, 'scripts', 'data', 'portrait_dual.json')
    with open(portrait_path, 'r', encoding='utf-8') as fh:
        p = json.load(fh)

    cols = p['cols']
    rows = p['rows']
    grid = p[mode]

    cw = fs * 0.6
    pw = cols * cw
    ph = rows * fs
    levels = t['portrait_opacity']

    row_elems = []
    for r, line in enumerate(grid):
        runs = []
        cur = None
        start = 0
        for c, (ch, lv) in enumerate(line + [[' ', -1]]):
            key = -1 if ch == ' ' else lv
            if key != cur:
                if cur is not None and cur >= 0:
                    runs.append((start, cur, ''.join(x[0] for x in line[start:c])))
                cur = key
                start = c
        if not runs:
            continue

        y = py + (r + 0.82) * fs
        ts = ''.join(
            '<tspan x="%.1f" class="l%d">%s</tspan>' % (px + s * cw, lv, esc(txt))
            for s, lv, txt in runs
        )
        cls = 'pr pr-a' if r % 2 == 0 else 'pr pr-b'
        delay_ms = 110 + r * 18
        row_elems.append('<text y="%.1f" class="%s" style="animation-delay:%dms">%s</text>' % (y, cls, delay_ms, ts))

    scan_dur = 0.11 + rows * 0.018 + 0.28
    css = (
        '.p text{font-family:\'PlexMono\',\'IBM Plex Mono\',Menlo,Consolas,monospace;'
        'font-size:%spx;font-weight:500;fill:%s;white-space:pre}' % (fs, t['ink'])
        + ''.join('.l%d{fill-opacity:%s}' % (i, v) for i, v in enumerate(levels))
        + '.pr-a{animation:compileA .55s cubic-bezier(.16,1,.3,1) backwards}'
        + '.pr-b{animation:compileB .55s cubic-bezier(.16,1,.3,1) backwards}'
        + '@keyframes compileA{0%%{opacity:0;transform:translateX(-12px)}100%%{opacity:1;transform:translateX(0)}}'
        + '@keyframes compileB{0%%{opacity:0;transform:translateX(12px)}100%%{opacity:1;transform:translateX(0)}}'
        + '.scan{animation:scan %.2fs cubic-bezier(.35,0,.45,1) .11s both}' % scan_dur
        + '@keyframes scan{0%%{transform:translateY(0);opacity:0}8%%{opacity:1}88%%{opacity:1}100%%{transform:translateY(%.1fpx);opacity:0}}' % ph
        + '.scan-amb{opacity:0;animation:scanAmb 11s ease-in-out 3.2s infinite}'
        + '@keyframes scanAmb{0%%,72%%{transform:translateY(0);opacity:0}76%%{opacity:.32}92%%{opacity:.22}100%%{transform:translateY(%.1fpx);opacity:0}}' % ph
    )
    return ''.join(row_elems), css, pw, ph
