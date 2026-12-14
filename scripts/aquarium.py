"""Dual-theme architectural rimless glass aquarium with two silk-veiled koi fish.

Zero text clutter, zero HUD boxes, zero canopy seam lines. Features a seamless full-width
water lighting field, subtle bathymetric current contours & geometric reef background,
and two anatomically sculpted koi with geometric scale lattice detailing.
"""
import math
from common import W, svg


def _kelp_blade(x_base, y_base, h, lean, w_base, col, vein_col, cls, delay_s, dur_s):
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
        '<path d="%s" fill="none" stroke="%s" stroke-opacity="0.22" stroke-width="0.75"/>'
        '</g>'
        % (cls, delay_s, dur_s, d, col, vein, vein_col)
    )


def _coral_fan(cx, cy, col, cls, delay_s):
    branches = [
        'M0 0 C-4 -14 -12 -24 -18 -34',
        'M-7 -15 C-14 -18 -18 -23 -22 -26',
        'M0 0 C2 -16 6 -28 8 -40',
        'M4 -20 C11 -24 15 -29 19 -33',
        'M0 0 C8 -12 16 -20 22 -28',
    ]
    paths = ''.join(
        '<path d="%s" fill="none" stroke="%s" stroke-width="1.8" stroke-linecap="round"/>' % (b, col)
        for b in branches
    )
    tips = ''.join(
        '<circle cx="%.1f" cy="%.1f" r="2.0" fill="%s"/>' % (tx, ty, col)
        for tx, ty in ((-18, -34), (-22, -26), (8, -40), (19, -33), (22, -28))
    )
    return (
        '<g transform="translate(%.1f %.1f)">'
        '<g class="%s" style="animation-delay:%.2fs;opacity:0.55">%s%s</g>'
        '</g>'
        % (cx, cy, cls, delay_s, paths, tips)
    )


