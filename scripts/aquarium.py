"""Dual-theme 10x next-gen architectural aquarium integrated natively into the profile grid.

Features Section 04 luxury header matching 01/02/03, seamless panoramic obsidian/crystal
glass biosphere enclosure, levitating open-frame sci-fi stations (Ingest Holo-Pod ->
3D Dual-Gyroscope Quantum RAG/LLM Reactor -> Floating VEC/LLM/API Hologram Blades),
and two sculpted fast-moving cyber-silk koi (8.4s synchronized cycle) physically carrying
folded glowing documents in their mouths across dynamic underwater currents.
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


def _file_card(stroke_col, paper_fill, halo_col, accent2=None, classified=False, scale=1.0):
    """Sleek holographic folded file document carried visibly in fish jaws and reactors."""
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
        '<circle cx="0" cy="0" r="14" fill="%s" fill-opacity="0.24"/>'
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
    """Geometric output pulse shard (Vector / LLM / API classification shapes)."""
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
        # Flowing twin ribbon veil tail
        tail_upper = 'M-33 -1.6 C-46 -15 -62 -20 -72 -12 C-62 -5 -55 -2 -49 0 Z'
        tail_lower = 'M-33 2.0 C-46 15 -62 20 -72 12 C-62 5 -55 2 -49 0 Z'
        tail_mid = 'M-34 -1.4 C-46 -6 -57 -4 -61 0 C-57 4 -46 6 -34 1.4 Z'
        tail_rays = 'M-35 -1 L-66 -11.5 M-35 0 L-58 0 M-35 1 L-66 11.5'
        mouth_x, mouth_y = 48.0, 0.5
        interior = (
            '<path d="M25 -8.5 C13 -11 4 -6 6 1.5 C8 6.5 18 6.8 25 1.8 C29 -2.2 28 -7.8 25 -8.5 Z" fill="%s" fill-opacity="0.28"/>'
            '<path d="M-4 -9.5 C-14 -8.5 -19 -3 -15 2.5 C-11 5.5 -2 3.8 0 -1.5 C1 -5.8 -1 -9 -4 -9.5 Z" fill="%s" fill-opacity="0.22"/>'
            # Sculpted cybernetic optical ribs + glowing dorsal vein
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
        mouth_x, mouth_y = 41.0, 0.5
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
    """Build Section 04: Merged-theme next-gen holographic biosphere & cyber-koi ML pipeline."""
    H = 382
    tx, ty, tw, th = 1, 66, W - 2, H - 78  # 1198 x 304 enclosure directly below Section 04 header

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
        floor_fill = '#131B26'
        pod_bg = '#161B22'
        pod_glass = '#0C1624'
        pod_stroke = '#38465A'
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
        pod_bg = '#F6F8FA'
        pod_glass = '#E2EDF9'
        pod_stroke = '#8FA4BC'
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
        '<linearGradient id="holoCone" x1="0" x2="0" y1="1" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.46"/><stop offset="0.55" stop-color="%s" stop-opacity="0.16"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<radialGradient id="auraBlue" cx="0.5" cy="0.5" r="0.5">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.46"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</radialGradient>'
        '<radialGradient id="auraGreen" cx="0.5" cy="0.5" r="0.5">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.50"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</radialGradient>'
        '<radialGradient id="auraGold" cx="0.5" cy="0.5" r="0.5">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.42"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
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

    # 8.4-second high-velocity GPU-only choreography (zero CPU filter lag)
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
        '.float-pod{animation:fpod 3.2s ease-in-out infinite}@keyframes fpod{0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}',
        # Holographic Attention Lattice & Quantum Gyroscope Reactor (8.4s cycle)
        '.att1{stroke-dasharray:16 164;animation:att1 2.8s linear infinite}@keyframes att1{from{stroke-dashoffset:180}to{stroke-dashoffset:0}}',
        '.att2{stroke-dasharray:14 146;animation:att2 2.1s linear infinite}@keyframes att2{from{stroke-dashoffset:160}to{stroke-dashoffset:0}}',
        '.n-in{animation:nin 8.4s ease-in-out infinite}@keyframes nin{0%,100%{opacity:.32}8%,26%{opacity:1}}',
        '.n-mid{animation:nmid 8.4s ease-in-out infinite}@keyframes nmid{0%,39%{opacity:.28}46%,58%{opacity:1}66%,100%{opacity:.28}}',
        '.n-out{animation:nout 8.4s ease-in-out infinite}@keyframes nout{0%,72%{opacity:.30}80%,94%{opacity:1}98%,100%{opacity:.30}}',
        '.gyro1{transform-box:fill-box;transform-origin:center;animation:g1 2.4s linear infinite}@keyframes g1{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}',
        '.gyro2{transform-box:fill-box;transform-origin:center;animation:g2 3.2s linear infinite}@keyframes g2{from{transform:rotate(360deg)}to{transform:rotate(0deg)}}',
        '.gyro-tilt{transform-box:fill-box;transform-origin:center;animation:gtilt 4.2s ease-in-out infinite}@keyframes gtilt{0%,100%{transform:rotate(-24deg) scaleY(.92)}50%{transform:rotate(24deg) scaleY(1.02)}}',
        '.core-glow{animation:cglow 8.4s ease-in-out infinite}@keyframes cglow{0%,38%{opacity:.22}46%,57%{opacity:1}65%,100%{opacity:.22}}',
        '.holo-beam{animation:hbeam 8.4s ease-out infinite}@keyframes hbeam{0%,42%{opacity:0;transform:scaleY(.25)}48%{opacity:.95;transform:scaleY(1.0)}60%,100%{opacity:0;transform:scaleY(1.06)}}',
        '.sonar-ring{transform-box:fill-box;transform-origin:center;animation:sring 8.4s cubic-bezier(.16,1,.3,1) infinite}@keyframes sring{0%,43%{transform:scale(.22);opacity:0}47%{opacity:.92}64%{transform:scale(1.52);opacity:0}100%{opacity:0}}',
        '.eq1{transform-box:fill-box;transform-origin:bottom center;animation:eq1 8.4s ease-in-out infinite}@keyframes eq1{0%,40%,62%,100%{transform:scaleY(.32)}46%{transform:scaleY(1.0)}51%{transform:scaleY(.54)}56%{transform:scaleY(.92)}}',
        '.eq2{transform-box:fill-box;transform-origin:bottom center;animation:eq2 8.4s ease-in-out infinite}@keyframes eq2{0%,41%,62%,100%{transform:scaleY(.42)}47%{transform:scaleY(.68)}52%{transform:scaleY(1.0)}57%{transform:scaleY(.60)}}',
        # Station LEDs & Levitating Hologram Blades (VEC / LLM / API)
        '.led1{animation:l1 8.4s ease-in-out infinite}@keyframes l1{0%,14%{opacity:1}24%,100%{opacity:.34}}',
        '.led2{animation:l2 8.4s ease-in-out infinite}@keyframes l2{0%,39%{opacity:.34}45%,58%{opacity:1}66%,100%{opacity:.34}}',
        '.led3{animation:l3 8.4s ease-in-out infinite}@keyframes l3{0%,80%{opacity:.34}85%,96%{opacity:1}100%{opacity:.34}}',
        '.blade1{animation:b1 8.4s ease-in-out infinite}@keyframes b1{0%,80%{opacity:.52}85%,95%{opacity:1}99%,100%{opacity:.52}}',
        '.blade2{animation:b2 8.4s ease-in-out infinite}@keyframes b2{0%,82%{opacity:.52}87%,96%{opacity:1}99%,100%{opacity:.52}}',
        '.blade3{animation:b3 8.4s ease-in-out infinite}@keyframes b3{0%,84%{opacity:.52}89%,97%{opacity:1}99%,100%{opacity:.52}}',
        # Seabed Optical Conduit Lasers (8.4s)
        '.fiber-a{stroke-dasharray:26 280;animation:fiba 8.4s linear infinite}@keyframes fiba{0%,9%{stroke-dashoffset:306;opacity:0}13%{opacity:1}40%{stroke-dashoffset:-306;opacity:1}44%,100%{stroke-dashoffset:-306;opacity:0}}',
        '.fiber-b{stroke-dasharray:26 280;animation:fibb 8.4s linear infinite}@keyframes fibb{0%,56%{stroke-dashoffset:306;opacity:0}60%{opacity:1}84%{stroke-dashoffset:-306;opacity:1}88%,100%{stroke-dashoffset:-306;opacity:0}}',
        # Rapid Cyber-Silk Koi Tail/Fin Propulsion
        '.tail1{animation:tail1 .34s ease-in-out infinite}@keyframes tail1{0%,100%{transform:scaleX(1) skewY(-5deg)}50%{transform:scaleX(.66) skewY(6deg)}}',
        '.tail2{animation:tail2 .29s ease-in-out infinite}@keyframes tail2{0%,100%{transform:scaleX(1) skewY(5deg)}50%{transform:scaleX(.64) skewY(-6deg)}}',
        '.pec1{animation:pec1 .50s ease-in-out infinite}@keyframes pec1{0%,100%{transform:rotate(0deg)}50%{transform:rotate(17deg)}}',
        '.dor1{animation:dor1 .68s ease-in-out infinite}@keyframes dor1{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.80)}}',
        # Mouth Files (locked crisp to jaws during carry sprints) & Speed Slipstreams
        '.f1-mouth{transform-box:fill-box;transform-origin:center;animation:f1m 8.4s linear infinite}@keyframes f1m{0%,7%{transform:scale(.4);opacity:0}9%,39%{transform:scale(1);opacity:1}41%,100%{transform:scale(.4);opacity:0}}',
        '.f2-mouth{transform-box:fill-box;transform-origin:center;animation:f2m 8.4s linear infinite}@keyframes f2m{0%,54%{transform:scale(.4);opacity:0}56%,84%{transform:scale(1);opacity:1}86%,100%{transform:scale(.4);opacity:0}}',
        '.f1-core{animation:f1c 8.4s ease-in-out infinite}@keyframes f1c{0%,5%{opacity:.18}10%,41%{opacity:1}45%,100%{opacity:.18}}',
        '.f1-wake{animation:f1w 8.4s ease-in-out infinite}@keyframes f1w{0%,9%{opacity:0}13%,39%{opacity:.95}43%,100%{opacity:0}}',
        '.f2-core{animation:f2c 8.4s ease-in-out infinite}@keyframes f2c{0%,52%{opacity:.18}57%,85%{opacity:1}89%,100%{opacity:.18}}',
        '.f2-wake{animation:f2w 8.4s ease-in-out infinite}@keyframes f2w{0%,57%{opacity:0}61%,84%{opacity:.95}88%,100%{opacity:0}}',
        # CYBER KOI 1 (scale=1.18, mouth @ +56.6px):
        # Docks right at Floating Cryo-Pod (238,200 -> mouth @ 295), sprints swooping up->down into Left Reactor Iris (476,246 -> mouth @ 532)
        '.f1x{animation:f1x 8.4s cubic-bezier(.38,0,.62,1) infinite}',
        '@keyframes f1x{0%,9%{transform:translateX(238px)}24%{transform:translateX(356px)}38%,44%{transform:translateX(476px)}49%{transform:translateX(440px)}72%{transform:translateX(312px)}94%,100%{transform:translateX(238px)}}',
        '.f1y{animation:f1y 8.4s ease-in-out infinite}',
        '@keyframes f1y{0%,9%{transform:translateY(210px)}24%{transform:translateY(172px)}38%,44%{transform:translateY(246px)}49%{transform:translateY(174px)}72%{transform:translateY(148px)}94%,100%{transform:translateY(210px)}}',
        '.f1rot{animation:f1r 8.4s ease-in-out infinite}',
        '@keyframes f1r{0%,9%{transform:rotate(0deg)}21%{transform:rotate(-8deg)}31%{transform:rotate(10deg)}38%,44%{transform:rotate(0deg)}49%{transform:rotate(-6deg)}72%{transform:rotate(5deg)}94%,100%{transform:rotate(0deg)}}',
        '.f1flip{animation:f1fl 8.4s ease-in-out infinite}',
        '@keyframes f1fl{0%,45.0%{transform:scaleX(1)}46.0%{transform:scaleX(0.42)}46.8%{transform:scaleX(-0.42)}47.8%,94.5%{transform:scaleX(-1)}95.5%{transform:scaleX(-0.42)}96.3%{transform:scaleX(0.42)}97.5%,100%{transform:scaleX(1)}}',
        # CYBER KOI 2 (scale=1.10, mouth @ ±45px):
        # Docks LEFT outside Right Reactor Ejection Iris (714,246 -> mouth @ 669), grabs classified file -> snappy 0.16s flip right ->
        # swoops fast over arc -> docks RIGHT at Stage 03 Holo Dish (956,246 -> mouth @ 1001)!
        '.f2x{animation:f2x 8.4s cubic-bezier(.38,0,.62,1) infinite}',
        '@keyframes f2x{0%{transform:translateX(954px)}24%{transform:translateX(838px)}50%,57%{transform:translateX(714px)}60%{transform:translateX(732px)}83%,89%{transform:translateX(956px)}100%{transform:translateX(954px)}}',
        '.f2y{animation:f2y 8.4s ease-in-out infinite}',
        '@keyframes f2y{0%{transform:translateY(162px)}24%{transform:translateY(144px)}50%,57%{transform:translateY(246px)}60%{transform:translateY(230px)}71%{transform:translateY(176px)}83%,89%{transform:translateY(246px)}100%{transform:translateY(162px)}}',
        '.f2rot{animation:f2r 8.4s ease-in-out infinite}',
        '@keyframes f2r{0%{transform:rotate(5deg)}24%{transform:rotate(-5deg)}50%,57%{transform:rotate(0deg)}60%{transform:rotate(-8deg)}77%{transform:rotate(9deg)}83%,89%{transform:rotate(0deg)}100%{transform:rotate(5deg)}}',
        '.f2flip{animation:f2fl 8.4s ease-in-out infinite}',
        '@keyframes f2fl{0%,56.8%{transform:scaleX(-1)}57.6%{transform:scaleX(-0.42)}58.4%{transform:scaleX(0.42)}59.2%,89.5%{transform:scaleX(1)}90.4%{transform:scaleX(0.42)}91.2%{transform:scaleX(-0.42)}92.2%,100%{transform:scaleX(-1)}}',
        # Stage 01 Holo-Pod -> Koi 1 Mouth (184,218) -> (295,210)
        '.pk-load{animation:plf 8.4s ease-out infinite}@keyframes plf{0%,1%{transform:translate(184px,218px) scale(.55);opacity:0}3%{opacity:1}8%{transform:translate(295px,210px) scale(.92);opacity:1}10%,100%{transform:translate(298px,210px) scale(.3);opacity:0}}',
        # Koi 1 Mouth (532,246) -> inside Quantum Gyro Core (566 -> 600)
        '.pk-drop{animation:pdf 8.4s ease-in infinite}@keyframes pdf{0%,38%{transform:translate(532px,246px) scale(.92);opacity:0}40%{opacity:1}44.5%{transform:translate(568px,246px) scale(.86);opacity:1}46%,100%{transform:translate(578px,246px) scale(.3);opacity:0}}',
        # Inside Reactor Core Transformation (568 -> 600 -> 642) [43%-53%]
        '.pk-core-in{animation:pci 8.4s linear infinite}@keyframes pci{0%,43%{transform:translate(566px,246px) scale(.5);opacity:0}45%{transform:translate(584px,246px) scale(.95);opacity:1}48%{transform:translate(600px,246px) scale(1.08);opacity:1}49.5%,100%{transform:translate(600px,246px) scale(.2);opacity:0}}',
        '.pk-core-out{animation:pco 8.4s linear infinite}@keyframes pco{0%,47.5%{transform:translate(600px,246px) scale(.4);opacity:0}49%{transform:translate(602px,246px) scale(1.08);opacity:1}52.5%{transform:translate(642px,246px) scale(.94);opacity:1}54%,100%{transform:translate(652px,246px) scale(.2);opacity:0}}',
        # Right Portal -> Koi 2 Mouth (644 -> 669,246) [51%-57%]
        '.pk-disp{animation:pds 8.4s ease-out infinite}@keyframes pds{0%,51%{transform:translate(644px,246px) scale(.6);opacity:0}52.5%{opacity:1}56%{transform:translate(669px,246px) scale(.90);opacity:1}57.5%,100%{transform:translate(673px,246px) scale(.3);opacity:0}}',
        # Koi 2 Mouth (1001,246) -> Floating VEC/LLM/API Hologram Blades (1016, 208/240/272)
        '.pk-out-v{animation:pov 8.4s ease-out infinite}@keyframes pov{0%,82.5%{transform:translate(1001px,246px) scale(.5);opacity:0}84%{opacity:1}89%{transform:translate(1018px,208px) scale(.96);opacity:1}91.5%,100%{transform:translate(1022px,208px) scale(.2);opacity:0}}',
        '.pk-out-l{animation:pol 8.4s ease-out infinite}@keyframes pol{0%,83.5%{transform:translate(1001px,246px) scale(.5);opacity:0}85%{opacity:1}90%{transform:translate(1018px,240px) scale(.96);opacity:1}92.5%,100%{transform:translate(1022px,240px) scale(.2);opacity:0}}',
        '.pk-out-a{animation:poa 8.4s ease-out infinite}@keyframes poa{0%,84.5%{transform:translate(1001px,246px) scale(.5);opacity:0}86%{opacity:1}91%{transform:translate(1018px,272px) scale(.96);opacity:1}93.5%,100%{transform:translate(1022px,272px) scale(.2);opacity:0}}',
        # Fast nano-plankton & bubbles
        '.bub{animation:bub 3.2s ease-in infinite}@keyframes bub{0%{transform:translate(0,0) scale(.65);opacity:0}12%{opacity:.75}50%{transform:translate(-5px,-90px) scale(.95)}95%{transform:translate(3px,-215px) scale(1.15);opacity:.15}100%{transform:translate(0,-232px) scale(1.2);opacity:0}}',
        '.wbub{animation:wb 1.8s ease-out infinite}@keyframes wb{0%{transform:translate(0,0) scale(.7);opacity:.62}100%{transform:translate(-14px,-34px) scale(1.15);opacity:0}}',
        '.mote{animation:mote 6.5s ease-in-out infinite}@keyframes mote{0%,100%{transform:translate(0,0);opacity:.18}50%{transform:translate(16px,-12px);opacity:.50}}',
        '@media (prefers-reduced-motion:reduce){*{animation:none!important}}',
    ]
    css = ''.join(css_blocks)

    # Start with native Section 04 Architectural Header (100% matched to 01, 02, 03!)
    b = [section_header(t, '04', 'Autonomous ML Pipeline', 'LIVE DATA BIOSPHERE')]
    b.append('<circle cx="%d" cy="29" r="3.5" fill="%s" class="live-dot"/>' % (W - 182, t['emerald']))
    b.append('<circle cx="%d" cy="29" r="3.5" fill="%s"/>' % (W - 182, t['emerald']))

    # Outer architectural corner brackets around panoramic aquarium frame
    b.append(corner_ticks(tx, ty - 4, tw, th + 8, frame_stroke, size=10, sw=1.1, opacity=0.55))

    b.append('<g clip-path="url(#aqClip)">')
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#waterG)"/>' % (tx, ty, tw, th))
    b.append('<rect x="%d" y="%d" width="%d" height="68" fill="url(#topWash)"/>' % (tx, ty, tw))

    # Subtle curved glass lab dome ribs across rear water wall (architectural lab biosphere!)
    for rx_arc in (240, 600, 960):
        b.append(
            '<path d="M%d %d Q%d %d %d %d" fill="none" stroke="%s" stroke-opacity="0.06" stroke-width="1.2"/>'
            % (rx_arc - 150, ty + th, rx_arc, ty + 14, rx_arc + 150, ty + th, accent_blue)
        )

    # Parallax abyssal terrain ridges & ambient water current ribbons
    b.append('<path d="M0 294 Q220 264 460 286 T920 274 Q1080 264 1200 288 L1200 %d L0 %d Z" fill="%s" fill-opacity="0.72"/>' % (H, H, ridge_far))
    b.append('<path d="M0 318 Q280 296 600 310 T1200 314 L1200 %d L0 %d Z" fill="%s"/>' % (H, H, ridge_mid))
    b.append('<g opacity="0.12">')
    b.append('<path class="cur1" d="%s" fill="none" stroke="%s" stroke-width="1"/>' % (smooth_ribbon(138, 10, 2 * math.pi / 360.0, 0.0), accent_blue))
    b.append('<path class="cur2" d="%s" fill="none" stroke="%s" stroke-width="0.85"/>' % (smooth_ribbon(178, 12, 2 * math.pi / 360.0, 1.5), accent_green))
    b.append('</g>')

    # Overhead Holographic Transformer Attention Graph (x=350..850, y=104..192)
    in_n = [(368, 122), (354, 152), (372, 180)]
    mid_n = [(530, 110), (600, 102), (670, 110), (552, 162), (648, 162)]
    out_n = [(828, 122), (846, 152), (826, 180)]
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

    # Quantum Reactor Upward Holographic Projection Beam + Expanding Sonar Ring
    b.append('<rect class="holo-beam" x="580" y="102" width="40" height="106" rx="20" fill="url(#holoCone)" style="transform-origin:600px 206px"/>')
    b.append('<circle class="sonar-ring" cx="600" cy="246" r="56" fill="none" stroke="%s" stroke-width="1.5"/>' % accent_green)

    # Volumetric rays + dual surface meniscus wave
    for rx, rw, r_del, r_dur in ((145, 76, 0.0, 5.2), (415, 98, -1.7, 6.0), (725, 66, -3.0, 5.0), (965, 86, -1.1, 5.7)):
        b.append(
            '<polygon class="ray" points="%d,%d %d,%d %d,%d %d,%d" fill="url(#rayG)" style="animation-delay:%.1fs;animation-duration:%.1fs"/>'
            % (rx, ty, rx + rw, ty, rx + rw + 68, ty + th, rx + 42, ty + th, r_del, r_dur)
        )
    b.append('<path class="wv2" d="%s" fill="%s" fill-opacity="0.06"/>' % (wave_path(ty + 26, 3.8), accent_green))
    b.append('<path class="wv1" d="%s" fill="%s" fill-opacity="0.07"/>' % (wave_path(ty + 28, 4.8), accent_blue))
    wave_line = wave_path(ty + 27, 4.3).split(' L1680')[0]
    b.append('<path class="wv1" d="%s" fill="none" stroke="%s" stroke-opacity="0.38" stroke-width="1.4"/>' % (wave_line, accent_blue))

    # Flanking bio-kelp ribbons & motes
    for kx, ky, kh, kl, kw, kc, kdel, kdur in (
        (46, 328, 146, 14, 13, kelp_a, -0.3, 4.4),
        (70, 330, 174, -12, 15, kelp_b, -1.4, 3.9),
        (1130, 330, 168, -14, 15, kelp_b, -2.0, 4.6),
        (1152, 332, 132, 10, 13, kelp_c, -0.5, 3.7),
    ):
        b.append(_kelp_ribbon(kx, ky, kh, kl, kw, kc + '44', t['ink'], 'kelp', kdel, kdur))
    for mx_c, my_c, mr_c, mdel in ((265, 136, 1.5, 0.0), (495, 166, 1.7, -2.1), (705, 126, 1.4, -4.3), (875, 178, 1.6, -1.5)):
        b.append('<circle class="mote" cx="%d" cy="%d" r="%.1f" fill="%s" style="animation-delay:%.1fs"/>' % (mx_c, my_c, mr_c, accent_cyan, mdel))

    # Seabed Fiber-Optic Conduit Trunk across all 3 stations
    tr_l = 'M198 312 Q370 302 544 312'
    tr_r = 'M656 312 Q832 302 1002 312'
    b.append('<path d="%s" fill="none" stroke="%s" stroke-opacity="0.28" stroke-width="2" stroke-linecap="round"/>' % (tr_l, accent_blue))
    b.append('<path d="%s" fill="none" stroke="%s" stroke-opacity="0.28" stroke-width="2" stroke-linecap="round"/>' % (tr_r, accent_green))
    b.append('<path class="fiber-a" d="%s" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>' % (tr_l, accent_cyan))
    b.append('<path class="fiber-b" d="%s" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>' % (tr_r, accent_green))

    # =========================================================================
    # STATION 01 (LEFT, cx=152): LEVITATING CRYO-GLASS VECTOR CAPSULE
    # =========================================================================
    b.append('<ellipse cx="152" cy="312" rx="44" ry="8" fill="%s" stroke="%s" stroke-width="1"/>' % (pod_bg, pod_stroke))
    b.append('<ellipse cx="152" cy="312" rx="30" ry="4.5" fill="%s" fill-opacity="0.24"/>' % accent_blue)
    b.append('<circle class="led1" cx="152" cy="242" r="46" fill="url(#auraBlue)"/>')
    # Magnetic anti-gravity levitation field cleanly connecting capsule floor (y=282) to ring pedestal (y=312)
    b.append('<polygon points="124,280 180,280 192,312 112,312" fill="url(#holoCone)" fill-opacity="0.48"/>')
    b.append('<g class="float-pod">')
    b.append('<rect x="122" y="196" width="60" height="86" rx="14" fill="%s" fill-opacity="0.56" stroke="%s" stroke-width="1.1"/>' % (pod_glass, accent_blue))
    # Cap rings top & bottom cleanly enclosing RAW · QUEUE badge
    b.append('<ellipse cx="152" cy="196" rx="30" ry="8.5" fill="%s" stroke="%s" stroke-width="1"/>' % (pod_bg, pod_stroke))
    b.append('<ellipse cx="152" cy="280" rx="28" ry="6" fill="%s" stroke="%s" stroke-width="1"/>' % (pod_bg, pod_stroke))
    b.append(mono_text(152, 198.5, 'RAW · QUEUE', 6.6, accent_cyan, 'middle'))
    # Floating queued file crystals cleanly spaced inside capsule
    for qx, qy in ((140, 224), (164, 232), (150, 258)):
        b.append('<g transform="translate(%d %d)">%s</g>' % (qx, qy, _file_card(accent_blue, paper_in, accent_blue, scale=0.64)))
    # Magnetic launch iris on right side of capsule (182, 218)
    b.append('<circle cx="183" cy="218" r="10" fill="%s" fill-opacity="0.72" stroke="%s" stroke-width="1.4"/>' % (pod_bg, accent_blue))
    b.append('<circle cx="183" cy="218" r="4.2" fill="%s"/>' % accent_cyan)
    b.append('</g>')

    # =========================================================================
    # STATION 02 (CENTER, cx=600): HOLOGRAPHIC 3D DUAL-GYROSCOPE RAG/LLM CORE
    # =========================================================================
    b.append('<ellipse cx="600" cy="312" rx="68" ry="10" fill="%s" stroke="%s" stroke-width="1.1"/>' % (pod_bg, pod_stroke))
    b.append('<ellipse cx="600" cy="312" rx="48" ry="5.5" fill="%s" fill-opacity="0.22"/>' % accent_green)
    b.append('<circle class="core-glow" cx="600" cy="246" r="64" fill="url(#auraGreen)"/>')
    # Slim outer structural magnetic cradle arms (open center so water & core glow shine through!)
    b.append('<path d="M542 310 C530 278 530 220 554 196" fill="none" stroke="%s" stroke-width="2.4" stroke-linecap="round"/>' % pod_stroke)
    b.append('<path d="M658 310 C670 278 670 220 646 196" fill="none" stroke="%s" stroke-width="2.4" stroke-linecap="round"/>' % pod_stroke)
    # 5 Micro Classifier Bars seated neatly in the pedestal front console (570..630, y=300)
    for bx_e, bcls_e, bcol_e in (
        (574, 'eq1', accent_blue),
        (586, 'eq2', accent_cyan),
        (598, 'eq1', accent_green),
        (610, 'eq2', accent_gold),
        (622, 'eq1', accent_green),
    ):
        b.append('<rect class="%s" x="%d" y="294" width="5" height="12" rx="1.5" fill="%s"/>' % (bcls_e, bx_e, bcol_e))

    # Spinning Multi-Axis 3D Gyroscope Rings centered at (600, 246)
    b.append('<circle cx="600" cy="246" r="42" fill="%s" fill-opacity="0.34" stroke="%s" stroke-width="1" stroke-opacity="0.55"/>' % (pod_glass, accent_blue))
    b.append('<circle class="gyro1" cx="600" cy="246" r="37" fill="none" stroke="%s" stroke-width="2.0" stroke-dasharray="18 8 6 8" stroke-opacity="0.86"/>' % accent_blue)
    b.append('<circle class="gyro2" cx="600" cy="246" r="28" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="14 6 4 6" stroke-opacity="0.90"/>' % accent_green)
    b.append('<g class="gyro-tilt"><ellipse cx="600" cy="246" rx="46" ry="13" fill="none" stroke="%s" stroke-width="1.2" stroke-opacity="0.62"/></g>' % accent_gold)
    # Floating inner neural diamond crystal core
    b.append('<polygon points="600,231 613,246 600,261 587,246" fill="%s" fill-opacity="0.30" stroke="#FFFFFF" stroke-width="1.0"/>' % accent_green)

    # Left Intake Portal Ring (534, 246) & Right Synthesis Ejection Portal Ring (666, 246)
    b.append('<ellipse cx="534" cy="246" rx="7" ry="16" fill="%s" stroke="%s" stroke-width="1.6"/>' % (pod_glass, accent_blue))
    b.append('<ellipse cx="534" cy="246" rx="3" ry="9" fill="%s" fill-opacity="0.72"/>' % accent_cyan)
    b.append(mono_text(534, 224, 'IN', 7.2, accent_cyan, 'middle'))
    b.append('<ellipse cx="666" cy="246" rx="7" ry="16" fill="%s" stroke="%s" stroke-width="1.6"/>' % (pod_glass, accent_green))
    b.append('<ellipse cx="666" cy="246" rx="3" ry="9" fill="%s" fill-opacity="0.72"/>' % accent_green)
    b.append(mono_text(666, 224, 'OUT', 7.2, accent_green, 'middle'))

    # =========================================================================
    # STATION 03 (RIGHT, cx=1048): FLOATING HOLOGRAPHIC CLASSIFICATION BLADES
    # =========================================================================
    b.append('<ellipse cx="1048" cy="312" rx="46" ry="8" fill="%s" stroke="%s" stroke-width="1"/>' % (pod_bg, pod_stroke))
    b.append('<circle class="led3" cx="1048" cy="242" r="48" fill="url(#auraGold)"/>')
    # Slim minimalist titanium backbone strut on far right + open-air holographic dock ring on left (1002, 246)
    b.append('<line x1="1084" x2="1084" y1="196" y2="310" stroke="%s" stroke-width="2.2" stroke-linecap="round"/>' % pod_stroke)
    b.append('<ellipse cx="1002" cy="246" rx="6" ry="15" fill="%s" stroke="%s" stroke-width="1.5"/>' % (pod_glass, accent_green))
    b.append('<ellipse cx="1002" cy="246" rx="2.6" ry="8" fill="%s" fill-opacity="0.72"/>' % accent_green)

    # 3 Distinct Floating Translucent Glass Output Blades (VEC / LLM / API)
    for by_b, bcol_b, blab_b, bcls_b in (
        (196, accent_green, 'VEC', 'blade1'),
        (228, accent_gold, 'LLM', 'blade2'),
        (260, accent_blue, 'API', 'blade3'),
    ):
        b.append('<g class="%s">' % bcls_b)
        b.append('<line x1="1076" x2="1084" y1="%d" y2="%d" stroke="%s" stroke-width="1.2"/>' % (by_b + 12, by_b + 12, bcol_b))
        b.append('<rect x="1014" y="%d" width="62" height="24" rx="7" fill="%s" fill-opacity="0.78" stroke="%s" stroke-width="1.05"/>' % (by_b, pod_glass, bcol_b))
        b.append('<circle cx="1024" cy="%d" r="2.6" fill="%s"/>' % (by_b + 10, bcol_b))
        b.append(mono_text(1048, by_b + 12.8, blab_b, 8.0, bcol_b, 'middle'))
        b.append('<rect x="1021" y="%d" width="48" height="2.4" rx="1.2" fill="%s" fill-opacity="0.22"/>' % (by_b + 17.5, bcol_b))
        b.append('<rect x="1021" y="%d" width="34" height="2.4" rx="1.2" fill="%s"/>' % (by_b + 17.5, bcol_b))
        b.append('</g>')

    # Core internal file metamorphosis (Cyan Raw File -> Gold/Emerald Classified Output File)
    b.append('<g class="pk-core-in">%s</g>' % _file_card(accent_blue, paper_in, accent_blue, scale=0.84))
    b.append('<g class="pk-core-out">%s</g>' % _file_card(accent_green, paper_out, accent_green, accent2=accent_gold, classified=True, scale=0.88))

    # Sculpted File Cards carried cleanly in Koi 1 & Koi 2 mouths
    f1_mouth = _file_card(accent_blue, paper_in, accent_blue, scale=0.82)
    f2_mouth = _file_card(accent_green, paper_out, accent_green, accent2=accent_gold, classified=True, scale=0.86)

    # CYBER KOI 2 (Output Synthesizer Koi — fast sprint across right lane carrying classified output file in mouth)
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

    # CYBER KOI 1 (Ingest Retriever Koi — fast swoop across left lane carrying raw file card in mouth)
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

    # Foreground synchronized file transfer handoffs & classified burst outputs
    b.append('<g class="pk-load">%s</g>' % _file_card(accent_blue, paper_in, accent_blue, scale=0.86))
    b.append('<g class="pk-drop">%s</g>' % _file_card(accent_blue, paper_in, accent_blue, scale=0.88))
    b.append('<g class="pk-disp">%s</g>' % _file_card(accent_green, paper_out, accent_green, accent2=accent_gold, classified=True, scale=0.88))
    b.append('<g class="pk-out-v">%s</g>' % _shard(accent_green, accent_green, 4.3, 'diamond'))
    b.append('<g class="pk-out-l">%s</g>' % _shard(accent_gold, accent_gold, 4.1, 'tri'))
    b.append('<g class="pk-out-a">%s</g>' % _shard(accent_blue, accent_blue, 3.9, 'hex'))

    # Recessed Clean Architectural Floor Sill & Classification Rail (y=328..370)
    b.append('<path d="M0 326 Q280 318 600 322 T1200 326 L1200 %d L0 %d Z" fill="%s"/>' % (H, H, floor_fill))
    b.append('<line x1="252" x2="480" y1="346" y2="346" stroke="%s" stroke-opacity="0.30" stroke-width="0.95" stroke-dasharray="3 3"/>' % accent_blue)
    b.append('<line x1="720" x2="934" y1="346" y2="346" stroke="%s" stroke-opacity="0.30" stroke-width="0.95" stroke-dasharray="3 3"/>' % accent_green)

    for sx_c, dx_led, slabel, scol, scls in (
        (160, 82, '01 · RAW VECTOR DATA', accent_blue, 'led1'),
        (604, 514, '02 · RAG / LLM REACTOR', accent_green, 'led2'),
        (1048, 956, '03 · CLASSIFIED OUTPUT', accent_gold, 'led3'),
    ):
        b.append('<circle class="%s" cx="%d" cy="345.5" r="2.7" fill="%s"/>' % (scls, dx_led, scol))
        b.append(mono_text(sx_c, 349, slabel, 8.8, t['ink2'], 'middle', extra=' style="letter-spacing:1.05px"'))

    # Subtle aerator bubbles rising above hardware cores
    for bx, by, br, bdel, bdur in (
        (140, 194, 2.0, 0.0, 3.0), (168, 194, 2.6, -1.1, 3.4),
        (584, 196, 1.9, -0.4, 3.1), (616, 196, 2.5, -1.7, 3.5),
        (1030, 192, 2.0, -0.8, 3.2), (1062, 192, 2.7, -2.2, 3.6),
    ):
        b.append(
            '<circle class="bub" cx="%d" cy="%d" r="%.1f" fill="%s" fill-opacity="0.14" '
            'stroke="%s" stroke-opacity="0.68" stroke-width="1" style="animation-delay:%.1fs;animation-duration:%.1fs"/>'
            % (bx, by, br, bubble_stroke, bubble_stroke, bdel, bdur)
        )

    # Optical depth ticks on left glass margin + glass glare sheen
    for dy_t in (122, 174, 226, 278):
        b.append('<line x1="8" x2="15" y1="%d" y2="%d" stroke="%s" stroke-opacity="0.28" stroke-width="1"/>' % (dy_t, dy_t, t['muted']))
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#glassSheen)"/>' % (tx, ty, tw, th))
    b.append('</g>')

    # Merged-theme thin beveled enclosure frame + bottom hairline
    b.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="14" fill="none" stroke="%s" stroke-width="1.15"/>'
             % (tx + 0.5, ty + 0.5, tw - 1, th - 1, frame_stroke))
    b.append('<rect x="32" y="%d" width="%d" height="3" rx="1.5" fill="%s" stroke="%s" stroke-width="0.7"/>' % (ty + th + 2, W - 64, plinth_bg, frame_stroke))

    return svg(H, '04 Autonomous ML Pipeline holographic aquarium showing cyber-koi feeding files into a 3D RAG/LLM reactor.', ''.join(b), css, defs, gap=0)
