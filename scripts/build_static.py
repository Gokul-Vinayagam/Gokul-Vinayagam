"""Builds all static executive theme-paired SVGs in assets/.

Run from repo root: python3 scripts/build_static.py
"""
import math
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
    ('01', 'Data & Signal Ingest', 'Structured tables · Local storage', 'PYTHON · PANDAS · SQLITE'),
    ('02', 'Applied AI & Modeling', 'Inference pipelines · Scoring logic', 'SCIKIT-LEARN · ML · RULES'),
    ('03', 'Software & API Core', 'Typed endpoints · Local-first runtime', 'TYPESCRIPT · FLASK · REACT'),
    ('04', 'Delivery & Automation', 'Cloud rollouts · Scheduled workflows', 'POWER AUTOMATE · FIREBASE'),
]

PRINCIPLES = [
    ('PRIVACY', 'Local-first architecture by default'),
    ('RELIABILITY', 'Deterministic flows & automated QA'),
    ('DELIVERY', 'Model → API → Production system'),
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

    # Expand portrait clip area across the right half so incoming 360-degree swarm clusters are clearly visible in flight
    clip_x = 585
    defs = (
        '<clipPath id="pc"><rect x="%d" y="22" width="%d" height="%d"/></clipPath>'
        '<clipPath id="pscan"><rect x="%.1f" y="%d" width="%.1f" height="%.1f"/></clipPath>'
        '<linearGradient id="sg" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0"/>'
        '<stop offset="1" stop-color="%s" stop-opacity=".34"/>'
        '</linearGradient>'
        % (clip_x, W - clip_x, H - 24, px - 8, py - 4, pw + 16, ph + 8, t['accent'], t['accent'])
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
    b.append('<line x1="0" x2="%d" y1="%d" y2="%d" stroke="%s" class="rule" style="animation-delay:380ms"/>' % (W, H - 1, H - 1, t['hairline']))

    sw = width(STATUS, 13.5, 500) + 46
    b.append('<g class="rise" style="animation-delay:60ms">')
    b.append('<rect x="0.5" y="38" width="%.0f" height="32" rx="16" fill="%s" stroke="%s"/>' % (sw, t['surface'], t['line']))
    b.append('<circle cx="20" cy="54" r="4" fill="%s" class="beacon"/>' % t['emerald'])
    b.append('<circle cx="20" cy="54" r="4" fill="%s"/>' % t['emerald'])
    b.append(text(34, 58.8, STATUS, 13.5, t['ink2'], 500))
    b.append('</g>')

    b.append(mono_text(2, 118, 'EXECUTIVE BRIEF // 00', 11.5, t['accent'], cls='rise', extra=' style="animation-delay:120ms;letter-spacing:1.2px"'))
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

    vx, vy, vw, vh = px - 12, py - 10, pw + 24, ph + 16
    b.append('<g class="rise" style="animation-delay:180ms">')
    b.append(corner_ticks(vx, vy, vw, vh, t['line'], size=12, sw=1.3, opacity=0.85))
    b.append(mono_text(vx + vw - 2, vy - 7, 'CODE.PORTRAIT // %s' % ('WHITE_ON_DARK' if mode == 'dark' else 'BLACK_ON_LIGHT'), 10, t['muted'], 'end', extra=' style="letter-spacing:0.9px;opacity:0.78"'))
    b.append('</g>')

    # 360-degree swarm portrait inside wide right-half clip, scan beam strictly inside portrait frame
    b.append('<g clip-path="url(#pc)"><g class="p">%s</g></g>' % portrait_rows)
    b.append(
        '<g clip-path="url(#pscan)">'
        '<g class="scan"><rect x="%.1f" y="%d" width="%.1f" height="44" fill="url(#sg)"/>'
        '<rect x="%.1f" y="%d" width="%.1f" height="1.5" fill="%s"/></g>'
        '<g class="scan-amb"><rect x="%.1f" y="%d" width="%.1f" height="34" fill="url(#sg)"/>'
        '<rect x="%.1f" y="%d" width="%.1f" height="1" fill="%s"/></g>'
        '</g>'
        % (px - 6, py - 44, pw + 12, px - 6, py, pw + 12, t['accent'],
           px - 6, py - 34, pw + 12, px - 6, py, pw + 12, t['accent'])
    )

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
    """Animated Systems Architecture & Neural Execution Pipeline (continuous 8s cycle)."""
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
        # Live header pulse
        '.live-dot{transform-box:fill-box;transform-origin:center;animation:liveDot 2.4s ease-out infinite}'
        '@keyframes liveDot{0%{transform:scale(.9);opacity:.85}75%,100%{transform:scale(2.4);opacity:0}}',
        # Equalizer tensor bars in Node 01 (always gracefully oscillating)
        '.eq{transform-box:fill-box;transform-origin:bottom center}',
        '@keyframes eqA{0%,100%{transform:scaleY(.35);opacity:.45}50%{transform:scaleY(1);opacity:.95}}',
        '@keyframes eqB{0%,100%{transform:scaleY(.92);opacity:.9}50%{transform:scaleY(.32);opacity:.45}}',
        '@keyframes eqC{0%,100%{transform:scaleY(.55);opacity:.65}35%{transform:scaleY(1);opacity:1}70%{transform:scaleY(.28);opacity:.4}}',
        '.eq0{animation:eqA 2.2s ease-in-out infinite}.eq1{animation:eqB 2.5s ease-in-out infinite}.eq2{animation:eqC 2.8s ease-in-out infinite}',
        # Neural network pulses in Node 02
        '.nn-in{animation:nnIn 8s ease-in-out infinite}@keyframes nnIn{0%,18%{opacity:.35}26%,38%{opacity:1}48%,100%{opacity:.35}}',
        '.nn-mid{animation:nnMid 8s ease-in-out infinite}@keyframes nnMid{0%,22%{opacity:.3}31%,44%{opacity:1}54%,100%{opacity:.3}}',
        '.nn-out{animation:nnOut 8s ease-in-out infinite}@keyframes nnOut{0%,27%{opacity:.35}36%,48%{opacity:1}58%,100%{opacity:.35}}',
        '.syn{animation:syn 8s ease-in-out infinite}@keyframes syn{0%,20%{stroke-opacity:.18}30%,44%{stroke-opacity:.85}56%,100%{stroke-opacity:.18}}',
        # Local-first core rotating telemetry rings in Node 03
        '.rot-cw{transform-box:fill-box;transform-origin:center;animation:rotCW 10s linear infinite}@keyframes rotCW{to{transform:rotate(360deg)}}',
        '.rot-ccw{transform-box:fill-box;transform-origin:center;animation:rotCCW 14s linear infinite}@keyframes rotCCW{to{transform:rotate(-360deg)}}',
        '.core-pulse{transform-box:fill-box;transform-origin:center;animation:coreP 8s ease-in-out infinite}@keyframes coreP{0%,45%{transform:scale(1);opacity:.65}56%,68%{transform:scale(1.35);opacity:1}78%,100%{transform:scale(1);opacity:.65}}',
        # Live SLA oscilloscope wave in Node 04
        '.wave-flow{stroke-dasharray:88 100;animation:wf 2.8s linear infinite}@keyframes wf{0%{stroke-dashoffset:188}100%{stroke-dashoffset:0}}',
        '.sla-ok{animation:sla 8s ease-in-out infinite}@keyframes sla{0%,68%{opacity:.45}76%,90%{opacity:1}98%,100%{opacity:.45}}',
        # Active stage bar illumination synchronized across 8s cycle
        '.st0{animation:st0 8s ease-in-out infinite}@keyframes st0{0%,22%{opacity:1}32%,92%{opacity:.35}100%{opacity:1}}',
        '.st1{animation:st1 8s ease-in-out infinite}@keyframes st1{0%,18%{opacity:.35}24%,46%{opacity:1}56%,100%{opacity:.35}}',
        '.st2{animation:st2 8s ease-in-out infinite}@keyframes st2{0%,44%{opacity:.35}50%,70%{opacity:1}80%,100%{opacity:.35}}',
        '.st3{animation:st3 8s ease-in-out infinite}@keyframes st3{0%,68%{opacity:.35}74%,94%{opacity:1}100%{opacity:.35}}',
        # Traveling signal packets between stages
        '.pkt1{animation:pkt1 8s linear infinite}@keyframes pkt1{0%,14%{opacity:0;transform:translateX(0)}17%{opacity:1}24%{opacity:1;transform:translateX(62px)}27%,100%{opacity:0;transform:translateX(62px)}}',
        '.pkt2{animation:pkt2 8s linear infinite}@keyframes pkt2{0%,40%{opacity:0;transform:translateX(0)}43%{opacity:1}50%{opacity:1;transform:translateX(62px)}53%,100%{opacity:0;transform:translateX(62px)}}',
        '.pkt3{animation:pkt3 8s linear infinite}@keyframes pkt3{0%,64%{opacity:0;transform:translateX(0)}67%{opacity:1}74%{opacity:1;transform:translateX(62px)}77%,100%{opacity:0;transform:translateX(62px)}}',
        # Returning evaluation feedback packet along bottom telemetry bus
        '.fb-pkt{animation:fbPkt 8s ease-in-out infinite}@keyframes fbPkt{0%,74%{opacity:0;transform:translateX(0)}78%{opacity:1}94%{opacity:1;transform:translateX(-930px)}99%,100%{opacity:0;transform:translateX(-930px)}}',
        # Moving dashes on bus lines
        '.bus-dash{stroke-dasharray:6 10;animation:bd 1.8s linear infinite}@keyframes bd{to{stroke-dashoffset:-32}}',
    ]

    b = [section_header(t, '01', 'Systems Architecture & Execution', 'END-TO-END RUNTIME')]
    # Subtle live green badge near right note
    b.append('<circle cx="%d" cy="29" r="3.5" fill="%s" class="live-dot"/>' % (W - 178, t['emerald']))
    b.append('<circle cx="%d" cy="29" r="3.5" fill="%s"/>' % (W - 178, t['emerald']))

    # Inter-node circuit bus lines + traveling signal packets
    for i in range(3):
        bx0 = i * (nw + gap) + nw
        bx1 = bx0 + gap
        b.append('<line x1="%.1f" x2="%.1f" y1="%d" y2="%d" stroke="%s" stroke-opacity="0.45"/>' % (bx0, bx1, bus_y - 10, bus_y - 10, t['line']))
        b.append('<line x1="%.1f" x2="%.1f" y1="%d" y2="%d" stroke="%s" stroke-width="1.3"/>' % (bx0, bx1, bus_y, bus_y, t['line']))
        b.append('<line class="bus-dash" x1="%.1f" x2="%.1f" y1="%d" y2="%d" stroke="%s" stroke-opacity="0.55"/>' % (bx0, bx1, bus_y, bus_y, t['accent']))
        b.append('<line x1="%.1f" x2="%.1f" y1="%d" y2="%d" stroke="%s" stroke-opacity="0.45"/>' % (bx0, bx1, bus_y + 10, bus_y + 10, t['line']))
        # Connector dots on panel edges
        b.append('<circle cx="%.1f" cy="%d" r="2.5" fill="%s"/>' % (bx0, bus_y, t['accent']))
        b.append('<circle cx="%.1f" cy="%d" r="2.5" fill="%s"/>' % (bx1, bus_y, t['accent']))
        # Animated traveling signal pulse
        cls_p = 'pkt%d' % (i + 1)
        b.append(
            '<g class="%s"><rect x="%.1f" y="%d" width="22" height="3" rx="1.5" fill="url(#pg)"/>'
            '<circle cx="%.1f" cy="%.1f" r="3" fill="%s"/></g>'
            % (cls_p, bx0 - 16, bus_y - 1.5, bx0 + 6, bus_y, t['ink'])
        )

    # Bottom feedback telemetry bus connecting Stage 04 back to Stage 01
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
    # Centered pill on feedback bus
    fb_lbl = 'EVALUATION & TELEMETRY FEEDBACK LOOP'
    fb_w = width(fb_lbl, 9.5, 500, tracking=0.8) + 28
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="18" rx="9" fill="%s" stroke="%s" stroke-width="0.9"/>' % (W / 2 - fb_w / 2, fb_y - 9, fb_w, t['bg'], t['line']))
    b.append(mono_text(W / 2, fb_y + 3.5, fb_lbl, 9.5, t['muted'], 'middle', extra=' style="letter-spacing:0.8px"'))
    # Returning feedback packet
    b.append(
        '<g class="fb-pkt"><rect x="%.1f" y="%.1f" width="28" height="2.5" rx="1.25" fill="url(#pgRev)"/>'
        '<circle cx="%.1f" cy="%.1f" r="2.8" fill="%s"/></g>'
        % (x_node4_mid - 14, fb_y - 1.25, x_node4_mid - 14, fb_y, t['emerald'])
    )

    # Render each of the 4 Pipeline Nodes + dedicated internal live SVG visualization
    for i, (num, title, sub, tag) in enumerate(PIPELINE_NODES):
        nx = i * (nw + gap)
        b.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" rx="10" fill="%s" stroke="%s"/>' % (nx + 0.5, ny + 0.5, nw - 1, nh - 1, t['surface'], t['line']))
        b.append(corner_ticks(nx + 8, ny + 8, nw - 16, nh - 16, t['line'], size=6, sw=1.0, opacity=0.6))
        # Synchronized active indicator bar
        b.append('<rect class="st%d" x="%.1f" y="%d" width="26" height="2.5" rx="1.25" fill="%s"/>' % (i, nx + 20, ny + 18, t['accent']))
        b.append(mono_text(nx + 54, ny + 22.5, 'STAGE %s' % num, 10.5, t['muted'], extra=' style="letter-spacing:0.8px"'))

        # Graphic viewport inside node: y = ny + 34 .. ny + 106 (72px tall)
        gx0, gy0, gw, gh = nx + 20, ny + 36, nw - 40, 66
        b.append('<line x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke="%s"/>' % (gx0, gx0 + gw, gy0 + gh + 8, gy0 + gh + 8, t['hairline']))

        if i == 0:
            # Stage 01: Animated Multi-Channel Signal Equalizer / Tensor Bars
            heights = [26, 42, 34, 52, 40, 56, 32, 48, 54, 36, 46, 28]
            bw = 9
            bgap = (gw - len(heights) * bw) / (len(heights) - 1)
            for k, bh_val in enumerate(heights):
                bx = gx0 + k * (bw + bgap)
                by = gy0 + gh - 6 - bh_val
                cls_e = 'eq eq%d' % (k % 3)
                col_e = t['accent'] if k in (3, 5, 8) else t['ink2']
                b.append('<rect class="%s" x="%.1f" y="%.1f" width="%d" height="%d" rx="2" fill="%s" style="animation-delay:%dms"/>' % (cls_e, bx, by, bw, bh_val, col_e, k * 140))

        elif i == 1:
            # Stage 02: Animated 3-Layer Neural Inference Mesh (3 -> 4 -> 2)
            l_in = [(gx0 + 26, gy0 + 14), (gx0 + 26, gy0 + 33), (gx0 + 26, gy0 + 52)]
            l_hid = [(gx0 + gw * 0.5, gy0 + 8), (gx0 + gw * 0.5, gy0 + 25), (gx0 + gw * 0.5, gy0 + 42), (gx0 + gw * 0.5, gy0 + 58)]
            l_out = [(gx0 + gw - 26, gy0 + 22), (gx0 + gw - 26, gy0 + 44)]
            for x1, y1 in l_in:
                for x2, y2 in l_hid:
                    b.append('<line class="syn" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1"/>' % (x1, y1, x2, y2, t['accent']))
            for x1, y1 in l_hid:
                for x2, y2 in l_out:
                    b.append('<line class="syn" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1"/>' % (x1, y1, x2, y2, t['accent']))
            for x1, y1 in l_in:
                b.append('<circle class="nn-in" cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (x1, y1, t['ink']))
            for x1, y1 in l_hid:
                b.append('<circle class="nn-mid" cx="%.1f" cy="%.1f" r="4.2" fill="%s"/>' % (x1, y1, t['accent']))
            for x1, y1 in l_out:
                b.append('<circle class="nn-out" cx="%.1f" cy="%.1f" r="4.5" fill="%s"/>' % (x1, y1, t['emerald']))

        elif i == 2:
            # Stage 03: Concentric Rotating Precision Runtime Core
            cx, cy = gx0 + gw * 0.5, gy0 + gh * 0.5
            b.append('<circle class="rot-cw" cx="%.1f" cy="%.1f" r="26" fill="none" stroke="%s" stroke-width="1.4" stroke-dasharray="14 8 4 8"/>' % (cx, cy, t['line']))
            b.append('<circle class="rot-ccw" cx="%.1f" cy="%.1f" r="18" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="22 10"/>' % (cx, cy, t['accent']))
            b.append('<circle class="core-pulse" cx="%.1f" cy="%.1f" r="7" fill="%s"/>' % (cx, cy, t['accent']))
            b.append('<circle cx="%.1f" cy="%.1f" r="3" fill="%s"/>' % (cx, cy, t['ink']))
            b.append(mono_text(gx0 + 2, cy + 3, 'LOCAL', 9.5, t['muted'], extra=' style="letter-spacing:0.6px"'))
            b.append(mono_text(gx0 + gw - 2, cy + 3, 'TYPED', 9.5, t['muted'], 'end', extra=' style="letter-spacing:0.6px"'))

        else:
            # Stage 04: Live Telemetry Oscilloscope Waveform & 200 OK Beacon
            pts = []
            for k in range(25):
                px_w = gx0 + (gw * k / 24.0)
                val = math.sin(k * 0.72) * 14 + math.cos(k * 1.45) * 6
                py_w = gy0 + gh * 0.5 - val
                pts.append('%.1f %.1f' % (px_w, py_w))
            d_wave = 'M' + ' L'.join(pts)
            b.append('<line x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" stroke="%s" stroke-dasharray="2 4"/>' % (gx0, gx0 + gw, gy0 + gh * 0.5, gy0 + gh * 0.5, t['line']))
            b.append('<path d="%s" fill="none" stroke="%s" stroke-width="1.2" stroke-opacity="0.32"/>' % (d_wave, t['line']))
            b.append('<path class="wave-flow" d="%s" fill="none" stroke="%s" stroke-width="2" stroke-linecap="round"/>' % (d_wave, t['emerald']))
            b.append(mono_text(gx0 + gw - 2, gy0 + 10, '200 OK', 9.5, t['emerald'], 'end', cls='sla-ok', extra=' style="letter-spacing:0.6px"'))

        # Typography block inside node
        b.append(text(nx + 20, ny + 132, title, 16.5, t['ink'], 600, extra=' letter-spacing="-0.2"'))
        b.append(text(nx + 20, ny + 153, sub, 12.5, t['muted'], 400))
        b.append(mono_text(nx + 20, ny + 180, tag, 10, t['accent'], extra=' style="letter-spacing:0.6px;opacity:0.9"'))

    # Bottom Engineering Principles Strip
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

    label = '01 Systems Architecture and Execution Pipeline: Data Ingest, Applied AI Modeling, Local-First Software Core, Delivery and Automation.'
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
