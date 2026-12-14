"""Dual-theme luminance-accurate code portrait engine.

Dark theme  -> Crisp White Code Face on transparent dark canvas (true positive lighting, zero halo).
Light theme -> Crisp Black Code Face on transparent light canvas (true positive ink density).
Cross-browser SVG transitions operate strictly on <text> and <g> elements (never <tspan> transform).
"""
import collections
import json
import os
from common import esc

# Approximate visual ink coverage of each glyph in portrait.json
_WEIGHT = {
    ' ': 0.00, '`': 0.06, "'": 0.07, '.': 0.08, ',': 0.09, '-': 0.11, '_': 0.12,
    '!': 0.14, ':': 0.15, '~': 0.16, ';': 0.17, '"': 0.18, '^': 0.18,
    '(': 0.22, ')': 0.22, '/': 0.23, '\\': 0.23, '<': 0.24, '>': 0.24,
    '*': 0.28, '+': 0.28, '?': 0.30, '1': 0.32, '7': 0.33, '[': 0.34, ']': 0.34,
    '{': 0.35, '}': 0.35, 'J': 0.38, 'L': 0.38, 'T': 0.40, 'Y': 0.40, 'C': 0.44,
    'c': 0.42, 'v': 0.42, 'x': 0.45, 'n': 0.46, 'r': 0.40, 's': 0.45, 'u': 0.46,
    'j': 0.36, 'l': 0.35, 'e': 0.48, 'a': 0.50, 'o': 0.48, 'y': 0.46, 'k': 0.50,
    'h': 0.54, '3': 0.52, '2': 0.54, '4': 0.58, '6': 0.62, '9': 0.62,
    'V': 0.56, 'S': 0.58, 'X': 0.58, 'P': 0.62, 'O': 0.64, 'U': 0.64, 'G': 0.66,
    'K': 0.68, 'H': 0.72, 'N': 0.78, 'p': 0.64, 'q': 0.64, 'b': 0.68, 'd': 0.68,
    'w': 0.66, '&': 0.78, '%': 0.88,
}

# Pure programming & mathematical syntax glyph ramp ordered sparse -> dense
_CODE_SYM = " .,:;-~=+*/\\<>()[]{}!?013579#%&@"


def _pick_code_sym(lum, r, c):
    i = int(round(max(0.0, min(1.0, lum)) * (len(_CODE_SYM) - 1)))
    if 6 <= i <= len(_CODE_SYM) - 3:
        jitter = ((r * 17 + c * 11) % 3) - 1
        i = max(1, min(len(_CODE_SYM) - 1, i + jitter))
    return _CODE_SYM[i]


