"""Dual-theme architectural glass aquarium biome tied to Gokul V's engineering profile.

Features rimless beveled glass enclosure, precision LED canopy, optical depth ticks,
volumetric caustics + sand floor light shimmer, faceted mineral reef, submerged local-first
monolith node, multi-species swaying flora, aerator bubble streams, and two anatomically
detailed articulated fish with non-flipping HUD tracking tags. Standard library only.
"""
from common import W, font_css, mono_text, svg


def _kelp_blade(x_base, y_base, h, lean, w_base, col, vein_col, cls, delay_s, dur_s):
    """Organic ribbon kelp with subtle central botanical vein anchored at bottom center."""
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
    vein = 'M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f' % (
        x_base, y_base - 2, x1, y1, x2, y2, xt, yt + 6
    )
    return (
        '<g class="%s" style="animation-delay:%.2fs;animation-duration:%.2fs">'
        '<path d="%s" fill="%s"/>'
        '<path d="%s" fill="none" stroke="%s" stroke-opacity="0.24" stroke-width="0.8"/>'
        '</g>'
        % (cls, delay_s, dur_s, d, col, vein, vein_col)
    )


def _coral_fan(cx, cy, col, cls, delay_s):
    """Minimalist geometric reef coral / sea-fan cluster."""
    branches = [
        'M0 0 C-4 -14 -12 -24 -18 -34',
        'M-7 -15 C-14 -18 -18 -23 -22 -26',
        'M0 0 C2 -16 6 -28 8 -40',
        'M4 -20 C11 -24 15 -29 19 -33',
        'M0 0 C8 -12 16 -20 22 -28',
    ]
    paths = ''.join(
        '<path d="%s" fill="none" stroke="%s" stroke-width="2" stroke-linecap="round"/>' % (b, col)
        for b in branches
    )
    tips = ''.join(
        '<circle cx="%.1f" cy="%.1f" r="2.2" fill="%s"/>' % (tx, ty, col)
        for tx, ty in ((-18, -34), (-22, -26), (8, -40), (19, -33), (22, -28))
    )
    return (
        '<g transform="translate(%.1f %.1f)">'
        '<g class="%s" style="animation-delay:%.2fs;opacity:0.65">%s%s</g>'
        '</g>'
        % (cx, cy, cls, delay_s, paths, tips)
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
    """Articulated multi-fin fish facing right (+X) with fin rays, scale arcs & detailed eye."""
    if kind == 'koi':
        body_path = 'M40 0 C33 -13 13 -17 -7 -13 C-18 -10 -24 -4.5 -27 -3 L-27 3 C-24 4.5 -18 10 -7 13 C13 17 33 13 40 0 Z'
        belly_sheen = 'M33 2 C23 11 6 13 -9 9 C-17 6.5 -22 3.5 -24 2 C-16 5.5 -4 8.5 11 7.5 C21 6.5 29 4.5 33 2 Z'
        dorsal_path = 'M11 -13 C2 -27 -13 -26 -20 -11 C-12 -10 -2 -11 11 -13 Z'
        dorsal_rays = (
            'M4 -13 L-1 -21 M-2 -12 L-7 -21 M-8 -12 L-13 -19 M-14 -11 L-17 -16'
        )
        ventral_path = 'M-4 11 C-9 18 -16 18 -19 10 Z'
        tail_path = 'M-25 -2.2 C-35 -14 -47 -19 -53 -15 C-46 -7.5 -44 -3 -41 0 C-44 3 -46 7.5 -53 15 C-47 19 -35 14 -25 2.2 Z'
        tail_rays = (
            'M-26 -1 L-48 -12 M-27 0 L-44 -5 M-27 0 L-44 5 M-26 1 L-48 12'
        )
        pec_path = 'M9 5 C3 17 -8 19 -15 15 C-8 10 -1 7 9 5 Z'
        # Graceful koi barbels + organic scale crescents
        details = (
            '<path d="M19 -9.5 C11 -11.5 4 -6.5 6 1 C8 6.5 15.5 6.5 21 1.5 C25 -3 24 -8.5 19 -9.5 Z" fill="%s" fill-opacity="0.34"/>'
            '<path d="M-4 -10.5 C-11 -9.5 -15 -4 -12.5 2 C-9.5 5.5 -3 3.5 -1 -2 C0 -6.5 -1 -9.5 -4 -10.5 Z" fill="%s" fill-opacity="0.26"/>'
            '<path d="M8 -5 A4 4 0 0 1 8 3 M2 -6 A4.5 4.5 0 0 1 2 4 M-4 -5 A4 4 0 0 1 -4 3" fill="none" stroke="#FFFFFF" stroke-opacity="0.18" stroke-width="0.9" stroke-linecap="round"/>'
            '<path d="M38 2 C41 6 39 9 36 10 M37 3 C38 7 35 10 32 10.5" fill="none" stroke="%s" stroke-opacity="0.65" stroke-width="0.9" stroke-linecap="round"/>'
            % (stripe_col, stripe_col, eye_outer)
        )
    else:
        body_path = 'M33 0 C27 -11.5 9 -14.5 -8 -10.5 C-18 -7.5 -23 -3.5 -26 -2.5 L-26 2.5 C-23 3.5 -18 7.5 -8 10.5 C9 14.5 27 11.5 33 0 Z'
        belly_sheen = 'M26 2 C18 9.5 3 10.5 -10 7 C-16 5 -20 3 -23 2 C-15 5 -3 7.5 9 6.5 C18 5.5 23 3.5 26 2 Z'
        dorsal_path = 'M8 -10.5 C0 -22 -12 -21 -17 -9.5 C-10 -8.5 -2 -9.5 8 -10.5 Z'
        dorsal_rays = 'M2 -10 L-2 -17 M-4 -10 L-8 -17 M-10 -9 L-13 -14'
        ventral_path = 'M-5 9 C-9 15 -14 15 -17 8.5 Z'
        tail_path = 'M-24 -2 C-33 -12.5 -43 -16 -48 -11.5 C-42 -5 -40 -2 -38 0 C-40 2 -42 5 -48 11.5 C-43 16 -33 12.5 -24 2 Z'
        tail_rays = 'M-25 -1 L-44 -9 M-26 0 L-41 -3 M-26 0 L-41 3 M-25 1 L-44 9'
        pec_path = 'M6.5 4.2 C0 14.5 -9 15.5 -15 12 C-8 8 -1 6 6.5 4.2 Z'
        details = (
            '<path d="M23 -2.2 L-17 -2.2 C-18 -1 -18 1 -17 2.2 L23 2.2 C26 1 26 -1 23 -2.2 Z" fill="%s" fill-opacity="0.40"/>'
            '<path d="M6 -4 A3.5 3.5 0 0 1 6 2.5 M0 -4 A3.5 3.5 0 0 1 0 2.5" fill="none" stroke="#FFFFFF" stroke-opacity="0.16" stroke-width="0.8" stroke-linecap="round"/>'
            % stripe_col
        )

    return (
        '<g transform="scale(%.2f)">'
        # Articulated ventral, dorsal & caudal fins with delicate ray spines
        '<path d="%s" fill="url(#%s)" fill-opacity="0.72"/>'
        '<g class="%s" style="transform-origin:-2px -10px">'
        '<path d="%s" fill="url(#%s)"/>'
        '<path d="%s" fill="none" stroke="#FFFFFF" stroke-opacity="0.25" stroke-width="0.7" stroke-linecap="round"/>'
        '</g>'
        '<g class="%s" style="transform-origin:-24px 0px">'
        '<path d="%s" fill="url(#%s)"/>'
        '<path d="%s" fill="none" stroke="#FFFFFF" stroke-opacity="0.26" stroke-width="0.75" stroke-linecap="round"/>'
        '</g>'
        # Hydrodynamic body + scale/stripe details + sheen
        '<path d="%s" fill="url(#%s)"/>'
        '%s'
        '<path d="%s" fill="#FFFFFF" fill-opacity="0.24"/>'
        # Gill curve & lateral highlight
        '<path d="M19 -6.5 C15.5 -2 15.5 3 19 6.5" fill="none" stroke="%s" stroke-opacity="0.35" stroke-width="1.15" stroke-linecap="round"/>'
        '<path d="M15 -6 C12 -2 12 2.5 15 5.5" fill="none" stroke="#FFFFFF" stroke-opacity="0.22" stroke-width="0.8" stroke-linecap="round"/>'
        # Pectoral fin
        '<path d="%s" fill="url(#%s)" class="%s" style="transform-origin:7px 5px"/>'
        # Multi-ring expressive eye + specular catchlight
        '<circle cx="26.5" cy="-2.2" r="3.2" fill="%s"/>'
        '<circle cx="27.0" cy="-2.2" r="1.8" fill="%s"/>'
        '<circle cx="27.7" cy="-3.0" r="0.75" fill="#FFFFFF"/>'
        '</g>'
        % (
            scale,
            ventral_path, grad_fin,
            dorsal_cls, dorsal_path, grad_fin, dorsal_rays,
            tail_cls, tail_path, grad_fin, tail_rays,
            body_path, grad_body,
            details,
            belly_sheen,
            eye_pupil,
            pec_path, grad_fin, pec_cls,
            eye_outer,
            eye_pupil,
        )
    )


def aquarium(t, mode):
    """Build profile-linked architectural glass aquarium with two detailed fish."""
    H = 316
    tx, ty, tw, th = 1, 14, W - 2, H - 24  # 1198 x 292 precision tank body

    if mode == 'dark':
        water_top = '#0F1B2B'
        water_mid = '#0A131E'
        water_bot = '#060B12'
        glass_stroke = '#30363D'
        canopy_bg = '#1B232E'
        canopy_led = '#79C0FF'
        ray_col = '#79C0FF'
        wave_col1 = '#58A6FF'
        wave_col2 = '#3FB950'
        sand_back = '#101721'
        sand_front = '#17202C'
        rock_col = '#222D3D'
        rock_hi = '#38485E'
        crystal_top = '#79C0FF'
        crystal_side = '#1F6FEB'
        kelp_a = '#196127'
        kelp_b = '#2EA043'
        kelp_c = '#1F6FEB'
        coral_col = '#58A6FF'
        f1_body = ('#F0F6FC', '#79C0FF', '#1F6FEB')
        f1_fin = ('#A5D6FF', '#58A6FF')
        f1_stripe = '#0969DA'
        f2_body = ('#7EE787', '#3FB950', '#196127')
        f2_fin = ('#F2B35B', '#3FB950')
        f2_stripe = '#F2B35B'
        bubble_stroke = '#A5D6FF'
        mote_col = '#79C0FF'
        hud_pill = '#0D1117'
    else:
        water_top = '#EFF6FD'
        water_mid = '#E1EDF9'
        water_bot = '#D3E3F4'
        glass_stroke = '#C8D1DC'
        canopy_bg = '#EAEEF2'
        canopy_led = '#0969DA'
        ray_col = '#FFFFFF'
        wave_col1 = '#0969DA'
        wave_col2 = '#1A7F37'
        sand_back = '#DAE3EE'
        sand_front = '#CCD7E4'
        rock_col = '#B4C2D4'
        rock_hi = '#E8EFF7'
        crystal_top = '#54AEFF'
        crystal_side = '#0969DA'
        kelp_a = '#1A7F37'
        kelp_b = '#2DA44E'
        kelp_c = '#0969DA'
        coral_col = '#0969DA'
        f1_body = ('#54AEFF', '#0969DA', '#0550AE')
        f1_fin = ('#80CCFF', '#0969DA')
        f1_stripe = '#FFFFFF'
        f2_body = ('#4AC26B', '#1A7F37', '#116329')
        f2_fin = ('#D4A72C', '#1A7F37')
        f2_stripe = '#FFF8C5'
        bubble_stroke = '#0969DA'
        mote_col = '#0969DA'
        hud_pill = '#FFFFFF'

    defs = (
        '<clipPath id="aqClip"><rect x="%d" y="%d" width="%d" height="%d" rx="10"/></clipPath>'
        '<linearGradient id="waterG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s"/><stop offset="0.55" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>'
        '<linearGradient id="canopyGlow" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.28"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<linearGradient id="rayG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0"/><stop offset="0.16" stop-color="%s" stop-opacity="0.17"/><stop offset="0.72" stop-color="%s" stop-opacity="0.05"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<linearGradient id="glassEdge" x1="0" x2="1" y1="0" y2="1">'
        '<stop offset="0" stop-color="#FFFFFF" stop-opacity="%s"/><stop offset="0.35" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="1" stop-color="%s" stop-opacity="0.07"/>'
        '</linearGradient>'
        '<linearGradient id="kelpG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.90"/><stop offset="1" stop-color="%s" stop-opacity="0.45"/>'
        '</linearGradient>'
        '<linearGradient id="f1B" x1="1" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s"/><stop offset="0.52" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>'
        '<linearGradient id="f1F" x1="1" x2="0" y1="0" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.90"/><stop offset="1" stop-color="%s" stop-opacity="0.26"/>'
        '</linearGradient>'
        '<linearGradient id="f2B" x1="1" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s"/><stop offset="0.52" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>'
        '<linearGradient id="f2F" x1="1" x2="0" y1="0" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.90"/><stop offset="1" stop-color="%s" stop-opacity="0.28"/>'
        '</linearGradient>'
        % (
            tx, ty, tw, th,
            water_top, water_mid, water_bot,
            canopy_led, canopy_led,
            ray_col, ray_col, ray_col, ray_col,
            '0.05' if mode == 'dark' else '0.32', canopy_led,
            kelp_b, kelp_a,
            f1_body[0], f1_body[1], f1_body[2],
            f1_fin[0], f1_fin[1],
            f2_body[0], f2_body[1], f2_body[2],
            f2_fin[0], f2_fin[1],
        )
    )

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
        font_css((400, 500, 600), mono=True)
        + '.wv1{animation:wv1 7.5s linear infinite}@keyframes wv1{0%{transform:translateX(0)}100%{transform:translateX(-240px)}}'
        + '.wv2{animation:wv2 11s linear infinite}@keyframes wv2{0%{transform:translateX(-240px)}100%{transform:translateX(0)}}'
        + '.ray{animation:ray 7s ease-in-out infinite}@keyframes ray{0%,100%{opacity:.42;transform:skewX(-12deg) translateX(0)}50%{opacity:.95;transform:skewX(-8deg) translateX(16px)}}'
        + '.caustic{animation:caus 6s ease-in-out infinite}@keyframes caus{0%,100%{opacity:.10;transform:scaleX(.92)}50%{opacity:.28;transform:scaleX(1.12)}}'
        + '.kelp{transform-box:fill-box;transform-origin:bottom center;animation:kelp 5.5s ease-in-out infinite}'
        '@keyframes kelp{0%,100%{transform:rotate(-4.5deg)}50%{transform:rotate(5.5deg)}}'
        + '.led-p{transform-box:fill-box;transform-origin:center;animation:ledp 2.8s ease-out infinite}@keyframes ledp{0%{transform:scale(.9);opacity:.85}75%,100%{transform:scale(2.4);opacity:0}}'
        + '.crys{animation:crys 4.5s ease-in-out infinite}@keyframes crys{0%,100%{opacity:.78}50%{opacity:1}}'
        # Articulated fin propulsion
        + '.tail1{animation:tail1 .80s ease-in-out infinite}@keyframes tail1{0%,100%{transform:scaleX(1) skewY(-4deg)}50%{transform:scaleX(.72) skewY(5deg)}}'
        + '.tail2{animation:tail2 .64s ease-in-out infinite}@keyframes tail2{0%,100%{transform:scaleX(1) skewY(4deg)}50%{transform:scaleX(.70) skewY(-5deg)}}'
        + '.pec1{animation:pec1 1.05s ease-in-out infinite}@keyframes pec1{0%,100%{transform:rotate(0deg)}50%{transform:rotate(14deg)}}'
        + '.dor1{animation:dor1 1.5s ease-in-out infinite}@keyframes dor1{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.84)}}'
        # Fish 1: 16s graceful patrol + non-flipping HUD tag + wake bubbles
        + '.f1x{animation:f1x 16s cubic-bezier(.42,0,.58,1) infinite}'
        '@keyframes f1x{0%,4%{transform:translateX(185px)}46%,52%{transform:translateX(1010px)}96%,100%{transform:translateX(185px)}}'
        + '.f1y{animation:f1y 16s ease-in-out infinite}'
        '@keyframes f1y{'
        '0%{transform:translateY(144px)}'
        '16%{transform:translateY(112px)}'
        '32%{transform:translateY(156px)}'
        '48%{transform:translateY(134px)}'
        '66%{transform:translateY(186px)}'
        '84%{transform:translateY(128px)}'
        '100%{transform:translateY(144px)}'
        '}'
        + '.f1rot{animation:f1r 16s ease-in-out infinite}'
        '@keyframes f1r{0%{transform:rotate(2deg)}16%{transform:rotate(-6deg)}32%{transform:rotate(5deg)}48%{transform:rotate(0deg)}66%{transform:rotate(-5deg)}84%{transform:rotate(6deg)}100%{transform:rotate(2deg)}}'
        + '.f1flip{animation:f1fl 16s ease-in-out infinite}'
        '@keyframes f1fl{0%,46.5%{transform:scaleX(1)}48.2%{transform:scaleX(0.52)}49.0%{transform:scaleX(-0.52)}51%,96.5%{transform:scaleX(-1)}98.2%{transform:scaleX(-0.52)}99.0%{transform:scaleX(0.52)}100%{transform:scaleX(1)}}'
        # Fish 2: 12.5s counter-current patrol
        + '.f2x{animation:f2x 12.5s cubic-bezier(.42,0,.58,1) infinite}'
        '@keyframes f2x{0%,4%{transform:translateX(970px)}46%,52%{transform:translateX(215px)}96%,100%{transform:translateX(970px)}}'
        + '.f2y{animation:f2y 12.5s ease-in-out infinite}'
        '@keyframes f2y{'
        '0%{transform:translateY(196px)}'
        '18%{transform:translateY(218px)}'
        '36%{transform:translateY(162px)}'
        '49%{transform:translateY(178px)}'
        '68%{transform:translateY(124px)}'
        '86%{transform:translateY(172px)}'
        '100%{transform:translateY(196px)}'
        '}'
        + '.f2rot{animation:f2r 12.5s ease-in-out infinite}'
        '@keyframes f2r{0%{transform:rotate(2deg)}18%{transform:rotate(-5deg)}36%{transform:rotate(6deg)}49%{transform:rotate(0deg)}68%{transform:rotate(-6deg)}86%{transform:rotate(5deg)}100%{transform:rotate(2deg)}}'
        + '.f2flip{animation:f2fl 12.5s ease-in-out infinite}'
        '@keyframes f2fl{0%,46.5%{transform:scaleX(-1)}48.2%{transform:scaleX(-0.52)}49.0%{transform:scaleX(0.52)}51%,96.5%{transform:scaleX(1)}98.2%{transform:scaleX(0.52)}99.0%{transform:scaleX(-0.52)}100%{transform:scaleX(-1)}}'
        # Rising aerator bubbles + fish wake bubbles
        + '.bub{animation:bub 4.6s ease-in infinite}'
        '@keyframes bub{0%{transform:translate(0,0) scale(.65);opacity:0}12%{opacity:.78}45%{transform:translate(-5px,-82px) scale(.9)}75%{transform:translate(4px,-158px) scale(1.05);opacity:.6}95%{transform:translate(-2px,-214px) scale(1.15);opacity:.18}100%{transform:translate(0,-230px) scale(1.2);opacity:0}}'
        + '.wbub{animation:wb 2.8s ease-out infinite}@keyframes wb{0%{transform:translate(0,0) scale(.7);opacity:.65}100%{transform:translate(-14px,-34px) scale(1.15);opacity:0}}'
        + '.mote{animation:mote 9s ease-in-out infinite}@keyframes mote{0%,100%{transform:translate(0,0);opacity:.16}50%{transform:translate(18px,-12px);opacity:.48}}'
    )

    b = []

    # Top sleek architectural LED aquarium light bar
    b.append('<rect x="180" y="6" width="%d" height="8" rx="3" fill="%s" stroke="%s" stroke-width="0.9"/>' % (W - 360, canopy_bg, glass_stroke))
    b.append('<rect x="200" y="11" width="%d" height="2" rx="1" fill="%s" fill-opacity="0.85"/>' % (W - 400, canopy_led))

    b.append('<g clip-path="url(#aqClip)">')
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#waterG)"/>' % (tx, ty, tw, th))
    # Subtle LED overhead wash into upper water column
    b.append('<rect x="180" y="%d" width="%d" height="62" fill="url(#canopyGlow)"/>' % (ty, W - 360))

    # Volumetric caustic light rays
    for rx, rw, r_del, r_dur in ((165, 76, 0.0, 7.0), (415, 98, -2.2, 8.4), (725, 66, -4.1, 6.6), (965, 86, -1.3, 7.8)):
        b.append(
            '<polygon class="ray" points="%d,%d %d,%d %d,%d %d,%d" fill="url(#rayG)" style="animation-delay:%.1fs;animation-duration:%.1fs"/>'
            % (rx, ty + 2, rx + rw, ty + 2, rx + rw + 68, ty + th, rx + 42, ty + th, r_del, r_dur)
        )

    # Dual sinusoidal surface waves
    b.append('<path class="wv2" d="%s" fill="%s" fill-opacity="0.06"/>' % (wave_path(ty + 34, 4.0), wave_col2))
    b.append('<path class="wv1" d="%s" fill="%s" fill-opacity="0.07"/>' % (wave_path(ty + 36, 5.2), wave_col1))
    wave_line = wave_path(ty + 35, 4.5).split(' L1680')[0]
    b.append('<path class="wv1" d="%s" fill="none" stroke="%s" stroke-opacity="0.38" stroke-width="1.4"/>' % (wave_line, wave_col1))

    # Back reef coral & multi-species flora
    b.append(_coral_fan(186, 272, coral_col, 'kelp', -0.9))
    b.append(_coral_fan(1018, 274, kelp_b, 'kelp', -2.3))

    back_kelp = [
        (82, 282, 134, 14, 15, kelp_a, -0.4, 6.2),
        (106, 284, 162, -12, 17, kelp_b, -1.9, 5.4),
        (136, 286, 114, 16, 13, kelp_c, -3.1, 6.8),
        (1066, 286, 148, -16, 16, kelp_a, -1.2, 5.9),
        (1096, 282, 178, 12, 18, kelp_b, -2.8, 6.4),
        (1124, 284, 124, -10, 14, kelp_c, -0.7, 5.1),
        (595, 290, 90, 10, 12, kelp_a, -2.1, 6.5),
    ]
    for kx, ky, kh, kl, kw, kc, kdel, kdur in back_kelp:
        b.append(_kelp_blade(kx, ky, kh, kl, kw, kc + '44', t['ink'], 'kelp', kdel, kdur))

    # Back seabed contour ridge
    b.append('<path d="M0 276 Q240 254 520 270 T1040 262 Q1140 258 1200 270 L1200 314 L0 314 Z" fill="%s"/>' % sand_back)

    # Left reef: faceted basalt + glowing Sapphire Data Crystal Cluster (Applied AI & Data)
    b.append('<polygon points="74,286 112,250 152,268 172,290" fill="%s" stroke="%s" stroke-width="0.9"/>' % (rock_col, glass_stroke))
    b.append('<polygon points="112,250 132,264 152,268" fill="%s" fill-opacity="0.45"/>' % rock_hi)
    # Glowing crystal shards
    b.append('<g class="crys">')
    b.append('<polygon points="148,274 155,244 162,274" fill="%s" stroke="%s" stroke-width="0.7"/>' % (crystal_top, glass_stroke))
    b.append('<polygon points="155,244 162,274 156,274" fill="%s" fill-opacity="0.75"/>' % crystal_side)
    b.append('<polygon points="160,276 169,254 173,276" fill="%s" stroke="%s" stroke-width="0.7"/>' % (crystal_top, glass_stroke))
    b.append('</g>')

    # Center seabed: Submerged Local-First Hardware/Software Monolith Node with live emerald LED
    b.append('<polygon points="566,288 574,264 622,264 630,288" fill="%s" stroke="%s" stroke-width="0.9"/>' % (rock_col, glass_stroke))
    b.append('<rect x="580" y="269" width="36" height="8" rx="2" fill="%s" stroke="%s" stroke-width="0.7"/>' % (sand_back, glass_stroke))
    b.append('<circle class="led-p" cx="588" cy="273" r="2.2" fill="%s"/>' % t['emerald'])
    b.append('<circle cx="588" cy="273" r="2.2" fill="%s"/>' % t['emerald'])
    b.append('<line x1="595" x2="610" y1="273" y2="273" stroke="%s" stroke-opacity="0.55" stroke-width="1.2" stroke-linecap="round"/>' % canopy_led)

    # Right reef: faceted slate rock monolith
    b.append('<polygon points="1032,288 1074,246 1118,264 1138,290" fill="%s" stroke="%s" stroke-width="0.9"/>' % (rock_col, glass_stroke))
    b.append('<polygon points="1074,246 1094,262 1118,264" fill="%s" fill-opacity="0.45"/>' % rock_hi)

    # Caustic light shimmer across seabed sand
    for cx_c, cy_c, rx_c, cdel in ((270, 288, 52, 0.0), (505, 290, 64, -1.8), (810, 286, 58, -3.4), (990, 290, 44, -4.9)):
        b.append('<ellipse class="caustic" cx="%d" cy="%d" rx="%d" ry="4" fill="%s" style="animation-delay:%.1fs"/>' % (cx_c, cy_c, rx_c, ray_col, cdel))

    # Suspended bioluminescent water motes
    for mx, my, mr, mdel in ((265, 112, 1.5, 0.0), (485, 152, 1.8, -2.5), (695, 100, 1.4, -5.1), (865, 165, 1.6, -1.8), (375, 222, 1.4, -3.7), (925, 114, 1.5, -6.2)):
        b.append('<circle class="mote" cx="%d" cy="%d" r="%.1f" fill="%s" style="animation-delay:%.1fs"/>' % (mx, my, mr, mote_col, mdel))

    # FISH 2 (Emerald-Gold Companion — SYS.OPS) with non-flipping readable HUD micro-tag
    f2_markup = _fish_svg(
        'f2B', 'f2F', t['surface'], '#0D1117', f2_stripe,
        scale=1.04, tail_cls='tail2', pec_cls='pec1', dorsal_cls='dor1', kind='tetra',
    )
    b.append('<g class="f2x"><g class="f2y">')
    b.append('<g class="f2rot"><g class="f2flip">%s</g></g>' % f2_markup)
    b.append('<circle class="wbub" cx="0" cy="-6" r="1.7" fill="none" stroke="%s" stroke-opacity="0.6" stroke-width="0.8"/>' % bubble_stroke)
    b.append('<g transform="translate(0 -26)" style="opacity:0.62">')
    b.append('<line x1="0" x2="0" y1="2" y2="8" stroke="%s" stroke-width="0.7" stroke-opacity="0.5"/>' % t['emerald'])
    b.append(mono_text(4, 3, 'SYS.OPS', 8.2, t['ink2'], extra=' style="letter-spacing:0.6px"'))
    b.append('</g></g></g>')

    # FISH 1 (Platinum-Sapphire Emperor Koi — AI.CORE) with non-flipping readable HUD micro-tag
    f1_markup = _fish_svg(
        'f1B', 'f1F', '#FFFFFF', '#0D1117', f1_stripe,
        scale=1.34, tail_cls='tail1', pec_cls='pec1', dorsal_cls='dor1', kind='koi',
    )
    b.append('<g class="f1x"><g class="f1y">')
    b.append('<g class="f1rot"><g class="f1flip">%s</g></g>' % f1_markup)
    b.append('<circle class="wbub" cx="0" cy="-8" r="2.1" fill="none" stroke="%s" stroke-opacity="0.65" stroke-width="0.9" style="animation-delay:-1.2s"/>' % bubble_stroke)
    b.append('<g transform="translate(0 -32)" style="opacity:0.68">')
    b.append('<line x1="0" x2="0" y1="2" y2="9" stroke="%s" stroke-width="0.75" stroke-opacity="0.55"/>' % t['accent'])
    b.append(mono_text(5, 3, 'AI.CORE', 8.5, t['ink'], extra=' style="letter-spacing:0.7px"'))
    b.append('</g></g></g>')

    # Foreground seabed terrain + smooth river pebbles + gradient kelp
    b.append('<path d="M0 286 Q190 270 430 286 T900 280 Q1080 276 1200 288 L1200 314 L0 314 Z" fill="%s"/>' % sand_front)
    for px_s, py_s, rx_s, ry_s in ((205, 290, 11, 4.5), (228, 293, 7, 3.2), (656, 292, 13, 4.5), (682, 295, 7, 3.0), (960, 290, 12, 4.5), (988, 294, 7, 3)):
        b.append('<ellipse cx="%d" cy="%d" rx="%.1f" ry="%.1f" fill="%s" stroke="%s" stroke-width="0.8"/>' % (px_s, py_s, rx_s, ry_s, rock_col, glass_stroke))

    b.append(_kelp_blade(64, 296, 94, 12, 12, 'url(#kelpG)', t['ink'], 'kelp', -1.5, 5.2))
    b.append(_kelp_blade(1148, 296, 104, -14, 12, 'url(#kelpG)', t['ink'], 'kelp', -2.6, 5.8))

    # Aerator bubble streams (left data-crystal reef, center monolith, right slate reef)
    bubbles = [
        (154, 270, 2.2, 0.0, 4.4), (159, 272, 3.2, -1.5, 4.8), (150, 274, 1.8, -3.0, 4.1),
        (164, 270, 2.6, -2.2, 5.0), (156, 272, 3.8, -0.8, 5.3),
        (602, 266, 2.0, -0.5, 4.6), (607, 268, 3.0, -2.4, 5.1), (598, 267, 1.6, -3.6, 4.2),
        (1082, 268, 2.4, -1.1, 4.5), (1088, 270, 3.5, -2.9, 5.2), (1078, 272, 1.9, -4.0, 4.3),
    ]
    for bx, by, br, bdel, bdur in bubbles:
        b.append(
            '<circle class="bub" cx="%d" cy="%d" r="%.1f" fill="%s" fill-opacity="0.14" '
            'stroke="%s" stroke-opacity="0.72" stroke-width="1" style="animation-delay:%.1fs;animation-duration:%.1fs"/>'
            % (bx, by, br, bubble_stroke, bubble_stroke, bdel, bdur)
        )

    # Precision left-wall depth ruler markings + subtle integrated biome HUD inside top glass
    for dy_t in (76, 130, 184, 238):
        b.append('<line x1="8" x2="16" y1="%d" y2="%d" stroke="%s" stroke-opacity="0.35" stroke-width="1"/>' % (dy_t, dy_t, t['muted']))
        b.append('<line x1="8" x2="12" y1="%d" y2="%d" stroke="%s" stroke-opacity="0.22" stroke-width="0.8"/>' % (dy_t + 27, dy_t + 27, t['muted']))

    # Minimal executive biome readout integrated into glass corners (zero clutter)
    b.append('<rect x="18" y="24" width="218" height="22" rx="6" fill="%s" fill-opacity="0.62" stroke="%s" stroke-opacity="0.6" stroke-width="0.8"/>' % (hud_pill, glass_stroke))
    b.append('<circle class="led-p" cx="30" cy="35" r="2.8" fill="%s"/>' % t['emerald'])
    b.append('<circle cx="30" cy="35" r="2.8" fill="%s"/>' % t['emerald'])
    b.append(mono_text(40, 38.5, 'LIVE BIOME · GOKUL V', 9.5, t['ink2'], extra=' style="letter-spacing:0.8px"'))

    b.append('<rect x="%d" y="24" width="206" height="22" rx="6" fill="%s" fill-opacity="0.62" stroke="%s" stroke-opacity="0.6" stroke-width="0.8"/>' % (W - 224, hud_pill, glass_stroke))
    b.append(mono_text(W - 121, 38.5, 'AI · SYSTEMS · AUTOMATION', 9.5, t['accent'], 'middle', extra=' style="letter-spacing:0.75px"'))

    # Smooth diagonal glass sheen
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#glassEdge)"/>' % (tx, ty, tw, th))
    b.append('</g>')

    # Rimless beveled glass tank frame + sleek bottom architectural plinth
    b.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="10" fill="none" stroke="%s" stroke-width="1.2"/>'
             % (tx + 0.5, ty + 0.5, tw - 1, th - 1, glass_stroke))
    b.append('<rect x="28" y="%d" width="%d" height="4" rx="2" fill="%s" stroke="%s" stroke-width="0.8"/>' % (ty + th + 2, W - 56, canopy_bg, glass_stroke))

    return svg(H, 'Executive live biome glass aquarium with AI.CORE and SYS.OPS fish.', ''.join(b), css, defs, gap=0)
