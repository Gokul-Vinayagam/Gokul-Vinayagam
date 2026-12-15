"""Dual-theme organic bioluminescent neural aquarium integrated under Section 04.

Replaces mechanical/industrial stations with three natural crystalline coral architectures:
- Stage 01 (VECTOR CORPUS): Sapphire crystal quartz geode emitting raw source files.
  Koi 1 physically swims right up nose-first, bites the file off the crystal tip directly
  into its jaws (zero remote floating pickup), pivots, and sprints across the tank.
- Stage 02 (NEURAL SYNTHESIS): Sculpted underwater coral-fan sanctuary cradling a
  suspended faceted Prism & Aurora lotus rings + living neural canopy overhead.
- Stage 03 (CLASSIFIED OUTPUT): Terraced pearl-coral sanctuary with three translucent
  floating crystalline plaques (VEC / LLM / API). Koi 2 swoops in mouth-first to grab
  the newly synthesized file straight from the right bloom and delivers it fast.
"""
import math
from common import W, corner_ticks, font_css, mono_text, section_header, svg


def _kelp_ribbon(x_base, y_base, h, lean, w_base, col, vein_col, cls, delay_s, dur_s):
    x1 = x_base + lean * 0.48
    y1 = y_base - h * 0.36
    x2 = x_base - lean * 0.36
    y2 = y_base - h * 0.72
    xt = x_base + lean * 0.28
    yt = y_base - h
    d = (
        'M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f '
        'C%.1f %.1f %.1f %.1f %.1f %.1f Z'
        % (
            x_base - w_base * 0.5, y_base,
            x1 - w_base * 0.45, y1,
            x2 - w_base * 0.28, y2,
            xt, yt,
            x2 + w_base * 0.28, y2,
            x1 + w_base * 0.45, y1,
            x_base + w_base * 0.5, y_base,
        )
    )
    vein = 'M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f' % (
        x_base, y_base - 2, x1, y1, x2, y2, xt, yt + 5
    )
    return (
        '<g class="%s" style="animation-delay:%.2fs;animation-duration:%.2fs">'
        '<path d="%s" fill="%s"/>'
        '<path d="%s" fill="none" stroke="%s" stroke-opacity="0.22" stroke-width="0.7"/>'
        '</g>'
        % (cls, delay_s, dur_s, d, col, vein, vein_col)
    )


def _coral_branch(cx, cy, flip_x, col_stem, col_tip, cls, delay_s):
    """Graceful sinuous deep-sea bioluminescent coral fan cradling the center prism."""
    sx = -1 if flip_x else 1
    arms = [
        'M0 0 C%d -24 %d -54 %d -84' % (18 * sx, 22 * sx, 4 * sx),
        'M%d -30 C%d -46 %d -60 %d -76' % (16 * sx, 30 * sx, 34 * sx, 22 * sx),
        'M%d -48 C%d -66 %d -82 %d -96' % (14 * sx, 10 * sx, 0, -10 * sx),
        'M0 0 C%d -18 %d -34 %d -50' % (-10 * sx, -18 * sx, -12 * sx),
    ]
    tips = (
        (4 * sx, -84), (22 * sx, -76), (-10 * sx, -96), (-12 * sx, -50)
    )
    paths = ''.join(
        '<path d="%s" fill="none" stroke="%s" stroke-width="2.1" stroke-linecap="round"/>' % (a, col_stem)
        for a in arms
    )
    bulbs = ''.join(
        '<circle cx="%.1f" cy="%.1f" r="3.4" fill="%s" fill-opacity="0.30"/>'
        '<circle cx="%.1f" cy="%.1f" r="1.8" fill="%s"/>'
        % (tx, ty, col_tip, tx, ty, col_tip)
        for tx, ty in tips
    )
    return (
        '<g transform="translate(%.1f %.1f)">'
        '<g class="%s" style="animation-delay:%.2fs">%s%s</g>'
        '</g>'
        % (cx, cy, cls, delay_s, paths, bulbs)
    )


def _crystal_cluster(cx, cy, spires, col_lit, col_shade, stroke_col):
    """Faceted crystalline quartz mineral spires rising naturally from seabed stones."""
    out = []
    for dx, h, w in spires:
        x0 = cx + dx
        pts = '%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f' % (
            x0 - w * 0.5, cy, x0, cy - h, x0 + w * 0.5, cy, x0, cy + 4
        )
        facet = '%.1f,%.1f %.1f,%.1f %.1f,%.1f' % (
            x0, cy - h, x0 + w * 0.5, cy, x0, cy + 4
        )
        out.append('<polygon points="%s" fill="%s" fill-opacity="0.88" stroke="%s" stroke-width="0.85" stroke-linejoin="round"/>' % (pts, col_lit, stroke_col))
        out.append('<polygon points="%s" fill="%s" fill-opacity="0.72"/>' % (facet, col_shade))
    return ''.join(out)


def _file_card(stroke_col, paper_fill, halo_col, accent2=None, classified=False, scale=1.0):
    """Crisp folded document card held directly in koi jaws and crystalline chalices."""
    c2 = accent2 or stroke_col
    badge = ''
    if classified:
        badge = (
            '<circle cx="2.8" cy="-4.5" r="2.2" fill="%s"/>'
            '<path d="M1.7 -4.5 L2.5 -3.7 L4.0 -5.4" fill="none" stroke="%s" stroke-width="0.9" stroke-linecap="round" stroke-linejoin="round"/>'
            % (c2, paper_fill)
        )
    return (
        '<g transform="scale(%.2f)">'
        '<circle cx="0" cy="0" r="13.5" fill="%s" fill-opacity="0.26"/>'
        '<path d="M-6.5 -9 L2.2 -9 L7 -4.2 L7 9 L-6.5 9 Z" '
        'fill="%s" fill-opacity="0.96" stroke="%s" stroke-width="1.35" stroke-linejoin="round"/>'
        '<path d="M2.2 -9 L2.2 -4.2 L7 -4.2" fill="none" stroke="%s" stroke-width="1.1" stroke-linejoin="round"/>'
        '<line x1="-3.5" y1="-1.2" x2="3.8" y2="-1.2" stroke="%s" stroke-width="1.35" stroke-linecap="round"/>'
        '<line x1="-3.5" y1="2.2" x2="3.8" y2="2.2" stroke="%s" stroke-width="1.35" stroke-linecap="round"/>'
        '<line x1="-3.5" y1="5.5" x2="1.6" y2="5.5" stroke="%s" stroke-width="1.35" stroke-linecap="round"/>'
        '%s'
        '</g>'
        % (scale, halo_col, paper_fill, stroke_col, stroke_col, stroke_col, c2, stroke_col, badge)
    )


def _shard(fill_col, halo_col, size=4.6, shape='diamond'):
    """Faceted vector gem shard (VEC / LLM / API)."""
    if shape == 'tri':
        pts = '0,-%.1f %.1f,%.1f -%.1f,%.1f' % (size * 1.15, size * 1.1, size * 0.9, size * 1.1, size * 0.9)
        inner = '0,-%.1f %.1f,%.1f -%.1f,%.1f' % (size * 0.52, size * 0.5, size * 0.42, size * 0.5, size * 0.42)
    elif shape == 'hex':
        r = size * 1.1
        pts = '%.1f,0 %.1f,-%.1f -%.1f,-%.1f -%.1f,0 -%.1f,%.1f %.1f,%.1f' % (
            r, r * 0.5, r * 0.86, r * 0.5, r * 0.86, r, r * 0.5, r * 0.86, r * 0.5, r * 0.86
        )
        r2 = r * 0.45
        inner = '%.1f,0 %.1f,-%.1f -%.1f,-%.1f -%.1f,0 -%.1f,%.1f %.1f,%.1f' % (
            r2, r2 * 0.5, r2 * 0.86, r2 * 0.5, r2 * 0.86, r2, r2 * 0.5, r2 * 0.86, r2 * 0.5, r2 * 0.86
        )
    else:
        h = size * 1.38
        pts = '0,-%.1f %.1f,0 0,%.1f -%.1f,0' % (size, h, size, h)
        inner = '0,-%.1f %.1f,0 0,%.1f -%.1f,0' % (size * 0.45, h * 0.45, size * 0.45, h * 0.45)
    return (
        '<circle cx="0" cy="0" r="%.1f" fill="%s" fill-opacity="0.24"/>'
        '<polygon points="%s" fill="%s" stroke="#FFFFFF" stroke-opacity="0.88" stroke-width="0.75"/>'
        '<polygon points="%s" fill="#FFFFFF" fill-opacity="0.92"/>'
        % (size * 1.85, halo_col, pts, fill_col, inner)
    )


