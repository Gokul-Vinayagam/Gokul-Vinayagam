"""Builds the static cards in assets/: hero, buttons, about, stack, work, contact.

Run from the repo root:  python3 scripts/build_static.py
Standard library only. Edit the CONTENT block and re-run to change any text.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (PAD, THEMES, W, card, esc, font_css, heading, svg, text,
                    width, wrap, write)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets')

# ---- CONTENT ---------------------------------------------------------------
NAME = 'Gokul V'
ROLE = 'AI & Data Science engineer'
STATEMENT = ['I build models, the APIs around them,', 'and the apps people use.']
STATUS = 'Open to AI/ML roles'
FACTS = [
    ('Focus', ['Applied machine learning, end to end']),
    ('Education', ['B.Tech AI & Data Science, final year',
                   'B.S. Abdur Rahman Crescent Institute']),
    ('Location', ['Chennai, India']),
]
ABOUT = ('Final-year B.Tech student in AI & Data Science at B.S. Abdur Rahman '
         'Crescent Institute, Chennai. I care about the part after the notebook: '
         'the API, the app, and the person who ends up using it.')
CAPABILITIES = [
    ('Models', 'Classical ML and deep learning, from raw data to a measured result.',
     'scikit-learn, NumPy, Pandas'),
    ('APIs', 'Models served behind typed, documented endpoints.',
     'FastAPI, PostgreSQL'),
    ('Apps', 'Mobile front ends that put the model in someone’s hand.',
     'React Native, Expo, TypeScript'),
]
STACK = [
    ('Languages', ['Python', 'TypeScript', 'JavaScript']),
    ('Machine learning', ['scikit-learn', 'NumPy', 'Pandas', 'Jupyter']),
    ('Backend', ['FastAPI', 'PostgreSQL']),
    ('Mobile', ['React Native', 'Expo']),
    ('Tools', ['Git', 'VS Code', 'Gemini', 'Claude']),
]
WORK_LEAD = 'Projects are released one at a time.'
WORK_SUB = 'Each one lands here with a demo, a write-up and the source.'
WORK_NOTE = 'ML internship completed.'
CONTACT_HEAD = 'Let’s talk.'
CONTACT_SUB = 'Open to AI/ML internships and entry-level roles.'
BUTTONS = [('resume', 'Résumé', 'doc'), ('linkedin', 'LinkedIn', 'in'),
           ('email', 'Email', 'mail'), ('portfolio', 'Portfolio', 'globe')]
# ---------------------------------------------------------------------------


def hero(t, mode):
    H = 640
    p = json.load(open(os.path.join(ROOT, 'scripts', 'data', 'portrait.json')))
    fs = 7.85
    cw = fs * 0.6
    pw = p['cols'] * cw
    px = W - PAD - pw + 20
    py = 26
    levels = [0.30, 0.50, 0.74, 1.0]
    rows = []
    for r, line in enumerate(p['grid']):
        runs, cur, start = [], None, 0
        for c, (ch, lv) in enumerate(line + [[' ', -1]]):
            key = -1 if ch == ' ' else lv
            if key != cur:
                if cur is not None and cur >= 0:
                    runs.append((start, cur, ''.join(x[0] for x in line[start:c])))
                cur, start = key, c
        if not runs:
            continue
        y = py + (r + 0.82) * fs
        spans = ''.join('<tspan x="%.1f" class="l%d">%s</tspan>' % (px + s * cw, lv, esc(txt))
                        for s, lv, txt in runs)
        rows.append('<text y="%.1f" class="r" style="animation-delay:%dms">%s</text>'
                    % (y, 120 + r * 22, spans))
    scan_end = p['rows'] * fs
    css = font_css((400, 500, 600), mono=True) + (
        '.p text{font-family:\'PlexMono\',\'IBM Plex Mono\',Menlo,Consolas,monospace;font-size:%spx;font-weight:500;fill:%s;white-space:pre}'
        % (fs, t['ink']) +
        ''.join('.l%d{fill-opacity:%s}' % (i, v) for i, v in enumerate(levels)) +
        '.r{animation:in .45s ease-out backwards}@keyframes in{from{opacity:0}}'
        '.scan{animation:scan %.2fs cubic-bezier(.4,0,.6,1) .12s both}'
        '@keyframes scan{0%%{transform:translateY(0);opacity:0}6%%{opacity:1}92%%{opacity:1}100%%{transform:translateY(%.1fpx);opacity:0}}'
        % (120 / 1000 + p['rows'] * 0.022 + 0.3, scan_end))
    defs = ('<clipPath id="c"><rect x="0" y="0" width="%d" height="%d" rx="20"/></clipPath>'
            '<linearGradient id="g" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="%s" stop-opacity="0"/>'
            '<stop offset="1" stop-color="%s" stop-opacity=".35"/></linearGradient>' % (W, H, t['accent'], t['accent']))
    b = [card(t, H)]
    # status pill
    sw = width(STATUS, 15, 500) + 46
    b.append('<rect x="%d" y="52" width="%.0f" height="34" rx="17" fill="none" stroke="%s"/>' % (PAD, sw, t['line']))
    b.append('<circle cx="%d" cy="69" r="4.5" fill="%s"/>' % (PAD + 20, t['amber']))
    b.append(text(PAD + 33, 74.5, STATUS, 15, t['ink2'], 500))
    b.append(text(PAD - 4, 206, NAME, 92, t['ink'], 600, extra=' letter-spacing="-3"'))
    b.append(text(PAD, 256, ROLE, 30, t['ink'], 500, extra=' letter-spacing="-0.4"'))
    for i, ln in enumerate(STATEMENT):
        b.append(text(PAD, 300 + i * 30, ln, 20, t['muted']))
    y = 396
    for label, vals in FACTS:
        b.append('<line x1="%d" x2="%d" y1="%d" y2="%d" stroke="%s"/>' % (PAD, PAD + 520, y, y, t['line']))
        b.append(text(PAD, y + 30, label, 14, t['muted'], 500))
        for j, v in enumerate(vals):
            b.append(text(PAD + 130, y + 30 + j * 25, v, 17, t['ink']))
        y += 22 + 25 * len(vals) + 16
    b.append('<line x1="%d" x2="%d" y1="%d" y2="%d" stroke="%s"/>' % (PAD, PAD + 520, y, y, t['line']))
    b.append('<g clip-path="url(#c)"><g class="p">%s</g>'
             '<g class="scan"><rect x="%.1f" y="%d" width="%.1f" height="44" fill="url(#g)"/>'
             '<rect x="%.1f" y="%d" width="%.1f" height="1.5" fill="%s"/></g></g>'
             % (''.join(rows), px - 6, py - 44, pw + 12, px - 6, py, pw + 12, t['accent']))
    label = '%s. %s. %s' % (NAME, ROLE, ' '.join(STATEMENT))
    return svg(H, label, ''.join(b), css, defs)


ICONS = {
    'doc': 'M5 2.5h6.5L15 6v11.5H5z M11.5 2.5V6H15 M7.5 10h5 M7.5 13h5',
    'in': 'M3.5 3.5h13v13h-13z M6.8 8.6v5 M6.8 6.2v.1 M9.6 13.6v-5 M9.6 10.8c0-1.4.9-2.3 2.1-2.3s2 .8 2 2.3v2.8',
    'mail': 'M3 5h14v10H3z M3 5.5l7 5.5 7-5.5',
    'globe': 'M10 2.8a7.2 7.2 0 1 0 0 14.4a7.2 7.2 0 1 0 0-14.4z M2.8 10h14.4 M10 2.8c2 2 2.9 4.4 2.9 7.2s-.9 5.2-2.9 7.2c-2-2-2.9-4.4-2.9-7.2s.9-5.2 2.9-7.2z',
}


def button(t, label, icon, primary):
    bw, bh = 186, 48
    fill = t['accent'] if primary else 'none'
    ink = t['on_accent'] if primary else t['ink']
    stroke = t['accent'] if primary else t['line']
    tw = width(label, 16, 500)
    gx = (bw - (20 + 10 + tw)) / 2
    body = ('<rect x="0.75" y="0.75" width="%.1f" height="%.1f" rx="24" fill="%s" stroke="%s" stroke-width="1.5"/>'
            '<g transform="translate(%.1f 14)"><path d="%s" fill="none" stroke="%s" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></g>'
            '<text x="%.1f" y="30" font-size="16" font-weight="500" fill="%s">%s</text>'
            % (bw - 1.5, bh - 1.5, fill, stroke, gx, ICONS[icon], ink, gx + 30, ink, esc(label)))
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img" aria-label="%s">'
            '<title>%s</title><style>%s</style>%s</svg>'
            % (bw, bh, bw, bh, esc(label), esc(label), font_css((500,)), body))


def about(t, mode):
    lines = wrap(ABOUT, 21, 820)
    H = 124 + len(lines) * 33 + 10 + 170
    b = [card(t, H), heading(t, 'About')]
    y = 124
    for ln in lines:
        b.append(text(PAD, y, ln, 21, t['ink2']))
        y += 33
    y += 6
    b.append('<line x1="%d" x2="%d" y1="%d" y2="%d" stroke="%s"/>' % (PAD, W - PAD, y, y, t['line']))
    colw = (W - 2 * PAD - 2 * 40) / 3
    for i, (title, desc, tools) in enumerate(CAPABILITIES):
        x = PAD + i * (colw + 40)
        if i:
            b.append('<line x1="%.1f" x2="%.1f" y1="%d" y2="%d" stroke="%s"/>' % (x - 20, x - 20, y + 28, y + 130, t['line']))
        b.append('<rect x="%.1f" y="%d" width="22" height="3" rx="1.5" fill="%s"/>' % (x, y + 30, t['accent']))
        b.append(text(x, y + 64, title, 19, t['ink'], 600))
        for j, ln in enumerate(wrap(desc, 15, colw - 10)):
            b.append(text(x, y + 92 + j * 23, ln, 15, t['muted']))
        b.append(text(x, y + 92 + len(wrap(desc, 15, colw - 10)) * 23 + 8, tools, 14, t['ink2'], 500))
    return svg(H, 'About. ' + ABOUT, ''.join(b), font_css())


def stack(t, mode):
    n = sum(len(v) for _, v in STACK)
    rowh = 58
    H = 104 + rowh * len(STACK) + 28
    b = [card(t, H), heading(t, 'Stack', '%d tools' % n)]
    y = 104
    for label, items in STACK:
        b.append('<line x1="%d" x2="%d" y1="%d" y2="%d" stroke="%s"/>' % (PAD, W - PAD, y, y, t['line']))
        b.append(text(PAD, y + 36, label, 15, t['muted'], 500))
        x = PAD + 230
        for it in items:
            cw = width(it, 15, 500) + 32
            b.append('<rect x="%.1f" y="%d" width="%.1f" height="34" rx="9" fill="%s"/>' % (x, y + 12, cw, t['soft']))
            b.append(text(x + 16, y + 34, it, 15, t['ink'], 500))
            x += cw + 10
        y += rowh
    label = 'Stack: ' + '; '.join('%s: %s' % (k, ', '.join(v)) for k, v in STACK)
    return svg(H, label, ''.join(b), font_css((400, 500, 600)))


def work(t, mode):
    H = 250
    b = [card(t, H), heading(t, 'Selected work', WORK_NOTE)]
    b.append(text(PAD, 136, WORK_LEAD, 24, t['ink'], 500, extra=' letter-spacing="-0.3"'))
    b.append(text(PAD, 170, WORK_SUB, 17, t['muted']))
    # the empty slot the first release will occupy
    sx, sw = 760, W - PAD - 760
    b.append('<rect x="%d" y="100" width="%d" height="104" rx="14" fill="none" stroke="%s" stroke-width="1.5" stroke-dasharray="6 6"/>'
             % (sx, sw, t['line']))
    b.append(text(sx + 24, 140, 'Release 01', 17, t['ink'], 600))
    b.append(text(sx + sw - 24, 140, 'In progress', 14, t['amber'], 500, 'end'))
    x = sx + 24
    for part in ('Demo', 'Write-up', 'Source'):
        pw = width(part, 14, 500) + 28
        b.append('<rect x="%.1f" y="160" width="%.1f" height="28" rx="8" fill="%s"/>' % (x, pw, t['soft']))
        b.append(text(x + 14, 179, part, 14, t['ink2'], 500))
        x += pw + 8
    return svg(H, 'Selected work. %s %s %s' % (WORK_NOTE, WORK_LEAD, WORK_SUB), ''.join(b), font_css())


def contact(t, mode):
    H = 210
    b = [card(t, H)]
    b.append(text(PAD - 2, 112, CONTACT_HEAD, 52, t['ink'], 600, extra=' letter-spacing="-1.5"'))
    b.append(text(PAD, 154, CONTACT_SUB, 18, t['muted']))
    b.append(text(W - PAD, 112, 'Chennai, India', 16, t['ink2'], 500, 'end'))
    b.append(text(W - PAD, 154, '© 2026 Gokul V', 15, t['muted'], 400, 'end'))
    return svg(H, '%s %s' % (CONTACT_HEAD, CONTACT_SUB), ''.join(b), font_css())


def main():
    for mode, t in THEMES.items():
        write(os.path.join(OUT, 'hero-%s.svg' % mode), hero(t, mode))
        write(os.path.join(OUT, 'about-%s.svg' % mode), about(t, mode))
        write(os.path.join(OUT, 'stack-%s.svg' % mode), stack(t, mode))
        write(os.path.join(OUT, 'work-%s.svg' % mode), work(t, mode))
        write(os.path.join(OUT, 'contact-%s.svg' % mode), contact(t, mode))
        for i, (key, label, icon) in enumerate(BUTTONS):
            write(os.path.join(OUT, 'btn-%s-%s.svg' % (key, mode)), button(t, label, icon, i == 0))
    print('assets written to', OUT)


if __name__ == '__main__':
    main()
