"""Builds all static executive theme-paired SVGs in assets/.

Run from repo root: python3 scripts/build_static.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (  # noqa: E402
    THEMES, W, corner_ticks, esc, font_css, mono_text, section_header, svg, text, width, write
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

PIPELINE_NODES = [
    ('01', 'Data & Problem Framing', 'Clean datasets & structured schema', 'PYTHON · PANDAS · SQLITE'),
    ('02', 'Applied ML & Modeling', 'Training, evaluation & decision logic', 'SCIKIT-LEARN · JUPYTER · ML'),
    ('03', 'Local-First Software', 'Privacy-first apps & typed interfaces', 'TYPESCRIPT · REACT · FLASK'),
    ('04', 'Automation & Cloud', 'Scheduled workflows & CI delivery', 'POWER AUTOMATE · FIREBASE'),
]

PRINCIPLES = [
    ('PRIVACY', 'Local-first architecture by default'),
    ('RELIABILITY', 'Tested flows & deterministic automation'),
    ('OWNERSHIP', 'Model → API → Production system'),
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
    fs = 5.85
    cw = fs * 0.6
    px = W - (132 * cw) - 22
    py = 26
    portrait_rows, portrait_css, pw, ph = render_portrait(ROOT, t, mode, px, py, fs=fs)

    clip_x = 585
    defs = '<clipPath id="pc"><rect x="%d" y="16" width="%d" height="%d"/></clipPath>' % (clip_x, W - clip_x, H - 18)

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
    b.append('<line x1="0" x2="%d" y1="%d" y2="%d" stroke="%s" class="rule" style="animation-delay:380ms"/>' % (W, H - 1, H - 1, t['hairline']))

    # Top bar: live status pill + refined executive dossier badge (no clunky "// 00")
    sw = width(STATUS, 13.5, 500) + 46
    b.append('<g class="rise" style="animation-delay:60ms">')
    b.append('<rect x="0.5" y="38" width="%.0f" height="32" rx="16" fill="%s" stroke="%s"/>' % (sw, t['surface'], t['line']))
    b.append('<circle cx="20" cy="54" r="4" fill="%s" class="beacon"/>' % t['emerald'])
    b.append('<circle cx="20" cy="54" r="4" fill="%s"/>' % t['emerald'])
    b.append(text(34, 58.8, STATUS, 13.5, t['ink2'], 500))
    b.append('</g>')

    # Refined executive eyebrow bar above name
    b.append('<g class="rise" style="animation-delay:110ms">')
    b.append('<rect x="0" y="101" width="3" height="16" rx="1.5" fill="%s"/>' % t['accent'])
    b.append(mono_text(13, 113, 'ENGINEERING DOSSIER', 11.5, t['ink2'], extra=' style="letter-spacing:1.8px"'))
    b.append('<circle cx="198" cy="109" r="1.8" fill="%s"/>' % t['accent'])
    b.append(mono_text(208, 113, 'CHENNAI · IN', 11, t['muted'], extra=' style="letter-spacing:1.2px"'))
    b.append('</g>')

    b.append(text(-3, 198, NAME, 84, t['ink'], 600, extra=' class="rise" style="animation-delay:170ms;letter-spacing:-2.8px"'))
    b.append(text(0, 246, ROLE, 27, t['ink2'], 500, extra=' class="rise" style="animation-delay:230ms;letter-spacing:-0.4px"'))
    b.append(text(0, 282, TAGLINE, 18, t['muted'], 400, extra=' class="rise" style="animation-delay:280ms"'))

    y = 352
    for i, (label, val) in enumerate(FACTS):
        d_rule = 310 + i * 70
        d_txt = 340 + i * 70
        b.append('<line x1="0" x2="575" y1="%d" y2="%d" stroke="%s" class="rule" style="animation-delay:%dms"/>' % (y, y, t['line'], d_rule))
        b.append(mono_text(0, y + 36, label.upper(), 11.5, t['muted'], cls='rise', extra=' style="animation-delay:%dms;letter-spacing:0.9px"' % d_txt))
        b.append(text(124, y + 36, val, 16.5, t['ink'], 400, extra=' class="rise" style="animation-delay:%dms"' % (d_txt + 20)))
        y += 62
    b.append('<line x1="0" x2="575" y1="%d" y2="%d" stroke="%s" class="rule" style="animation-delay:540ms"/>' % (y, y, t['line']))

    # Clean architectural corner framing around portrait (no noisy underscore tag, no scanner beam)
    vx, vy, vw, vh = px - 12, py - 10, pw + 24, ph + 16
    b.append('<g class="rise" style="animation-delay:180ms">')
    b.append(corner_ticks(vx, vy, vw, vh, t['line'], size=12, sw=1.3, opacity=0.85))
    b.append('</g>')

    b.append('<g clip-path="url(#pc)"><g class="p">%s</g></g>' % portrait_rows)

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


def pipeline(t, mode):
    """Humanized Engineering Workflow SVG (Data -> Model -> Product -> Automation) with sequential 8s motion."""
    H = 398
    nw, nh = 250, 198
    gap = 66.6
    ny = 74
    bus_y = ny + 86

    defs = (
        '<linearGradient id="pg" x1="0" x2="1" y1="0" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0"/>'
        '<stop offset="0.55" stop-color="%s" stop-opacity="0.65"/>'
        '<stop offset="1" stop-color="%s" stop-opacity="1"/>'
        '</linearGradient>'
        '<linearGradient id="pgRev" x1="1" x2="0" y1="0" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0"/>'
        '<stop offset="0.6" stop-color="%s" stop-opacity="0.55"/>'
        '<stop offset="1" stop-color="%s" stop-opacity="0.95"/>'
        '</linearGradient>'
        % (t['accent'], t['accent'], t['ink'], t['emerald'], t['emerald'], t['accent'])
    )

    css_parts = [
        font_css((400, 500, 600), mono=True),
        '.live-dot{transform-box:fill-box;transform-origin:center;animation:liveDot 2.4s ease-out infinite}'
        '@keyframes liveDot{0%{transform:scale(.9);opacity:.85}75%,100%{transform:scale(2.4);opacity:0}}',
        # Stage 01: Structured data row validation sweep (clean human-readable data framing)
        '.r-hi{animation:rHi 8s ease-in-out infinite}@keyframes rHi{0%,2%{transform:translateY(0);opacity:1}8%{transform:translateY(17px);opacity:1}15%{transform:translateY(34px);opacity:1}24%,94%{transform:translateY(34px);opacity:.35}100%{transform:translateY(0);opacity:1}}',
        '.row-ok1{animation:ro1 8s ease-in-out infinite}@keyframes ro1{0%,3%{opacity:.35}7%,26%{opacity:1}32%,100%{opacity:.35}}',
        '.row-ok2{animation:ro2 8s ease-in-out infinite}@keyframes ro2{0%,10%{opacity:.35}14%,26%{opacity:1}32%,100%{opacity:.35}}',
        '.row-ok3{animation:ro3 8s ease-in-out infinite}@keyframes ro3{0%,17%{opacity:.35}21%,26%{opacity:1}32%,100%{opacity:.35}}',
        # Stage 02: Smooth ML fitting curve draw + optimal convergence dot
        '.fit-curve{stroke-dasharray:190;animation:fc 8s ease-in-out infinite}@keyframes fc{0%,20%{stroke-dashoffset:190;opacity:.3}34%,52%{stroke-dashoffset:0;opacity:1}60%,100%{stroke-dashoffset:0;opacity:.45}}',
        '.fit-pt{transform-box:fill-box;transform-origin:center;animation:fp 8s ease-in-out infinite}@keyframes fp{0%,28%{transform:scale(.6);opacity:.3}36%,48%{transform:scale(1.25);opacity:1}58%,100%{transform:scale(.9);opacity:.45}}',
        # Stage 03: Product UI wireframe window progressive build
        '.ui-b1{transform-box:fill-box;transform-origin:left center;animation:ub1 8s ease-in-out infinite}@keyframes ub1{0%,44%{transform:scaleX(.35);opacity:.4}52%,72%{transform:scaleX(1);opacity:1}80%,100%{transform:scaleX(.7);opacity:.5}}',
        '.ui-b2{transform-box:fill-box;transform-origin:left center;animation:ub2 8s ease-in-out infinite}@keyframes ub2{0%,48%{transform:scaleX(.25);opacity:.35}56%,72%{transform:scaleX(1);opacity:1}80%,100%{transform:scaleX(.6);opacity:.45}}',
        '.ui-card{animation:uc 8s ease-in-out infinite}@keyframes uc{0%,50%{opacity:.35}58%,72%{opacity:1}80%,100%{opacity:.45}}',
        # Stage 04: Sequential automated workflow pipeline (Trigger -> Validate -> Live)
        '.auto1{animation:au1 8s ease-in-out infinite}@keyframes au1{0%,66%{opacity:.35}71%,95%{opacity:1}99%,100%{opacity:.35}}',
        '.auto2{animation:au2 8s ease-in-out infinite}@keyframes au2{0%,72%{opacity:.35}77%,95%{opacity:1}99%,100%{opacity:.35}}',
        '.auto3{animation:au3 8s ease-in-out infinite}@keyframes au3{0%,78%{opacity:.35}83%,95%{opacity:1}99%,100%{opacity:.35}}',
        # Stage indicator illumination
        '.st0{animation:st0 8s ease-in-out infinite}@keyframes st0{0%,22%{opacity:1}32%,92%{opacity:.35}100%{opacity:1}}',
        '.st1{animation:st1 8s ease-in-out infinite}@keyframes st1{0%,18%{opacity:.35}24%,46%{opacity:1}56%,100%{opacity:.35}}',
        '.st2{animation:st2 8s ease-in-out infinite}@keyframes st2{0%,44%{opacity:.35}50%,70%{opacity:1}80%,100%{opacity:.35}}',
        '.st3{animation:st3 8s ease-in-out infinite}@keyframes st3{0%,68%{opacity:.35}74%,94%{opacity:1}100%{opacity:.35}}',
        # Traveling signal packets between stages
        '.pkt1{animation:pkt1 8s linear infinite}@keyframes pkt1{0%,16%{opacity:0;transform:translateX(0)}19%{opacity:1}25%{opacity:1;transform:translateX(62px)}28%,100%{opacity:0;transform:translateX(62px)}}',
        '.pkt2{animation:pkt2 8s linear infinite}@keyframes pkt2{0%,42%{opacity:0;transform:translateX(0)}45%{opacity:1}51%{opacity:1;transform:translateX(62px)}54%,100%{opacity:0;transform:translateX(62px)}}',
        '.pkt3{animation:pkt3 8s linear infinite}@keyframes pkt3{0%,66%{opacity:0;transform:translateX(0)}69%{opacity:1}75%{opacity:1;transform:translateX(62px)}78%,100%{opacity:0;transform:translateX(62px)}}',
        '.fb-pkt{animation:fbPkt 8s ease-in-out infinite}@keyframes fbPkt{0%,78%{opacity:0;transform:translateX(0)}81%{opacity:1}95%{opacity:1;transform:translateX(-930px)}99%,100%{opacity:0;transform:translateX(-930px)}}',
        '.bus-dash{stroke-dasharray:6 10;animation:bd 1.8s linear infinite}@keyframes bd{to{stroke-dashoffset:-32}}',
    ]

    b = [section_header(t, '01', 'Engineering Workflow & Delivery', 'END-TO-END OWNERSHIP')]
    b.append('<circle cx="%d" cy="29" r="3.5" fill="%s" class="live-dot"/>' % (W - 186, t['emerald']))
    b.append('<circle cx="%d" cy="29" r="3.5" fill="%s"/>' % (W - 186, t['emerald']))

    # Inter-stage bus traces + packets
    for i in range(3):
        bx0 = i * (nw + gap) + nw
        bx1 = bx0 + gap
        b.append('<line x1="%.1f" x2="%.1f" y1="%d" y2="%d" stroke="%s" stroke-width="1.3"/>' % (bx0, bx1, bus_y, bus_y, t['line']))
        b.append('<line class="bus-dash" x1="%.1f" x2="%.1f" y1="%d" y2="%d" stroke="%s" stroke-opacity="0.55"/>' % (bx0, bx1, bus_y, bus_y, t['accent']))
        b.append('<circle cx="%.1f" cy="%d" r="2.5" fill="%s"/>' % (bx0, bus_y, t['accent']))
        b.append('<circle cx="%.1f" cy="%d" r="2.5" fill="%s"/>' % (bx1, bus_y, t['accent']))
        cls_p = 'pkt%d' % (i + 1)
        b.append(
            '<g class="%s"><rect x="%.1f" y="%d" width="22" height="3" rx="1.5" fill="url(#pg)"/>'
            '<circle cx="%.1f" cy="%.1f" r="3" fill="%s"/></g>'
            % (cls_p, bx0 - 16, bus_y - 1.5, bx0 + 6, bus_y, t['ink'])
        )

    # Bottom feedback loop
    x_node1_mid = nw * 0.5
    x_node4_mid = 3 * (nw + gap) + nw * 0.5
    fb_y = ny + nh + 24
    b.append(
        '<path d="M%.1f %d L%.1f %d L%.1f %d L%.1f %d" fill="none" stroke="%s" stroke-width="1.1"/>'
        % (x_node4_mid, ny + nh, x_node4_mid, fb_y, x_node1_mid, fb_y, x_node1_mid, ny + nh, t['line'])
    )
    b.append(
        '<path class="bus-dash" d="M%.1f %d L%.1f %d" fill="none" stroke="%s" stroke-opacity="0.45"/>'
        % (x_node4_mid, fb_y, x_node1_mid, fb_y, t['emerald'])
    )
    b.append('<polygon points="%.1f,%d %.1f,%d %.1f,%d" fill="%s"/>' % (x_node1_mid, ny + nh + 2, x_node1_mid - 4, ny + nh + 9, x_node1_mid + 4, ny + nh + 9, t['emerald']))
    fb_lbl = 'ITERATE · MEASURE · IMPROVE'
    fb_w = width(fb_lbl, 9.5, 500, tracking=0.8) + 28
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="18" rx="9" fill="%s" stroke="%s" stroke-width="0.9"/>' % (W / 2 - fb_w / 2, fb_y - 9, fb_w, t['bg'], t['line']))
    b.append(mono_text(W / 2, fb_y + 3.5, fb_lbl, 9.5, t['muted'], 'middle', extra=' style="letter-spacing:0.8px"'))
    b.append(
        '<g class="fb-pkt"><rect x="%.1f" y="%.1f" width="28" height="2.5" rx="1.25" fill="url(#pgRev)"/>'
        '<circle cx="%.1f" cy="%.1f" r="2.8" fill="%s"/></g>'
        % (x_node4_mid - 14, fb_y - 1.25, x_node4_mid - 14, fb_y, t['emerald'])
    )

    # Render each stage with authentic, humanized engineering micro-UI
    for i, (num, title, sub, tag) in enumerate(PIPELINE_NODES):
        nx = i * (nw + gap)
        b.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" rx="10" fill="%s" stroke="%s"/>' % (nx + 0.5, ny + 0.5, nw - 1, nh - 1, t['surface'], t['line']))
        b.append(corner_ticks(nx + 8, ny + 8, nw - 16, nh - 16, t['line'], size=6, sw=1.0, opacity=0.6))
        b.append('<rect class="st%d" x="%.1f" y="%d" width="26" height="2.5" rx="1.25" fill="%s"/>' % (i, nx + 20, ny + 18, t['accent']))
        b.append(mono_text(nx + 54, ny + 22.5, 'STAGE %s' % num, 10.5, t['muted'], extra=' style="letter-spacing:0.8px"'))

        gx0, gy0, gw, gh = nx + 20, ny + 36, nw - 40, 66
        b.append('<line x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke="%s"/>' % (gx0, gx0 + gw, gy0 + gh + 8, gy0 + gh + 8, t['hairline']))

        if i == 0:
            # Stage 01: Structured Data Schema Rows + Validation Sweep
            b.append('<rect class="r-hi" x="%.1f" y="%.1f" width="%.1f" height="15" rx="3" fill="%s" fill-opacity="0.14"/>' % (gx0, gy0 + 6, gw, t['accent']))
            rows_meta = [('01', 'signals.raw', 'PARSED'), ('02', 'features.tbl', 'CLEAN'), ('03', 'records.db', 'READY')]
            for r_i, (rk, rv, rs) in enumerate(rows_meta):
                ry = gy0 + 17 + r_i * 17
                b.append('<line x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke="%s" stroke-opacity="0.5"/>' % (gx0, gx0 + gw, ry + 4, ry + 4, t['hairline']))
                b.append(mono_text(gx0 + 6, ry, rk, 9.5, t['muted']))
                b.append(mono_text(gx0 + 28, ry, rv, 10, t['ink2']))
                b.append(mono_text(gx0 + gw - 6, ry, rs, 9.5, t['emerald'], 'end', cls='row-ok%d' % (r_i + 1)))

        elif i == 1:
            # Stage 02: Smooth ML Curve Fitting & Validation Convergence
            # Axes
            b.append('<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f" fill="none" stroke="%s" stroke-width="1"/>' % (gx0 + 10, gy0 + 8, gx0 + 10, gy0 + gh - 8, gx0 + gw - 6, gy0 + gh - 8, t['line']))
            # Scatter data observations
            pts = [(26, 48), (48, 36), (72, 42), (96, 28), (122, 22), (148, 15), (176, 12)]
            for dx_p, dy_p in pts:
                b.append('<circle cx="%.1f" cy="%.1f" r="2.2" fill="%s" fill-opacity="0.65"/>' % (gx0 + dx_p, gy0 + dy_p, t['ink2']))
            # Smooth fitted ML trend curve
            b.append('<path class="fit-curve" d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f" fill="none" stroke="%s" stroke-width="2" stroke-linecap="round"/>'
                     % (gx0 + 16, gy0 + 52, gx0 + 70, gy0 + 42, gx0 + 110, gy0 + 22, gx0 + 188, gy0 + 11, t['accent']))
            b.append('<circle class="fit-pt" cx="%.1f" cy="%.1f" r="4" fill="%s" stroke="%s" stroke-width="1.5"/>' % (gx0 + 188, gy0 + 11, t['emerald'], t['surface']))
            b.append(mono_text(gx0 + 20, gy0 + 16, 'LOSS ↘ · FIT', 9.5, t['accent'], extra=' style="letter-spacing:0.6px"'))

        elif i == 2:
            # Stage 03: Clean Software Application Frame & Progressive Layout Build
            b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="6" fill="%s" stroke="%s"/>' % (gx0 + 6, gy0 + 4, gw - 12, gh - 8, t['bg'], t['line']))
            b.append('<line x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke="%s"/>' % (gx0 + 6, gx0 + gw - 6, gy0 + 18, gy0 + 18, t['hairline']))
            for d_i in range(3):
                b.append('<circle cx="%.1f" cy="%.1f" r="2" fill="%s"/>' % (gx0 + 16 + d_i * 7, gy0 + 11, t['muted']))
            b.append(mono_text(gx0 + gw - 14, gy0 + 13.5, 'APP.TSX', 8.5, t['muted'], 'end'))
            # UI layout blocks inside app window
            b.append('<rect class="ui-b1" x="%.1f" y="%.1f" width="74" height="6" rx="2" fill="%s"/>' % (gx0 + 16, gy0 + 27, t['accent']))
            b.append('<rect class="ui-b2" x="%.1f" y="%.1f" width="118" height="5" rx="2" fill="%s" fill-opacity="0.55"/>' % (gx0 + 16, gy0 + 38, t['ink2']))
            b.append('<rect class="ui-card" x="%.1f" y="%.1f" width="52" height="10" rx="2.5" fill="%s" fill-opacity="0.22" stroke="%s" stroke-width="0.7"/>' % (gx0 + 16, gy0 + 48, t['accent'], t['accent']))
            b.append('<rect class="ui-card" x="%.1f" y="%.1f" width="52" height="10" rx="2.5" fill="%s" fill-opacity="0.16" stroke="%s" stroke-width="0.7"/>' % (gx0 + 74, gy0 + 48, t['emerald'], t['emerald']))
            b.append('<rect class="ui-card" x="%.1f" y="%.1f" width="52" height="10" rx="2.5" fill="%s" fill-opacity="0.14" stroke="%s" stroke-width="0.7"/>' % (gx0 + 132, gy0 + 48, t['ink2'], t['line']))

        else:
            # Stage 04: Sequential Automated Workflow (Trigger -> Validate -> Deployed)
            steps = [('01', 'CRON / TRIGGER', 'auto1', t['accent']),
                     ('02', 'QA & VALIDATE', 'auto2', t['accent']),
                     ('03', 'PROD · 200 OK', 'auto3', t['emerald'])]
            for s_i, (sk, sl, scls, scol) in enumerate(steps):
                sy_step = gy0 + 8 + s_i * 18
                b.append('<g class="%s">' % scls)
                b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="14" rx="3.5" fill="%s" fill-opacity="0.1" stroke="%s" stroke-opacity="0.35" stroke-width="0.8"/>' % (gx0 + 4, sy_step, gw - 8, scol, scol))
                b.append('<circle cx="%.1f" cy="%.1f" r="2.5" fill="%s"/>' % (gx0 + 14, sy_step + 7, scol))
                b.append(mono_text(gx0 + 24, sy_step + 10, sl, 9.5, t['ink2'], extra=' style="letter-spacing:0.5px"'))
                b.append('<path d="M%.1f %.1f l2.2 2.2 l4.3 -4.6" fill="none" stroke="%s" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>' % (gx0 + gw - 18, sy_step + 7.2, scol))
                b.append('</g>')

        b.append(text(nx + 20, ny + 132, title, 16.5, t['ink'], 600, extra=' letter-spacing="-0.2"'))
        b.append(text(nx + 20, ny + 153, sub, 12.5, t['muted'], 400))
        b.append(mono_text(nx + 20, ny + 180, tag, 10, t['accent'], extra=' style="letter-spacing:0.6px;opacity:0.9"'))

    sy = 330
    b.append('<line x1="0" x2="%d" y1="%d" y2="%d" stroke="%s"/>' % (W, sy, sy, t['hairline']))
    pcol = W / 3.0
    for i, (k_lbl, v_lbl) in enumerate(PRINCIPLES):
        px_col = i * pcol + (0 if i == 0 else 28)
        if i:
            b.append('<line x1="%.1f" x2="%.1f" y1="%d" y2="%d" stroke="%s"/>' % (i * pcol, i * pcol, sy + 14, sy + 52, t['hairline']))
        b.append(mono_text(px_col, sy + 28, k_lbl, 10.5, t['accent'], extra=' style="letter-spacing:0.9px"'))
        b.append(text(px_col, sy + 50, v_lbl, 14, t['ink2'], 500))
    b.append('<line x1="0" x2="%d" y1="%d" y2="%d" stroke="%s"/>' % (W, H - 1, H - 1, t['line']))

    label = '01 Engineering Workflow and Delivery: Data Framing, Applied ML Modeling, Local-First Software, Automation and Cloud Delivery.'
    return svg(H, label, ''.join(b), ''.join(css_parts), defs, gap=0)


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
        write(os.path.join(OUT, 'pipeline-%s.svg' % mode), pipeline(t, mode))
        write(os.path.join(OUT, 'stack-%s.svg' % mode), stack(t))
        for key, label, icon, primary in BUTTONS:
            write(os.path.join(OUT, 'btn-%s-%s.svg' % (key, mode)), button(t, label, icon, primary))
    print('assets written to', OUT)


if __name__ == '__main__':
    main()