def _analyze_portrait(portrait_path):
    with open(portrait_path, 'r', encoding='utf-8') as fh:
        p = json.load(fh)
    grid = p['grid']
    rows, cols = len(grid), len(grid[0])

    # 1. Flood-fill background from perimeter
    bg = [[False] * cols for _ in range(rows)]
    q = collections.deque()
    for r in range(rows):
        for c in (0, cols - 1):
            if grid[r][c][0] == ' ':
                bg[r][c] = True
                q.append((r, c))
    for c in range(cols):
        for r in (0, rows - 1):
            if grid[r][c][0] == ' ' and not bg[r][c]:
                bg[r][c] = True
                q.append((r, c))
    while q:
        r, c = q.popleft()
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and not bg[nr][nc] and grid[nr][nc][0] == ' ':
                bg[nr][nc] = True
                q.append((nr, nc))

    # 2. Remove isolated stray dust islands (e.g. bottom-right artifacts)
    fg = [[not bg[r][c] for c in range(cols)] for r in range(rows)]
    vis = [[False] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if fg[r][c] and not vis[r][c]:
                comp = []
                dq = collections.deque([(r, c)])
                vis[r][c] = True
                while dq:
                    cr, cc = dq.popleft()
                    comp.append((cr, cc))
                    for dr in (-1, 0, 1):
                        for dc in (-1, 0, 1):
                            nr, nc = cr + dr, cc + dc
                            if 0 <= nr < rows and 0 <= nc < cols and fg[nr][nc] and not vis[nr][nc]:
                                vis[nr][nc] = True
                                dq.append((nr, nc))
                if len(comp) <= 28:
                    for cr, cc in comp:
                        fg[cr][cc] = False

    # 3. Reconstruct normalized photo darkness D[r][c] in [0..1]
    darkness = [[0.0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            ch, lv = grid[r][c]
            if not fg[r][c]:
                continue
            # Also drop faint detached shoulder/collar dust at bottom corners
            if (r >= 66 and c >= 85) or (r >= 76 and c <= 38):
                fg[r][c] = False
                continue
            w = _WEIGHT.get(ch, 0.25 * (lv + 1))
            darkness[r][c] = min(1.0, max(0.04, 0.55 * w + 0.45 * (lv / 3.0)))

    # 4. Distance transform from background to suppress anti-aliased white-bg hair halo
    dist_bg = [[99] * cols for _ in range(rows)]
    dq = collections.deque()
    for r in range(rows):
        for c in range(cols):
            if not fg[r][c]:
                dist_bg[r][c] = 0
                dq.append((r, c))
    while dq:
        r, c = dq.popleft()
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and dist_bg[nr][nc] > dist_bg[r][c] + 1:
                dist_bg[nr][nc] = dist_bg[r][c] + 1
                dq.append((nr, nc))

    is_fringe = [[False] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if not fg[r][c]:
                continue
            if r <= 18 or dist_bg[r][c] == 1:
                is_fringe[r][c] = True
            elif r >= 66 and c >= 75 and dist_bg[r][c] <= 6:
                is_fringe[r][c] = True
            elif dist_bg[r][c] <= 5:
                has_dark = any(
                    0 <= r + dr < rows and 0 <= c + dc < cols and darkness[r + dr][c + dc] >= 0.48
                    for dr in range(-4, 5) for dc in range(-5, 6)
                )
                in_left_cheek = (36 <= r <= 62 and 24 <= c <= 42 and dist_bg[r][c] >= 2)
                if has_dark and not in_left_cheek:
                    is_fringe[r][c] = True

    return grid, rows, cols, fg, darkness, dist_bg, is_fringe


def render_portrait(root, t, mode, px, py, fs=7.45):
    """Render theme-matched portrait SVG group + CSS animations + scan beam."""
    portrait_path = os.path.join(root, 'scripts', 'data', 'portrait.json')
    grid, rows, cols, fg, darkness, dist_bg, is_fringe = _analyze_portrait(portrait_path)

    cw = fs * 0.6
    pw = cols * cw
    ph = rows * fs
    levels = t['portrait_opacity']

    row_elems = []
    for r in range(rows):
        spans = []
        for c in range(cols):
            if not fg[r][c]:
                continue
            d = darkness[r][c]
            if mode == 'dark':
                if is_fringe[r][c]:
                    if dist_bg[r][c] == 1:
                        lum = 0.16 if (r < 45 and c < 72) else 0.10
                    elif dist_bg[r][c] == 2:
                        lum = 0.22 if (r < 42 and c < 65) else 0.13
                    else:
                        lum = max(0.10, min(0.28, (1.0 - d) * 0.34))
                    ch = _pick_code_sym(lum, r, c)
                    if dist_bg[r][c] <= 2 and lum < 0.25:
                        ch = (':', ';', '-', '~', '/', '\\')[(r + c) % 6]
                else:
                    lum = 1.0 - d
                    if lum >= 0.58:
                        lum = min(1.0, 0.65 + (lum - 0.58) * 0.83)
                    elif lum < 0.25:
                        lum = max(0.08, lum * 0.72)
                    ch = _pick_code_sym(lum, r, c)
                if ch == ' ':
                    ch = '.'
                if lum >= 0.78:
                    lv = 3
                elif lum >= 0.54:
                    lv = 2
                elif lum >= 0.28:
                    lv = 1
                else:
                    lv = 0
                spans.append((c, lv, ch))
            else:
                ch, lv = grid[r][c]
                spans.append((c, lv, ch))

        if not spans:
            continue

        merged = []
        sc, slv, buf = spans[0][0], spans[0][1], [spans[0][2]]
        for c, lv, ch in spans[1:]:
            if lv == slv and c == sc + len(buf):
                buf.append(ch)
            else:
                merged.append((sc, slv, ''.join(buf)))
                sc, slv, buf = c, lv, [ch]
        merged.append((sc, slv, ''.join(buf)))

        y = py + (r + 0.82) * fs
        ts = ''.join(
            '<tspan x="%.1f" class="l%d">%s</tspan>' % (px + c0 * cw, lv, esc(txt))
            for c0, lv, txt in merged
        )
        cls = 'pr pr-a' if r % 2 == 0 else 'pr pr-b'
        delay_ms = 120 + r * 19
        row_elems.append('<text y="%.1f" class="%s" style="animation-delay:%dms">%s</text>' % (y, cls, delay_ms, ts))

    scan_dur = 0.12 + rows * 0.019 + 0.28
    css = (
        '.p text{font-family:\'PlexMono\',\'IBM Plex Mono\',Menlo,Consolas,monospace;'
        'font-size:%spx;font-weight:500;fill:%s;white-space:pre}' % (fs, t['ink'])
        + ''.join('.l%d{fill-opacity:%s}' % (i, v) for i, v in enumerate(levels))
        + '.pr-a{animation:compileA .55s cubic-bezier(.16,1,.3,1) backwards}'
        + '.pr-b{animation:compileB .55s cubic-bezier(.16,1,.3,1) backwards}'
        + '@keyframes compileA{0%{opacity:0;transform:translateX(-12px)}100%{opacity:1;transform:translateX(0)}}'
        + '@keyframes compileB{0%{opacity:0;transform:translateX(12px)}100%{opacity:1;transform:translateX(0)}}'
        + '.scan{animation:scan %.2fs cubic-bezier(.35,0,.45,1) .12s both}' % scan_dur
        + '@keyframes scan{0%%{transform:translateY(0);opacity:0}8%%{opacity:1}88%%{opacity:1}100%%{transform:translateY(%.1fpx);opacity:0}}' % ph
        + '.scan-amb{opacity:0;animation:scanAmb 11s ease-in-out 3.2s infinite}'
        + '@keyframes scanAmb{0%%,72%%{transform:translateY(0);opacity:0}76%%{opacity:.32}92%%{opacity:.22}100%%{transform:translateY(%.1fpx);opacity:0}}' % ph
    )
    return ''.join(row_elems), css, pw, ph
