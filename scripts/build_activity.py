"""Builds the live cards from GitHub data: dist/activity-*.svg and dist/game-*.svg.

Runs in GitHub Actions (see .github/workflows/profile.yml). Standard library only.
  GITHUB_TOKEN   token for the GraphQL API (the workflow passes it in)
  GH_LOGIN       account to read; defaults to the repository owner
Local preview with made-up numbers:  python3 scripts/build_activity.py --sample
"""
import datetime as dt
import json
import math
import os
import random
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import PAD, THEMES, W, card, esc, font_css, heading, svg, text, write  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'dist')
LEVEL = {'NONE': 0, 'FIRST_QUARTILE': 1, 'SECOND_QUARTILE': 2, 'THIRD_QUARTILE': 3, 'FOURTH_QUARTILE': 4}

QUERY = """
query($login:String!){ user(login:$login){
  contributionsCollection{
    totalCommitContributions totalPullRequestContributions totalIssueContributions
    totalPullRequestReviewContributions restrictedContributionsCount
    contributionCalendar{ totalContributions weeks{ contributionDays{ date weekday contributionCount contributionLevel } } }
  }
  repositories(ownerAffiliations:OWNER, isFork:false, privacy:PUBLIC, first:100){
    totalCount nodes{ stargazerCount languages(first:10, orderBy:{field:SIZE, direction:DESC}){ edges{ size node{ name } } } }
  }
}}"""

# ---------------------------------------------------------------- data ------


def fetch(login, token):
    req = urllib.request.Request(
        'https://api.github.com/graphql',
        data=json.dumps({'query': QUERY, 'variables': {'login': login}}).encode(),
        headers={'Authorization': 'bearer ' + token, 'Content-Type': 'application/json',
                 'User-Agent': 'profile-builder'})
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if 'errors' in payload:
        raise SystemExit('GraphQL error: %s' % payload['errors'])
    u = payload['data']['user']
    cc = u['contributionsCollection']
    weeks = [[(d['date'], d['weekday'], d['contributionCount'], LEVEL[d['contributionLevel']])
              for d in w['contributionDays']] for w in cc['contributionCalendar']['weeks']]
    langs = {}
    for repo in u['repositories']['nodes']:
        for e in repo['languages']['edges']:
            langs[e['node']['name']] = langs.get(e['node']['name'], 0) + e['size']
    return {
        'weeks': weeks,
        'total': cc['contributionCalendar']['totalContributions'],
        'mix': {'Commits': cc['totalCommitContributions'], 'Pull requests': cc['totalPullRequestContributions'],
                'Issues': cc['totalIssueContributions'], 'Reviews': cc['totalPullRequestReviewContributions']},
        'langs': langs,
        'repos': u['repositories']['totalCount'],
        'stars': sum(r['stargazerCount'] for r in u['repositories']['nodes']),
    }


def sample():
    """Made-up data for previewing the layout locally. Never published."""
    rnd = random.Random(7)
    end = dt.date.today()
    start = end - dt.timedelta(days=364 + (end.weekday() + 1) % 7)
    weeks, cur, d = [], [], start
    while d <= end:
        wd = (d.weekday() + 1) % 7
        ramp = (d - start).days / 365
        p = 0.25 + 0.6 * ramp
        n = rnd.choice([1, 2, 3, 4, 6, 9, 12]) if rnd.random() < p else 0
        cur.append([d.isoformat(), wd, n, 0])
        if wd == 6:
            weeks.append(cur)
            cur = []
        d += dt.timedelta(days=1)
    if cur:
        weeks.append(cur)
    counts = sorted(x[2] for w in weeks for x in w if x[2])
    q = [counts[int(len(counts) * f)] for f in (.25, .5, .75)]
    for w in weeks:
        for x in w:
            x[3] = 0 if not x[2] else 1 + sum(x[2] > v for v in q)
    total = sum(x[2] for w in weeks for x in w)
    return {'weeks': weeks, 'total': total,
            'mix': {'Commits': int(total * .82), 'Pull requests': int(total * .1), 'Issues': int(total * .05), 'Reviews': int(total * .03)},
            'langs': {'Python': 412000, 'TypeScript': 188000, 'Jupyter Notebook': 120000, 'JavaScript': 41000, 'CSS': 9000},
            'repos': 6, 'stars': 11}


