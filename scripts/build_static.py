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
from aquarium import aquarium  # noqa: E402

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
    fs = 6.05
    line_h = 5.36
    cw = fs * 0.6002
    px = W - (132 * cw) - 24
    py = 42
    portrait_rows, portrait_css, pw, ph = render_portrait(ROOT, t, mode, px, py, fs=fs, line_h=line_h)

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

    sw = width(STATUS, 13.5, 500) + 46
    b.append('<g class="rise" style="animation-delay:60ms">')
    b.append('<rect x="0.5" y="38" width="%.0f" height="32" rx="16" fill="%s" stroke="%s"/>' % (sw, t['surface'], t['line']))
    b.append('<circle cx="20" cy="54" r="4" fill="%s" class="beacon"/>' % t['emerald'])
    b.append('<circle cx="20" cy="54" r="4" fill="%s"/>' % t['emerald'])
    b.append(text(34, 58.8, STATUS, 13.5, t['ink2'], 500))
    b.append('</g>')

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


# ---- MINECRAFT VOXEL GEOMETRY HELPERS --------------------------------------

def _voxel(cx, cy, s, c_top, c_left, c_right, stroke, h=None, cls='', extra=''):
    """Crisp 2:1 isometric Minecraft block centered horizontally at (cx, cy_top_center)."""
    dx = s
    dy = s * 0.5
    vh = s * 1.05 if h is None else h
    top_pts = '%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f' % (
        cx, cy - dy, cx + dx, cy, cx, cy + dy, cx - dx, cy
    )
    left_pts = '%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f' % (
        cx - dx, cy, cx, cy + dy, cx, cy + dy + vh, cx - dx, cy + vh
    )
    right_pts = '%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f' % (
        cx, cy + dy, cx + dx, cy, cx + dx, cy + vh, cx, cy + dy + vh
    )
    g_attr = (' class="%s"' % cls if cls else '') + extra
    return (
        '<g%s>'
        '<polygon points="%s" fill="%s" stroke="%s" stroke-width="0.9" stroke-linejoin="round"/>'
        '<polygon points="%s" fill="%s" stroke="%s" stroke-width="0.9" stroke-linejoin="round"/>'
        '<polygon points="%s" fill="%s" stroke="%s" stroke-width="0.9" stroke-linejoin="round"/>'
        '</g>'
        % (g_attr, top_pts, c_top, stroke, left_pts, c_left, stroke, right_pts, c_right, stroke)
    )


