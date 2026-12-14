"""Dual-theme architectural glass aquarium with two articulated swimming fish.

Pure SVG + CSS @keyframes (universal support inside GitHub <img> tags). Standard library only.
"""
import math
from common import W, font_css, svg


def _kelp_blade(x_base, y_base, h, lean, w_base, col, cls, delay_s, dur_s):
    """Smooth organic ribbon kelp anchored strictly at bottom center for natural current sway."""
    x1 = x_base + lean * 0.45
    y1 = y_base - h * 0.38
    x2 = x_base - lean * 0.35
    y2 = y_base - h * 0.72
    xt = x_base + lean * 0.25
    yt = y_base - h
    d = (
        'M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f '
        'C%.1f %.1f %.1f %.1f %.1f %.1f Z'
        % (
            x_base - w_base * 0.5, y_base,
            x1 - w_base * 0.45, y1,
            x2 - w_base * 0.30, y2,
            xt, yt,
            x2 + w_base * 0.30, y2,
            x1 + w_base * 0.45, y1,
            x_base + w_base * 0.5, y_base,
        )
    )
    return (
        '<path d="%s" fill="%s" class="%s" style="animation-delay:%.2fs;animation-duration:%.2fs"/>'
        % (d, col, cls, delay_s, dur_s)
    )


def _fish_svg(
    grad_body,
    grad_fin,
    eye_outer,
    eye_pupil,
    stripe_col,
    scale,
    tail_cls,
    pec_cls,
    dorsal_cls,
    kind='koi',
):
    """Articulated hydrodynamic fish facing right (+X), centered near (0,0) for clean scaleX turnaround."""
    # Fish local coords: nose at +38, tail peduncle at -22, tail tip at -46
    # All fin pivots use explicit SVG transform-origin at attachment joints!
    if kind == 'koi':
        body_path = 'M38 0 C32 -12 12 -16 -6 -12 C-17 -9 -23 -4 -26 -3 L-26 3 C-23 4 -17 9 -6 12 C12 16 32 12 38 0 Z'
        belly_sheen = 'M31 2 C22 10 6 12 -8 8 C-16 6 -21 3 -23 2 C-16 5 -4 8 10 7 C20 6 27 4 31 2 Z'
        dorsal_path = 'M10 -12 C2 -25 -12 -24 -18 -11 C-12 -10 -2 -11 10 -12 Z'
        tail_path = 'M-24 -2 C-34 -13 -45 -18 -50 -14 C-44 -7 -42 -3 -40 0 C-42 3 -44 7 -50 14 C-45 18 -34 13 -24 2 Z'
        pec_path = 'M8 5 C2 16 -8 18 -14 14 C-7 10 -1 7 8 5 Z'
        markings = (
            '<path d="M18 -9 C10 -11 4 -6 6 1 C8 6 15 6 20 1 C24 -3 23 -8 18 -9 Z" fill="%s" fill-opacity="0.34"/>'
            '<path d="M-4 -10 C-10 -9 -14 -4 -12 2 C-9 5 -3 3 -1 -2 C0 -6 -1 -9 -4 -10 Z" fill="%s" fill-opacity="0.26"/>'
            % (stripe_col, stripe_col)
        )
    else:
        # Sleek streamlined tetra/angel companion
        body_path = 'M32 0 C26 -11 8 -14 -8 -10 C-17 -7 -22 -3 -25 -2.5 L-25 2.5 C-22 3 -17 7 -8 10 C8 14 26 11 32 0 Z'
        belly_sheen = 'M25 2 C17 9 3 10 -9 7 C-15 5 -19 3 -22 2 C-14 5 -3 7 8 6 C17 5 22 3 25 2 Z'
        dorsal_path = 'M7 -10 C0 -21 -11 -20 -16 -9 C-10 -8 -2 -9 7 -10 Z'
        tail_path = 'M-23 -2 C-32 -12 -42 -15 -46 -11 C-41 -5 -39 -2 -37 0 C-39 2 -41 5 -46 11 C-42 15 -32 12 -23 2 Z'
        pec_path = 'M6 4 C0 14 -9 15 -14 12 C-8 8 -1 6 6 4 Z'
        markings = (
            '<path d="M22 -2 L-16 -2 C-17 -1 -17 1 -16 2 L22 2 C25 1 25 -1 22 -2 Z" fill="%s" fill-opacity="0.38"/>'
            % stripe_col
        )

    return (
        '<g transform="scale(%.2f)">'
        # Articulated dorsal & caudal fins behind body
        '<path d="%s" fill="url(#%s)" class="%s" style="transform-origin:-2px -10px"/>'
        '<path d="%s" fill="url(#%s)" class="%s" style="transform-origin:-23px 0px"/>'
        # Hydrodynamic body + subtle sheen + pattern markings
        '<path d="%s" fill="url(#%s)"/>'
        '%s'
        '<path d="%s" fill="#FFFFFF" fill-opacity="0.22"/>'
        # Subtle gill curve
        '<path d="M18 -6 C15 -2 15 3 18 6" fill="none" stroke="%s" stroke-opacity="0.32" stroke-width="1.1" stroke-linecap="round"/>'
        # Pectoral fin
        '<path d="%s" fill="url(#%s)" class="%s" style="transform-origin:7px 5px"/>'
        # Expressive eye + catchlight
        '<circle cx="25.5" cy="-2.2" r="2.9" fill="%s"/>'
        '<circle cx="26.1" cy="-2.2" r="1.6" fill="%s"/>'
        '<circle cx="26.7" cy="-2.9" r="0.7" fill="#FFFFFF"/>'
        '</g>'
        % (
            scale,
            dorsal_path, grad_fin, dorsal_cls,
            tail_path, grad_fin, tail_cls,
            body_path, grad_body,
            markings,
            belly_sheen,
            eye_pupil,
            pec_path, grad_fin, pec_cls,
            eye_outer,
            eye_pupil,
        )
    )