def _cyber_koi(
    grad_body,
    grad_fin,
    eye_ring,
    eye_core,
    crest_col,
    circuit_col,
    wake_cols,
    mouth_file,
    scale,
    tail_cls,
    pec_cls,
    dor_cls,
    core_cls,
    wake_cls,
    mouth_cls,
    variant='sapphire',
):
    """Streamlined cyber-silk hydrodynamic koi with bifurcated ribbon tail & optical veins."""
    c_node, w1, w2, w3 = wake_cols
    if variant == 'sapphire':
        body_d = (
            'M46 0.2 C38 -12.5 14 -16.5 -10 -11.5 C-23 -8.5 -30 -4 -34 -2.2 '
            'L-34 2.6 C-30 4.2 -23 8.8 -10 11.5 C14 16 38 12.2 46 0.2 Z'
        )
        belly_d = (
            'M38 2.6 C25 10.2 5 11.8 -13 7.8 C-23 5.5 -28 3 -31 1.8 '
            'C-19 5.2 -4 7.5 13 6.8 C25 6.2 33 4.4 38 2.6 Z'
        )
        dor_d = 'M15 -11.5 C3 -27 -16 -24 -25 -9 C-14 -8.2 -1 -9.8 15 -11.5 Z'
        dor_rays = 'M9 -11 L3 -20.5 M2 -10.5 L-4 -20.5 M-5 -9.8 L-10 -18.5 M-12 -9.2 L-16 -15.5'
        pec_d = 'M12 5.2 C4 18.5 -11 20.5 -21 15.2 C-12 10.2 -2 7 12 5.2 Z'
        pec_rays = 'M8 6.8 L-13 13.5 M5 7.6 L-7 14'
        vent_d = 'M-6 10.2 C-12 17.5 -20 17 -24 8.8 Z'
        tail_upper = 'M-33 -1.6 C-46 -15 -62 -20 -72 -12 C-62 -5 -55 -2 -49 0 Z'
        tail_lower = 'M-33 2.0 C-46 15 -62 20 -72 12 C-62 5 -55 2 -49 0 Z'
        tail_mid = 'M-34 -1.4 C-46 -6 -57 -4 -61 0 C-57 4 -46 6 -34 1.4 Z'
        tail_rays = 'M-35 -1 L-66 -11.5 M-35 0 L-58 0 M-35 1 L-66 11.5'
        mouth_x, mouth_y = 48.0, 0.4
        interior = (
            '<path d="M25 -8.5 C13 -11 4 -6 6 1.5 C8 6.5 18 6.8 25 1.8 C29 -2.2 28 -7.8 25 -8.5 Z" fill="%s" fill-opacity="0.28"/>'
            '<path d="M-4 -9.5 C-14 -8.5 -19 -3 -15 2.5 C-11 5.5 -2 3.8 0 -1.5 C1 -5.8 -1 -9 -4 -9.5 Z" fill="%s" fill-opacity="0.22"/>'
            '<path d="M24 -0.4 L-28 -0.4" fill="none" stroke="%s" stroke-opacity="0.72" stroke-width="1.15" stroke-dasharray="4 2"/>'
            '<path d="M16 -7.2 C11 -2.5 11 2.5 16 7 M8 -8.2 C3 -2.5 3 2.5 8 7.8 M0 -7.8 C-4.5 -2.5 -4.5 2.5 0 7.2 M-8 -6.8 C-12 -2 -12 2 -8 6" '
            'fill="none" stroke="#FFFFFF" stroke-opacity="0.28" stroke-width="0.9" stroke-linecap="round"/>'
            '<g class="%s" style="transform-origin:10px -0.5px">'
            '<circle cx="10" cy="-0.5" r="7.2" fill="%s" fill-opacity="0.34"/>'
            '<polygon points="10,-5.2 14.8,-0.5 10,4.2 5.2,-0.5" fill="%s" stroke="#FFFFFF" stroke-width="0.8"/>'
            '</g>'
            '<circle cx="-5" cy="-0.4" r="1.4" fill="%s" fill-opacity="0.88"/>'
            '<circle cx="-18" cy="-0.4" r="1.2" fill="%s" fill-opacity="0.80"/>'
            '<path d="M44 2.0 C47 6.8 45 10.6 40.5 11.4 M42 3.0 C43.2 7.5 40 10.8 36 11.6" '
            'fill="none" stroke="%s" stroke-opacity="0.82" stroke-width="1.0" stroke-linecap="round"/>'
            % (crest_col, crest_col, circuit_col, core_cls, c_node, c_node, circuit_col, circuit_col, eye_ring)
        )
        wake = (
            '<g class="%s">'
            '<path d="M-40 -7 L-64 -10 M-44 7 L-68 10" fill="none" stroke="%s" stroke-opacity="0.48" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="8 6"/>'
            '<g transform="translate(-58 -5)">%s</g>'
            '<g transform="translate(-76 4) scale(0.76)">%s</g>'
            '<g transform="translate(-92 -1) scale(0.55)">%s</g>'
            '</g>'
            % (wake_cls, w1, _shard(w1, w1, 3.0, 'diamond'), _shard(w2, w2, 2.7, 'diamond'), _shard(w3, w3, 2.4, 'diamond'))
        )
    else:
        body_d = (
            'M39 0.2 C31 -11 10 -14 -9 -9.8 C-20 -7.2 -26 -3.5 -30 -2.0 '
            'L-30 2.4 C-26 3.8 -20 7.4 -9 9.8 C10 14 31 11 39 0.2 Z'
        )
        belly_d = (
            'M31 2.2 C21 9 4 10 -11 6.8 C-19 5 -24 2.6 -26 1.6 '
            'C-17 4.4 -3 6.6 11 5.8 C21 5.2 27 3.8 31 2.2 Z'
        )
        dor_d = 'M11 -9.8 C2 -22.5 -13 -20.5 -20 -8 C-12 -7.2 -1 -8.4 11 -9.8 Z'
        dor_rays = 'M5 -9.2 L1 -17.5 M-2 -8.8 L-6 -17 M-9 -8.2 L-13 -14'
        pec_d = 'M8.5 4.2 C2 15 -9 16.5 -18 12.2 C-10 8 -2 5.6 8.5 4.2 Z'
        pec_rays = 'M5.5 5.6 L-11 11'
        vent_d = 'M-6 8.6 C-11 15 -17 14.5 -20 7.8 Z'
        tail_upper = 'M-29 -1.4 C-40 -13 -54 -17 -62 -10 C-53 -4 -47 -1.5 -42 0 Z'
        tail_lower = 'M-29 1.6 C-40 13 -54 17 -62 10 C-53 4 -47 1.5 -42 0 Z'
        tail_mid = 'M-30 -1.2 C-40 -5 -49 -3 -53 0 C-49 3 -40 5 -30 1.2 Z'
        tail_rays = 'M-31 -0.8 L-57 -9.5 M-31 0 L-50 0 M-31 0.8 L-57 9.5'
        mouth_x, mouth_y = 41.0, 0.4
        interior = (
            '<path d="M27 -2 L-20 -2 C-21.5 -0.8 -21.5 0.8 -20 2 L27 2 C30 0.8 30 -0.8 27 -2 Z" fill="%s" fill-opacity="0.34"/>'
            '<path d="M18 -0.2 L-20 -0.2" fill="none" stroke="%s" stroke-opacity="0.72" stroke-width="1.05" stroke-dasharray="3 2"/>'
            '<path d="M12 -6 C8 -2 8 2 12 6 M5 -6.8 C1.5 -2 1.5 2 5 6.8 M-2 -6 C-5.5 -2 -5.5 2 -2 6" '
            'fill="none" stroke="#FFFFFF" stroke-opacity="0.25" stroke-width="0.85" stroke-linecap="round"/>'
            '<g class="%s" style="transform-origin:7px -0.4px">'
            '<circle cx="7" cy="-0.4" r="6.4" fill="%s" fill-opacity="0.36"/>'
            '<polygon points="7,-4.6 11.2,-0.4 7,3.8 2.8,-0.4" fill="%s" stroke="#FFFFFF" stroke-width="0.8"/>'
            '</g>'
            '<circle cx="-7" cy="-0.2" r="1.2" fill="%s" fill-opacity="0.85"/>'
            '<path d="M37 1.8 C39.5 5.6 38 8.8 34.5 9.6" fill="none" stroke="%s" stroke-opacity="0.78" stroke-width="0.9" stroke-linecap="round"/>'
            % (crest_col, circuit_col, core_cls, c_node, c_node, circuit_col, eye_ring)
        )
        wake = (
            '<g class="%s">'
            '<path d="M-36 -6 L-56 -8.5 M-38 6 L-58 8.5" fill="none" stroke="%s" stroke-opacity="0.48" stroke-width="1.05" stroke-linecap="round" stroke-dasharray="7 5"/>'
            '<g transform="translate(-52 -4)">%s</g>'
            '<g transform="translate(-68 3.5) scale(0.76)">%s</g>'
            '<g transform="translate(-82 -1.2) scale(0.58)">%s</g>'
            '</g>'
            % (wake_cls, w1, _shard(w1, w1, 2.9, 'diamond'), _shard(w2, w2, 2.7, 'tri'), _shard(w3, w3, 2.4, 'hex'))
        )

    mouth_group = (
        '<g transform="translate(%.1f %.1f)"><g class="%s">%s</g></g>'
        % (mouth_x, mouth_y, mouth_cls, mouth_file)
    )
    eye_cx = 31.5 if variant == 'sapphire' else 26.5

    return (
        '<g transform="scale(%.2f)">'
        '%s'
        '<path d="%s" fill="url(#%s)" fill-opacity="0.72"/>'
        '<g class="%s" style="transform-origin:-3px -9px">'
        '<path d="%s" fill="url(#%s)"/>'
        '<path d="%s" fill="none" stroke="#FFFFFF" stroke-opacity="0.32" stroke-width="0.75" stroke-linecap="round"/>'
        '</g>'
        '<g class="%s" style="transform-origin:-31px 0px">'
        '<path d="%s" fill="url(#%s)" fill-opacity="0.88"/>'
        '<path d="%s" fill="url(#%s)" fill-opacity="0.88"/>'
        '<path d="%s" fill="url(#%s)" fill-opacity="0.65"/>'
        '<path d="%s" fill="none" stroke="#FFFFFF" stroke-opacity="0.34" stroke-width="0.75" stroke-linecap="round"/>'
        '</g>'
        '<path d="%s" fill="url(#%s)"/>'
        '%s'
        '<path d="%s" fill="#FFFFFF" fill-opacity="0.22"/>'
        '<path d="M%.1f -6.5 C%.1f -2 %.1f 2.5 %.1f 6.5" fill="none" stroke="%s" stroke-opacity="0.42" stroke-width="1.2" stroke-linecap="round"/>'
        '<g class="%s" style="transform-origin:7px 4.5px">'
        '<path d="%s" fill="url(#%s)"/>'
        '<path d="%s" fill="none" stroke="#FFFFFF" stroke-opacity="0.24" stroke-width="0.7" stroke-linecap="round"/>'
        '</g>'
        '<circle cx="%.1f" cy="-2.2" r="3.4" fill="%s"/>'
        '<circle cx="%.1f" cy="-2.2" r="1.9" fill="%s"/>'
        '<circle cx="%.1f" cy="-3.0" r="0.85" fill="#FFFFFF"/>'
        '%s'
        '</g>'
        % (
            scale,
            wake,
            vent_d, grad_fin,
            dor_cls, dor_d, grad_fin, dor_rays,
            tail_cls, tail_upper, grad_fin, tail_lower, grad_fin, tail_mid, grad_fin, tail_rays,
            body_d, grad_body,
            interior,
            belly_d,
            eye_cx - 7.5, eye_cx - 11.2, eye_cx - 11.2, eye_cx - 7.5, eye_core,
            pec_cls, pec_d, grad_fin, pec_rays,
            eye_cx, eye_ring,
            eye_cx + 0.6, eye_core,
            eye_cx + 1.3,
            mouth_group,
        )
    )