def _koi_svg(
    grad_body,
    grad_fin,
    eye_outer,
    eye_pupil,
    accent_col,
    spine_col,
    scale,
    tail_cls,
    pec_cls,
    dorsal_cls,
    variant='emperor',
):
    """Bespoke sculptural koi with silk-veil fins, geometric scale lattice & spine trace."""
    if variant == 'emperor':
        body_path = (
            'M44 0 C37 -14 15 -18 -6 -13.5 C-18 -10.5 -25 -5 -29 -3.2 '
            'L-29 3.2 C-25 5 -18 10.5 -6 13.5 C15 18 37 14 44 0 Z'
        )
        belly_sheen = (
            'M36 2.5 C25 11.5 7 13.5 -9 9.5 C-18 7 -23 3.5 -26 2.2 '
            'C-17 5.5 -4 8.5 12 7.8 C23 7 31 5 36 2.5 Z'
        )
        dorsal_path = 'M14 -13.5 C4 -29 -13 -27 -22 -11 C-13 -10 -1 -11.5 14 -13.5 Z'
        dorsal_rays = (
            'M7 -13 L2 -22 M1 -12.5 L-4 -22 M-5 -12 L-10 -21 M-11 -11.5 L-15 -19 M-16 -11 L-19 -16'
        )
        ventral_path = 'M-3 11.5 C-9 19 -17 19 -21 10.5 Z'
        # Long flowing silk-veil caudal tail
        tail_path = (
            'M-27 -2.4 C-39 -16 -53 -22 -61 -16 C-54 -8.5 -50 -3.5 -46 0 '
            'C-50 3.5 -54 8.5 -61 16 C-53 22 -39 16 -27 2.4 Z'
        )
        tail_rays = (
            'M-28 -1.5 L-55 -14 M-29 -0.7 L-52 -7 M-29 0 L-46 0 '
            'M-29 0.7 L-52 7 M-28 1.5 L-55 14'
        )
        pec_path = 'M11 5.5 C4 19 -9 21 -17 16.5 C-9 11 -1 7.5 11 5.5 Z'
        pec_rays = 'M8 7 L-10 15 M6 8 L-5 15'
        # Subtle porcelain crest + geometric diamond-lattice dorsal pattern + flowing barbels
        ornament = (
            '<path d="M22 -10 C12 -12 5 -7 7 1 C9 7 17 7 23 1.5 C27 -3 26 -9 22 -10 Z" fill="%s" fill-opacity="0.32"/>'
            '<path d="M-4 -11 C-12 -10 -16 -4.5 -13.5 2 C-10 5.5 -3 3.5 -1 -2 C0 -6.5 -1 -10 -4 -11 Z" fill="%s" fill-opacity="0.24"/>'
            # Precision lateral spine trace & micro-nodes (engineering craft inside the koi)
            '<path d="M20 -0.5 L-20 -0.5" fill="none" stroke="%s" stroke-opacity="0.45" stroke-width="0.9" stroke-dasharray="3 2"/>'
            '<circle cx="12" cy="-0.5" r="1.4" fill="%s" fill-opacity="0.72"/>'
            '<circle cx="-2" cy="-0.5" r="1.4" fill="%s" fill-opacity="0.72"/>'
            '<circle cx="-15" cy="-0.5" r="1.2" fill="%s" fill-opacity="0.65"/>'
            # Fine iridescent scale lattice arcs
            '<path d="M10 -7 A5 5 0 0 1 10 5 M4 -8 A5.5 5.5 0 0 1 4 6 M-2 -7.5 A5 5 0 0 1 -2 5.5 M-8 -6.5 A4.5 4.5 0 0 1 -8 4.5" '
            'fill="none" stroke="#FFFFFF" stroke-opacity="0.20" stroke-width="0.85" stroke-linecap="round"/>'
            # Koi barbels
            '<path d="M42 2.2 C45 6.8 43 10.5 39 11.5 M40.5 3.2 C41.5 7.5 38.5 11 35 11.8" '
            'fill="none" stroke="%s" stroke-opacity="0.70" stroke-width="0.95" stroke-linecap="round"/>'
            % (accent_col, accent_col, spine_col, spine_col, spine_col, spine_col, eye_outer)
        )
    else:
        body_path = (
            'M36 0 C29 -12 10 -15 -7 -11 C-18 -8 -24 -4 -27 -2.6 '
            'L-27 2.6 C-24 4 -18 8 -7 11 C10 15 29 12 36 0 Z'
        )
        belly_sheen = (
            'M29 2 C20 10 4 11 -10 7.5 C-17 5.5 -21 3 -24 2 '
            'C-16 5 -3 7.5 10 6.8 C19 6 25 4 29 2 Z'
        )
        dorsal_path = 'M9 -11 C1 -23 -12 -22 -18 -9.5 C-11 -8.5 -2 -9.5 9 -11 Z'
        dorsal_rays = 'M3 -10.5 L-1 -18 M-3 -10 L-7 -18 M-9 -9.5 L-13 -15'
        ventral_path = 'M-5 9.5 C-9 16 -15 16 -18 9 Z'
        tail_path = (
            'M-25 -2 C-35 -13.5 -46 -17.5 -52 -12.5 C-45 -5.5 -43 -2 -40 0 '
            'C-43 2 -45 5.5 -52 12.5 C-46 17.5 -35 13.5 -25 2 Z'
        )
        tail_rays = 'M-26 -1.2 L-47 -10 M-27 0 L-43 -3.5 M-27 0 L-43 3.5 M-26 1.2 L-47 10'
        pec_path = 'M7.5 4.5 C1 15.5 -9 16.5 -16 13 C-9 8.5 -1 6 7.5 4.5 Z'
        pec_rays = 'M5 6 L-10 12'
        ornament = (
            '<path d="M25 -2.2 L-18 -2.2 C-19 -1 -19 1 -18 2.2 L25 2.2 C28 1 28 -1 25 -2.2 Z" fill="%s" fill-opacity="0.38"/>'
            '<path d="M16 -0.2 L-14 -0.2" fill="none" stroke="%s" stroke-opacity="0.48" stroke-width="0.85" stroke-dasharray="2.5 2"/>'
            '<circle cx="8" cy="-0.2" r="1.2" fill="%s" fill-opacity="0.72"/>'
            '<circle cx="-5" cy="-0.2" r="1.1" fill="%s" fill-opacity="0.68"/>'
            '<path d="M8 -5 A4 4 0 0 1 8 4 M2 -5.5 A4.5 4.5 0 0 1 2 4.5 M-4 -4.5 A4 4 0 0 1 -4 3.5" '
            'fill="none" stroke="#FFFFFF" stroke-opacity="0.18" stroke-width="0.8" stroke-linecap="round"/>'
            % (accent_col, spine_col, spine_col, spine_col)
        )

    return (
        '<g transform="scale(%.2f)">'
        '<path d="%s" fill="url(#%s)" fill-opacity="0.72"/>'
        '<g class="%s" style="transform-origin:-2px -10px">'
        '<path d="%s" fill="url(#%s)"/>'
        '<path d="%s" fill="none" stroke="#FFFFFF" stroke-opacity="0.28" stroke-width="0.75" stroke-linecap="round"/>'
        '</g>'
        '<g class="%s" style="transform-origin:-26px 0px">'
        '<path d="%s" fill="url(#%s)"/>'
        '<path d="%s" fill="none" stroke="#FFFFFF" stroke-opacity="0.28" stroke-width="0.75" stroke-linecap="round"/>'
        '</g>'
        '<path d="%s" fill="url(#%s)"/>'
        '%s'
        '<path d="%s" fill="#FFFFFF" fill-opacity="0.24"/>'
        '<path d="M21 -7 C17 -2 17 3 21 7" fill="none" stroke="%s" stroke-opacity="0.35" stroke-width="1.2" stroke-linecap="round"/>'
        '<path d="M16.5 -6.5 C13 -2 13 2.5 16.5 6" fill="none" stroke="#FFFFFF" stroke-opacity="0.24" stroke-width="0.85" stroke-linecap="round"/>'
        '<g class="%s" style="transform-origin:8px 5px">'
        '<path d="%s" fill="url(#%s)"/>'
        '<path d="%s" fill="none" stroke="#FFFFFF" stroke-opacity="0.22" stroke-width="0.7" stroke-linecap="round"/>'
        '</g>'
        '<circle cx="29.0" cy="-2.4" r="3.4" fill="%s"/>'
        '<circle cx="29.6" cy="-2.4" r="1.9" fill="%s"/>'
        '<circle cx="30.3" cy="-3.2" r="0.8" fill="#FFFFFF"/>'
        '</g>'
        % (
            scale,
            ventral_path, grad_fin,
            dorsal_cls, dorsal_path, grad_fin, dorsal_rays,
            tail_cls, tail_path, grad_fin, tail_rays,
            body_path, grad_body,
            ornament,
            belly_sheen,
            eye_pupil,
            pec_cls, pec_path, grad_fin, pec_rays,
            eye_outer,
            eye_pupil,
        )
    )


