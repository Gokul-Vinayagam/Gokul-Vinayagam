"""Builds live GitHub telemetry cards: dist/activity-dark.svg and dist/activity-light.svg.

Runs automatically via GitHub Actions (.github/workflows/profile.yml). Standard library only.
Local preview with sample data: python3 scripts/build_activity.py --sample
"""
import datetime as dt
import json
import math
import os
import random
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import THEMES, W, font_css, mono_text, section_header, svg, text, write  # noqa: E402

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


def fetch(login, token):
    req = urllib.request.Request(
        'https://api.github.com/graphql',
        data=json.dumps({'query': QUERY, 'variables': {'login': login}}).encode(),
        headers={
            'Authorization': 'bearer ' + token,
            'Content-Type': 'application/json',
            'User-Agent': 'profile-telemetry-builder',
        },
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if 'errors' in payload:
        raise SystemExit('GraphQL error: %s' % payload['errors'])
    u = payload['data']['user']
    cc = u['contributionsCollection']
    weeks = [
        [(d['date'], d['weekday'], d['contributionCount'], LEVEL[d['contributionLevel']]) for d in w['contributionDays']]
        for w in cc['contributionCalendar']['weeks']
    ]
    langs = {}
    for repo in u['repositories']['nodes']:
        for e in repo['languages']['edges']:
            langs[e['node']['name']] = langs.get(e['node']['name'], 0) + e['size']
    return {
        'weeks': weeks,
        'total': cc['contributionCalendar']['totalContributions'],
        'langs': langs,
        'repos': u['repositories']['totalCount'],
    }


def sample():
    """Realistic local preview dataset when running without GITHUB_TOKEN."""
    rnd = random.Random(7)
    end = dt.date.today()
    start = end - dt.timedelta(days=364 + (end.weekday() + 1) % 7)
    weeks, cur, d = [], [], start
    while d <= end:
        wd = (d.weekday() + 1) % 7
        ramp = (d - start).days / 365
        n = rnd.choice([1, 2, 3, 5, 8, 12]) if rnd.random() < (0.2 + 0.55 * ramp) else 0
        cur.append([d.isoformat(), wd, n, 0])
        if wd == 6:
            weeks.append(cur)
            cur = []
        d += dt.timedelta(days=1)
    if cur:
        weeks.append(cur)
    counts = sorted(x[2] for w in weeks for x in w if x[2])
    q = [counts[int(len(counts) * f)] for f in (0.25, 0.5, 0.75)]
    for w in weeks:
        for x in w:
            x[3] = 0 if not x[2] else 1 + sum(x[2] > v for v in q)
    return {
        'weeks': weeks,
        'total': sum(x[2] for w in weeks for x in w),
        'langs': {'TypeScript': 1029000, 'GDScript': 640600, 'HTML': 713400, 'Python': 165000, 'CSS': 65000},
        'repos': 7,
    }


def stats(data):
    days = [x for w in data['weeks'] for x in w]
    active = sum(1 for x in days if x[2] > 0)
    longest = run = 0
    for x in days:
        run = run + 1 if x[2] > 0 else 0
        longest = max(longest, run)
    cur = 0
    seq = days[:-1] if days and days[-1][2] == 0 else days
    for x in reversed(seq):
        if x[2] == 0:
            break
        cur += 1
    return active, cur, longest


PITCH = 21.85
CELL = 17.0
GX = 40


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


def activity(t, data, updated):
    weeks = data['weeks']
    total = data['total']
    active, cur, longest = stats(data)
    H = 678

    b = [section_header(t, '03', 'Engineering Telemetry', '12-month live window · updated %s' % updated)]

    # Executive KPI Strip
    kpis = [
        (fmt(total), 'CONTRIBUTIONS'),
        (fmt(active), 'ACTIVE DAYS'),
        ('%dd' % cur if cur else '0d', 'CURRENT STREAK'),
        ('%dd' % longest, 'LONGEST STREAK'),
    ]
    colw = W / 4
    for i, (v, label) in enumerate(kpis):
        x = i * colw + (0 if i == 0 else 28)
        if i:
            b.append('<line x1="%.1f" x2="%.1f" y1="74" y2="146" stroke="%s"/>' % (i * colw, i * colw, t['hairline']))
        b.append('<g class="kpi" style="animation-delay:%dms">' % (80 + i * 70))
        b.append(text(x, 118, v, 38, t['ink'], 600, extra=' letter-spacing="-1.2"'))
        b.append(mono_text(x, 144, label, 11, t['muted'], extra=' style="letter-spacing:0.8px"'))
        b.append('</g>')
    b.append('<line x1="0" x2="%d" y1="168" y2="168" stroke="%s"/>' % (W, t['line']))

    # 52-Week Contribution Heatmap
    y0 = 216
    for i, m in month_labels(weeks):
        b.append(mono_text(GX + i * PITCH, y0 - 12, m, 11.5, t['muted']))
    for r, name in ((1, 'Mon'), (3, 'Wed'), (5, 'Fri')):
        b.append(mono_text(0, y0 + r * PITCH + 13, name, 11, t['muted']))
    cells = []
    for c, w in enumerate(weeks):
        for date, wd, n, lv in w:
            x, y = cell_xy(c, wd, y0)
            cells.append(
                '<rect x="%.1f" y="%.1f" width="%s" height="%s" rx="3.5" fill="%s" style="animation-delay:%dms"><title>%s: %d</title></rect>'
                % (x, y, CELL, CELL, t['heat'][lv], c * 12 + wd * 8, date, n)
            )
    b.append('<g class="hm">%s</g>' % ''.join(cells))

    ly = y0 + 7 * PITCH + 18
    lx = W - 5 * (CELL + 4) - 42
    b.append(mono_text(lx - 8, ly + 13, 'Less', 11, t['muted'], 'end'))
    for i, col in enumerate(t['heat']):
        b.append('<rect x="%.1f" y="%.1f" width="%s" height="%s" rx="3.5" fill="%s"/>' % (lx + i * (CELL + 4), ly, CELL, CELL, col))
    b.append(mono_text(lx + 5 * (CELL + 4) + 6, ly + 13, 'More', 11, t['muted']))

    # Weekly Commit Velocity
    cy, ch = 468, 160
    cx0, cx1 = 0, 720
    b.append(mono_text(cx0, cy - 18, 'WEEKLY VELOCITY', 12, t['ink2'], extra=' style="letter-spacing:0.8px"'))
    series = [sum(x[2] for x in w) for w in weeks]
    top = max(series) or 1
    nice = max(4, int(math.ceil(top / 4.0)) * 4)
    for k in range(5):
        gy = cy + ch - ch * k / 4
        b.append(
            '<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="%s"%s/>'
            % (cx0 + 34, cx1, gy, gy, t['line'], '' if k == 0 else ' stroke-dasharray="2 4" stroke-opacity="0.65"')
        )
        b.append(mono_text(cx0 + 24, gy + 4, str(nice * k // 4), 11, t['muted'], 'end'))
    px0, px1 = cx0 + 42, cx1 - 6
    step = (px1 - px0) / max(len(series) - 1, 1)
    pts = [(px0 + i * step, cy + ch - ch * v / nice) for i, v in enumerate(series)]
    line = 'M' + ' L'.join('%.1f %.1f' % p for p in pts)
    area = line + ' L%.1f %.1f L%.1f %.1f Z' % (pts[-1][0], cy + ch, pts[0][0], cy + ch)
    plen = sum(math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)) + 1
    b.append('<path d="%s" fill="%s" fill-opacity=".14"/>' % (area, t['accent']))
    b.append(
        '<path class="ln" d="%s" fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round" '
        'stroke-linecap="round"/>' % (line, t['accent'])
    )
    for i, m in month_labels(weeks):
        if i < len(pts):
            b.append(mono_text(pts[i][0], cy + ch + 22, m, 11, t['muted'], 'middle'))
    if max(series):
        pi = series.index(max(series))
        px, py = pts[pi]
        b.append('<circle class="pk-ring" cx="%.1f" cy="%.1f" r="6" fill="none" stroke="%s" stroke-width="1.5"/>' % (px, py, t['accent']))
        b.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="%s" stroke="%s" stroke-width="2"/>' % (px, py, t['accent'], t['bg']))
        anchor = 'end' if px > cx1 - 120 else 'start'
        b.append(mono_text(px + (-10 if anchor == 'end' else 10), py - 9, 'Peak: %d' % max(series), 11.5, t['ink'], anchor))

    # Language Breakdown
    lx0, lx1 = 780, W
    b.append(mono_text(lx0, cy - 18, 'LANGUAGE MIX', 12, t['ink2'], extra=' style="letter-spacing:0.8px"'))
    b.append(mono_text(lx1, cy - 18, '%d PUBLIC REPOS' % data['repos'], 11.5, t['muted'], 'end'))
    langs = sorted(data['langs'].items(), key=lambda kv: -kv[1])
    tot = sum(v for _, v in langs)
    if tot:
        rows = langs[:5]
        rest = sum(v for _, v in langs[5:])
        if rest:
            rows.append(('Other', rest))
        rh = ch / 6.0
        for i, (name, v) in enumerate(rows):
            y = cy + 6 + i * rh
            pct = 100.0 * v / tot
            b.append(text(lx0, y + 14, name, 13.5, t['ink'], 500))
            bx = lx0 + 136
            bw = lx1 - 48 - bx
            bar_w = max(8, bw * pct / 100)
            b.append('<rect x="%d" y="%.1f" width="%.1f" height="7" rx="3.5" fill="%s"/>' % (bx, y + 5, bw, t['soft']))
            b.append(
                '<rect class="bar" x="%d" y="%.1f" width="%.1f" height="7" rx="3.5" fill="%s" style="animation-delay:%dms"/>'
                % (bx, y + 5, bar_w, t['accent'], 260 + i * 80)
            )
            b.append(mono_text(lx1, y + 14, ('%.0f%%' % pct) if pct >= 1 else '<1%', 12, t['muted'], 'end'))
    else:
        b.append(text(lx0, cy + 40, 'No public repository language data yet.', 13.5, t['muted']))

    css = (
        font_css((400, 500, 600), mono=True)
        + '.kpi{animation:kpi .55s cubic-bezier(.16,1,.3,1) backwards}@keyframes kpi{0%{opacity:.85;transform:translateY(5px)}100%{opacity:1;transform:translateY(0)}}'
        + '.hm rect{animation:hm .45s ease-out backwards}@keyframes hm{from{opacity:.75}}'
        + '.pk-ring{transform-box:fill-box;transform-origin:center;animation:pk 2.8s ease-out infinite}@keyframes pk{0%{transform:scale(.8);opacity:.75}75%,100%{transform:scale(2.4);opacity:0}}'
        + '.bar{transform-box:fill-box;transform-origin:left center;animation:bar .75s cubic-bezier(.16,1,.3,1) backwards}@keyframes bar{from{transform:scaleX(.85);opacity:.85}}'
    )
    label = (
        'Engineering Telemetry: %s contributions, %s active days, current streak %d days, longest streak %d days.'
        % (fmt(total), fmt(active), cur, longest)
    )
    return svg(H, label, ''.join(b), css, gap=0)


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
    print('dist written:', sorted(os.listdir(OUT)))


if __name__ == '__main__':
    main()