def pipeline(t, mode):
    """Single unified Minecraft x GitHub architectural animation (9s continuous cycle)."""
    H = 334
    # Theme-calibrated voxel face palettes (top, left, right, edge)
    if mode == 'dark':
        stone = ('#26303D', '#181F28', '#1D2530', '#354152')
        obsidian = ('#1E2631', '#11161D', '#161C24', '#2C3747')
        sapphire = ('#79C0FF', '#1F6FEB', '#388BFD', '#A5D6FF')
        emerald = ('#56D364', '#238636', '#2EA043', '#7EE787')
        redstone = '#FF7B72'
        rail_col = '#8B949E'
        floor_line = '#21262D'
        floor_fill = '#131820'
    else:
        stone = ('#FFFFFF', '#DCE3EB', '#EAEFF5', '#C7D1DC')
        obsidian = ('#EAEEF2', '#CBD4DF', '#DBE1E8', '#B8C3D0')
        sapphire = ('#54AEFF', '#0550AE', '#0969DA', '#80CCFF')
        emerald = ('#4AC26B', '#116329', '#1A7F37', '#6FDD8B')
        redstone = '#CF222E'
        rail_col = '#656D76'
        floor_line = '#E5EBF1'
        floor_fill = '#F6F8FA'

    defs = (
        '<clipPath id="sc"><rect x="0" y="56" width="%d" height="252"/></clipPath>'
        '<linearGradient id="beaconBeam" x1="0" x2="0" y1="1" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.48"/>'
        '<stop offset="0.55" stop-color="%s" stop-opacity="0.18"/>'
        '<stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<linearGradient id="rsTrail" x1="0" x2="1" y1="0" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0"/>'
        '<stop offset="1" stop-color="%s" stop-opacity="0.95"/>'
        '</linearGradient>'
        % (W, emerald[0], sapphire[0], sapphire[0], sapphire[0], sapphire[0])
    )

    css = (
        font_css((400, 500, 600), mono=True)
        + '.live-dot{transform-box:fill-box;transform-origin:center;animation:ld 2.4s ease-out infinite}'
        '@keyframes ld{0%{transform:scale(.9);opacity:.85}75%,100%{transform:scale(2.4);opacity:0}}'
        # Drifting minimalist Minecraft voxel clouds
        + '.mc-c1{animation:mcC1 28s linear infinite}@keyframes mcC1{0%{transform:translateX(-40px)}100%{transform:translateX(1240px)}}'
        + '.mc-c2{animation:mcC2 38s linear -16s infinite}@keyframes mcC2{0%{transform:translateX(-80px)}100%{transform:translateX(1260px)}}'
        # Piston extractor & data ore pulse (0% - 22%)
        + '.piston-arm{animation:pis 9s ease-in-out infinite}@keyframes pis{0%,5%{transform:translateX(0)}11%{transform:translateX(14px)}19%,100%{transform:translateX(0)}}'
        + '.ore-glow{animation:og 9s ease-in-out infinite}@keyframes og{0%,22%{opacity:.45}10%{opacity:1}30%,100%{opacity:.45}}'
        # Minecart glides smoothly carrying sapphire data block across rails (x=190 -> x=465)
        + '.cart{animation:cart 9s cubic-bezier(.42,0,.58,1) infinite}'
        '@keyframes cart{0%,12%{transform:translateX(0);opacity:0}16%{opacity:1}42%{transform:translateX(272px);opacity:1}46%,100%{transform:translateX(272px);opacity:0}}'
        + '.cart-blk{animation:cblk 9s cubic-bezier(.42,0,.58,1) infinite}'
        '@keyframes cblk{0%,14%{opacity:0;transform:translateY(0)}17%{opacity:1;transform:translateY(0)}40%{opacity:1;transform:translateY(0)}45%,100%{opacity:0;transform:translateY(-20px)}}'
        # Redstone torch & powered rail boosters along track
        + '.rt1{animation:rt1 9s ease-in-out infinite}@keyframes rt1{0%,18%{opacity:.25}24%,32%{opacity:1}38%,100%{opacity:.25}}'
        + '.rt2{animation:rt2 9s ease-in-out infinite}@keyframes rt2{0%,29%{opacity:.25}35%,43%{opacity:1}49%,100%{opacity:.25}}'
        # 3x3 Crafting grid illumination (AI Models) (40% - 62%)
        + '.cg0{animation:cg0 9s ease-in-out infinite}@keyframes cg0{0%,38%{opacity:.16}44%,56%{opacity:1}65%,100%{opacity:.16}}'
        + '.cg1{animation:cg1 9s ease-in-out infinite}@keyframes cg1{0%,42%{opacity:.16}48%,58%{opacity:1}65%,100%{opacity:.16}}'
        + '.cg2{animation:cg2 9s ease-in-out infinite}@keyframes cg2{0%,46%{opacity:.16}52%,62%{opacity:1}68%,100%{opacity:.16}}'
        # Crafted Sapphire Software Cube rising out of crafting table & riding redstone line to tower (50% - 72%)
        + '.craft-out{animation:cout 9s cubic-bezier(.22,1,.36,1) infinite}'
        '@keyframes cout{0%,47%{transform:translate(0,12px);opacity:0}54%{transform:translate(0,-6px);opacity:1}60%{transform:translate(0,-6px);opacity:1}74%{transform:translate(268px,-6px);opacity:1}78%,100%{transform:translate(268px,-6px);opacity:0}}'
        # Redstone repeater pulse on wire to tower
        + '.rs-wire{stroke-dasharray:10 8;animation:rsw 1.6s linear infinite}@keyframes rsw{to{stroke-dashoffset:-36}}'
        + '.rep1{animation:rep1 9s ease-in-out infinite}@keyframes rep1{0%,57%{opacity:.28}62%,72%{opacity:1}78%,100%{opacity:.28}}'
        + '.rep2{animation:rep2 9s ease-in-out infinite}@keyframes rep2{0%,63%{opacity:.28}68%,78%{opacity:1}84%,100%{opacity:.28}}'
        # Block-by-block tower drop + Beacon beam ignition (68% - 96%)
        + '.tw1{animation:tw1 9s cubic-bezier(.22,1,.36,1) infinite}@keyframes tw1{0%,66%{transform:translateY(-28px);opacity:0}72%,92%{transform:translateY(0);opacity:1}98%,100%{transform:translateY(0);opacity:.22}}'
        + '.tw2{animation:tw2 9s cubic-bezier(.22,1,.36,1) infinite}@keyframes tw2{0%,70%{transform:translateY(-32px);opacity:0}76%,92%{transform:translateY(0);opacity:1}98%,100%{transform:translateY(0);opacity:.22}}'
        + '.tw3{animation:tw3 9s cubic-bezier(.22,1,.36,1) infinite}@keyframes tw3{0%,74%{transform:translateY(-36px);opacity:0}80%,92%{transform:translateY(0);opacity:1}98%,100%{transform:translateY(0);opacity:.22}}'
        + '.b-beam{transform-box:fill-box;transform-origin:bottom center;animation:bb 9s ease-in-out infinite}@keyframes bb{0%,78%{transform:scaleY(0);opacity:0}83%,93%{transform:scaleY(1);opacity:1}98%,100%{transform:scaleY(0);opacity:0}}'
        + '.b-core{animation:bc 9s ease-in-out infinite}@keyframes bc{0%,76%{opacity:.35}82%,94%{opacity:1}99%,100%{opacity:.35}}'
    )

    b = [section_header(t, '01', 'Engineering Architecture', 'BLOCK BY BLOCK')]
    b.append('<circle cx="%d" cy="29" r="3.5" fill="%s" class="live-dot"/>' % (W - 144, t['emerald']))
    b.append('<circle cx="%d" cy="29" r="3.5" fill="%s"/>' % (W - 144, t['emerald']))

    b.append('<g clip-path="url(#sc)">')

    # 1. Serene drifting minimalist Minecraft pixel clouds in upper sky (subtle atmosphere)
    for cls_c, cy_c in (('mc-c1', 74), ('mc-c2', 94)):
        b.append('<g class="%s" fill="%s" fill-opacity="0.09">' % (cls_c, t['ink2']))
        b.append('<rect x="0" y="%d" width="54" height="10" rx="1"/>' % cy_c)
        b.append('<rect x="12" y="%d" width="28" height="8" rx="1"/>' % (cy_c - 7))
        b.append('<rect x="82" y="%d" width="38" height="8" rx="1"/>' % (cy_c + 4))
        b.append('</g>')

    # 2. Architectural Minecraft Voxel Ground Platform (seamless chunk plane at y = 244)
    gy = 244
    b.append('<polygon points="24,%d %d,%d %d,%d 8,%d" fill="%s" stroke="%s" stroke-width="0.9"/>'
             % (gy - 16, W - 8, gy - 16, W - 24, gy + 24, gy + 24, floor_fill, t['line']))
    for gx_line in range(60, W - 30, 48):
        b.append('<line x1="%d" x2="%d" y1="%d" y2="%d" stroke="%s" stroke-width="0.8"/>'
                 % (gx_line, gx_line - 14, gy - 16, gy + 24, floor_line))
    b.append('<line x1="16" x2="%d" y1="%d" y2="%d" stroke="%s" stroke-width="0.8"/>' % (W - 16, gy + 4, gy + 4, floor_line))

    # 3. ZONE 1 (Left x=70..190): DATA ORE CLUSTER & EXTRACTOR PISTON
    b.append(_voxel(96, 198, 22, *obsidian))
    b.append(_voxel(136, 202, 22, *stone))
    b.append(_voxel(116, 172, 22, *sapphire, cls='ore-glow'))
    b.append(_voxel(76, 210, 18, *stone))
    b.append('<g class="piston-arm">')
    b.append('<rect x="148" y="204" width="22" height="5" fill="%s"/>' % t['muted'])
    b.append('<rect x="168" y="198" width="5" height="17" rx="1" fill="%s"/>' % t['ink2'])
    b.append('</g>')

    # 4. ZONE 1 -> 2: MINECRAFT RAIL TRACK + POWERED REDSTONE TORCHES + MOVING VOXEL MINECART
    rx0, rx1, ry = 186, 488, 240
    for tx in range(rx0, rx1, 18):
        b.append('<line x1="%d" x2="%d" y1="%d" y2="%d" stroke="%s" stroke-width="2" stroke-opacity="0.45"/>' % (tx, tx - 5, ry - 4, ry + 6, rail_col))
    b.append('<line x1="%d" x2="%d" y1="%d" y2="%d" stroke="%s" stroke-width="1.6"/>' % (rx0 - 4, rx1 - 4, ry - 2, ry - 2, rail_col))
    b.append('<line x1="%d" x2="%d" y1="%d" y2="%d" stroke="%s" stroke-width="1.6"/>' % (rx0, rx1, ry + 3, ry + 3, rail_col))
    for torch_x, rcls in ((266, 'rt1'), (386, 'rt2')):
        b.append('<rect x="%d" y="%d" width="3" height="11" fill="%s"/>' % (torch_x, ry - 15, t['muted']))
        b.append('<rect class="%s" x="%d" y="%d" width="7" height="7" rx="1.5" fill="%s"/>' % (rcls, torch_x - 2, ry - 20, redstone))

    b.append('<g class="cart">')
    b.append('<g class="cart-blk">%s</g>' % _voxel(202, 206, 11, *sapphire))
    b.append('<polygon points="184,212 220,212 216,230 188,230" fill="%s" stroke="%s" stroke-width="1.2"/>' % (obsidian[0], t['ink2']))
    b.append('<line x1="186" x2="218" y1="218" y2="218" stroke="%s" stroke-width="0.9"/>' % t['line'])
    b.append('<circle cx="192" cy="234" r="4.5" fill="%s" stroke="%s" stroke-width="1.2"/>' % (t['surface'], t['ink2']))
    b.append('<circle cx="212" cy="234" r="4.5" fill="%s" stroke="%s" stroke-width="1.2"/>' % (t['surface'], t['ink2']))
    b.append('</g>')

    # 5. ZONE 2 (Center): ISOMETRIC 3x3 MINECRAFT CRAFTING MATRIX (AI MODELS)
    cx_grid, cy_grid = 580, 224
    s_tile = 17
    for gx_i in range(-1, 2):
        for gy_i in range(-1, 2):
            sx = cx_grid + (gx_i - gy_i) * s_tile
            sy = cy_grid + (gx_i + gy_i) * (s_tile * 0.5)
            ring = abs(gx_i) + abs(gy_i)
            c_cls = 'cg%d' % (2 - min(ring, 2))
            b.append('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s" stroke="%s" stroke-width="0.9"/>'
                     % (sx, sy - 8.5, sx + 17, sy, sx, sy + 8.5, sx - 17, sy, stone[0], t['line']))
            b.append('<polygon class="%s" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s"/>'
                     % (c_cls, sx, sy - 6.5, sx + 13, sy, sx, sy + 6.5, sx - 13, sy, sapphire[0]))

    b.append('<g class="craft-out">%s</g>' % _voxel(580, 172, 16, *sapphire))

    # 6. ZONE 2 -> 3: REDSTONE WIRE & REPEATERS
    wx0, wx1, wy = 648, 868, 240
    b.append('<line x1="%d" x2="%d" y1="%d" y2="%d" stroke="%s" stroke-width="2" stroke-opacity="0.35"/>' % (wx0, wx1, wy, wy, redstone))
    b.append('<line class="rs-wire" x1="%d" x2="%d" y1="%d" y2="%d" stroke="%s" stroke-width="2.2"/>' % (wx0, wx1, wy, wy, redstone))
    for rx_rep, rep_cls in ((712, 'rep1'), (798, 'rep2')):
        b.append('<rect x="%d" y="%d" width="32" height="10" rx="2" fill="%s" stroke="%s" stroke-width="1"/>' % (rx_rep, wy - 5, obsidian[0], t['line']))
        b.append('<rect class="%s" x="%d" y="%d" width="5" height="9" rx="1" fill="%s"/>' % (rep_cls, rx_rep + 5, wy - 12, redstone))
        b.append('<rect class="%s" x="%d" y="%d" width="5" height="9" rx="1" fill="%s"/>' % (rep_cls, rx_rep + 22, wy - 12, redstone))

    # 7. ZONE 4 (Right): VOXEL SYSTEM ARCHITECTURE TOWER + MINECRAFT BEACON
    tx = 995
    b.append('<rect class="b-beam" x="%d" y="56" width="22" height="116" fill="url(#beaconBeam)"/>' % (tx - 11))
    b.append('<rect class="b-beam" x="%d" y="56" width="6" height="116" fill="url(#beaconBeam)"/>' % (tx - 3))

    for bx_off in (-32, 0, 32):
        b.append(_voxel(tx + bx_off, 224, 18, *obsidian))
    b.append(_voxel(tx - 16, 214, 18, *stone))
    b.append(_voxel(tx + 16, 214, 18, *stone))

    b.append(_voxel(tx, 198, 20, *stone, cls='tw1'))
    b.append(_voxel(tx, 176, 18, *sapphire, cls='tw2'))
    b.append('<g class="tw3">%s</g>' % _voxel(tx, 156, 15, *emerald, cls='b-core'))

    b.append(_voxel(1062, 220, 16, *stone))
    b.append(_voxel(1062, 204, 16, *sapphire, cls='tw2'))

    b.append('</g>')

    # 8. Strictly minimal executive milestone labels along the voxel chunk axis
    labels = [
        (116, 'DATA'),
        (338, 'PIPELINE'),
        (580, 'AI MODELS'),
        (755, 'SOFTWARE'),
        (995, 'AUTOMATION & CLOUD'),
    ]
    b.append('<line x1="0" x2="%d" y1="280" y2="280" stroke="%s"/>' % (W, t['hairline']))
    for lx, ltxt in labels:
        b.append('<circle cx="%d" cy="280" r="2.5" fill="%s"/>' % (lx, t['accent']))
        b.append(mono_text(lx, 304, ltxt, 11, t['ink2'], 'middle', extra=' style="letter-spacing:1.1px"'))
    b.append('<line x1="0" x2="%d" y1="%d" y2="%d" stroke="%s"/>' % (W, H - 1, H - 1, t['line']))

    label = '01 Engineering Architecture: Minecraft voxel animation illustrating Data, Pipeline, AI Models, Software, Automation and Cloud.'
    return svg(H, label, ''.join(b), css, defs, gap=0)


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
        write(os.path.join(OUT, 'aquarium-%s.svg' % mode), aquarium(t, mode))
        for key, label, icon, primary in BUTTONS:
            write(os.path.join(OUT, 'btn-%s-%s.svg' % (key, mode)), button(t, label, icon, primary))
    print('assets written to', OUT)


if __name__ == '__main__':
    main()