def stats(data):
    days = [x for w in data['weeks'] for x in w]
    active = sum(1 for x in days if x[2] > 0)
    longest = run = 0
    for x in days:
        run = run + 1 if x[2] > 0 else 0
        longest = max(longest, run)
    cur = 0
    seq = days[:-1] if days and days[-1][2] == 0 else days     # today may still be empty
    for x in reversed(seq):
        if x[2] == 0:
            break
        cur += 1
    return active, cur, longest


# ---------------------------------------------------------------- grid ------
PITCH = 19.85
CELL = 15.5
GX = PAD + 34                       # grid origin shared by the activity map and the game


def cell_xy(col, row, y0):
    return GX + col * PITCH, y0 + row * PITCH


def month_labels(weeks):
    out, last = [], None
    for i, w in enumerate(weeks):
        d = dt.date.fromisoformat(w[0][0])
        if d.month != last and (i > 0 or d.day <= 7):
            if not out or i - out[-1][0] >= 3:
                out.append((i, d.strftime('%b')))
            last = d.month
    return out


def fmt(n):
    return '{:,}'.format(n)


# ------------------------------------------------------------ activity ------


def activity(t, data, updated):
    weeks = data['weeks']
    total = data['total']
    active, cur, longest = stats(data)
    H = 748
    b = [card(t, H), heading(t, 'Activity', 'Last 12 months, updated %s' % updated)]

    # KPI row: hairline-separated figures, no boxes
    kpis = [(fmt(total), 'Contributions'), (fmt(active), 'Active days'),
            ('%d d' % cur if cur else '0', 'Current streak'), ('%d d' % longest, 'Longest streak')]
    colw = (W - 2 * PAD) / 4
    b.append('<line x1="%d" x2="%d" y1="96" y2="96" stroke="%s"/>' % (PAD, W - PAD, t['line']))
    for i, (v, label) in enumerate(kpis):
        x = PAD + i * colw + (0 if i == 0 else 28)
        if i:
            b.append('<line x1="%.1f" x2="%.1f" y1="118" y2="186" stroke="%s"/>' % (PAD + i * colw, PAD + i * colw, t['line']))
        b.append(text(x, 160, v, 40, t['ink'], 600, extra=' letter-spacing="-1"'))
        b.append(text(x, 186, label, 14, t['muted'], 500))
    b.append('<line x1="%d" x2="%d" y1="208" y2="208" stroke="%s"/>' % (PAD, W - PAD, t['line']))

    # contribution map
    y0 = 262
    for i, m in month_labels(weeks):
        b.append(text(GX + i * PITCH, y0 - 12, m, 13, t['muted']))
    for r, name in ((1, 'Mon'), (3, 'Wed'), (5, 'Fri')):
        b.append(text(PAD, y0 + r * PITCH + 12, name, 12, t['muted']))
    cells = []
    for c, w in enumerate(weeks):
        for date, wd, n, lv in w:
            x, y = cell_xy(c, wd, y0)
            cells.append('<rect x="%.1f" y="%.1f" width="%s" height="%s" rx="3.5" fill="%s" style="animation-delay:%dms"><title>%s: %d</title></rect>'
                         % (x, y, CELL, CELL, t['heat'][lv], c * 14 + wd * 10, date, n))
    b.append('<g class="hm">%s</g>' % ''.join(cells))
    ly = y0 + 7 * PITCH + 20
    lx = W - PAD - 5 * (CELL + 4) - 40
    b.append(text(lx - 8, ly + 12, 'Less', 12, t['muted'], 400, 'end'))
    for i, col in enumerate(t['heat']):
        b.append('<rect x="%.1f" y="%.1f" width="%s" height="%s" rx="3.5" fill="%s"/>' % (lx + i * (CELL + 4), ly, CELL, CELL, col))
    b.append(text(lx + 5 * (CELL + 4) + 4, ly + 12, 'More', 12, t['muted']))

    # weekly line chart
    cy, ch = 500, 170
    cx0, cx1 = PAD, 700
    b.append(text(cx0, cy - 18, 'Contributions per week', 15, t['ink2'], 600))
    series = [sum(x[2] for x in w) for w in weeks]
    top = max(series) or 1
    nice = max(4, int(math.ceil(top / 4.0)) * 4)
    for k in range(5):
        gy = cy + ch - ch * k / 4
        b.append('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="%s"%s/>'
                 % (cx0 + 34, cx1, gy, gy, t['line'], '' if k == 0 else ' stroke-dasharray="2 4"'))
        b.append(text(cx0 + 22, gy + 4, str(nice * k // 4), 12, t['muted'], 400, 'end'))
    px0, px1 = cx0 + 44, cx1 - 6
    step = (px1 - px0) / max(len(series) - 1, 1)
    pts = [(px0 + i * step, cy + ch - ch * v / nice) for i, v in enumerate(series)]
    line = 'M' + ' L'.join('%.1f %.1f' % p for p in pts)
    area = line + ' L%.1f %.1f L%.1f %.1f Z' % (pts[-1][0], cy + ch, pts[0][0], cy + ch)
    plen = sum(math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)) + 1
    b.append('<path d="%s" fill="%s" fill-opacity=".16"/>' % (area, t['accent']))
    b.append('<path class="ln" d="%s" fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="%.0f" stroke-dashoffset="0"/>' % (line, t['accent'], plen))
    for i, m in month_labels(weeks):
        if i < len(pts):
            b.append(text(pts[i][0], cy + ch + 22, m, 12, t['muted'], 400, 'middle'))
    if max(series):
        pi = series.index(max(series))
        px, py = pts[pi]
        b.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="%s" stroke="%s" stroke-width="2"/>' % (px, py, t['accent'], t['card']))
        anchor = 'end' if px > cx1 - 120 else 'start'
        b.append(text(px + (-10 if anchor == 'end' else 10), py - 8, 'Peak week: %d' % max(series), 13, t['ink'], 500, anchor))

    # languages
    lx0, lx1 = 768, W - PAD
    b.append(text(lx0, cy - 18, 'Languages', 15, t['ink2'], 600))
    b.append(text(lx1, cy - 18, '%d public repos' % data['repos'], 13, t['muted'], 400, 'end'))
    langs = sorted(data['langs'].items(), key=lambda kv: -kv[1])
    tot = sum(v for _, v in langs)
    if tot:
        rows = langs[:5]
        rest = sum(v for _, v in langs[5:])
        if rest:
            rows.append(('Other', rest))
        rh = ch / 6.0
        for i, (name, v) in enumerate(rows):
            y = cy + 8 + i * rh
            pct = 100.0 * v / tot
            b.append(text(lx0, y + 14, name, 14, t['ink'], 500))
            bx = lx0 + 140
            bw = lx1 - 52 - bx
            b.append('<rect x="%d" y="%.1f" width="%.1f" height="8" rx="4" fill="%s"/>' % (bx, y + 5, bw, t['soft']))
            b.append('<rect x="%d" y="%.1f" width="%.1f" height="8" rx="4" fill="%s"/>' % (bx, y + 5, max(8, bw * pct / 100), t['accent']))
            b.append(text(lx1, y + 14, ('%.0f%%' % pct) if pct >= 1 else '<1%', 13, t['muted'], 400, 'end'))
    else:
        b.append(text(lx0, cy + 40, 'Shown once public repositories contain code.', 14, t['muted']))

    css = font_css() + (
        '.hm rect{animation:hm .5s ease-out backwards}@keyframes hm{from{opacity:0}}'
        '.ln{animation:ln 1.6s ease-out .4s backwards}@keyframes ln{from{stroke-dashoffset:%.0f}}' % plen)
    label = ('Activity in the last 12 months: %s contributions, %s active days, current streak %d days, longest streak %d days.'
             % (fmt(total), fmt(active), cur, longest))
    return svg(H, label, ''.join(b), css)


# ---------------------------------------------------------------- game ------


def game(t, data):
    weeks = data['weeks']
    H = 404
    y0 = 108
    lane = y0 + 7 * PITCH + 64            # ship baseline
    b = [card(t, H), heading(t, 'Contribution invaders', 'Darker days take more hits to clear')]

    targets = [(c, wd, lv) for c, w in enumerate(weeks) for _, wd, _, lv in w if lv > 0]
    hits_total = sum(lv for *_, lv in targets)
    per_hit_one = hits_total > 520             # keep the file small on very busy years
    speed, gap = 1200.0, 0.07
    plan = []                                   # (fire, hit, col, row, level_after, cell_index)
    tnow, ship_stops = 0.6, [(0.0, None)]
    cols = sorted(set(c for c, _, _ in targets))
    ship_x = lambda c: GX + c * PITCH + CELL / 2
    prev = None
    index = {(c, r): i for i, (c, r, _) in enumerate(targets)}
    for c in cols:
        move = 0.0 if prev is None else 0.05 + 0.018 * (c - prev)
        ship_stops.append((tnow, prev))
        tnow += move
        ship_stops.append((tnow, c))
        for r in sorted([r for cc, r, _ in targets if cc == c], reverse=True):
            lv = next(l for cc, rr, l in targets if cc == c and rr == r)
            n = 1 if per_hit_one else lv
            for k in range(n):
                ty = y0 + r * PITCH + CELL
                hit = tnow + (lane - 14 - ty) / speed
                plan.append((tnow, hit, c, r, 0 if per_hit_one else lv - k - 1, index[(c, r)]))
                tnow += gap
        tnow += 0.06
        prev = c
    end_play = (max(p[1] for p in plan) if plan else tnow) + 1.2
    T = max(end_play + 1.0, 6.0)
    reset = end_play
    pct = lambda s: '%.3f%%' % (100.0 * s / T)

    css = [font_css((400, 500, 600))]
    body = []
    for r, name in ((1, 'Mon'), (3, 'Wed'), (5, 'Fri')):
        body.append(text(PAD, y0 + r * PITCH + 12, name, 12, t['muted']))
    # fleet
    for i, (c, r, lv) in enumerate(targets):
        x, y = cell_xy(c, r, y0)
        hits = [p for p in plan if p[5] == i]
        frames = ['0%%{fill:%s}' % t['heat'][lv]]
        for p in hits:
            frames.append('%s{fill:%s}' % (pct(p[1]), t['heat'][p[4]]))
        frames.append('%s{fill:%s;animation-timing-function:linear}' % (pct(reset), t['heat'][0]))
        frames.append('100%%{fill:%s}' % t['heat'][lv])
        css.append('@keyframes f%d{%s}.f%d{animation:f%d %.2fs step-end infinite}' % (i, ''.join(frames), i, i, T))
        body.append('<rect class="f%d" x="%.1f" y="%.1f" width="%s" height="%s" rx="3.5" fill="%s"/>' % (i, x, y, CELL, CELL, t['heat'][lv]))
    occupied = {(c, r) for c, r, _ in targets}
    empties = ''.join('<rect x="%.1f" y="%.1f" width="%s" height="%s" rx="3.5" fill="%s"/>'
                      % (*cell_xy(c, wd, y0), CELL, CELL, t['heat'][0])
                      for c, w in enumerate(weeks) for _, wd, _, _ in w if (c, wd) not in occupied)
    body.insert(0, empties)

    # bursts where a day is cleared
    kills = [p for p in plan if p[4] == 0]
    for j, p in enumerate(kills):
        x, y = cell_xy(p[2], p[3], y0)
        css.append('@keyframes k%d{0%%,%s{opacity:0;transform:scale(.3)}%s{opacity:.9;transform:scale(.4)}%s,100%%{opacity:0;transform:scale(1.7)}}'
                   '.k%d{animation:k%d %.2fs linear infinite}'
                   % (j, pct(max(p[1] - 0.001, 0)), pct(p[1]), pct(min(p[1] + 0.35, T)), j, j, T))
        body.append('<circle class="k%d bx" cx="%.1f" cy="%.1f" r="11" fill="none" stroke="%s" stroke-width="2"/>'
                    % (j, x + CELL / 2, y + CELL / 2, t['accent']))

    # shots
    for j, p in enumerate(plan):
        fire, hit, c, r = p[:4]
        x = ship_x(c) - 1.25
        dy = (y0 + r * PITCH + CELL) - (lane - 14)
        css.append('@keyframes s%d{0%%,%s{opacity:0;transform:translateY(0)}%s{opacity:1;transform:translateY(0)}'
                   '%s{opacity:1;transform:translateY(%.1fpx)}%s,100%%{opacity:0;transform:translateY(%.1fpx)}}'
                   '.s%d{animation:s%d %.2fs linear infinite}'
                   % (j, pct(max(fire - 0.001, 0)), pct(fire), pct(hit), dy, pct(min(hit + 0.001, T)), dy, j, j, T))
        body.append('<rect class="s%d" x="%.1f" y="%.1f" width="2.5" height="10" rx="1.25" fill="%s"/>' % (j, x, lane - 24, t['accent']))

    # ship
    if cols:
        frames = ['0%%{transform:translateX(%.1fpx)}' % ship_x(cols[0])]
        for s, c in ship_stops[1:]:
            frames.append('%s{transform:translateX(%.1fpx)}' % (pct(s), ship_x(c if c is not None else cols[0])))
        frames.append('%s{transform:translateX(%.1fpx)}' % (pct(reset), ship_x(cols[-1])))
        frames.append('100%%{transform:translateX(%.1fpx)}' % ship_x(cols[0]))
        css.append('@keyframes sh{%s}.sh{animation:sh %.2fs ease-in-out infinite}' % (''.join(frames), T))
    else:
        css.append('@keyframes sh{0%%,100%%{transform:translateX(%.1fpx)}50%%{transform:translateX(%.1fpx)}}.sh{animation:sh 8s ease-in-out infinite}'
                   % (GX + 40, W - PAD - 40))
    css.append('@keyframes fl{0%,100%{opacity:.35}50%{opacity:.9}}.fl{animation:fl .18s linear infinite}')
    body.append('<line x1="%d" x2="%d" y1="%d" y2="%d" stroke="%s" stroke-dasharray="2 6"/>' % (PAD, W - PAD, lane + 16, lane + 16, t['line']))
    body.append('<g class="sh"><g transform="translate(0 %d)">'
                '<path d="M0 -16 L11 8 L4 5 L0 9 L-4 5 L-11 8 Z" fill="%s"/>'
                '<path d="M0 -8 L3 0 L-3 0 Z" fill="%s"/>'
                '<rect class="fl" x="-2" y="10" width="4" height="5" rx="2" fill="%s"/></g></g>'
                % (lane, t['ink'], t['accent'], t['amber']))

    # progress
    py = H - 34
    body.append(text(PAD, py + 5, 'Cleared', 13, t['muted'], 500))
    bx, bw = PAD + 70, W - 2 * PAD - 70 - 190
    body.append('<rect x="%d" y="%d" width="%d" height="6" rx="3" fill="%s"/>' % (bx, py - 3, bw, t['soft']))
    if kills:
        frames = ['0%{transform:scaleX(0)}']
        for j, p in enumerate(kills):
            frames.append('%s{transform:scaleX(%.4f)}' % (pct(p[1]), (j + 1) / len(kills)))
        frames.append('%s{transform:scaleX(1);animation-timing-function:linear}' % pct(reset))
        frames.append('100%{transform:scaleX(0)}')
        css.append('@keyframes pg{%s}.pg{transform-box:fill-box;transform-origin:left center;animation:pg %.2fs step-end infinite}' % (''.join(frames), T))
        body.append('<rect class="pg" x="%d" y="%d" width="%d" height="6" rx="3" fill="%s"/>' % (bx, py - 3, bw, t['accent']))
    body.append(text(W - PAD, py + 5, '%s days with contributions' % fmt(len(targets)), 13, t['ink2'], 500, 'end'))
    css.append('.bx{transform-box:fill-box;transform-origin:center}')

    b.extend(body)
    label = 'Contribution invaders: a ship clears each day of the last 12 months of contributions; %d days with activity.' % len(targets)
    return svg(H, label, ''.join(b), ''.join(css))


def main():
    if '--sample' in sys.argv:
        data = sample()
    else:
        token = os.environ.get('GITHUB_TOKEN') or sys.exit('GITHUB_TOKEN is not set')
        login = os.environ.get('GH_LOGIN') or os.environ.get('GITHUB_REPOSITORY_OWNER') or sys.exit('GH_LOGIN is not set')
        data = fetch(login, token)
    now = dt.datetime.now(dt.timezone.utc)
    updated = '%d %s' % (now.day, now.strftime('%b %Y'))
    for mode, t in THEMES.items():
        write(os.path.join(OUT, 'activity-%s.svg' % mode), activity(t, data, updated))
        write(os.path.join(OUT, 'game-%s.svg' % mode), game(t, data))
    print('dist written:', sorted(os.listdir(OUT)))


if __name__ == '__main__':
    main()