def aquarium(t, mode):
    """Build seamless rimless aquarium with deep underwater wave backdrop and bespoke koi."""
    H = 304
    tx, ty, tw, th = 1, 8, W - 2, H - 16  # 1198 x 288 seamless rimless tank

    if mode == 'dark':
        water_top = '#101E30'
        water_mid = '#0A131F'
        water_bot = '#060B12'
        glass_stroke = '#30363D'
        plinth_bg = '#161B22'
        ray_col = '#79C0FF'
        wave_col1 = '#58A6FF'
        wave_col2 = '#3FB950'
        bg_curve_col = '#58A6FF'
        bg_node_col = '#79C0FF'
        bg_ridge_col = '#111A27'
        sand_back = '#111924'
        sand_front = '#17212E'
        rock_col = '#222E3F'
        rock_hi = '#3A4B63'
        crystal_top = '#79C0FF'
        crystal_side = '#1F6FEB'
        kelp_a = '#196127'
        kelp_b = '#2EA043'
        kelp_c = '#1F6FEB'
        coral_col = '#58A6FF'
        f1_body = ('#F0F6FC', '#79C0FF', '#1F6FEB')
        f1_fin = ('#BAE6FD', '#58A6FF')
        f1_acc = '#0969DA'
        f1_spine = '#FFFFFF'
        f2_body = ('#86EFAC', '#3FB950', '#166534')
        f2_fin = ('#FDE68A', '#3FB950')
        f2_acc = '#F2B35B'
        f2_spine = '#FEF08A'
        bubble_stroke = '#A5D6FF'
        mote_col = '#79C0FF'
    else:
        water_top = '#EFF6FD'
        water_mid = '#DFECF9'
        water_bot = '#CFE0F2'
        glass_stroke = '#C8D1DC'
        plinth_bg = '#EAEEF2'
        ray_col = '#FFFFFF'
        wave_col1 = '#0969DA'
        wave_col2 = '#1A7F37'
        bg_curve_col = '#0969DA'
        bg_node_col = '#0969DA'
        bg_ridge_col = '#D5E2F1'
        sand_back = '#D7E1ED'
        sand_front = '#C9D5E3'
        rock_col = '#B2C0D2'
        rock_hi = '#E8EFF7'
        crystal_top = '#54AEFF'
        crystal_side = '#0969DA'
        kelp_a = '#1A7F37'
        kelp_b = '#2DA44E'
        kelp_c = '#0969DA'
        coral_col = '#0969DA'
        f1_body = ('#54AEFF', '#0969DA', '#0550AE')
        f1_fin = ('#93C5FD', '#0969DA')
        f1_acc = '#FFFFFF'
        f1_spine = '#DBEAFE'
        f2_body = ('#4AC26B', '#1A7F37', '#116329')
        f2_fin = ('#F59E0B', '#1A7F37')
        f2_acc = '#FEF3C7'
        f2_spine = '#FFFFFF'
        bubble_stroke = '#0969DA'
        mote_col = '#0969DA'

    defs = (
        '<clipPath id="aqClip"><rect x="%d" y="%d" width="%d" height="%d" rx="12"/></clipPath>'
        '<linearGradient id="waterG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s"/><stop offset="0.55" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>'
        '<linearGradient id="topWash" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.22"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<linearGradient id="rayG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0"/><stop offset="0.18" stop-color="%s" stop-opacity="0.16"/><stop offset="0.74" stop-color="%s" stop-opacity="0.04"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<linearGradient id="glassEdge" x1="0" x2="1" y1="0" y2="1">'
        '<stop offset="0" stop-color="#FFFFFF" stop-opacity="%s"/><stop offset="0.35" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="1" stop-color="%s" stop-opacity="0.06"/>'
        '</linearGradient>'
        '<linearGradient id="kelpG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.88"/><stop offset="1" stop-color="%s" stop-opacity="0.42"/>'
        '</linearGradient>'
        '<linearGradient id="f1B" x1="1" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s"/><stop offset="0.52" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>'
        '<linearGradient id="f1F" x1="1" x2="0" y1="0" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.90"/><stop offset="1" stop-color="%s" stop-opacity="0.22"/>'
        '</linearGradient>'
        '<linearGradient id="f2B" x1="1" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s"/><stop offset="0.52" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>'
        '<linearGradient id="f2F" x1="1" x2="0" y1="0" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.90"/><stop offset="1" stop-color="%s" stop-opacity="0.26"/>'
        '</linearGradient>'
        % (
            tx, ty, tw, th,
            water_top, water_mid, water_bot,
            wave_col1, wave_col1,
            ray_col, ray_col, ray_col, ray_col,
            '0.045' if mode == 'dark' else '0.30', wave_col1,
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

    def smooth_ribbon(y_base, amp, freq, phase, total=1680, step=30):
        pts = []
        for x in range(0, total + step, step):
            y = y_base + math.sin(x * freq + phase) * amp
            pts.append(('M' if x == 0 else 'L') + '%.1f %.1f' % (x, y))
        return ' '.join(pts)

    css = (
        '.wv1{animation:wv1 7.5s linear infinite}@keyframes wv1{0%{transform:translateX(0)}100%{transform:translateX(-240px)}}'
        '.wv2{animation:wv2 11s linear infinite}@keyframes wv2{0%{transform:translateX(-240px)}100%{transform:translateX(0)}}'
        '.cur1{animation:cur1 18s linear infinite}@keyframes cur1{0%{transform:translateX(0)}100%{transform:translateX(-360px)}}'
        '.cur2{animation:cur2 24s linear infinite}@keyframes cur2{0%{transform:translateX(-360px)}100%{transform:translateX(0)}}'
        '.ray{animation:ray 7s ease-in-out infinite}@keyframes ray{0%,100%{opacity:.42;transform:skewX(-12deg) translateX(0)}50%{opacity:.95;transform:skewX(-8deg) translateX(16px)}}'
        '.caustic{animation:caus 6s ease-in-out infinite}@keyframes caus{0%,100%{opacity:.10;transform:scaleX(.92)}50%{opacity:.28;transform:scaleX(1.12)}}'
        '.kelp{transform-box:fill-box;transform-origin:bottom center;animation:kelp 5.5s ease-in-out infinite}'
        '@keyframes kelp{0%,100%{transform:rotate(-4.5deg)}50%{transform:rotate(5.5deg)}}'
        '.led-p{transform-box:fill-box;transform-origin:center;animation:ledp 2.8s ease-out infinite}@keyframes ledp{0%{transform:scale(.9);opacity:.85}75%,100%{transform:scale(2.4);opacity:0}}'
        '.crys{animation:crys 4.5s ease-in-out infinite}@keyframes crys{0%,100%{opacity:.78}50%{opacity:1}}'
        '.net-p{animation:netp 6s ease-in-out infinite}@keyframes netp{0%,100%{opacity:.25}50%{opacity:.85}}'
        # Articulated fin propulsion
        '.tail1{animation:tail1 .78s ease-in-out infinite}@keyframes tail1{0%,100%{transform:scaleX(1) skewY(-4deg)}50%{transform:scaleX(.72) skewY(5deg)}}'
        '.tail2{animation:tail2 .64s ease-in-out infinite}@keyframes tail2{0%,100%{transform:scaleX(1) skewY(4deg)}50%{transform:scaleX(.70) skewY(-5deg)}}'
        '.pec1{animation:pec1 1.05s ease-in-out infinite}@keyframes pec1{0%,100%{transform:rotate(0deg)}50%{transform:rotate(14deg)}}'
        '.dor1{animation:dor1 1.5s ease-in-out infinite}@keyframes dor1{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.84)}}'
        # Fish 1: 16s graceful patrol
        '.f1x{animation:f1x 16s cubic-bezier(.42,0,.58,1) infinite}'
        '@keyframes f1x{0%,4%{transform:translateX(185px)}46%,52%{transform:translateX(1010px)}96%,100%{transform:translateX(185px)}}'
        '.f1y{animation:f1y 16s ease-in-out infinite}'
        '@keyframes f1y{0%{transform:translateY(138px)}16%{transform:translateY(104px)}32%{transform:translateY(150px)}48%{transform:translateY(128px)}66%{transform:translateY(182px)}84%{transform:translateY(120px)}100%{transform:translateY(138px)}}'
        '.f1rot{animation:f1r 16s ease-in-out infinite}'
        '@keyframes f1r{0%{transform:rotate(2deg)}16%{transform:rotate(-6deg)}32%{transform:rotate(5deg)}48%{transform:rotate(0deg)}66%{transform:rotate(-5deg)}84%{transform:rotate(6deg)}100%{transform:rotate(2deg)}}'
        '.f1flip{animation:f1fl 16s ease-in-out infinite}'
        '@keyframes f1fl{0%,46.5%{transform:scaleX(1)}48.2%{transform:scaleX(0.52)}49.0%{transform:scaleX(-0.52)}51%,96.5%{transform:scaleX(-1)}98.2%{transform:scaleX(-0.52)}99.0%{transform:scaleX(0.52)}100%{transform:scaleX(1)}}'
        # Fish 2: 12.5s counter-current patrol
        '.f2x{animation:f2x 12.5s cubic-bezier(.42,0,.58,1) infinite}'
        '@keyframes f2x{0%,4%{transform:translateX(970px)}46%,52%{transform:translateX(215px)}96%,100%{transform:translateX(970px)}}'
        '.f2y{animation:f2y 12.5s ease-in-out infinite}'
        '@keyframes f2y{0%{transform:translateY(190px)}18%{transform:translateY(214px)}36%{transform:translateY(154px)}49%{transform:translateY(172px)}68%{transform:translateY(114px)}86%{transform:translateY(166px)}100%{transform:translateY(190px)}}'
        '.f2rot{animation:f2r 12.5s ease-in-out infinite}'
        '@keyframes f2r{0%{transform:rotate(2deg)}18%{transform:rotate(-5deg)}36%{transform:rotate(6deg)}49%{transform:rotate(0deg)}68%{transform:rotate(-6deg)}86%{transform:rotate(5deg)}100%{transform:rotate(2deg)}}'
        '.f2flip{animation:f2fl 12.5s ease-in-out infinite}'
        '@keyframes f2fl{0%,46.5%{transform:scaleX(-1)}48.2%{transform:scaleX(-0.52)}49.0%{transform:scaleX(0.52)}51%,96.5%{transform:scaleX(1)}98.2%{transform:scaleX(0.52)}99.0%{transform:scaleX(-0.52)}100%{transform:scaleX(-1)}}'
        # Bubbles & water motes
        '.bub{animation:bub 4.6s ease-in infinite}'
        '@keyframes bub{0%{transform:translate(0,0) scale(.65);opacity:0}12%{opacity:.78}45%{transform:translate(-5px,-82px) scale(.9)}75%{transform:translate(4px,-158px) scale(1.05);opacity:.6}95%{transform:translate(-2px,-214px) scale(1.15);opacity:.18}100%{transform:translate(0,-230px) scale(1.2);opacity:0}}'
        '.wbub{animation:wb 2.8s ease-out infinite}@keyframes wb{0%{transform:translate(0,0) scale(.7);opacity:.65}100%{transform:translate(-14px,-34px) scale(1.15);opacity:0}}'
        '.mote{animation:mote 9s ease-in-out infinite}@keyframes mote{0%,100%{transform:translate(0,0);opacity:.16}50%{transform:translate(18px,-12px);opacity:.48}}'
        '@media (prefers-reduced-motion:reduce){*{animation:none!important}}'
    )

    b = []

    b.append('<g clip-path="url(#aqClip)">')
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#waterG)"/>' % (tx, ty, tw, th))
    # Full-width seamless surface illumination (NO rectangular edge cutoff!)
    b.append('<rect x="%d" y="%d" width="%d" height="68" fill="url(#topWash)"/>' % (tx, ty, tw))

    # 1. Deep Parallax Underwater Background Layer: Distant reef ridge + Architectural Data-Current Contours + Subtle Neural Mesh
    b.append('<path d="M0 236 Q180 202 390 226 T810 212 Q1020 198 1200 228 L1200 304 L0 304 Z" fill="%s" fill-opacity="0.55"/>' % bg_ridge_col)

    # Flowing algorithmic bathymetric wave curves drifting quietly across the mid-water background
    b.append('<g opacity="0.14">')
    b.append('<path class="cur1" d="%s" fill="none" stroke="%s" stroke-width="1"/>' % (smooth_ribbon(108, 12, 2 * math.pi / 360.0, 0.0), bg_curve_col))
    b.append('<path class="cur2" d="%s" fill="none" stroke="%s" stroke-width="0.9"/>' % (smooth_ribbon(146, 15, 2 * math.pi / 360.0, 1.4), bg_curve_col))
    b.append('<path class="cur1" d="%s" fill="none" stroke="%s" stroke-width="0.8"/>' % (smooth_ribbon(184, 10, 2 * math.pi / 360.0, 2.8), wave_col2))
    b.append('</g>')

    # Subtle submerged geometric architectural constellation in rear center water (Data/AI motif, zero text)
    nodes = [(430, 128), (505, 96), (595, 138), (680, 102), (765, 144), (545, 174), (655, 176)]
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (2, 5), (2, 6), (3, 6), (5, 6), (1, 3)]
    b.append('<g opacity="0.18">')
    for u, v in edges:
        x1, y1 = nodes[u]
        x2, y2 = nodes[v]
        b.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="0.9"/>' % (x1, y1, x2, y2, bg_node_col))
    for k, (nx_c, ny_c) in enumerate(nodes):
        b.append('<circle class="net-p" cx="%d" cy="%d" r="2.2" fill="%s" style="animation-delay:%.1fs"/>' % (nx_c, ny_c, bg_node_col, -k * 0.9))
    b.append('</g>')

    # Volumetric caustic light shafts descending cleanly from the full water surface
    for rx, rw, r_del, r_dur in ((145, 76, 0.0, 7.0), (415, 98, -2.2, 8.4), (725, 66, -4.1, 6.6), (965, 86, -1.3, 7.8)):
        b.append(
            '<polygon class="ray" points="%d,%d %d,%d %d,%d %d,%d" fill="url(#rayG)" style="animation-delay:%.1fs;animation-duration:%.1fs"/>'
            % (rx, ty, rx + rw, ty, rx + rw + 68, ty + th, rx + 42, ty + th, r_del, r_dur)
        )

    # Dual sinusoidal surface waves + clean continuous specular meniscus
    b.append('<path class="wv2" d="%s" fill="%s" fill-opacity="0.06"/>' % (wave_path(ty + 28, 4.0), wave_col2))
    b.append('<path class="wv1" d="%s" fill="%s" fill-opacity="0.07"/>' % (wave_path(ty + 30, 5.2), wave_col1))
    wave_line = wave_path(ty + 29, 4.5).split(' L1680')[0]
    b.append('<path class="wv1" d="%s" fill="none" stroke="%s" stroke-opacity="0.38" stroke-width="1.4"/>' % (wave_line, wave_col1))

    # Back reef coral & multi-species veined flora
    b.append(_coral_fan(186, 266, coral_col, 'kelp', -0.9))
    b.append(_coral_fan(1018, 268, kelp_b, 'kelp', -2.3))

    back_kelp = [
        (82, 276, 134, 14, 15, kelp_a, -0.4, 6.2),
        (106, 278, 162, -12, 17, kelp_b, -1.9, 5.4),
        (136, 280, 114, 16, 13, kelp_c, -3.1, 6.8),
        (1066, 280, 148, -16, 16, kelp_a, -1.2, 5.9),
        (1096, 276, 178, 12, 18, kelp_b, -2.8, 6.4),
        (1124, 278, 124, -10, 14, kelp_c, -0.7, 5.1),
        (595, 284, 90, 10, 12, kelp_a, -2.1, 6.5),
    ]
    for kx, ky, kh, kl, kw, kc, kdel, kdur in back_kelp:
        b.append(_kelp_blade(kx, ky, kh, kl, kw, kc + '44', t['ink'], 'kelp', kdel, kdur))

    # Back seabed contour ridge
    b.append('<path d="M0 270 Q240 248 520 264 T1040 256 Q1140 252 1200 264 L1200 304 L0 304 Z" fill="%s"/>' % sand_back)

    # Left reef: faceted basalt + glowing sapphire crystal shards
    b.append('<polygon points="74,280 112,244 152,262 172,284" fill="%s" stroke="%s" stroke-width="0.9"/>' % (rock_col, glass_stroke))
    b.append('<polygon points="112,244 132,258 152,262" fill="%s" fill-opacity="0.45"/>' % rock_hi)
    b.append('<g class="crys">')
    b.append('<polygon points="148,268 155,238 162,268" fill="%s" stroke="%s" stroke-width="0.7"/>' % (crystal_top, glass_stroke))
    b.append('<polygon points="155,238 162,268 156,268" fill="%s" fill-opacity="0.75"/>' % crystal_side)
    b.append('<polygon points="160,270 169,248 173,270" fill="%s" stroke="%s" stroke-width="0.7"/>' % (crystal_top, glass_stroke))
    b.append('</g>')

    # Center seabed: Submerged architectural monolith node with quiet pulsing emerald LED
    b.append('<polygon points="566,282 574,258 622,258 630,282" fill="%s" stroke="%s" stroke-width="0.9"/>' % (rock_col, glass_stroke))
    b.append('<rect x="580" y="263" width="36" height="8" rx="2" fill="%s" stroke="%s" stroke-width="0.7"/>' % (sand_back, glass_stroke))
    b.append('<circle class="led-p" cx="588" cy="267" r="2.2" fill="%s"/>' % t['emerald'])
    b.append('<circle cx="588" cy="267" r="2.2" fill="%s"/>' % t['emerald'])
    b.append('<line x1="595" x2="610" y1="267" y2="267" stroke="%s" stroke-opacity="0.55" stroke-width="1.2" stroke-linecap="round"/>' % wave_col1)

    # Right reef: faceted slate rock monolith
    b.append('<polygon points="1032,282 1074,240 1118,258 1138,284" fill="%s" stroke="%s" stroke-width="0.9"/>' % (rock_col, glass_stroke))
    b.append('<polygon points="1074,240 1094,256 1118,258" fill="%s" fill-opacity="0.45"/>' % rock_hi)

    # Caustic light shimmer across seabed sand
    for cx_c, cy_c, rx_c, cdel in ((270, 282, 52, 0.0), (505, 284, 64, -1.8), (810, 280, 58, -3.4), (990, 284, 44, -4.9)):
        b.append('<ellipse class="caustic" cx="%d" cy="%d" rx="%d" ry="4" fill="%s" style="animation-delay:%.1fs"/>' % (cx_c, cy_c, rx_c, ray_col, cdel))

    # Suspended bioluminescent water motes
    for mx, my, mr, mdel in ((265, 108, 1.5, 0.0), (485, 148, 1.8, -2.5), (695, 96, 1.4, -5.1), (865, 160, 1.6, -1.8), (375, 216, 1.4, -3.7), (925, 108, 1.5, -6.2)):
        b.append('<circle class="mote" cx="%d" cy="%d" r="%.1f" fill="%s" style="animation-delay:%.1fs"/>' % (mx, my, mr, mote_col, mdel))

    # FISH 2 (Emerald-Gold Silk-Veil Koi — zero floating text!)
    f2_markup = _koi_svg(
        'f2B', 'f2F', t['surface'], '#0D1117', f2_acc, f2_spine,
        scale=1.10, tail_cls='tail2', pec_cls='pec1', dorsal_cls='dor1', variant='companion',
    )
    b.append('<g class="f2x"><g class="f2y">')
    b.append('<g class="f2rot"><g class="f2flip">%s</g></g>' % f2_markup)
    b.append('<circle class="wbub" cx="0" cy="-6" r="1.7" fill="none" stroke="%s" stroke-opacity="0.6" stroke-width="0.8"/>' % bubble_stroke)
    b.append('</g></g>')

    # FISH 1 (Platinum-Sapphire Emperor Koi — zero floating text!)
    f1_markup = _koi_svg(
        'f1B', 'f1F', '#FFFFFF', '#0D1117', f1_acc, f1_spine,
        scale=1.42, tail_cls='tail1', pec_cls='pec1', dorsal_cls='dor1', variant='emperor',
    )
    b.append('<g class="f1x"><g class="f1y">')
    b.append('<g class="f1rot"><g class="f1flip">%s</g></g>' % f1_markup)
    b.append('<circle class="wbub" cx="0" cy="-8" r="2.1" fill="none" stroke="%s" stroke-opacity="0.65" stroke-width="0.9" style="animation-delay:-1.2s"/>' % bubble_stroke)
    b.append('</g></g>')

    # Foreground seabed terrain + river pebbles + gradient kelp
    b.append('<path d="M0 280 Q190 264 430 280 T900 274 Q1080 270 1200 282 L1200 304 L0 304 Z" fill="%s"/>' % sand_front)
    for px_s, py_s, rx_s, ry_s in ((205, 284, 11, 4.5), (228, 287, 7, 3.2), (656, 286, 13, 4.5), (682, 289, 7, 3.0), (960, 284, 12, 4.5), (988, 288, 7, 3)):
        b.append('<ellipse cx="%d" cy="%d" rx="%.1f" ry="%.1f" fill="%s" stroke="%s" stroke-width="0.8"/>' % (px_s, py_s, rx_s, ry_s, rock_col, glass_stroke))

    b.append(_kelp_blade(64, 290, 94, 12, 12, 'url(#kelpG)', t['ink'], 'kelp', -1.5, 5.2))
    b.append(_kelp_blade(1148, 290, 104, -14, 12, 'url(#kelpG)', t['ink'], 'kelp', -2.6, 5.8))

    # Aerator bubble streams
    bubbles = [
        (154, 264, 2.2, 0.0, 4.4), (159, 266, 3.2, -1.5, 4.8), (150, 268, 1.8, -3.0, 4.1),
        (164, 264, 2.6, -2.2, 5.0), (156, 266, 3.8, -0.8, 5.3),
        (602, 260, 2.0, -0.5, 4.6), (607, 262, 3.0, -2.4, 5.1), (598, 261, 1.6, -3.6, 4.2),
        (1082, 262, 2.4, -1.1, 4.5), (1088, 264, 3.5, -2.9, 5.2), (1078, 266, 1.9, -4.0, 4.3),
    ]
    for bx, by, br, bdel, bdur in bubbles:
        b.append(
            '<circle class="bub" cx="%d" cy="%d" r="%.1f" fill="%s" fill-opacity="0.14" '
            'stroke="%s" stroke-opacity="0.72" stroke-width="1" style="animation-delay:%.1fs;animation-duration:%.1fs"/>'
            % (bx, by, br, bubble_stroke, bubble_stroke, bdel, bdur)
        )

    # Subtle optical depth ticks on left glass edge
    for dy_t in (70, 124, 178, 232):
        b.append('<line x1="8" x2="15" y1="%d" y2="%d" stroke="%s" stroke-opacity="0.28" stroke-width="1"/>' % (dy_t, dy_t, t['muted']))

    # Smooth diagonal glass glare sheen
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#glassEdge)"/>' % (tx, ty, tw, th))
    b.append('</g>')

    # Rimless beveled glass tank frame + sleek bottom architectural plinth
    b.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="12" fill="none" stroke="%s" stroke-width="1.2"/>'
             % (tx + 0.5, ty + 0.5, tw - 1, th - 1, glass_stroke))
    b.append('<rect x="28" y="%d" width="%d" height="3.5" rx="1.75" fill="%s" stroke="%s" stroke-width="0.7"/>' % (ty + th + 2.5, W - 56, plinth_bg, glass_stroke))

    return svg(H, 'Executive glass aquarium with two swimming koi fish.', ''.join(b), css, defs, gap=0)
