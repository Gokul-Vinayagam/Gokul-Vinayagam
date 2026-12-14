"""Builds all static executive theme-paired SVGs in assets/.

Run from repo root: python3 scripts/build_static.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (  # noqa: E402
    THEMES, W, corner_ticks, esc, font_css, mono_text, section_header, svg, text, width, wrap, write
)
from portrait import render_portrait  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets')

# ---- PROFILE CONTENT -------------------------------------------------------
NAME = 'Gokul V'
ROLE = 'AI & Software Systems Engineer'
TAGLINE = 'Full-stack products, automation systems & applied ML.'
STATUS = 'Available · Engineering & Applied AI'

FACTS = [
    ('Focus', 'Applied AI · Local-First Software · Automation'),
    ('Experience', 'Syrma SGS Technology · Gaia Geo Science India'),
    ('Education', 'B.Tech AI & Data Science · Crescent Institute, Chennai'),
]

WORK_CARDS = [
    (
        'syrma',
        '01',
        'INTERNSHIP · ENTERPRISE AUTOMATION',
        'Syrma SGS Technology',
        'Automated QSP review, calibration, supplier scorecards & training digests across Microsoft 365.',
        ['Power Automate', 'Excel Online', 'Python'],
    ),
    (
        'gaiageos',
        '02',
        'INTERNSHIP · LIVE PRODUCTION',
        'Gaia Geo Science',
        'Designed & deployed Three.js + GSAP corporate web architecture via Firebase Hosting & GoDaddy DNS.',
        ['Three.js', 'GSAP', 'Firebase Hosting'],
    ),
    (
        'pageforge',
        '03',
        'SHIPPED PRODUCT · v0.5.0',
        'PageForge Workspace',
        'Privacy-first Chrome & Edge MV3 workspace with multi-segment OPFS downloads, DNR privacy & scripting.',
        ['TypeScript', 'React', 'Manifest V3'],
    ),
    (
        'inventpro',
        '04',
        'SHIPPED PRODUCT · LIVE RELEASE',
        'InventPro POS & Inventory',
        'Offline-first retail inventory, barcode POS billing, lending ledger & ECharts analytics packaged for Windows.',
        ['Python', 'Flask', 'SQLite'],
    ),
]

STACK = [
    ('AI & Data', ['Python', 'scikit-learn', 'Pandas', 'NumPy', 'Jupyter']),
    ('Product & Web', ['TypeScript', 'React', 'Three.js', 'GSAP', 'Manifest V3']),
    ('Backend & Cloud', ['Flask', 'SQLite', 'Firebase Hosting', 'REST APIs']),
    ('Automation & QA', ['Power Automate', 'PowerShell', 'Git & Actions', 'Playwright']),
]

BUTTONS = [
    ('linkedin', 'LinkedIn', 'in', True),
    ('email', 'gokulvinayagam123@gmail.com', 'mail', False),
    ('portfolio', 'Portfolio', 'globe', False),
    ('resume', 'Résumé', 'doc', False),
]
# ----------------------------------------------------------------------------


def hero(t, mode):
    H = 604
    # Portrait geometry on right side (122 cols x 83 rows from portrait_dual.json)
    fs = 6.5
    cw = fs * 0.6
    px = W - (122 * cw) - 20
    py = 34
    portrait_rows, portrait_css, pw, ph = render_portrait(ROOT, t, mode, px, py, fs=fs)

    defs = (
        '<clipPath id="pc"><rect x="%.1f" y="%d" width="%.1f" height="%.1f"/></clipPath>'
        '<linearGradient id="sg" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0"/>'
        '<stop offset="1" stop-color="%s" stop-opacity=".34"/>'
        '</linearGradient>'
        % (px - 10, py - 10, pw + 20, ph + 16, t['accent'], t['accent'])
    )

    css = (
        font_css((400, 500, 600), mono=True)
        + portrait_css
        + '.rise{animation:rise .65s cubic-bezier(.16,1,.3,1) backwards}'
        + '@keyframes rise{0%{opacity:0;transform:translateY(10px)}100%{opacity:1;transform:translateY(0)}}'
        + '.rule{transform-box:fill-box;transform-origin:left center;animation:rule .75s cubic-bezier(.16,1,.3,1) backwards}'
        + '@keyframes rule{0%{transform:scaleX(0);opacity:0}100%{transform:scaleX(1);opacity:1}}'
        + '.beacon{transform-box:fill-box;transform-origin:center;animation:beacon 3.2s ease-out infinite}'
        + '@keyframes beacon{0%{transform:scale(.9);opacity:.75}70%,100%{transform:scale(2.3);opacity:0}}'
    )

    b = []
    # Crisp bottom framing hairline separating Hero from CTA bar / sections
    b.append('<line x1="0" x2="%d" y1="%d" y2="%d" stroke="%s" class="rule" style="animation-delay:380ms"/>' % (W, H - 1, H - 1, t['hairline']))

    # Status pill
    sw = width(STATUS, 13.5, 500) + 46
    b.append('<g class="rise" style="animation-delay:60ms">')
    b.append('<rect x="0.5" y="38" width="%.0f" height="32" rx="16" fill="%s" stroke="%s"/>' % (sw, t['surface'], t['line']))
    b.append('<circle cx="20" cy="54" r="4" fill="%s" class="beacon"/>' % t['emerald'])
    b.append('<circle cx="20" cy="54" r="4" fill="%s"/>' % t['emerald'])
    b.append(text(34, 58.8, STATUS, 13.5, t['ink2'], 500))
    b.append('</g>')

    # Executive identity
    b.append(mono_text(2, 118, 'EXECUTIVE BRIEF // 00', 11.5, t['accent'], cls='rise', extra=' style="animation-delay:120ms;letter-spacing:1.2px"'))
    b.append(text(-3, 198, NAME, 84, t['ink'], 600, extra=' class="rise" style="animation-delay:170ms;letter-spacing:-2.8px"'))
    b.append(text(0, 246, ROLE, 27, t['ink2'], 500, extra=' class="rise" style="animation-delay:230ms;letter-spacing:-0.4px"'))
    b.append(text(0, 282, TAGLINE, 18, t['muted'], 400, extra=' class="rise" style="animation-delay:280ms"'))

    # 3 crisp executive facts with animated rules
    y = 352
    for i, (label, val) in enumerate(FACTS):
        d_rule = 310 + i * 70
        d_txt = 340 + i * 70
        b.append('<line x1="0" x2="600" y1="%d" y2="%d" stroke="%s" class="rule" style="animation-delay:%dms"/>' % (y, y, t['line'], d_rule))
        b.append(mono_text(0, y + 36, label.upper(), 11.5, t['muted'], cls='rise', extra=' style="animation-delay:%dms;letter-spacing:0.9px"' % d_txt))
        b.append(text(124, y + 36, val, 16.5, t['ink'], 400, extra=' class="rise" style="animation-delay:%dms"' % (d_txt + 20)))
        y += 62
    b.append('<line x1="0" x2="600" y1="%d" y2="%d" stroke="%s" class="rule" style="animation-delay:540ms"/>' % (y, y, t['line']))

    # Portrait viewport brackets & subtle theme-tag
    vx, vy, vw, vh = px - 12, py - 12, pw + 24, ph + 18
    b.append('<g class="rise" style="animation-delay:180ms">')
    b.append(corner_ticks(vx, vy, vw, vh, t['line'], size=12, sw=1.3, opacity=0.85))
    b.append(mono_text(vx + vw - 2, vy - 7, 'CODE.PORTRAIT // %s' % ('WHITE_ON_DARK' if mode == 'dark' else 'BLACK_ON_LIGHT'), 10, t['muted'], 'end', extra=' style="letter-spacing:0.9px;opacity:0.78"'))
    b.append('</g>')

    # Portrait + synchronized biometric scan beam + subtle ambient loop
    b.append('<g clip-path="url(#pc)">')
    b.append('<g class="p">%s</g>' % portrait_rows)
    b.append(
        '<g class="scan"><rect x="%.1f" y="%d" width="%.1f" height="42" fill="url(#sg)"/>'
        '<rect x="%.1f" y="%d" width="%.1f" height="1.5" fill="%s"/></g>'
        % (px - 6, py - 42, pw + 12, px - 6, py, pw + 12, t['accent'])
    )
    b.append(
        '<g class="scan-amb"><rect x="%.1f" y="%d" width="%.1f" height="34" fill="url(#sg)"/>'
        '<rect x="%.1f" y="%d" width="%.1f" height="1" fill="%s"/></g>'
        % (px - 6, py - 34, pw + 12, px - 6, py, pw + 12, t['accent'])
    )
    b.append('</g>')

    label = '%s. %s. %s' % (NAME, ROLE, TAGLINE)
    return svg(H, label, ''.join(b), css, defs, gap=0)


ICONS = {
    'doc': 'M5 2.5h6.5L15 6v11.5H5z M11.5 2.5V6H15 M7.5 10h5 M7.5 13h5',
    'in': 'M3.5 3.5h13v13h-13z M6.8 8.6v5 M6.8 6.2v.1 M9.6 13.6v-5 M9.6 10.8c0-1.4.9-2.3 2.1-2.3s2 .8 2 2.3v2.8',
    'mail': 'M3 5h14v10H3z M3 5.5l7 5.5 7-5.5',
    'globe': 'M10 2.8a7.2 7.2 0 1 0 0 14.4a7.2 7.2 0 1 0 0-14.4z M2.8 10h14.4 M10 2.8c2 2 2.9 4.4 2.9 7.2s-.9 5.2-2.9 7.2c-2-2-2.9-4.4-2.9-7.2s.9-5.2 2.9-7.2z',
}


def button(t, label, icon, primary):
    tw = width(label, 14.5, 500)
    bw = max(164, int(round(tw + 76)))
    bh = 42
    fill = t['btn_primary_bg'] if primary else t['surface']
    ink = t['btn_primary_ink'] if primary else t['ink']
    stroke = t['btn_primary_bg'] if primary else t['line']
    gx = (bw - (18 + 10 + tw + 16)) / 2
    ax = gx + 18 + 10 + tw + 7
    body = (
        '<rect x="0.5" y="0.5" width="%.1f" height="%.1f" rx="21" fill="%s" stroke="%s"/>'
        '<g transform="translate(%.1f 11)"><path d="%s" fill="none" stroke="%s" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></g>'
        '<text x="%.1f" y="26" font-size="14.5" font-weight="500" fill="%s">%s</text>'
        '<text x="%.1f" y="25.5" font-size="13" font-weight="500" fill="%s" fill-opacity="0.72">↗</text>'
        % (bw - 1, bh - 1, fill, stroke, gx, ICONS[icon], ink, gx + 28, ink, esc(label), ax, ink)
    )
    return svg(bh, label, body, font_css((500,)), width_px=bw, gap=0)


def sec_work(t):
    H = 56
    body = section_header(t, '01', 'Selected Work & Industry Experience', 'Click any engagement to inspect repository')
    return svg(H, '01 Selected Work and Industry Experience', body, font_css((400, 600), mono=True), gap=0)


def work_card(t, idx, badge, title, summary, tags):
    CW, CH = 590, 188
    css = (
        font_css((400, 500, 600), mono=True)
        + '.cr{animation:cr .55s cubic-bezier(.16,1,.3,1) %dms backwards}' % (60 + int(idx) * 70)
        + '@keyframes cr{0%{opacity:.85;transform:translateY(5px)}100%{opacity:1;transform:translateY(0)}}'
    )
    b = ['<g class="cr">']
    b.append('<rect x="0.5" y="0.5" width="%d" height="%d" rx="12" fill="%s" stroke="%s"/>' % (CW - 1, CH - 1, t['surface'], t['line']))
    # Crisp 2px top-left accent marker
    b.append('<rect x="24" y="22" width="18" height="2.5" rx="1.25" fill="%s"/>' % t['accent'])
    b.append(mono_text(50, 27, '%s // %s' % (idx, badge), 11, t['accent'], extra=' style="letter-spacing:0.6px"'))
    b.append(mono_text(CW - 24, 27, 'OPEN ↗', 11, t['muted'], 'end'))

    b.append(text(24, 62, title, 20, t['ink'], 600, extra=' letter-spacing="-0.3"'))
    for j, ln in enumerate(wrap(summary, 14.5, CW - 48)[:2]):
        b.append(text(24, 89 + j * 21, ln, 14.5, t['ink2'], 400))

    x = 24
    for tg in tags:
        pw = width(tg, 12.5, 500) + 22
        b.append('<rect x="%.1f" y="138" width="%.1f" height="26" rx="6" fill="%s" stroke="%s" stroke-width="0.8"/>' % (x, pw, t['soft'], t['line']))
        b.append(text(x + 11, 155.5, tg, 12.5, t['ink2'], 500))
        x += pw + 8
    b.append('</g>')
    return svg(CH, '%s. %s. %s' % (title, badge, summary), ''.join(b), css, width_px=CW, gap=0)


def stack(t):
    rowh = 56
    H = 66 + rowh * len(STACK) + 8
    n = sum(len(v) for _, v in STACK)
    css = (
        font_css((400, 500, 600), mono=True)
        + '.sr{animation:sr .5s cubic-bezier(.16,1,.3,1) backwards}'
        + '@keyframes sr{0%{opacity:.88;transform:translateY(4px)}100%{opacity:1;transform:translateY(0)}}'
    )
    b = [section_header(t, '02', 'Core Engineering Stack', '%d verified tools' % n)]
    y = 66
    for i, (label, items) in enumerate(STACK):
        b.append('<g class="sr" style="animation-delay:%dms">' % (80 + i * 70))
        if i:
            b.append('<line x1="0" x2="%d" y1="%d" y2="%d" stroke="%s"/>' % (W, y, y, t['hairline']))
        b.append(mono_text(0, y + 34, label.upper(), 12, t['muted'], extra=' style="letter-spacing:0.8px"'))
        x = 230
        for it in items:
            pw = width(it, 14, 500) + 30
            b.append('<rect x="%.1f" y="%d" width="%.1f" height="32" rx="7" fill="%s" stroke="%s" stroke-width="0.9"/>' % (x, y + 12, pw, t['surface'], t['line']))
            b.append(text(x + 15, y + 32.5, it, 14, t['ink'], 500))
            x += pw + 10
        b.append('</g>')
        y += rowh
    b.append('<line x1="0" x2="%d" y1="%d" y2="%d" stroke="%s"/>' % (W, y, y, t['line']))
    label = 'Core Engineering Stack: ' + '; '.join('%s: %s' % (k, ', '.join(v)) for k, v in STACK)
    return svg(H, label, ''.join(b), css, gap=0)


def main():
    for mode, t in THEMES.items():
        write(os.path.join(OUT, 'hero-%s.svg' % mode), hero(t, mode))
        write(os.path.join(OUT, 'sec-work-%s.svg' % mode), sec_work(t))
        write(os.path.join(OUT, 'stack-%s.svg' % mode), stack(t))
        for slug, idx, badge, title, summary, tags in WORK_CARDS:
            write(os.path.join(OUT, 'card-%s-%s.svg' % (slug, mode)), work_card(t, idx, badge, title, summary, tags))
        for key, label, icon, primary in BUTTONS:
            write(os.path.join(OUT, 'btn-%s-%s.svg' % (key, mode)), button(t, label, icon, primary))
    print('assets written to', OUT)


if __name__ == '__main__':
    main()
