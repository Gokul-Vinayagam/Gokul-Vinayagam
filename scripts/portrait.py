"""Dual-theme photo-derived code portrait renderer with 360-degree swarm convergence.

Dark theme  -> Crisp White Code Face on transparent dark canvas.
Light theme -> Crisp Black Code Face on transparent light canvas.
All transforms run strictly on <text> elements (never <tspan>) for universal SVG-in-<img> support.
"""
import json
import math
import os
from common import esc

# 24 radial entry vectors (dx, dy) in pixels so code clusters fly in from every direction
_N_DIRS = 24


def _build_dir_css():
    rules = []
    for k in range(_N_DIRS):
        ang = (2.0 * math.pi * k) / _N_DIRS
        rad = 210 + (k % 3) * 45
        dx = round(math.cos(ang) * rad)
        dy = round(math.sin(ang) * rad)
        rules.append(
            '@keyframes d%d{0%%{opacity:0;transform:translate(%dpx,%dpx)}16%%{opacity:.88}100%%{opacity:1;transform:translate(0,0)}}'
            '.d%d{animation:d%d 1.55s cubic-bezier(.16,1,.3,1) backwards}'
            % (k, dx, dy, k, k)
        )
    return ''.join(rules)


def render_portrait(root, t, mode, px, py, fs=5.85):
    """Render theme-matched portrait SVG micro-clusters + 360-degree flight + scan beam."""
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
    cx_mid = cols * 0.52
    cy_mid = rows * 0.48

    elems = []
    max_chunk = 8  # compact ~8-char micro-clusters so fragments stream individually from all directions

    for r, line in enumerate(grid):
        y = py + (r + 0.82) * fs
        c = 0
        while c < cols:
            if line[c][0] == ' ':
                c += 1
                continue
            # Gather a micro-cluster up to max_chunk chars, allowing tiny 1-space gap inside or stopping at space
            chunk_start = c
            spans = []
            while c < cols and (c - chunk_start) < max_chunk:
                if line[c][0] == ' ':
                    break
                lv = line[c][1]
                s0 = c
                chars = []
                while c < cols and (c - chunk_start) < max_chunk and line[c][0] != ' ' and line[c][1] == lv:
                    chars.append(line[c][0])
                    c += 1
                spans.append((s0, lv, ''.join(chars)))

            # Compute outward radial direction + slight deterministic swirl for this micro-cluster
            mc = chunk_start + 0.5 * (c - chunk_start)
            dx = mc - cx_mid
            dy = (r - cy_mid) * 1.5
            base_ang = math.atan2(dy, dx)
            swirl = (((r * 37 + chunk_start * 19) % 9) - 4) * 0.28
            ang = (base_ang + swirl) % (2.0 * math.pi)
            dir_idx = int(round((ang / (2.0 * math.pi)) * _N_DIRS)) % _N_DIRS

            # Outer silhouette arrives earlier, central eyes/nose/lips lock cleanly into place last
            dist_norm = min(1.0, math.hypot(dx / (cols * 0.5), (r - cy_mid) / (rows * 0.5)))
            jitter_ms = ((r * 53 + chunk_start * 29) % 180)
            delay_ms = int(90 + (1.0 - dist_norm) * 760 + r * 4 + jitter_ms)

            x_anchor = px + chunk_start * cw
            if len(spans) == 1:
                _, lv, txt = spans[0]
                elems.append(
                    '<text x="%.1f" y="%.1f" class="l%d d%d" style="animation-delay:%dms">%s</text>'
                    % (x_anchor, y, lv, dir_idx, delay_ms, esc(txt))
                )
            else:
                ts = ''.join(
                    '<tspan x="%.1f" class="l%d">%s</tspan>' % (px + s0 * cw, lv, esc(txt))
                    for s0, lv, txt in spans
                )
                elems.append(
                    '<text y="%.1f" class="d%d" style="animation-delay:%dms">%s</text>'
                    % (y, dir_idx, delay_ms, ts)
                )

    css = (
        '.p text{font-family:\'PlexMono\',\'IBM Plex Mono\',Menlo,Consolas,monospace;'
        'font-size:%spx;font-weight:500;fill:%s;white-space:pre}' % (fs, t['ink'])
        + ''.join('.l%d{fill-opacity:%s}' % (i, v) for i, v in enumerate(levels))
        + _build_dir_css()
        + '.scan{opacity:0;animation:scan 1.75s cubic-bezier(.35,0,.45,1) 1.05s both}'
        + '@keyframes scan{0%%{transform:translateY(0);opacity:0}10%%{opacity:1}86%%{opacity:1}100%%{transform:translateY(%.1fpx);opacity:0}}' % ph
        + '.scan-amb{opacity:0;animation:scanAmb 12s ease-in-out 4.5s infinite}'
        + '@keyframes scanAmb{0%%,74%%{transform:translateY(0);opacity:0}78%%{opacity:.30}92%%{opacity:.20}100%%{transform:translateY(%.1fpx);opacity:0}}' % ph
    )
    return ''.join(elems), css, pw, ph