def aquarium(t, mode):
    """Build seamless theme-matched executive glass aquarium with two biomorphic fish."""
    H = 296
    tx, ty, tw, th = 1, 10, W - 2, H - 16  # 1198 x 280 glass pane

    if mode == 'dark':
        water_top = '#0E1826'
        water_mid = '#0A121D'
        water_bot = '#070C14'
        glass_stroke = '#30363D'
        glass_hi = '#58A6FF'
        ray_col = '#79C0FF'
        wave_col1 = '#58A6FF'
        wave_col2 = '#3FB950'
        sand_back = '#121923'
        sand_front = '#18212E'
        rock_col = '#222D3C'
        rock_hi = '#303E52'
        kelp_a = '#1F6F54'
        kelp_b = '#2EA043'
        kelp_c = '#1F6FEB'
        # Fish 1: Platinum-Sapphire Emperor Koi
        f1_body = ('#F0F6FC', '#79C0FF', '#1F6FEB')
        f1_fin = ('#A5D6FF', '#58A6FF')
        f1_stripe = '#0969DA'
        # Fish 2: Luminous Emerald-Amber Companion
        f2_body = ('#7EE787', '#3FB950', '#196127')
        f2_fin = ('#F2B35B', '#3FB950')
        f2_stripe = '#F2B35B'
        bubble_stroke = '#A5D6FF'
        mote_col = '#79C0FF'
    else:
        water_top = '#F0F6FD'
        water_mid = '#E3EEF9'
        water_bot = '#D6E5F5'
        glass_stroke = '#D0D7DE'
        glass_hi = '#0969DA'
        ray_col = '#FFFFFF'
        wave_col1 = '#0969DA'
        wave_col2 = '#1A7F37'
        sand_back = '#DCE5F0'
        sand_front = '#CFD9E6'
        rock_col = '#B8C5D6'
        rock_hi = '#E5ECF4'
        kelp_a = '#1A7F37'
        kelp_b = '#2DA44E'
        kelp_c = '#0969DA'
        # Fish 1: Royal Cobalt-Sapphire Koi
        f1_body = ('#54AEFF', '#0969DA', '#0550AE')
        f1_fin = ('#80CCFF', '#0969DA')
        f1_stripe = '#FFFFFF'
        # Fish 2: Deep Emerald-Amber Companion
        f2_body = ('#4AC26B', '#1A7F37', '#116329')
        f2_fin = ('#D4A72C', '#1A7F37')
        f2_stripe = '#FFF8C5'
        bubble_stroke = '#0969DA'
        mote_col = '#0969DA'

    defs = (
        '<clipPath id="aqClip"><rect x="%d" y="%d" width="%d" height="%d" rx="12"/></clipPath>'
        '<linearGradient id="waterG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s"/><stop offset="0.55" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>'
        '<linearGradient id="rayG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0"/><stop offset="0.18" stop-color="%s" stop-opacity="0.16"/><stop offset="0.72" stop-color="%s" stop-opacity="0.05"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<linearGradient id="glassEdge" x1="0" x2="1" y1="0" y2="1">'
        '<stop offset="0" stop-color="#FFFFFF" stop-opacity="%s"/><stop offset="0.35" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="1" stop-color="%s" stop-opacity="0.08"/>'
        '</linearGradient>'
        '<linearGradient id="kelpG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.88"/><stop offset="1" stop-color="%s" stop-opacity="0.45"/>'
        '</linearGradient>'
        '<linearGradient id="f1B" x1="1" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s"/><stop offset="0.52" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>'
        '<linearGradient id="f1F" x1="1" x2="0" y1="0" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.88"/><stop offset="1" stop-color="%s" stop-opacity="0.25"/>'
        '</linearGradient>'
        '<linearGradient id="f2B" x1="1" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s"/><stop offset="0.52" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>'
        '<linearGradient id="f2F" x1="1" x2="0" y1="0" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.88"/><stop offset="1" stop-color="%s" stop-opacity="0.28"/>'
        '</linearGradient>'
        % (
            tx, ty, tw, th,
            water_top, water_mid, water_bot,
            ray_col, ray_col, ray_col, ray_col,
            '0.05' if mode == 'dark' else '0.32', glass_hi,
            kelp_b, kelp_a,
            f1_body[0], f1_body[1], f1_body[2],
            f1_fin[0], f1_fin[1],
            f2_body[0], f2_body[1], f2_body[2],
            f2_fin[0], f2_fin[1],
        )
    )

    # Repeating seamless sinusoidal surface wave (wavelength = 240px across 1680px so -240px loops invisibly)
    def wave_path(y0, amp, wl=240, total=1680):
        pts = ['M0 %.1f' % y0]
        x = 0
        while x < total:
            pts.append('Q%.1f %.1f %.1f %.1f' % (x + wl * 0.25, y0 - amp, x + wl * 0.5, y0))
            pts.append('Q%.1f %.1f %.1f %.1f' % (x + wl * 0.75, y0 + amp, x + wl, y0))
            x += wl
        pts.append('L%d %d L0 %d Z' % (total, ty + th + 20, ty + th + 20))
        return ' '.join(pts)

    css = (
        font_css((500,), mono=True)
        # Water surface seamless horizontal drift
        + '.wv1{animation:wv1 7.5s linear infinite}@keyframes wv1{0%{transform:translateX(0)}100%{transform:translateX(-240px)}}'
        + '.wv2{animation:wv2 11s linear infinite}@keyframes wv2{0%{transform:translateX(-240px)}100%{transform:translateX(0)}}'
        # Caustic light rays breathing gently
        + '.ray{animation:ray 7s ease-in-out infinite}@keyframes ray{0%,100%{opacity:.45;transform:skewX(-12deg) translateX(0)}50%{opacity:.95;transform:skewX(-8deg) translateX(16px)}}'
        # Swaying underwater kelp blades anchored strictly at bottom center
        + '.kelp{transform-box:fill-box;transform-origin:bottom center;animation:kelp 5.5s ease-in-out infinite}'
        '@keyframes kelp{0%,100%{transform:rotate(-4.5deg)}50%{transform:rotate(5.5deg)}}'
        # Articulated fin propulsion
        + '.tail1{animation:tail1 .82s ease-in-out infinite}@keyframes tail1{0%,100%{transform:scaleX(1) skewY(-4deg)}50%{transform:scaleX(.72) skewY(5deg)}}'
        + '.tail2{animation:tail2 .66s ease-in-out infinite}@keyframes tail2{0%,100%{transform:scaleX(1) skewY(4deg)}50%{transform:scaleX(.70) skewY(-5deg)}}'
        + '.pec1{animation:pec1 1.1s ease-in-out infinite}@keyframes pec1{0%,100%{transform:rotate(0deg)}50%{transform:rotate(14deg)}}'
        + '.dor1{animation:dor1 1.6s ease-in-out infinite}@keyframes dor1{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.84)}}'
        # Fish 1: 16s graceful full-tank patrol with organic depth modulation, pitch tilt & 3D scaleX U-turns!
        + '.f1x{animation:f1x 16s cubic-bezier(.42,0,.58,1) infinite}'
        '@keyframes f1x{0%,4%{transform:translateX(175px)}46%,52%{transform:translateX(1015px)}96%,100%{transform:translateX(175px)}}'
        + '.f1y{animation:f1y 16s ease-in-out infinite}'
        '@keyframes f1y{'
        '0%{transform:translateY(138px) rotate(2deg)}'
        '16%{transform:translateY(108px) rotate(-6deg)}'
        '32%{transform:translateY(148px) rotate(5deg)}'
        '48%{transform:translateY(126px) rotate(0deg)}'
        '66%{transform:translateY(178px) rotate(-5deg)}'
        '84%{transform:translateY(124px) rotate(6deg)}'
        '100%{transform:translateY(138px) rotate(2deg)}'
        '}'
        + '.f1flip{animation:f1fl 16s ease-in-out infinite}'
        '@keyframes f1fl{'
        '0%,46.5%{transform:scaleX(1)}'
        '48.2%{transform:scaleX(0.52)}'
        '49.0%{transform:scaleX(-0.52)}'
        '51%,96.5%{transform:scaleX(-1)}'
        '98.2%{transform:scaleX(-0.52)}'
        '99.0%{transform:scaleX(0.52)}'
        '100%{transform:scaleX(1)}'
        '}'
        # Fish 2: 12.5s independent counter-current orbit (starts right -> left, weaves around Fish 1!)
        + '.f2x{animation:f2x 12.5s cubic-bezier(.42,0,.58,1) infinite}'
        '@keyframes f2x{0%,4%{transform:translateX(975px)}46%,52%{transform:translateX(210px)}96%,100%{transform:translateX(975px)}}'
        + '.f2y{animation:f2y 12.5s ease-in-out infinite}'
        '@keyframes f2y{'
        '0%{transform:translateY(188px) rotate(2deg)}'
        '18%{transform:translateY(212px) rotate(-5deg)}'
        '36%{transform:translateY(156px) rotate(6deg)}'
        '49%{transform:translateY(172px) rotate(0deg)}'
        '68%{transform:translateY(118px) rotate(-6deg)}'
        '86%{transform:translateY(168px) rotate(5deg)}'
        '100%{transform:translateY(188px) rotate(2deg)}'
        '}'
        + '.f2flip{animation:f2fl 12.5s ease-in-out infinite}'
        '@keyframes f2fl{'
        '0%,46.5%{transform:scaleX(-1)}'
        '48.2%{transform:scaleX(-0.52)}'
        '49.0%{transform:scaleX(0.52)}'
        '51%,96.5%{transform:scaleX(1)}'
        '98.2%{transform:scaleX(0.52)}'
        '99.0%{transform:scaleX(-0.52)}'
        '100%{transform:scaleX(-1)}'
        '}'
        # Rising wobble bubbles expanding softly to the surface
        + '.bub{animation:bub 4.6s ease-in infinite}'
        '@keyframes bub{'
        '0%{transform:translate(0,0) scale(.65);opacity:0}'
        '12%{opacity:.75}'
        '45%{transform:translate(-5px,-80px) scale(.9)}'
        '75%{transform:translate(4px,-155px) scale(1.05);opacity:.6}'
        '95%{transform:translate(-2px,-210px) scale(1.15);opacity:.18}'
        '100%{transform:translate(0,-225px) scale(1.2);opacity:0}'
        '}'
        # Gentle suspended water light motes
        + '.mote{animation:mote 9s ease-in-out infinite}'
        '@keyframes mote{0%,100%{transform:translate(0,0);opacity:.15}50%{transform:translate(18px,-12px);opacity:.48}}'
    )

    b = []
    # Main glass water enclosure
    b.append('<g clip-path="url(#aqClip)">')
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#waterG)"/>' % (tx, ty, tw, th))

    # Volumetric caustic light shafts descending seamlessly from surface
    for rx, rw, r_del, r_dur in ((160, 72, 0.0, 7.0), (410, 96, -2.2, 8.4), (720, 64, -4.1, 6.6), (960, 84, -1.3, 7.8)):
        b.append(
            '<polygon class="ray" points="%d,%d %d,%d %d,%d %d,%d" fill="url(#rayG)" style="animation-delay:%.1fs;animation-duration:%.1fs"/>'
            % (rx, ty + 2, rx + rw, ty + 2, rx + rw + 68, ty + th, rx + 42, ty + th, r_del, r_dur)
        )

    # Back water surface wave + translucent meniscus
    b.append('<path class="wv2" d="%s" fill="%s" fill-opacity="0.06"/>' % (wave_path(ty + 28, 4.0), wave_col2))
    b.append('<path class="wv1" d="%s" fill="%s" fill-opacity="0.07"/>' % (wave_path(ty + 30, 5.2), wave_col1))
    # Crisp glistening surface line
    wave_line = wave_path(ty + 29, 4.5).split(' L1680')[0]
    b.append('<path class="wv1" d="%s" fill="none" stroke="%s" stroke-opacity="0.35" stroke-width="1.4"/>' % (wave_line, wave_col1))

    # Back kelp blades (depth layer behind rocks & fish)
    back_kelp = [
        (82, 268, 128, 14, 15, kelp_a, -0.4, 6.2),
        (106, 270, 156, -12, 17, kelp_b, -1.9, 5.4),
        (134, 272, 108, 16, 13, kelp_c, -3.1, 6.8),
        (1068, 272, 142, -16, 16, kelp_a, -1.2, 5.9),
        (1096, 268, 172, 12, 18, kelp_b, -2.8, 6.4),
        (1124, 270, 118, -10, 14, kelp_c, -0.7, 5.1),
        (615, 278, 86, 10, 12, kelp_a, -2.1, 6.5),
    ]
    for kx, ky, kh, kl, kw, kc, kdel, kdur in back_kelp:
        b.append(_kelp_blade(kx, ky, kh, kl, kw, kc + '44' if len(kc) == 7 else kc, 'kelp', kdel, kdur))

    # Back seabed contour ridge
    b.append(
        '<path d="M0 264 Q240 242 520 258 T1040 250 Q1140 246 1200 258 L1200 300 L0 300 Z" fill="%s"/>'
        % sand_back
    )

    # Architectural submerged rock monoliths + pebbles
    b.append('<polygon points="78,274 114,242 152,256 168,278" fill="%s" stroke="%s" stroke-width="0.9"/>' % (rock_col, glass_stroke))
    b.append('<polygon points="114,242 132,254 152,256 114,242" fill="%s" fill-opacity="0.4"/>' % rock_hi)
    b.append('<polygon points="1032,276 1074,236 1118,252 1138,278" fill="%s" stroke="%s" stroke-width="0.9"/>' % (rock_col, glass_stroke))
    b.append('<ellipse cx="622" cy="274" rx="22" ry="9" fill="%s" stroke="%s" stroke-width="0.8"/>' % (rock_col, glass_stroke))

    # Suspended bioluminescent light motes
    for mx, my, mr, mdel in ((260, 105, 1.5, 0.0), (480, 145, 1.8, -2.5), (690, 92, 1.4, -5.1), (860, 158, 1.6, -1.8), (370, 212, 1.4, -3.7), (920, 104, 1.5, -6.2)):
        b.append('<circle class="mote" cx="%d" cy="%d" r="%.1f" fill="%s" style="animation-delay:%.1fs"/>' % (mx, my, mr, mote_col, mdel))

    # FISH 2 (companion, slightly behind Fish 1 in depth)
    f2_markup = _fish_svg(
        'f2B', 'f2F', t['surface'], '#0D1117', f2_stripe,
        scale=1.02, tail_cls='tail2', pec_cls='pec1', dorsal_cls='dor1', kind='tetra',
    )
    b.append('<g class="f2x"><g class="f2y"><g class="f2flip">%s</g></g></g>' % f2_markup)

    # FISH 1 (Lead Platinum-Sapphire Emperor Koi)
    f1_markup = _fish_svg(
        'f1B', 'f1F', '#FFFFFF', '#0D1117', f1_stripe,
        scale=1.32, tail_cls='tail1', pec_cls='pec1', dorsal_cls='dor1', kind='koi',
    )
    b.append('<g class="f1x"><g class="f1y"><g class="f1flip">%s</g></g></g>' % f1_markup)

    # Foreground seabed terrain + river stones + foreground kelp accents
    b.append(
        '<path d="M0 274 Q190 258 430 274 T900 268 Q1080 264 1200 276 L1200 300 L0 300 Z" fill="%s"/>'
        % sand_front
    )
    for px_s, py_s, rx_s, ry_s in ((205, 276, 11, 4.5), (228, 279, 7, 3.2), (595, 279, 14, 5), (645, 281, 8, 3.5), (960, 276, 12, 4.5), (988, 280, 7, 3)):
        b.append('<ellipse cx="%d" cy="%d" rx="%.1f" ry="%.1f" fill="%s" stroke="%s" stroke-width="0.8"/>' % (px_s, py_s, rx_s, ry_s, rock_col, glass_stroke))

    # Foreground kelp accent tips (gradient shaded for seamless aquatic depth)
    b.append(_kelp_blade(64, 282, 92, 12, 12, 'url(#kelpG)', 'kelp', -1.5, 5.2))
    b.append(_kelp_blade(1148, 282, 102, -14, 12, 'url(#kelpG)', 'kelp', -2.6, 5.8))

    # Rising aerator bubble streams (left cluster, center-right cluster)
    bubbles = [
        (124, 258, 2.2, 0.0, 4.4), (129, 260, 3.2, -1.5, 4.8), (120, 262, 1.8, -3.0, 4.1),
        (134, 258, 2.6, -2.2, 5.0), (126, 260, 3.8, -0.8, 5.3),
        (632, 268, 2.0, -0.5, 4.6), (636, 270, 3.0, -2.4, 5.1), (628, 269, 1.6, -3.6, 4.2),
        (1082, 256, 2.4, -1.1, 4.5), (1088, 258, 3.5, -2.9, 5.2), (1078, 260, 1.9, -4.0, 4.3),
    ]
    for bx, by, br, bdel, bdur in bubbles:
        b.append(
            '<circle class="bub" cx="%d" cy="%d" r="%.1f" fill="%s" fill-opacity="0.14" '
            'stroke="%s" stroke-opacity="0.72" stroke-width="1" style="animation-delay:%.1fs;animation-duration:%.1fs"/>'
            % (bx, by, br, bubble_stroke, bubble_stroke, bdel, bdur)
        )

    # Architectural glass sheen (soft smooth diagonal glaze, no sharp corner triangle)
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#glassEdge)"/>' % (tx, ty, tw, th))
    b.append('</g>')

    # Rimless architectural glass tank outline
    b.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="12" fill="none" stroke="%s" stroke-width="1.2"/>'
             % (tx + 0.5, ty + 0.5, tw - 1, th - 1, glass_stroke))

    return svg(H, 'Executive glass aquarium with two gracefully swimming fish.', ''.join(b), css, defs, gap=0)