def aquarium(t, mode):
    """Build Section 04 organic coral-prism aquarium with physical mouth pickup & zero machines."""
    H = 382
    tx, ty, tw, th = 1, 66, W - 2, H - 78  # 1198 x 304 seamless enclosure

    if mode == 'dark':
        water_top = '#0B1626'
        water_mid = '#08101C'
        water_bot = '#050911'
        frame_stroke = '#30363D'
        plinth_bg = '#161B22'
        ray_col = '#79C0FF'
        accent_blue = '#58A6FF'
        accent_cyan = '#79C0FF'
        accent_green = '#3FB950'
        accent_gold = '#FDE68A'
        paper_in = '#0D1117'
        paper_out = '#0F1E18'
        ridge_far = '#0E1929'
        ridge_mid = '#111C2D'
        floor_fill = '#121A26'
        stone_col = '#1C2636'
        stone_hi = '#2E3D52'
        stone_stroke = '#334257'
        crystal_a1, crystal_a2 = '#79C0FF', '#1F6FEB'
        crystal_g1, crystal_g2 = '#56D364', '#1A7F37'
        gem_glass = '#0C1624'
        coral_stem = '#23664A'
        coral_tip = '#56D364'
        kelp_a, kelp_b, kelp_c = '#196127', '#2EA043', '#1F6FEB'
        f1_body = ('#F0F6FC', '#79C0FF', '#1F6FEB')
        f1_fin = ('#BAE6FD', '#388BFD')
        f1_crest, f1_circ = '#0969DA', '#FFFFFF'
        f2_body = ('#86EFAC', '#3FB950', '#166534')
        f2_fin = ('#FDE68A', '#3FB950')
        f2_crest, f2_circ = '#F59E0B', '#FEF08A'
        bubble_stroke = '#A5D6FF'
    else:
        water_top = '#ECF4FD'
        water_mid = '#DBE9F8'
        water_bot = '#C7DAEE'
        frame_stroke = '#D0D7DE'
        plinth_bg = '#EAEEF2'
        ray_col = '#FFFFFF'
        accent_blue = '#0969DA'
        accent_cyan = '#54AEFF'
        accent_green = '#1A7F37'
        accent_gold = '#D97706'
        paper_in = '#FFFFFF'
        paper_out = '#F0FDF4'
        ridge_far = '#D1E0F0'
        ridge_mid = '#C8D8EA'
        floor_fill = '#BDCEE2'
        stone_col = '#9DB0C7'
        stone_hi = '#DFE9F5'
        stone_stroke = '#8FA4BC'
        crystal_a1, crystal_a2 = '#54AEFF', '#0969DA'
        crystal_g1, crystal_g2 = '#4AC26B', '#1A7F37'
        gem_glass = '#EAF3FD'
        coral_stem = '#1A7F37'
        coral_tip = '#2DA44E'
        kelp_a, kelp_b, kelp_c = '#1A7F37', '#2DA44E', '#0969DA'
        f1_body = ('#54AEFF', '#0969DA', '#0550AE')
        f1_fin = ('#93C5FD', '#0969DA')
        f1_crest, f1_circ = '#FFFFFF', '#DBEAFE'
        f2_body = ('#4AC26B', '#1A7F37', '#116329')
        f2_fin = ('#F59E0B', '#1A7F37')
        f2_crest, f2_circ = '#FEF3C7', '#FFFFFF'
        bubble_stroke = '#0969DA'

    defs = (
        '<clipPath id="aqClip"><rect x="%d" y="%d" width="%d" height="%d" rx="14"/></clipPath>'
        '<linearGradient id="waterG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s"/><stop offset="0.52" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>'
        '<linearGradient id="topWash" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.18"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<linearGradient id="rayG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0"/><stop offset="0.18" stop-color="%s" stop-opacity="0.12"/>'
        '<stop offset="0.72" stop-color="%s" stop-opacity="0.03"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<linearGradient id="bloomBeam" x1="0" x2="0" y1="1" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.50"/><stop offset="0.55" stop-color="%s" stop-opacity="0.18"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<radialGradient id="auraBlue" cx="0.5" cy="0.5" r="0.5">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.48"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</radialGradient>'
        '<radialGradient id="auraGreen" cx="0.5" cy="0.5" r="0.5">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.54"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</radialGradient>'
        '<radialGradient id="auraGold" cx="0.5" cy="0.5" r="0.5">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.44"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</radialGradient>'
        '<linearGradient id="glassSheen" x1="0" x2="1" y1="0" y2="1">'
        '<stop offset="0" stop-color="#FFFFFF" stop-opacity="%s"/><stop offset="0.32" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="1" stop-color="%s" stop-opacity="0.05"/>'
        '</linearGradient>'
        '<linearGradient id="kelpG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.86"/><stop offset="1" stop-color="%s" stop-opacity="0.38"/>'
        '</linearGradient>'
        '<linearGradient id="f1B" x1="1" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s"/><stop offset="0.52" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>'
        '<linearGradient id="f1F" x1="1" x2="0" y1="0" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.92"/><stop offset="1" stop-color="%s" stop-opacity="0.18"/>'
        '</linearGradient>'
        '<linearGradient id="f2B" x1="1" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s"/><stop offset="0.52" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>'
        '<linearGradient id="f2F" x1="1" x2="0" y1="0" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.92"/><stop offset="1" stop-color="%s" stop-opacity="0.22"/>'
        '</linearGradient>'
        % (
            tx, ty, tw, th,
            water_top, water_mid, water_bot,
            accent_blue, accent_blue,
            ray_col, ray_col, ray_col, ray_col,
            accent_green, accent_blue, accent_blue,
            accent_blue, accent_blue,
            accent_green, accent_green,
            accent_gold, accent_gold,
            '0.045' if mode == 'dark' else '0.32', accent_blue,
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

    # 8.4s synchronized organic choreography: BOTH fish physically reach the crystal/bloom mouth-first!
    css_blocks = [
        font_css((400, 500, 600), mono=True),
        '.live-dot{transform-box:fill-box;transform-origin:center;animation:ld 2.4s ease-out infinite}'
        '@keyframes ld{0%{transform:scale(.9);opacity:.85}75%,100%{transform:scale(2.4);opacity:0}}',
        '.wv1{animation:wv1 4.4s linear infinite}@keyframes wv1{0%{transform:translateX(0)}100%{transform:translateX(-240px)}}',
        '.wv2{animation:wv2 6.8s linear infinite}@keyframes wv2{0%{transform:translateX(-240px)}100%{transform:translateX(0)}}',
        '.cur1{animation:cur1 10s linear infinite}@keyframes cur1{0%{transform:translateX(0)}100%{transform:translateX(-360px)}}',
        '.cur2{animation:cur2 14s linear infinite}@keyframes cur2{0%{transform:translateX(-360px)}100%{transform:translateX(0)}}',
        '.ray{animation:ray 5.2s ease-in-out infinite}@keyframes ray{0%,100%{opacity:.36;transform:skewX(-12deg) translateX(0)}50%{opacity:.82;transform:skewX(-8deg) translateX(18px)}}',
        '.kelp{transform-box:fill-box;transform-origin:bottom center;animation:kelp 3.6s ease-in-out infinite}@keyframes kelp{0%,100%{transform:rotate(-4.5deg)}50%{transform:rotate(5.5deg)}}',
        # Neural canopy & aurora lotus prism
        '.att1{stroke-dasharray:16 164;animation:att1 2.8s linear infinite}@keyframes att1{from{stroke-dashoffset:180}to{stroke-dashoffset:0}}',
        '.att2{stroke-dasharray:14 146;animation:att2 2.1s linear infinite}@keyframes att2{from{stroke-dashoffset:160}to{stroke-dashoffset:0}}',
        '.n-in{animation:nin 8.4s ease-in-out infinite}@keyframes nin{0%,100%{opacity:.32}8%,26%{opacity:1}}',
        '.n-mid{animation:nmid 8.4s ease-in-out infinite}@keyframes nmid{0%,39%{opacity:.28}45%,58%{opacity:1}66%,100%{opacity:.28}}',
        '.n-out{animation:nout 8.4s ease-in-out infinite}@keyframes nout{0%,72%{opacity:.30}80%,94%{opacity:1}98%,100%{opacity:.30}}',
        '.aurora1{transform-box:fill-box;transform-origin:center;animation:aur1 9s linear infinite}@keyframes aur1{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}',
        '.aurora2{transform-box:fill-box;transform-origin:center;animation:aur2 12s linear infinite}@keyframes aur2{from{transform:rotate(360deg)}to{transform:rotate(0deg)}}',
        '.prism-float{animation:pfloat 3.2s ease-in-out infinite}@keyframes pfloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}',
        '.prism-bloom{animation:pbloom 8.4s ease-in-out infinite}@keyframes pbloom{0%,38%{opacity:.24}45%,56%{opacity:1}64%,100%{opacity:.24}}',
        '.bloom-beam{animation:bbeam 8.4s ease-out infinite}@keyframes bbeam{0%,41%{opacity:0;transform:scaleY(.25)}47%{opacity:.95;transform:scaleY(1.0)}59%,100%{opacity:0;transform:scaleY(1.06)}}',
        '.sonar1{transform-box:fill-box;transform-origin:center;animation:son1 8.4s cubic-bezier(.16,1,.3,1) infinite}@keyframes son1{0%,42%{transform:scale(.20);opacity:0}46%{opacity:.90}63%{transform:scale(1.55);opacity:0}100%{opacity:0}}',
        '.sonar2{transform-box:fill-box;transform-origin:center;animation:son2 8.4s cubic-bezier(.16,1,.3,1) infinite}@keyframes son2{0%,45%{transform:scale(.20);opacity:0}49%{opacity:.75}67%{transform:scale(1.85);opacity:0}100%{opacity:0}}',
        # Seabed stage LEDs & floating crystalline VEC / LLM / API plaques
        '.led1{animation:l1 8.4s ease-in-out infinite}@keyframes l1{0%,12%{opacity:1}22%,100%{opacity:.34}}',
        '.led2{animation:l2 8.4s ease-in-out infinite}@keyframes l2{0%,38%{opacity:.34}45%,58%{opacity:1}66%,100%{opacity:.34}}',
        '.led3{animation:l3 8.4s ease-in-out infinite}@keyframes l3{0%,79%{opacity:.34}84%,96%{opacity:1}100%{opacity:.34}}',
        '.blade1{animation:b1 8.4s ease-in-out infinite}@keyframes b1{0%,79%{opacity:.54}84%,95%{opacity:1}99%,100%{opacity:.54}}',
        '.blade2{animation:b2 8.4s ease-in-out infinite}@keyframes b2{0%,81%{opacity:.54}86%,96%{opacity:1}99%,100%{opacity:.54}}',
        '.blade3{animation:b3 8.4s ease-in-out infinite}@keyframes b3{0%,83%{opacity:.54}88%,97%{opacity:1}99%,100%{opacity:.54}}',
        # Biotic seabed current filaments (8.4s)
        '.fiber-a{stroke-dasharray:26 280;animation:fiba 8.4s linear infinite}@keyframes fiba{0%,9%{stroke-dashoffset:306;opacity:0}13%{opacity:1}40%{stroke-dashoffset:-306;opacity:1}44%,100%{stroke-dashoffset:-306;opacity:0}}',
        '.fiber-b{stroke-dasharray:26 280;animation:fibb 8.4s linear infinite}@keyframes fibb{0%,55%{stroke-dashoffset:306;opacity:0}59%{opacity:1}84%{stroke-dashoffset:-306;opacity:1}88%,100%{stroke-dashoffset:-306;opacity:0}}',
        # Brisk natural cyber-koi strokes
        '.tail1{animation:tail1 .34s ease-in-out infinite}@keyframes tail1{0%,100%{transform:scaleX(1) skewY(-5deg)}50%{transform:scaleX(.66) skewY(6deg)}}',
        '.tail2{animation:tail2 .29s ease-in-out infinite}@keyframes tail2{0%,100%{transform:scaleX(1) skewY(5deg)}50%{transform:scaleX(.64) skewY(-6deg)}}',
        '.pec1{animation:pec1 .50s ease-in-out infinite}@keyframes pec1{0%,100%{transform:rotate(0deg)}50%{transform:rotate(17deg)}}',
        '.dor1{animation:dor1 .68s ease-in-out infinite}@keyframes dor1{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.80)}}',
        # MOUTH FILES — strictly ON inside jaws right as fish physically bites the file!
        # Koi 1 physically swims nose-left up to crystal queued file (172,226) [mouth @ 171.4,226], grabs it @ 3.5%, turns right @ 5-7%, drops into Prism @ 40%!
        '.q-file{transform-box:fill-box;transform-origin:center;animation:qfile 8.4s ease-in-out infinite}'
        '@keyframes qfile{0%,3.2%{transform:translate(172px,226px) scale(.92);opacity:1}4.5%,22%{transform:translate(172px,226px) scale(.25);opacity:0}36%,92%{transform:translate(172px,226px) scale(.92);opacity:1}100%{transform:translate(172px,226px) scale(.92);opacity:1}}',
        '.f1-mouth{transform-box:fill-box;transform-origin:center;animation:f1m 8.4s linear infinite}'
        '@keyframes f1m{0%,2.5%{transform:scale(.4);opacity:0}3.8%,39.5%{transform:scale(1);opacity:1}41.5%,100%{transform:scale(.4);opacity:0}}',
        '.f2-mouth{transform-box:fill-box;transform-origin:center;animation:f2m 8.4s linear infinite}'
        '@keyframes f2m{0%,53.5%{transform:scale(.4);opacity:0}54.8%,83.5%{transform:scale(1);opacity:1}85.5%,100%{transform:scale(.4);opacity:0}}',
        '.f1-core{animation:f1c 8.4s ease-in-out infinite}@keyframes f1c{0%,2%{opacity:.18}5%,40%{opacity:1}45%,100%{opacity:.18}}',
        '.f1-wake{animation:f1w 8.4s ease-in-out infinite}@keyframes f1w{0%,8%{opacity:0}12%,38%{opacity:.95}42%,100%{opacity:0}}',
        '.f2-core{animation:f2c 8.4s ease-in-out infinite}@keyframes f2c{0%,52%{opacity:.18}56%,84%{opacity:1}89%,100%{opacity:.18}}',
        '.f2-wake{animation:f2w 8.4s ease-in-out infinite}@keyframes f2w{0%,58%{opacity:0}62%,82%{opacity:.95}86%,100%{opacity:0}}',
        # CYBER KOI 1 (scale=1.18, mouth @ ±56.6px):
        # 0%-4%: Mouth LEFT touches Crystal Queued File (f1x=228 -> mouth=171.4, y=226)! Bites it cleanly!
        # 5%-7.5%: Fast crisp pivot RIGHT (scaleX(-1) -> scaleX(1)) keeping file locked in mouth, lifts gently to (228,214)!
        # 9%-39%: Fast dynamic carry sprint across curved water -> docks nose-right inside Prism Aura (f1x=518 -> mouth=574.6, y=226)!
        # 40%-44%: Releases file cleanly into Prism center (575 -> 600)!
        # 46%-48%: Snappy turn LEFT -> glides swiftly along upper arc back down to Crystal (228,226) mouth-first!
        '.f1x{animation:f1x 8.4s cubic-bezier(.38,0,.62,1) infinite}',
        '@keyframes f1x{0%,6%{transform:translateX(228px)}23%{transform:translateX(368px)}39%,44%{transform:translateX(518px)}48%{transform:translateX(478px)}72%{transform:translateX(332px)}96%,100%{transform:translateX(228px)}}',
        '.f1y{animation:f1y 8.4s ease-in-out infinite}',
        '@keyframes f1y{0%,4%{transform:translateY(226px)}7%{transform:translateY(210px)}23%{transform:translateY(166px)}39%,44%{transform:translateY(226px)}49%{transform:translateY(168px)}72%{transform:translateY(148px)}96%,100%{transform:translateY(226px)}}',
        '.f1rot{animation:f1r 8.4s ease-in-out infinite}',
        '@keyframes f1r{0%,4%{transform:rotate(0deg)}7%{transform:rotate(-4deg)}20%{transform:rotate(-8deg)}31%{transform:rotate(9deg)}39%,44%{transform:rotate(0deg)}49%{transform:rotate(-7deg)}72%{transform:rotate(8deg)}96%,100%{transform:rotate(0deg)}}',
        '.f1flip{animation:f1fl 8.4s ease-in-out infinite}',
        '@keyframes f1fl{0%,4.8%{transform:scaleX(-1)}5.6%{transform:scaleX(-0.42)}6.4%{transform:scaleX(0.42)}7.2%,45.5%{transform:scaleX(1)}46.4%{transform:scaleX(0.42)}47.2%{transform:scaleX(-0.42)}48.0%,100%{transform:scaleX(-1)}}',
        # CYBER KOI 2 (scale=1.10, mouth @ ±45.1px):
        # 0%-52%: Returns gracefully along upper water right->left, diving nose-first straight to Prism Right Bloom (f2x=672 -> mouth=626.9, y=226)!
        # 52%-56%: Waits nose-first on right bloom as newly processed Classified File blooms directly @ (626,226) -> bites it directly into mouth @ 55%!
        # 56.5%-58.5%: Snappy crisp flip RIGHT (scaleX(-1) -> scaleX(1)) lifting gently to (680,214)!
        # 59%-83%: Sprints rapidly rightward over arc -> docks nose-right right inside Pearl Sanctuary chalice (f2x=956 -> mouth=1001, y=228)!
        # 84%-89%: Feeds classified file cleanly into Pearl Sanctuary -> brisk flip left @ 90-92% -> glides back!
        '.f2x{animation:f2x 8.4s cubic-bezier(.38,0,.62,1) infinite}',
        '@keyframes f2x{0%{transform:translateX(940px)}26%{transform:translateX(810px)}50%,56.5%{transform:translateX(672px)}59%{transform:translateX(684px)}83%,89%{transform:translateX(956px)}100%{transform:translateX(940px)}}',
        '.f2y{animation:f2y 8.4s ease-in-out infinite}',
        '@keyframes f2y{0%{transform:translateY(166px)}26%{transform:translateY(144px)}50%,56.5%{transform:translateY(226px)}59%{transform:translateY(212px)}71%{transform:translateY(170px)}83%,89%{transform:translateY(228px)}100%{transform:translateY(166px)}}',
        '.f2rot{animation:f2r 8.4s ease-in-out infinite}',
        '@keyframes f2r{0%{transform:rotate(6deg)}26%{transform:rotate(-5deg)}50%,56.5%{transform:rotate(0deg)}59%{transform:rotate(-8deg)}75%{transform:rotate(9deg)}83%,89%{transform:rotate(0deg)}100%{transform:rotate(6deg)}}',
        '.f2flip{animation:f2fl 8.4s ease-in-out infinite}',
        '@keyframes f2fl{0%,56.5%{transform:scaleX(-1)}57.3%{transform:scaleX(-0.42)}58.1%{transform:scaleX(0.42)}59.0%,89.5%{transform:scaleX(1)}90.4%{transform:scaleX(0.42)}91.2%{transform:scaleX(-0.42)}92.2%,100%{transform:scaleX(-1)}}',
        # Inside Center Coral Prism Transformation ONLY (short clean motion from Koi 1 mouth 575 -> Center 600 -> Koi 2 waiting mouth 626!)
        '.pk-core-in{animation:pci 8.4s ease-in infinite}@keyframes pci{0%,39%{transform:translate(575px,226px) scale(.85);opacity:0}40.5%{opacity:1}45.5%{transform:translate(600px,226px) scale(1.05);opacity:1}47.5%,100%{transform:translate(600px,226px) scale(.2);opacity:0}}',
        '.pk-core-out{animation:pco 8.4s ease-out infinite}@keyframes pco{0%,46%{transform:translate(600px,226px) scale(.3);opacity:0}48.5%{transform:translate(602px,226px) scale(1.08);opacity:1}54.5%{transform:translate(626px,226px) scale(.92);opacity:1}56.5%,100%{transform:translate(626px,226px) scale(.25);opacity:0}}',
        # Stage 03 Pearl Delivery -> 3 Floating Gem Blades (1001,228 -> 1022, 198/232/266)
        '.pk-out-v{animation:pov 8.4s ease-out infinite}@keyframes pov{0%,82.5%{transform:translate(1001px,228px) scale(.5);opacity:0}84%{opacity:1}89%{transform:translate(1024px,198px) scale(.96);opacity:1}91.5%,100%{transform:translate(1028px,198px) scale(.2);opacity:0}}',
        '.pk-out-l{animation:pol 8.4s ease-out infinite}@keyframes pol{0%,83.5%{transform:translate(1001px,228px) scale(.5);opacity:0}85%{opacity:1}90%{transform:translate(1024px,232px) scale(.96);opacity:1}92.5%,100%{transform:translate(1028px,232px) scale(.2);opacity:0}}',
        '.pk-out-a{animation:poa 8.4s ease-out infinite}@keyframes poa{0%,84.5%{transform:translate(1001px,228px) scale(.5);opacity:0}86%{opacity:1}91%{transform:translate(1024px,266px) scale(.96);opacity:1}93.5%,100%{transform:translate(1028px,266px) scale(.2);opacity:0}}',
        '.bub{animation:bub 3.2s ease-in infinite}@keyframes bub{0%{transform:translate(0,0) scale(.65);opacity:0}12%{opacity:.75}50%{transform:translate(-5px,-90px) scale(.95)}95%{transform:translate(3px,-215px) scale(1.15);opacity:.15}100%{transform:translate(0,-232px) scale(1.2);opacity:0}}',
        '.wbub{animation:wb 1.8s ease-out infinite}@keyframes wb{0%{transform:translate(0,0) scale(.7);opacity:.62}100%{transform:translate(-14px,-34px) scale(1.15);opacity:0}}',
        '.mote{animation:mote 6.5s ease-in-out infinite}@keyframes mote{0%,100%{transform:translate(0,0);opacity:.18}50%{transform:translate(16px,-12px);opacity:.50}}',
        '@media (prefers-reduced-motion:reduce){*{animation:none!important}}',
    ]
    css = ''.join(css_blocks)

    b = [section_header(t, '04', 'Autonomous ML Pipeline', 'LIVE DATA BIOSPHERE')]
    b.append('<circle cx="%d" cy="29" r="3.5" fill="%s" class="live-dot"/>' % (W - 182, t['emerald']))
    b.append('<circle cx="%d" cy="29" r="3.5" fill="%s"/>' % (W - 182, t['emerald']))

    b.append(corner_ticks(tx, ty - 4, tw, th + 8, frame_stroke, size=10, sw=1.1, opacity=0.55))

    b.append('<g clip-path="url(#aqClip)">')
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#waterG)"/>' % (tx, ty, tw, th))
    b.append('<rect x="%d" y="%d" width="%d" height="68" fill="url(#topWash)"/>' % (tx, ty, tw))

    # Parallax abyssal trenches & gentle ocean current curves
    b.append('<path d="M0 294 Q220 264 460 286 T920 274 Q1080 264 1200 288 L1200 %d L0 %d Z" fill="%s" fill-opacity="0.72"/>' % (H, H, ridge_far))
    b.append('<path d="M0 318 Q280 296 600 310 T1200 314 L1200 %d L0 %d Z" fill="%s"/>' % (H, H, ridge_mid))
    b.append('<g opacity="0.12">')
    b.append('<path class="cur1" d="%s" fill="none" stroke="%s" stroke-width="1"/>' % (smooth_ribbon(138, 10, 2 * math.pi / 360.0, 0.0), accent_blue))
    b.append('<path class="cur2" d="%s" fill="none" stroke="%s" stroke-width="0.85"/>' % (smooth_ribbon(178, 12, 2 * math.pi / 360.0, 1.5), accent_green))
    b.append('</g>')

    # Overhead Living Neural Attention Canopy (bioluminescent synaptic lattice above Stage 02 Coral Sanctuary)
    in_n = [(368, 120), (354, 150), (372, 178)]
    mid_n = [(530, 108), (600, 100), (670, 108), (552, 160), (648, 160)]
    out_n = [(828, 120), (846, 150), (826, 178)]
    b.append('<g opacity="%s">' % ('0.34' if mode == 'dark' else '0.40'))
    for ix, iy in in_n:
        for mx, my in mid_n[:3]:
            cx1, cx2 = ix + 74, mx - 74
            d = 'M%d %d C%d %d %d %d %d %d' % (ix, iy, cx1, iy, cx2, my, mx, my)
            b.append('<path d="%s" fill="none" stroke="%s" stroke-width="0.85" stroke-opacity="0.45"/>' % (d, accent_blue))
            b.append('<path class="att1" d="%s" fill="none" stroke="%s" stroke-width="1.4" stroke-linecap="round"/>' % (d, accent_cyan))
    for mx, my in mid_n:
        for ox, oy in out_n:
            cx1, cx2 = mx + 74, ox - 74
            d = 'M%d %d C%d %d %d %d %d %d' % (mx, my, cx1, my, cx2, oy, ox, oy)
            b.append('<path d="%s" fill="none" stroke="%s" stroke-width="0.85" stroke-opacity="0.45"/>' % (d, accent_blue))
            b.append('<path class="att2" d="%s" fill="none" stroke="%s" stroke-width="1.4" stroke-linecap="round"/>' % (d, accent_green))
    for mx, my in mid_n[3:]:
        b.append('<line x1="%d" y1="%d" x2="600" y2="200" stroke="%s" stroke-opacity="0.38" stroke-width="0.9" stroke-dasharray="3 3"/>' % (mx, my, accent_green))
    for k, (nx_c, ny_c) in enumerate(in_n):
        b.append('<circle class="n-in" cx="%d" cy="%d" r="3.2" fill="%s" stroke="#FFFFFF" stroke-width="0.7" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, accent_blue, k * 0.12))
    for k, (nx_c, ny_c) in enumerate(mid_n):
        b.append('<circle class="n-mid" cx="%d" cy="%d" r="8.5" fill="%s" fill-opacity="0.22" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, accent_green, k * 0.08))
        b.append('<circle class="n-mid" cx="%d" cy="%d" r="3.8" fill="%s" stroke="#FFFFFF" stroke-width="0.8" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, accent_green, k * 0.10))
    for k, (nx_c, ny_c) in enumerate(out_n):
        b.append('<circle class="n-out" cx="%d" cy="%d" r="3.2" fill="%s" stroke="#FFFFFF" stroke-width="0.7" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, accent_gold, k * 0.12))
    b.append('</g>')

    # Neural Coral Prism Upward Aurora Bloom Beam & Dual Concentric Water Ripples
    b.append('<rect class="bloom-beam" x="580" y="100" width="40" height="126" rx="20" fill="url(#bloomBeam)" style="transform-origin:600px 226px"/>')
    b.append('<circle class="sonar1" cx="600" cy="226" r="56" fill="none" stroke="%s" stroke-width="1.5"/>' % accent_cyan)
    b.append('<circle class="sonar2" cx="600" cy="226" r="64" fill="none" stroke="%s" stroke-width="1.35"/>' % accent_green)

    # Volumetric rays & surface waves
    for rx, rw, r_del, r_dur in ((145, 76, 0.0, 5.2), (415, 98, -1.7, 6.0), (725, 66, -3.0, 5.0), (965, 86, -1.1, 5.7)):
        b.append(
            '<polygon class="ray" points="%d,%d %d,%d %d,%d %d,%d" fill="url(#rayG)" style="animation-delay:%.1fs;animation-duration:%.1fs"/>'
            % (rx, ty, rx + rw, ty, rx + rw + 68, ty + th, rx + 42, ty + th, r_del, r_dur)
        )
    b.append('<path class="wv2" d="%s" fill="%s" fill-opacity="0.06"/>' % (wave_path(ty + 26, 3.8), accent_green))
    b.append('<path class="wv1" d="%s" fill="%s" fill-opacity="0.07"/>' % (wave_path(ty + 28, 4.8), accent_blue))
    wave_line = wave_path(ty + 27, 4.3).split(' L1680')[0]
    b.append('<path class="wv1" d="%s" fill="none" stroke="%s" stroke-opacity="0.38" stroke-width="1.4"/>' % (wave_line, accent_blue))

    # Flanking kelp ribbons & ambient motes
    for kx, ky, kh, kl, kw, kc, kdel, kdur in (
        (42, 328, 150, 14, 13, kelp_a, -0.3, 4.4),
        (64, 330, 176, -12, 15, kelp_b, -1.4, 3.9),
        (1134, 330, 172, -14, 15, kelp_b, -2.0, 4.6),
        (1156, 332, 136, 10, 13, kelp_c, -0.5, 3.7),
    ):
        b.append(_kelp_ribbon(kx, ky, kh, kl, kw, kc + '44', t['ink'], 'kelp', kdel, kdur))
    for mx_c, my_c, mr_c, mdel in ((265, 136, 1.5, 0.0), (495, 166, 1.7, -2.1), (705, 126, 1.4, -4.3), (875, 178, 1.6, -1.5)):
        b.append('<circle class="mote" cx="%d" cy="%d" r="%.1f" fill="%s" style="animation-delay:%.1fs"/>' % (mx_c, my_c, mr_c, accent_cyan, mdel))

    # Organic Luminous Seabed Current Conduits linking all 3 reef formations
    tr_l = 'M172 312 Q365 302 558 312'
    tr_r = 'M642 312 Q825 302 1004 312'
    b.append('<path d="%s" fill="none" stroke="%s" stroke-opacity="0.26" stroke-width="1.8" stroke-linecap="round"/>' % (tr_l, accent_blue))
    b.append('<path d="%s" fill="none" stroke="%s" stroke-opacity="0.26" stroke-width="1.8" stroke-linecap="round"/>' % (tr_r, accent_green))
    b.append('<path class="fiber-a" d="%s" fill="none" stroke="%s" stroke-width="2.5" stroke-linecap="round"/>' % (tr_l, accent_cyan))
    b.append('<path class="fiber-b" d="%s" fill="none" stroke="%s" stroke-width="2.5" stroke-linecap="round"/>' % (tr_r, accent_green))

    # =========================================================================
    # FORMATION 01 (LEFT, cx=136): SAPPHIRE VECTOR CRYSTAL REEF (ZERO MACHINES!)
    # =========================================================================
    b.append('<circle class="led1" cx="152" cy="240" r="52" fill="url(#auraBlue)"/>')
    # Sculpted basalt reef stones
    b.append('<polygon points="82,318 112,286 154,294 176,318" fill="%s" stroke="%s" stroke-width="0.9"/>' % (stone_col, stone_stroke))
    b.append('<polygon points="112,286 134,296 154,294" fill="%s" fill-opacity="0.45"/>' % stone_hi)
    # Towering glowing sapphire quartz crystals
    b.append(_crystal_cluster(132, 300, [(-18, 42, 16), (-2, 68, 20), (14, 54, 17), (28, 38, 14)], crystal_a1, crystal_a2, stone_stroke))
    # Subtle crystal sea-fan frond behind crystal
    b.append(_coral_branch(114, 298, True, accent_blue, accent_cyan, 'kelp', -1.1))
    # Queued Source File levitating peacefully right at (172, 226) -> Blue Fish swims right up to bite it with its mouth!
    b.append('<g class="q-file">%s</g>' % _file_card(accent_blue, paper_in, accent_blue, scale=0.88))

    # =========================================================================
    # FORMATION 02 (CENTER, cx=600): BIOLUMINESCENT NEURAL CORAL SANCTUARY & PRISM
    # =========================================================================
    b.append('<circle class="prism-bloom" cx="600" cy="226" r="68" fill="url(#auraGreen)"/>')
    # Smooth obsidian terraced river reef stone bed
    b.append('<polygon points="530,320 554,296 646,296 670,320" fill="%s" stroke="%s" stroke-width="0.95"/>' % (stone_col, stone_stroke))
    b.append('<polygon points="554,296 588,302 646,296 620,288 580,288" fill="%s" fill-opacity="0.45"/>' % stone_hi)
    # Graceful symmetrical sea-fan coral framing the floating Neural Prism (pure nature, ZERO machinery!)
    b.append(_coral_branch(564, 298, True, coral_stem, accent_cyan, 'kelp', -0.4))
    b.append(_coral_branch(636, 298, False, coral_stem, coral_tip, 'kelp', -1.7))
    # Subtle bioluminescent glowing coral polyps along base crest
    for px_c, py_c, pr_c, pcol_c in ((574, 294, 2.2, accent_blue), (588, 291, 2.5, accent_cyan), (600, 290, 2.8, accent_green), (612, 291, 2.5, accent_gold), (626, 294, 2.2, accent_green)):
        b.append('<circle cx="%d" cy="%d" r="%.1f" fill="%s"/>' % (px_c, py_c, pr_c, pcol_c))

    # Floating Aurora Light Ripples & Levitating Faceted Neural Prism (cx=600, cy=226)
    b.append('<circle class="aurora1" cx="600" cy="226" r="40" fill="none" stroke="%s" stroke-width="1.25" stroke-dasharray="28 16 10 16" stroke-opacity="0.68"/>' % accent_blue)
    b.append('<circle class="aurora2" cx="600" cy="226" r="30" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="20 12" stroke-opacity="0.72"/>' % accent_green)
    b.append('<g class="prism-float">')
    b.append('<polygon points="600,204 618,226 600,248 582,226" fill="%s" fill-opacity="0.42" stroke="%s" stroke-width="1.2"/>' % (gem_glass, accent_cyan))
    b.append('<polygon points="600,204 618,226 600,248" fill="%s" fill-opacity="0.34"/>' % crystal_g1)
    b.append('<polygon points="600,213 610,226 600,239 590,226" fill="%s" fill-opacity="0.42" stroke="#FFFFFF" stroke-width="0.9"/>' % accent_green)
    b.append('</g>')

    # =========================================================================
    # FORMATION 03 (RIGHT, cx=1048): PEARL-CORAL SANCTUARY & FLOATING VEC/LLM/API GEMS
    # =========================================================================
    b.append('<circle class="led3" cx="1044" cy="236" r="54" fill="url(#auraGold)"/>')
    # Right reef basalt terrace & jade crystal spire cluster
    b.append('<polygon points="994,318 1022,288 1078,292 1106,318" fill="%s" stroke="%s" stroke-width="0.9"/>' % (stone_col, stone_stroke))
    b.append(_crystal_cluster(1062, 300, [(-14, 34, 12), (4, 52, 16), (20, 40, 14)], crystal_g1, crystal_g2, stone_stroke))
    b.append(_coral_branch(1082, 298, False, coral_stem, accent_gold, 'kelp', -1.3))
    # Subtle glowing Pearl Chalice reception halo on left edge where Koi 2 delivers @ (1001, 228)
    b.append('<ellipse cx="1001" cy="228" rx="9" ry="15" fill="%s" fill-opacity="0.16" stroke="%s" stroke-width="1.15" stroke-opacity="0.72"/>' % (accent_green, accent_green))

    # 3 Translucent Floating Pearl-Glass Gem Plaques rising above the right crystal sanctuary (zero steel/box look!)
    for by_b, bcol_b, blab_b, bcls_b in (
        (186, accent_green, 'VEC', 'blade1'),
        (220, accent_gold, 'LLM', 'blade2'),
        (254, accent_blue, 'API', 'blade3'),
    ):
        b.append('<g class="%s">' % bcls_b)
        b.append('<rect x="1018" y="%d" width="58" height="24" rx="12" fill="%s" fill-opacity="0.72" stroke="%s" stroke-width="1.05"/>' % (by_b, gem_glass, bcol_b))
        b.append('<circle cx="1028" cy="%d" r="2.8" fill="%s"/>' % (by_b + 12, bcol_b))
        b.append(mono_text(1051, by_b + 15.2, blab_b, 8.2, bcol_b, 'middle'))
        b.append('</g>')

    # Center Neural Prism Transformation (Koi 1 mouth 575 -> Center 600 -> Koi 2 waiting mouth 626!)
    b.append('<g class="pk-core-in">%s</g>' % _file_card(accent_blue, paper_in, accent_blue, scale=0.86))
    b.append('<g class="pk-core-out">%s</g>' % _file_card(accent_green, paper_out, accent_green, accent2=accent_gold, classified=True, scale=0.90))

    # Mouth-held files locked straight onto Fish 1 & Fish 2 jaws
    f1_mouth = _file_card(accent_blue, paper_in, accent_blue, scale=0.84)
    f2_mouth = _file_card(accent_green, paper_out, accent_green, accent2=accent_gold, classified=True, scale=0.88)

    # CYBER KOI 2 (Emerald Output Koi: dives mouth-first into (626,226) -> grabs classified file -> sprints right -> deposits @ (1001,228))
    f2_markup = _cyber_koi(
        'f2B', 'f2F', t['surface'], '#0D1117', f2_crest, f2_circ,
        (accent_gold, accent_green, accent_gold, accent_blue), f2_mouth,
        scale=1.10, tail_cls='tail2', pec_cls='pec1', dor_cls='dor1',
        core_cls='f2-core', wake_cls='f2-wake', mouth_cls='f2-mouth', variant='emerald',
    )
    b.append('<g class="f2x"><g class="f2y">')
    b.append('<g class="f2rot"><g class="f2flip">%s</g></g>' % f2_markup)
    b.append('<circle class="wbub" cx="0" cy="-6" r="1.7" fill="none" stroke="%s" stroke-opacity="0.6" stroke-width="0.8"/>' % bubble_stroke)
    b.append('</g></g>')

    # CYBER KOI 1 (Sapphire Ingest Koi: swims nose-left to (171,226) -> bites raw file straight off crystal tip -> sprints right -> feeds Prism @ (575,226))
    f1_markup = _cyber_koi(
        'f1B', 'f1F', '#FFFFFF', '#0D1117', f1_crest, f1_circ,
        (accent_blue, accent_blue, accent_cyan, accent_blue), f1_mouth,
        scale=1.18, tail_cls='tail1', pec_cls='pec1', dor_cls='dor1',
        core_cls='f1-core', wake_cls='f1-wake', mouth_cls='f1-mouth', variant='sapphire',
    )
    b.append('<g class="f1x"><g class="f1y">')
    b.append('<g class="f1rot"><g class="f1flip">%s</g></g>' % f1_markup)
    b.append('<circle class="wbub" cx="0" cy="-8" r="2.0" fill="none" stroke="%s" stroke-opacity="0.65" stroke-width="0.9" style="animation-delay:-0.7s"/>' % bubble_stroke)
    b.append('</g></g>')

    # Output Delivery Gems cascading cleanly from Koi 2 mouth (1001,228) -> VEC / LLM / API pearl plaques
    b.append('<g class="pk-out-v">%s</g>' % _shard(accent_green, accent_green, 4.3, 'diamond'))
    b.append('<g class="pk-out-l">%s</g>' % _shard(accent_gold, accent_gold, 4.1, 'tri'))
    b.append('<g class="pk-out-a">%s</g>' % _shard(accent_blue, accent_blue, 3.9, 'hex'))

    # Recessed Floor Contour & Minimal Architectural Classifications
    b.append('<path d="M0 326 Q280 318 600 322 T1200 326 L1200 %d L0 %d Z" fill="%s"/>' % (H, H, floor_fill))
    b.append('<line x1="242" x2="486" y1="346" y2="346" stroke="%s" stroke-opacity="0.30" stroke-width="0.95" stroke-dasharray="3 3"/>' % accent_blue)
    b.append('<line x1="714" x2="936" y1="346" y2="346" stroke="%s" stroke-opacity="0.30" stroke-width="0.95" stroke-dasharray="3 3"/>' % accent_green)

    for sx_c, dx_led, slabel, scol, scls in (
        (152, 82, '01 · VECTOR CORPUS', accent_blue, 'led1'),
        (604, 514, '02 · NEURAL SYNTHESIS', accent_green, 'led2'),
        (1048, 956, '03 · CLASSIFIED OUTPUT', accent_gold, 'led3'),
    ):
        b.append('<circle class="%s" cx="%d" cy="345.5" r="2.7" fill="%s"/>' % (scls, dx_led, scol))
        b.append(mono_text(sx_c, 349, slabel, 8.8, t['ink2'], 'middle', extra=' style="letter-spacing:1.05px"'))

    # Natural rising reef oxygen bubbles
    for bx, by, br, bdel, bdur in (
        (124, 240, 2.0, 0.0, 3.0), (144, 232, 2.7, -1.1, 3.4),
        (580, 238, 1.9, -0.4, 3.1), (620, 238, 2.5, -1.7, 3.5),
        (1054, 248, 2.0, -0.8, 3.2), (1076, 252, 2.6, -2.2, 3.6),
    ):
        b.append(
            '<circle class="bub" cx="%d" cy="%d" r="%.1f" fill="%s" fill-opacity="0.14" '
            'stroke="%s" stroke-opacity="0.68" stroke-width="1" style="animation-delay:%.1fs;animation-duration:%.1fs"/>'
            % (bx, by, br, bubble_stroke, bubble_stroke, bdel, bdur)
        )

    for dy_t in (122, 174, 226, 278):
        b.append('<line x1="8" x2="15" y1="%d" y2="%d" stroke="%s" stroke-opacity="0.28" stroke-width="1"/>' % (dy_t, dy_t, t['muted']))
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#glassSheen)"/>' % (tx, ty, tw, th))
    b.append('</g>')

    b.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="14" fill="none" stroke="%s" stroke-width="1.15"/>'
             % (tx + 0.5, ty + 0.5, tw - 1, th - 1, frame_stroke))
    b.append('<rect x="32" y="%d" width="%d" height="3" rx="1.5" fill="%s" stroke="%s" stroke-width="0.7"/>' % (ty + th + 2, W - 64, plinth_bg, frame_stroke))

    return svg(H, '04 Autonomous ML Pipeline organic coral biosphere aquarium showing cyber-koi physically retrieving and transferring files through a living neural prism.', ''.join(b), css, defs, gap=0)
