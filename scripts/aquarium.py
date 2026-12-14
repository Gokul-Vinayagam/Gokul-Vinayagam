"""Dual-theme architectural aquarium with fast 9s synchronized file-in-mouth RAG pipeline.

Koi 1 (Encoder Carrier) grabs raw folded vector files from Stage 01 (RAW VECTOR DATA)
right in its mouth, sprints across the left water lane, and feeds them directly into
the IN hopper of Stage 02 (RAG / LLM ENGINE). Inside the transparent reactor core,
raw files transform into classified outputs as the orbital turbine and Transformer web
surge. Koi 2 (Output Carrier) receives the processed file directly in its mouth from OUT,
darts across the right lane, and delivers classified outputs to VEC / LLM / API bays.
"""
import math
from common import W, font_css, mono_text, svg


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
        '<path d="%s" fill="none" stroke="%s" stroke-opacity="0.20" stroke-width="0.75"/>'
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
        '<path d="%s" fill="none" stroke="%s" stroke-width="1.6" stroke-linecap="round"/>' % (b, col)
        for b in branches
    )
    tips = ''.join(
        '<circle cx="%.1f" cy="%.1f" r="1.8" fill="%s"/>' % (tx, ty, col)
        for tx, ty in ((-18, -34), (-22, -26), (8, -40), (19, -33), (22, -28))
    )
    return (
        '<g transform="translate(%.1f %.1f)">'
        '<g class="%s" style="animation-delay:%.2fs;opacity:0.48">%s%s</g>'
        '</g>'
        % (cx, cy, cls, delay_s, paths, tips)
    )


def _file_icon(accent_col, paper_fill, halo_col, accent2=None, scale=1.0):
    """Crisp folded-corner file document carried in fish mouths and processed inside the machine."""
    c2 = accent2 or accent_col
    return (
        '<g transform="scale(%.2f)">'
        '<circle cx="0" cy="0" r="13" fill="%s" fill-opacity="0.26"/>'
        '<path d="M-6 -8.5 L2 -8.5 L6.5 -4 L6.5 8.5 L-6 8.5 Z" '
        'fill="%s" stroke="%s" stroke-width="1.35" stroke-linejoin="round"/>'
        '<path d="M2 -8.5 L2 -4 L6.5 -4" fill="none" stroke="%s" stroke-width="1.15" stroke-linejoin="round"/>'
        '<line x1="-3.3" y1="-1.5" x2="3.5" y2="-1.5" stroke="%s" stroke-width="1.3" stroke-linecap="round"/>'
        '<line x1="-3.3" y1="1.8" x2="3.5" y2="1.8" stroke="%s" stroke-width="1.3" stroke-linecap="round"/>'
        '<line x1="-3.3" y1="5.0" x2="1.5" y2="5.0" stroke="%s" stroke-width="1.3" stroke-linecap="round"/>'
        '</g>'
        % (scale, halo_col, paper_fill, accent_col, accent_col, accent_col, c2, accent_col)
    )


def _packet_shard(fill_col, halo_col, size=5.0, shape='diamond'):
    """Crisp luminescent classified geometric shard for bay delivery & wake."""
    if shape == 'tri':
        pts = '0,-%.1f %.1f,%.1f -%.1f,%.1f' % (size * 1.15, size * 1.15, size * 0.9, size * 1.15, size * 0.9)
        inner = '0,-%.1f %.1f,%.1f -%.1f,%.1f' % (size * 0.55, size * 0.55, size * 0.45, size * 0.55, size * 0.45)
    elif shape == 'hex':
        r = size * 1.1
        pts = '%.1f,0 %.1f,-%.1f -%.1f,-%.1f -%.1f,0 -%.1f,%.1f %.1f,%.1f' % (
            r, r * 0.5, r * 0.86, r * 0.5, r * 0.86, r, r * 0.5, r * 0.86, r * 0.5, r * 0.86
        )
        r2 = r * 0.48
        inner = '%.1f,0 %.1f,-%.1f -%.1f,-%.1f -%.1f,0 -%.1f,%.1f %.1f,%.1f' % (
            r2, r2 * 0.5, r2 * 0.86, r2 * 0.5, r2 * 0.86, r2, r2 * 0.5, r2 * 0.86, r2 * 0.5, r2 * 0.86
        )
    else:
        h = size * 1.38
        pts = '0,-%.1f %.1f,0 0,%.1f -%.1f,0' % (size, h, size, h)
        inner = '0,-%.1f %.1f,0 0,%.1f -%.1f,0' % (size * 0.45, h * 0.45, size * 0.45, h * 0.45)
    return (
        '<circle cx="0" cy="0" r="%.1f" fill="%s" fill-opacity="0.24"/>'
        '<polygon points="%s" fill="%s" stroke="#FFFFFF" stroke-opacity="0.86" stroke-width="0.75"/>'
        '<polygon points="%s" fill="#FFFFFF" fill-opacity="0.92"/>'
        % (size * 1.85, halo_col, pts, fill_col, inner)
    )


def _koi_svg(
    grad_body,
    grad_fin,
    eye_outer,
    eye_pupil,
    accent_col,
    spine_col,
    wake_cols,
    mouth_file_markup,
    scale,
    tail_cls,
    pec_cls,
    dorsal_cls,
    carry_cls,
    wake_cls,
    mouth_cls,
    variant='emperor',
):
    """Sculptural fast-swimming silk-veil koi holding active data files directly in its mouth."""
    c_main, c_w1, c_w2, c_w3 = wake_cols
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
        dorsal_rays = 'M7 -13 L2 -22 M1 -12.5 L-4 -22 M-5 -12 L-10 -21 M-11 -11.5 L-15 -19 M-16 -11 L-19 -16'
        ventral_path = 'M-3 11.5 C-9 19 -17 19 -21 10.5 Z'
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
        mouth_x, mouth_y = 46.5, 0.5
        ornament = (
            '<path d="M22 -10 C12 -12 5 -7 7 1 C9 7 17 7 23 1.5 C27 -3 26 -9 22 -10 Z" fill="%s" fill-opacity="0.30"/>'
            '<path d="M-4 -11 C-12 -10 -16 -4.5 -13.5 2 C-10 5.5 -3 3.5 -1 -2 C0 -6.5 -1 -10 -4 -11 Z" fill="%s" fill-opacity="0.22"/>'
            '<path d="M21 -0.5 L-22 -0.5" fill="none" stroke="%s" stroke-opacity="0.58" stroke-width="1.0" stroke-dasharray="3 2"/>'
            '<circle cx="13" cy="-0.5" r="1.5" fill="%s" fill-opacity="0.82"/>'
            '<circle cx="-1" cy="-0.5" r="1.5" fill="%s" fill-opacity="0.82"/>'
            '<circle cx="-15" cy="-0.5" r="1.3" fill="%s" fill-opacity="0.72"/>'
            '<g class="%s" style="transform-origin:10px -1px">'
            '<circle cx="10" cy="-1" r="6.8" fill="%s" fill-opacity="0.30"/>'
            '<polygon points="10,-5 14,-1 10,3 6,-1" fill="%s" stroke="#FFFFFF" stroke-width="0.75"/>'
            '</g>'
            '<path d="M10 -7 A5 5 0 0 1 10 5 M4 -8 A5.5 5.5 0 0 1 4 6 M-2 -7.5 A5 5 0 0 1 -2 5.5 M-8 -6.5 A4.5 4.5 0 0 1 -8 4.5" '
            'fill="none" stroke="#FFFFFF" stroke-opacity="0.22" stroke-width="0.85" stroke-linecap="round"/>'
            '<path d="M42 2.2 C45 6.8 43 10.5 39 11.5 M40.5 3.2 C41.5 7.5 38.5 11 35 11.8" '
            'fill="none" stroke="%s" stroke-opacity="0.75" stroke-width="1.0" stroke-linecap="round"/>'
            % (accent_col, accent_col, spine_col, spine_col, spine_col, spine_col, carry_cls, c_main, c_main, eye_outer)
        )
        wake = (
            '<g class="%s">'
            '<g transform="translate(-49 -5)">%s</g>'
            '<g transform="translate(-66 4) scale(0.76)">%s</g>'
            '<g transform="translate(-81 -2) scale(0.55)">%s</g>'
            '</g>'
            % (wake_cls, _packet_shard(c_w1, c_w1, 3.2, 'diamond'), _packet_shard(c_w2, c_w2, 2.9, 'diamond'), _packet_shard(c_w3, c_w3, 2.6, 'diamond'))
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
        mouth_x, mouth_y = 39.0, 0.5
        ornament = (
            '<path d="M25 -2.2 L-18 -2.2 C-19 -1 -19 1 -18 2.2 L25 2.2 C28 1 28 -1 25 -2.2 Z" fill="%s" fill-opacity="0.34"/>'
            '<path d="M16 -0.2 L-14 -0.2" fill="none" stroke="%s" stroke-opacity="0.58" stroke-width="0.95" stroke-dasharray="2.5 2"/>'
            '<circle cx="9" cy="-0.2" r="1.3" fill="%s" fill-opacity="0.82"/>'
            '<circle cx="-5" cy="-0.2" r="1.2" fill="%s" fill-opacity="0.78"/>'
            '<g class="%s" style="transform-origin:6px -0.5px">'
            '<circle cx="6" cy="-0.5" r="6.2" fill="%s" fill-opacity="0.34"/>'
            '<polygon points="6,-4.4 9.8,-0.5 6,3.4 2.2,-0.5" fill="%s" stroke="#FFFFFF" stroke-width="0.75"/>'
            '</g>'
            '<path d="M8 -5 A4 4 0 0 1 8 4 M2 -5.5 A4.5 4.5 0 0 1 2 4.5 M-4 -4.5 A4 4 0 0 1 -4 3.5" '
            'fill="none" stroke="#FFFFFF" stroke-opacity="0.20" stroke-width="0.8" stroke-linecap="round"/>'
            % (accent_col, spine_col, spine_col, spine_col, carry_cls, c_main, c_main)
        )
        wake = (
            '<g class="%s">'
            '<g transform="translate(-44 -4)">%s</g>'
            '<g transform="translate(-59 3.5) scale(0.78)">%s</g>'
            '<g transform="translate(-73 -1.5) scale(0.60)">%s</g>'
            '</g>'
            % (wake_cls, _packet_shard(c_w1, c_w1, 3.1, 'diamond'), _packet_shard(c_w2, c_w2, 2.9, 'tri'), _packet_shard(c_w3, c_w3, 2.6, 'hex'))
        )

    mouth_payload = (
        '<g transform="translate(%.1f %.1f)"><g class="%s">%s</g></g>'
        % (mouth_x, mouth_y, mouth_cls, mouth_file_markup)
    )

    return (
        '<g transform="scale(%.2f)">'
        '%s'
        '<path d="%s" fill="url(#%s)" fill-opacity="0.72"/>'
        '<g class="%s" style="transform-origin:-2px -10px">'
        '<path d="%s" fill="url(#%s)"/>'
        '<path d="%s" fill="none" stroke="#FFFFFF" stroke-opacity="0.30" stroke-width="0.75" stroke-linecap="round"/>'
        '</g>'
        '<g class="%s" style="transform-origin:-26px 0px">'
        '<path d="%s" fill="url(#%s)"/>'
        '<path d="%s" fill="none" stroke="#FFFFFF" stroke-opacity="0.30" stroke-width="0.75" stroke-linecap="round"/>'
        '</g>'
        '<path d="%s" fill="url(#%s)"/>'
        '%s'
        '<path d="%s" fill="#FFFFFF" fill-opacity="0.24"/>'
        '<path d="M21 -7 C17 -2 17 3 21 7" fill="none" stroke="%s" stroke-opacity="0.38" stroke-width="1.2" stroke-linecap="round"/>'
        '<path d="M16.5 -6.5 C13 -2 13 2.5 16.5 6" fill="none" stroke="#FFFFFF" stroke-opacity="0.24" stroke-width="0.85" stroke-linecap="round"/>'
        '<g class="%s" style="transform-origin:8px 5px">'
        '<path d="%s" fill="url(#%s)"/>'
        '<path d="%s" fill="none" stroke="#FFFFFF" stroke-opacity="0.22" stroke-width="0.7" stroke-linecap="round"/>'
        '</g>'
        '<circle cx="29.0" cy="-2.4" r="3.4" fill="%s"/>'
        '<circle cx="29.6" cy="-2.4" r="1.9" fill="%s"/>'
        '<circle cx="30.3" cy="-3.2" r="0.8" fill="#FFFFFF"/>'
        '%s'
        '</g>'
        % (
            scale,
            wake,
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
            mouth_payload,
        )
    )


def aquarium(t, mode):
    """Build dual-theme fast 9s rimless aquarium where Koi 1 & 2 visibly carry files in their mouths."""
    H = 312
    tx, ty, tw, th = 1, 8, W - 2, H - 16

    if mode == 'dark':
        water_top = '#0F1E30'
        water_mid = '#091320'
        water_bot = '#050B13'
        glass_stroke = '#30363D'
        plinth_bg = '#161B22'
        ray_col = '#79C0FF'
        wave_col1 = '#58A6FF'
        wave_col2 = '#3FB950'
        bg_curve_col = '#58A6FF'
        bg_ridge_col = '#101A28'
        fiber_base = '#388BFD'
        fiber_pulse1 = '#79C0FF'
        fiber_pulse2 = '#56D364'
        pkt_raw = '#58A6FF'
        pkt_vec = '#3FB950'
        pkt_llm = '#FDE68A'
        pkt_api = '#79C0FF'
        file_paper = '#0D1117'
        file_paper_out = '#11221A'
        sand_back = '#101925'
        sand_front = '#151E2B'
        mach_body = '#1C2533'
        mach_trim = '#2A3648'
        mach_glass = '#0B1420'
        mach_stroke = '#3D4D63'
        label_ink = '#C9D1D9'
        label_muted = '#8B949E'
        kelp_a, kelp_b, kelp_c = '#196127', '#2EA043', '#1F6FEB'
        coral_col = '#58A6FF'
        f1_body = ('#F0F6FC', '#79C0FF', '#1F6FEB')
        f1_fin = ('#BAE6FD', '#58A6FF')
        f1_acc, f1_spine = '#0969DA', '#FFFFFF'
        f2_body = ('#86EFAC', '#3FB950', '#166534')
        f2_fin = ('#FDE68A', '#3FB950')
        f2_acc, f2_spine = '#F2B35B', '#FEF08A'
        bubble_stroke = '#A5D6FF'
    else:
        water_top = '#EDF5FD'
        water_mid = '#DCEAF8'
        water_bot = '#CBDCF0'
        glass_stroke = '#C8D1DC'
        plinth_bg = '#EAEEF2'
        ray_col = '#FFFFFF'
        wave_col1 = '#0969DA'
        wave_col2 = '#1A7F37'
        bg_curve_col = '#0969DA'
        bg_ridge_col = '#D3E1F1'
        fiber_base = '#0969DA'
        fiber_pulse1 = '#0969DA'
        fiber_pulse2 = '#1A7F37'
        pkt_raw = '#0969DA'
        pkt_vec = '#1A7F37'
        pkt_llm = '#D97706'
        pkt_api = '#0969DA'
        file_paper = '#FFFFFF'
        file_paper_out = '#F0FDF4'
        sand_back = '#D7E1ED'
        sand_front = '#C5D2E1'
        mach_body = '#DCE5F0'
        mach_trim = '#EBF1F8'
        mach_glass = '#C9D9EC'
        mach_stroke = '#8FA4BC'
        label_ink = '#1F2328'
        label_muted = '#57606A'
        kelp_a, kelp_b, kelp_c = '#1A7F37', '#2DA44E', '#0969DA'
        coral_col = '#0969DA'
        f1_body = ('#54AEFF', '#0969DA', '#0550AE')
        f1_fin = ('#93C5FD', '#0969DA')
        f1_acc, f1_spine = '#FFFFFF', '#DBEAFE'
        f2_body = ('#4AC26B', '#1A7F37', '#116329')
        f2_fin = ('#F59E0B', '#1A7F37')
        f2_acc, f2_spine = '#FEF3C7', '#FFFFFF'
        bubble_stroke = '#0969DA'

    defs = (
        '<clipPath id="aqClip"><rect x="%d" y="%d" width="%d" height="%d" rx="12"/></clipPath>'
        '<linearGradient id="waterG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s"/><stop offset="0.55" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>'
        '<linearGradient id="topWash" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.20"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<linearGradient id="rayG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0"/><stop offset="0.18" stop-color="%s" stop-opacity="0.13"/><stop offset="0.74" stop-color="%s" stop-opacity="0.03"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<linearGradient id="ragBeamG" x1="0" x2="0" y1="1" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.55"/><stop offset="0.55" stop-color="%s" stop-opacity="0.24"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<radialGradient id="auraBlue" cx="0.5" cy="0.5" r="0.5">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.48"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</radialGradient>'
        '<radialGradient id="auraGreen" cx="0.5" cy="0.5" r="0.5">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.50"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</radialGradient>'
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
            fiber_pulse2, fiber_pulse1, fiber_pulse1,
            pkt_raw, pkt_raw,
            pkt_vec, pkt_vec,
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

    # FAST 9-SECOND HIGH-SPEED SYNCHRONIZED LOOP (1.8x faster swim & brisk tail propulsion!)
    css_blocks = [
        font_css(sans=(), mono=True),
        '.wv1{animation:wv1 4.8s linear infinite}@keyframes wv1{0%{transform:translateX(0)}100%{transform:translateX(-240px)}}',
        '.wv2{animation:wv2 7.2s linear infinite}@keyframes wv2{0%{transform:translateX(-240px)}100%{transform:translateX(0)}}',
        '.cur1{animation:cur1 12s linear infinite}@keyframes cur1{0%{transform:translateX(0)}100%{transform:translateX(-360px)}}',
        '.cur2{animation:cur2 16s linear infinite}@keyframes cur2{0%{transform:translateX(-360px)}100%{transform:translateX(0)}}',
        '.ray{animation:ray 5.5s ease-in-out infinite}@keyframes ray{0%,100%{opacity:.40;transform:skewX(-12deg) translateX(0)}50%{opacity:.86;transform:skewX(-8deg) translateX(16px)}}',
        '.kelp{transform-box:fill-box;transform-origin:bottom center;animation:kelp 4.0s ease-in-out infinite}',
        '@keyframes kelp{0%,100%{transform:rotate(-4.5deg)}50%{transform:rotate(5.5deg)}}',
        # Transformer web continuous light pulses + center RAG spike (9s)
        '.att-flow1{stroke-dasharray:18 170;animation:att1 3.0s linear infinite}@keyframes att1{from{stroke-dashoffset:188}to{stroke-dashoffset:0}}',
        '.att-flow2{stroke-dasharray:14 146;animation:att2 2.25s linear infinite}@keyframes att2{from{stroke-dashoffset:160}to{stroke-dashoffset:0}}',
        '.n-in{animation:nin 9s ease-in-out infinite}@keyframes nin{0%,100%{opacity:.34}8%,26%{opacity:1}}',
        '.n-mid{animation:nmid 9s ease-in-out infinite}@keyframes nmid{0%,40%{opacity:.28}46%,58%{opacity:1}66%,100%{opacity:.28}}',
        '.n-out{animation:nout 9s ease-in-out infinite}@keyframes nout{0%,72%{opacity:.30}80%,94%{opacity:1}98%,100%{opacity:.30}}',
        # Machine internals: high-speed turbine + surge (9s)
        '.orb-spin{transform-box:fill-box;transform-origin:center;animation:orb 2.8s linear infinite}@keyframes orb{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}',
        '.orb-spin2{transform-box:fill-box;transform-origin:center;animation:orb2 4.0s linear infinite}@keyframes orb2{from{transform:rotate(360deg)}to{transform:rotate(0deg)}}',
        '.proc-glow{animation:pglow 9s ease-in-out infinite}@keyframes pglow{0%,39%{opacity:.20}46%,57%{opacity:1}65%,100%{opacity:.20}}',
        '.proc-beam{animation:pbeam 9s ease-out infinite}@keyframes pbeam{0%,43%{opacity:0;transform:scaleY(.35)}49%{opacity:.95;transform:scaleY(1.0)}60%,100%{opacity:0;transform:scaleY(1.05)}}',
        '.proc-ring{transform-box:fill-box;transform-origin:center;animation:pring 9s cubic-bezier(.16,1,.3,1) infinite}@keyframes pring{0%,44%{transform:scale(.25);opacity:0}47%{opacity:.90}62%{transform:scale(1.38);opacity:0}100%{opacity:0}}',
        '.eq1{transform-box:fill-box;transform-origin:bottom center;animation:eq1 9s ease-in-out infinite}@keyframes eq1{0%,40%,62%,100%{transform:scaleY(.35)}46%{transform:scaleY(1.0)}51%{transform:scaleY(.55)}56%{transform:scaleY(.92)}}',
        '.eq2{transform-box:fill-box;transform-origin:bottom center;animation:eq2 9s ease-in-out infinite}@keyframes eq2{0%,41%,62%,100%{transform:scaleY(.45)}47%{transform:scaleY(.70)}52%{transform:scaleY(1.0)}57%{transform:scaleY(.62)}}',
        '.eq3{transform-box:fill-box;transform-origin:bottom center;animation:eq3 9s ease-in-out infinite}@keyframes eq3{0%,40%,62%,100%{transform:scaleY(.30)}46%{transform:scaleY(.95)}50%{transform:scaleY(.48)}55%{transform:scaleY(1.0)}}',
        # Station plinth LEDs & Right Classification Bays
        '.led1{animation:l1 9s ease-in-out infinite}@keyframes l1{0%,13%{opacity:1}22%,100%{opacity:.34}}',
        '.led2{animation:l2 9s ease-in-out infinite}@keyframes l2{0%,40%{opacity:.34}46%,58%{opacity:1}66%,100%{opacity:.34}}',
        '.led3{animation:l3 9s ease-in-out infinite}@keyframes l3{0%,80%{opacity:.34}85%,96%{opacity:1}100%{opacity:.34}}',
        '.bay1{animation:bay1 9s ease-in-out infinite}@keyframes bay1{0%,81%{opacity:.50}86%,96%{opacity:1}99%,100%{opacity:.50}}',
        '.bay2{animation:bay2 9s ease-in-out infinite}@keyframes bay2{0%,83%{opacity:.50}88%,97%{opacity:1}99%,100%{opacity:.50}}',
        '.bay3{animation:bay3 9s ease-in-out infinite}@keyframes bay3{0%,85%{opacity:.50}90%,98%{opacity:1}99%,100%{opacity:.50}}',
        # Fast seabed optical conduits (9s)
        '.fiber-a{stroke-dasharray:22 280;animation:fiba 9s linear infinite}@keyframes fiba{0%,9%{stroke-dashoffset:302;opacity:0}13%{opacity:1}40%{stroke-dashoffset:-302;opacity:1}44%,100%{stroke-dashoffset:-302;opacity:0}}',
        '.fiber-b{stroke-dasharray:22 280;animation:fibb 9s linear infinite}@keyframes fibb{0%,56%{stroke-dashoffset:302;opacity:0}60%{opacity:1}84%{stroke-dashoffset:-302;opacity:1}88%,100%{stroke-dashoffset:-302;opacity:0}}',
        # HIGH-SPEED koi tail & fin propulsion (~1.9x faster stroke!)
        '.tail1{animation:tail1 .38s ease-in-out infinite}@keyframes tail1{0%,100%{transform:scaleX(1) skewY(-5deg)}50%{transform:scaleX(.68) skewY(6deg)}}',
        '.tail2{animation:tail2 .32s ease-in-out infinite}@keyframes tail2{0%,100%{transform:scaleX(1) skewY(5deg)}50%{transform:scaleX(.66) skewY(-6deg)}}',
        '.pec1{animation:pec1 .55s ease-in-out infinite}@keyframes pec1{0%,100%{transform:rotate(0deg)}50%{transform:rotate(16deg)}}',
        '.dor1{animation:dor1 .75s ease-in-out infinite}@keyframes dor1{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.82)}}',
        # Files visibly held IN MOUTH (on during fast carry sprint, off cleanly on empty return!)
        '.f1-mouth{transform-box:fill-box;transform-origin:center;animation:f1m 9s linear infinite}',
        '@keyframes f1m{0%,7%{transform:scale(.4);opacity:0}9%,39%{transform:scale(1);opacity:1}41%,100%{transform:scale(.4);opacity:0}}',
        '.f2-mouth{transform-box:fill-box;transform-origin:center;animation:f2m 9s linear infinite}',
        '@keyframes f2m{0%,54%{transform:scale(.4);opacity:0}56%,84%{transform:scale(1);opacity:1}86%,100%{transform:scale(.4);opacity:0}}',
        '.f1-carry{animation:f1c 9s ease-in-out infinite}@keyframes f1c{0%,5%{opacity:.18}10%,41%{opacity:1}45%,100%{opacity:.18}}',
        '.f1-wake{animation:f1w 9s ease-in-out infinite}@keyframes f1w{0%,9%{opacity:0}13%,39%{opacity:.95}43%,100%{opacity:0}}',
        '.f2-carry{animation:f2c 9s ease-in-out infinite}@keyframes f2c{0%,52%{opacity:.18}57%,85%{opacity:1}89%,100%{opacity:.18}}',
        '.f2-wake{animation:f2w 9s ease-in-out infinite}@keyframes f2w{0%,57%{opacity:0}61%,84%{opacity:.95}88%,100%{opacity:0}}',
        # FAST KOI 1 (9s): 0-9% grabs raw file @ (242,170), 9-38% sprints fast -> docks (462,206, mouth file @ 519,206),
        # 38-44% feeds file into Machine IN, 44-47% snappy 0.2s turn, 47-95% jets back -> fast turn @ 95-98%
        '.f1x{animation:f1x 9s cubic-bezier(.38,0,.62,1) infinite}',
        '@keyframes f1x{0%,9%{transform:translateX(242px)}38%,44%{transform:translateX(462px)}49%{transform:translateX(432px)}72%{transform:translateX(305px)}94%,100%{transform:translateX(242px)}}',
        '.f1y{animation:f1y 9s ease-in-out infinite}',
        '@keyframes f1y{0%,9%{transform:translateY(170px)}23%{transform:translateY(144px)}38%,44%{transform:translateY(206px)}49%{transform:translateY(144px)}72%{transform:translateY(118px)}94%,100%{transform:translateY(170px)}}',
        '.f1rot{animation:f1r 9s ease-in-out infinite}',
        '@keyframes f1r{0%,9%{transform:rotate(0deg)}23%{transform:rotate(-5deg)}38%,44%{transform:rotate(0deg)}49%{transform:rotate(-4deg)}72%{transform:rotate(4deg)}94%,100%{transform:rotate(0deg)}}',
        '.f1flip{animation:f1fl 9s ease-in-out infinite}',
        '@keyframes f1fl{0%,45.0%{transform:scaleX(1)}46.0%{transform:scaleX(0.42)}46.8%{transform:scaleX(-0.42)}47.8%,94.5%{transform:scaleX(-1)}95.5%{transform:scaleX(-0.42)}96.3%{transform:scaleX(0.42)}97.5%,100%{transform:scaleX(1)}}',
        # FAST KOI 2 (9s): docks nose-left @ (722,206, mouth @ 678) 50-57%, gets output file in mouth ->
        # 57-59% snappy flip right -> 59-83% sprints fast to Right Terminal (958,204, mouth @ 1002) -> deposits 83-90% -> speeds back!
        '.f2x{animation:f2x 9s cubic-bezier(.38,0,.62,1) infinite}',
        '@keyframes f2x{0%{transform:translateX(956px)}24%{transform:translateX(838px)}50%,57%{transform:translateX(722px)}60%{transform:translateX(738px)}83%,89%{transform:translateX(958px)}100%{transform:translateX(956px)}}',
        '.f2y{animation:f2y 9s ease-in-out infinite}',
        '@keyframes f2y{0%{transform:translateY(130px)}24%{transform:translateY(116px)}50%,57%{transform:translateY(206px)}60%{transform:translateY(194px)}71%{transform:translateY(146px)}83%,89%{transform:translateY(204px)}100%{transform:translateY(130px)}}',
        '.f2rot{animation:f2r 9s ease-in-out infinite}',
        '@keyframes f2r{0%{transform:rotate(4deg)}24%{transform:rotate(-4deg)}50%,57%{transform:rotate(0deg)}60%{transform:rotate(-5deg)}83%,89%{transform:rotate(0deg)}100%{transform:rotate(4deg)}}',
        '.f2flip{animation:f2fl 9s ease-in-out infinite}',
        '@keyframes f2fl{0%,56.8%{transform:scaleX(-1)}57.6%{transform:scaleX(-0.42)}58.4%{transform:scaleX(0.42)}59.2%,89.5%{transform:scaleX(1)}90.4%{transform:scaleX(0.42)}91.2%{transform:scaleX(-0.42)}92.2%,100%{transform:scaleX(-1)}}',
        # 1) Left Silo -> straight into Koi 1 Mouth (186,184) -> (299,170) [1%-9%]
        '.pk-load-file{animation:plf 9s ease-out infinite}@keyframes plf{0%,1%{transform:translate(186px,184px) scale(.55);opacity:0}3%{opacity:1}8%{transform:translate(299px,170px) scale(.92);opacity:1}10%,100%{transform:translate(302px,170px) scale(.3);opacity:0}}',
        # 2) Koi 1 Mouth (519,206) -> Machine IN Hopper (556,208) [38%-45%]
        '.pk-drop-file{animation:pdf 9s ease-in infinite}@keyframes pdf{0%,38%{transform:translate(519px,206px) scale(.92);opacity:0}40%{opacity:1}44.5%{transform:translate(556px,208px) scale(.85);opacity:1}46%,100%{transform:translate(566px,208px) scale(.3);opacity:0}}',
        # 3) INSIDE Machine Processing Core (556 -> 600 -> 648) [43%-52%]
        '.pk-core-in{animation:pci 9s linear infinite}@keyframes pci{0%,43%{transform:translate(554px,208px) scale(.5);opacity:0}45%{transform:translate(578px,208px) scale(.95);opacity:1}48%{transform:translate(600px,208px) scale(1.05);opacity:1}49.5%,100%{transform:translate(600px,208px) scale(.2);opacity:0}}',
        '.pk-core-out{animation:pco 9s linear infinite}@keyframes pco{0%,47.5%{transform:translate(600px,208px) scale(.4);opacity:0}49%{transform:translate(602px,208px) scale(1.05);opacity:1}52.5%{transform:translate(648px,208px) scale(.92);opacity:1}54%,100%{transform:translate(658px,208px) scale(.2);opacity:0}}',
        # 4) Machine OUT -> straight into Koi 2 Mouth (652,206) -> (678,206) [51%-57%]
        '.pk-disp-file{animation:pds 9s ease-out infinite}@keyframes pds{0%,51%{transform:translate(650px,206px) scale(.6);opacity:0}52.5%{opacity:1}56%{transform:translate(678px,206px) scale(.88);opacity:1}57.5%,100%{transform:translate(682px,206px) scale(.3);opacity:0}}',
        # 5) Koi 2 Mouth (1002,204) -> classified trio straight into VEC / LLM / API LED sockets (1025, 195/215/235) [83%-92%]
        '.pk-out-v{animation:pov 9s ease-out infinite}@keyframes pov{0%,82.5%{transform:translate(1002px,204px) scale(.5);opacity:0}84%{opacity:1}89%{transform:translate(1025px,195px) scale(.95);opacity:1}91.5%,100%{transform:translate(1026px,195px) scale(.2);opacity:0}}',
        '.pk-out-l{animation:pol 9s ease-out infinite}@keyframes pol{0%,83.5%{transform:translate(1002px,204px) scale(.5);opacity:0}85%{opacity:1}90%{transform:translate(1025px,215px) scale(.95);opacity:1}92.5%,100%{transform:translate(1026px,215px) scale(.2);opacity:0}}',
        '.pk-out-a{animation:poa 9s ease-out infinite}@keyframes poa{0%,84.5%{transform:translate(1002px,204px) scale(.5);opacity:0}86%{opacity:1}91%{transform:translate(1025px,235px) scale(.95);opacity:1}93.5%,100%{transform:translate(1026px,235px) scale(.2);opacity:0}}',
        # Fast rising aerator bubbles
        '.bub{animation:bub 3.4s ease-in infinite}',
        '@keyframes bub{0%{transform:translate(0,0) scale(.65);opacity:0}12%{opacity:.78}45%{transform:translate(-5px,-82px) scale(.9)}75%{transform:translate(4px,-158px) scale(1.05);opacity:.6}95%{transform:translate(-2px,-214px) scale(1.15);opacity:.18}100%{transform:translate(0,-230px) scale(1.2);opacity:0}}',
        '.wbub{animation:wb 2.0s ease-out infinite}@keyframes wb{0%{transform:translate(0,0) scale(.7);opacity:.65}100%{transform:translate(-14px,-34px) scale(1.15);opacity:0}}',
        '@media (prefers-reduced-motion:reduce){*{animation:none!important}}',
    ]
    css = ''.join(css_blocks)

    b = []
    b.append('<g clip-path="url(#aqClip)">')
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#waterG)"/>' % (tx, ty, tw, th))
    b.append('<rect x="%d" y="%d" width="%d" height="68" fill="url(#topWash)"/>' % (tx, ty, tw))

    # Background ridge + bathymetric current contours
    b.append('<path d="M0 242 Q180 208 390 232 T810 218 Q1020 204 1200 234 L1200 312 L0 312 Z" fill="%s" fill-opacity="0.55"/>' % bg_ridge_col)
    b.append('<g opacity="0.12">')
    b.append('<path class="cur1" d="%s" fill="none" stroke="%s" stroke-width="1"/>' % (smooth_ribbon(98, 10, 2 * math.pi / 360.0, 0.0), bg_curve_col))
    b.append('<path class="cur2" d="%s" fill="none" stroke="%s" stroke-width="0.9"/>' % (smooth_ribbon(138, 12, 2 * math.pi / 360.0, 1.4), bg_curve_col))
    b.append('</g>')

    # Submerged Transformer / RAG Attention Graph directly linked to the Center Machine (x=360..840, y=56..154)
    in_nodes = [(368, 84), (354, 118), (372, 148)]
    mid_nodes = [(530, 72), (600, 62), (670, 72), (550, 126), (650, 126)]
    out_nodes = [(828, 86), (846, 118), (826, 146)]
    b.append('<g opacity="%s">' % ('0.32' if mode == 'dark' else '0.38'))
    for ix, iy in in_nodes:
        for mx, my in mid_nodes[:3]:
            cx1, cx2 = ix + 74, mx - 74
            d = 'M%d %d C%d %d %d %d %d %d' % (ix, iy, cx1, iy, cx2, my, mx, my)
            b.append('<path d="%s" fill="none" stroke="%s" stroke-width="0.85" stroke-opacity="0.45"/>' % (d, fiber_base))
            b.append('<path class="att-flow1" d="%s" fill="none" stroke="%s" stroke-width="1.35" stroke-linecap="round"/>' % (d, fiber_pulse1))
    for mx, my in mid_nodes:
        for ox, oy in out_nodes:
            cx1, cx2 = mx + 74, ox - 74
            d = 'M%d %d C%d %d %d %d %d %d' % (mx, my, cx1, my, cx2, oy, ox, oy)
            b.append('<path d="%s" fill="none" stroke="%s" stroke-width="0.85" stroke-opacity="0.45"/>' % (d, fiber_base))
            b.append('<path class="att-flow2" d="%s" fill="none" stroke="%s" stroke-width="1.35" stroke-linecap="round"/>' % (d, fiber_pulse2))
    for mx, my in mid_nodes[3:]:
        b.append('<line x1="%d" y1="%d" x2="600" y2="168" stroke="%s" stroke-opacity="0.38" stroke-width="0.9" stroke-dasharray="3 3"/>' % (mx, my, fiber_pulse2))
    for k, (nx_c, ny_c) in enumerate(in_nodes):
        b.append('<circle class="n-in" cx="%d" cy="%d" r="3.2" fill="%s" stroke="#FFFFFF" stroke-width="0.7" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, pkt_raw, k * 0.12))
    for k, (nx_c, ny_c) in enumerate(mid_nodes):
        b.append('<circle class="n-mid" cx="%d" cy="%d" r="8.5" fill="%s" fill-opacity="0.22" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, pkt_vec, k * 0.08))
        b.append('<circle class="n-mid" cx="%d" cy="%d" r="3.8" fill="%s" stroke="#FFFFFF" stroke-width="0.8" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, pkt_vec, k * 0.10))
    for k, (nx_c, ny_c) in enumerate(out_nodes):
        b.append('<circle class="n-out" cx="%d" cy="%d" r="3.2" fill="%s" stroke="#FFFFFF" stroke-width="0.7" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, pkt_llm, k * 0.12))
    b.append('</g>')

    # Vertical Optical Projection Beam + Core Sonar Ring emitted above Center Machine
    b.append('<rect class="proc-beam" x="582" y="64" width="36" height="106" rx="18" fill="url(#ragBeamG)" style="transform-origin:600px 170px"/>')
    b.append('<circle class="proc-ring" cx="600" cy="208" r="54" fill="none" stroke="%s" stroke-width="1.5"/>' % fiber_pulse2)

    # Volumetric rays & surface waves
    for rx, rw, r_del, r_dur in ((145, 76, 0.0, 5.5), (415, 98, -1.8, 6.2), (725, 66, -3.1, 5.2), (965, 86, -1.0, 5.9)):
        b.append(
            '<polygon class="ray" points="%d,%d %d,%d %d,%d %d,%d" fill="url(#rayG)" style="animation-delay:%.1fs;animation-duration:%.1fs"/>'
            % (rx, ty, rx + rw, ty, rx + rw + 68, ty + th, rx + 42, ty + th, r_del, r_dur)
        )
    b.append('<path class="wv2" d="%s" fill="%s" fill-opacity="0.06"/>' % (wave_path(ty + 28, 4.0), wave_col2))
    b.append('<path class="wv1" d="%s" fill="%s" fill-opacity="0.07"/>' % (wave_path(ty + 30, 5.2), wave_col1))
    wave_line = wave_path(ty + 29, 4.5).split(' L1680')[0]
    b.append('<path class="wv1" d="%s" fill="none" stroke="%s" stroke-opacity="0.38" stroke-width="1.4"/>' % (wave_line, wave_col1))

    # Flanking kelp & coral
    b.append(_coral_fan(96, 266, coral_col, 'kelp', -0.7))
    b.append(_coral_fan(1108, 268, kelp_b, 'kelp', -1.8))
    for kx, ky, kh, kl, kw, kc, kdel, kdur in (
        (52, 276, 134, 14, 14, kelp_a, -0.3, 4.6),
        (76, 278, 158, -12, 16, kelp_b, -1.4, 4.1),
        (1126, 278, 154, -14, 16, kelp_b, -2.0, 4.8),
        (1148, 280, 122, 10, 14, kelp_c, -0.5, 3.9),
    ):
        b.append(_kelp_blade(kx, ky, kh, kl, kw, kc + '44', t['ink'], 'kelp', kdel, kdur))

    # Back sand ridge + Seabed Fiber-Optic Conduits connecting Stage 01 -> 02 -> 03
    b.append('<path d="M0 272 Q260 256 520 266 T1040 260 Q1140 256 1200 268 L1200 312 L0 312 Z" fill="%s"/>' % sand_back)
    tr_l = 'M198 258 Q362 248 530 258'
    tr_r = 'M670 258 Q836 248 1004 258'
    b.append('<path d="%s" fill="none" stroke="%s" stroke-opacity="0.28" stroke-width="2" stroke-linecap="round"/>' % (tr_l, fiber_base))
    b.append('<path d="%s" fill="none" stroke="%s" stroke-opacity="0.28" stroke-width="2" stroke-linecap="round"/>' % (tr_r, fiber_base))
    b.append('<path class="fiber-a" d="%s" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>' % (tr_l, fiber_pulse1))
    b.append('<path class="fiber-b" d="%s" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>' % (tr_r, fiber_pulse2))

    # STAGE 01 HARDWARE (LEFT, cx=160): RAW VECTOR INGEST SILO
    b.append('<circle class="led1" cx="160" cy="218" r="38" fill="url(#auraBlue)"/>')
    b.append('<polygon points="122,270 130,190 190,190 198,270" fill="%s" stroke="%s" stroke-width="1.1"/>' % (mach_body, mach_stroke))
    b.append('<rect x="134" y="180" width="52" height="14" rx="2.5" fill="%s" stroke="%s" stroke-width="0.9"/>' % (mach_trim, mach_stroke))
    b.append('<polygon points="184,185 198,182 194,196 184,196" fill="%s" stroke="%s" stroke-width="0.8"/>' % (pkt_raw, mach_stroke))
    b.append('<rect x="138" y="200" width="44" height="54" rx="4" fill="%s" stroke="%s" stroke-width="0.9"/>' % (mach_glass, mach_stroke))
    for rx_s, ry_s in ((150, 218), (168, 224), (153, 240), (170, 244)):
        b.append('<g transform="translate(%d %d)">%s</g>' % (rx_s, ry_s, _file_icon(pkt_raw, file_paper, pkt_raw, scale=0.65)))
    b.append(mono_text(160, 189.5, 'RAW', 7.4, pkt_raw, 'middle'))

    # STAGE 02 HARDWARE (CENTER, cx=600): SUBMERGED RAG / LLM PROCESSING MACHINE
    b.append('<circle class="proc-glow" cx="600" cy="208" r="56" fill="url(#auraGreen)"/>')
    b.append('<polygon points="518,194 550,198 550,218 518,222 524,208" fill="%s" stroke="%s" stroke-width="1.0"/>' % (mach_trim, mach_stroke))
    b.append('<line x1="523" x2="523" y1="196" y2="220" stroke="%s" stroke-width="2.2" stroke-linecap="round"/>' % pkt_raw)
    b.append('<polygon points="650,198 682,194 676,208 682,222 650,218" fill="%s" stroke="%s" stroke-width="1.0"/>' % (mach_trim, mach_stroke))
    b.append('<line x1="677" x2="677" y1="196" y2="220" stroke="%s" stroke-width="2.2" stroke-linecap="round"/>' % pkt_vec)
    b.append('<polygon points="540,270 548,176 566,166 634,166 652,176 660,270" fill="%s" stroke="%s" stroke-width="1.2"/>' % (mach_body, mach_stroke))
    b.append('<rect x="572" y="162" width="56" height="8" rx="2" fill="%s" stroke="%s" stroke-width="0.9"/>' % (mach_trim, mach_stroke))
    b.append(mono_text(535, 190, 'IN', 7.2, pkt_raw, 'middle'))
    b.append(mono_text(665, 190, 'OUT', 7.2, pkt_vec, 'middle'))
    b.append('<circle cx="600" cy="208" r="29" fill="%s" stroke="%s" stroke-width="1.2"/>' % (mach_glass, mach_stroke))
    b.append('<circle cx="600" cy="208" r="23" fill="none" stroke="%s" stroke-width="1.8" stroke-dasharray="14 8 6 8" class="orb-spin" stroke-opacity="0.80"/>' % pkt_raw)
    b.append('<circle cx="600" cy="208" r="16" fill="none" stroke="%s" stroke-width="1.4" stroke-dasharray="10 6" class="orb-spin2" stroke-opacity="0.84"/>' % pkt_vec)
    b.append('<polygon points="600,196 610,208 600,220 590,208" fill="%s" fill-opacity="0.28" stroke="%s" stroke-width="1.1"/>' % (pkt_vec, pkt_vec))
    b.append('<rect x="564" y="242" width="72" height="18" rx="3" fill="%s" stroke="%s" stroke-width="0.8"/>' % (mach_glass, mach_stroke))
    for bx_e, bcls_e, bcol_e in (
        (574, 'eq1', pkt_raw),
        (586, 'eq2', pkt_raw),
        (598, 'eq3', pkt_vec),
        (610, 'eq2', pkt_llm),
        (622, 'eq1', pkt_vec),
    ):
        b.append('<rect class="%s" x="%d" y="245" width="6" height="12" rx="1.5" fill="%s"/>' % (bcls_e, bx_e, bcol_e))

    # STAGE 03 HARDWARE (RIGHT, cx=1040): CLASSIFIED OUTPUT TERMINAL (VEC / LLM / API)
    b.append('<circle class="led3" cx="1040" cy="218" r="42" fill="url(#auraGreen)"/>')
    b.append('<polygon points="1000,192 1016,196 1016,214 1000,218 1004,205" fill="%s" stroke="%s" stroke-width="1.0"/>' % (mach_trim, mach_stroke))
    b.append('<line x1="1003" x2="1003" y1="194" y2="216" stroke="%s" stroke-width="2.2" stroke-linecap="round"/>' % pkt_vec)
    b.append('<polygon points="1004,270 1010,174 1070,174 1076,270" fill="%s" stroke="%s" stroke-width="1.1"/>' % (mach_body, mach_stroke))
    b.append('<rect x="1014" y="182" width="52" height="72" rx="4" fill="%s" stroke="%s" stroke-width="0.9"/>' % (mach_glass, mach_stroke))
    for by_r, bcol_r, blab_r, bcls_r in (
        (188, pkt_vec, 'VEC', 'bay1'),
        (208, pkt_llm, 'LLM', 'bay2'),
        (228, pkt_api, 'API', 'bay3'),
    ):
        b.append('<g class="%s">' % bcls_r)
        b.append('<rect x="1019" y="%d" width="42" height="14" rx="2.5" fill="%s" fill-opacity="0.16" stroke="%s" stroke-width="0.8"/>' % (by_r, bcol_r, bcol_r))
        b.append('<circle cx="1026" cy="%d" r="2.4" fill="%s"/>' % (by_r + 7, bcol_r))
        b.append(mono_text(1045, by_r + 9.5, blab_r, 7.6, bcol_r, 'middle'))
        b.append('</g>')

    # Internal Machine Core File Transformation (raw cyan document -> classified emerald-gold output document)
    b.append('<g class="pk-core-in">%s</g>' % _file_icon(pkt_raw, file_paper, pkt_raw, scale=0.88))
    b.append('<g class="pk-core-out">%s</g>' % _file_icon(pkt_vec, file_paper_out, pkt_vec, accent2=pkt_llm, scale=0.92))

    # MOUTH PAYLOAD FILES (attached directly at each fish's lips!)
    f1_mouth_file = _file_icon(pkt_raw, file_paper, pkt_raw, scale=0.86)
    f2_mouth_file = _file_icon(pkt_vec, file_paper_out, pkt_vec, accent2=pkt_llm, scale=0.90)

    # FISH 2: Fast Emerald Output Carrier Koi carrying classified file visibly in mouth -> Stage 03 bays
    f2_markup = _koi_svg(
        'f2B', 'f2F', t['surface'], '#0D1117', f2_acc, f2_spine,
        (pkt_llm, pkt_vec, pkt_llm, pkt_api), f2_mouth_file,
        scale=1.12, tail_cls='tail2', pec_cls='pec1', dorsal_cls='dor1',
        carry_cls='f2-carry', wake_cls='f2-wake', mouth_cls='f2-mouth', variant='companion',
    )
    b.append('<g class="f2x"><g class="f2y">')
    b.append('<g class="f2rot"><g class="f2flip">%s</g></g>' % f2_markup)
    b.append('<circle class="wbub" cx="0" cy="-6" r="1.7" fill="none" stroke="%s" stroke-opacity="0.6" stroke-width="0.8"/>' % bubble_stroke)
    b.append('</g></g>')

    # FISH 1: Fast Sapphire Input Carrier Koi carrying raw file visibly in mouth -> Machine IN
    f1_markup = _koi_svg(
        'f1B', 'f1F', '#FFFFFF', '#0D1117', f1_acc, f1_spine,
        (pkt_raw, pkt_raw, fiber_pulse1, pkt_raw), f1_mouth_file,
        scale=1.24, tail_cls='tail1', pec_cls='pec1', dorsal_cls='dor1',
        carry_cls='f1-carry', wake_cls='f1-wake', mouth_cls='f1-mouth', variant='emperor',
    )
    b.append('<g class="f1x"><g class="f1y">')
    b.append('<g class="f1rot"><g class="f1flip">%s</g></g>' % f1_markup)
    b.append('<circle class="wbub" cx="0" cy="-8" r="2.1" fill="none" stroke="%s" stroke-opacity="0.65" stroke-width="0.9" style="animation-delay:-0.8s"/>' % bubble_stroke)
    b.append('</g></g>')

    # Synchronized Hand-Off Transfers IN FRONT of silhouettes so files visibly pass from Vault -> Mouth -> Machine -> Mouth -> Classified Bays!
    b.append('<g class="pk-load-file">%s</g>' % _file_icon(pkt_raw, file_paper, pkt_raw, scale=0.92))
    b.append('<g class="pk-drop-file">%s</g>' % _file_icon(pkt_raw, file_paper, pkt_raw, scale=0.95))
    b.append('<g class="pk-disp-file">%s</g>' % _file_icon(pkt_vec, file_paper_out, pkt_vec, accent2=pkt_llm, scale=0.92))
    b.append('<g class="pk-out-v">%s</g>' % _packet_shard(pkt_vec, pkt_vec, 4.2, 'diamond'))
    b.append('<g class="pk-out-l">%s</g>' % _packet_shard(pkt_llm, pkt_llm, 4.0, 'tri'))
    b.append('<g class="pk-out-a">%s</g>' % _packet_shard(pkt_api, pkt_api, 3.8, 'hex'))

    # Clean Foreground Seabed Strip with Recessed Architectural Classifications
    b.append('<path d="M0 272 Q260 264 600 268 T1200 272 L1200 312 L0 312 Z" fill="%s"/>' % sand_front)
    b.append('<line x1="256" x2="478" y1="286" y2="286" stroke="%s" stroke-opacity="0.28" stroke-width="0.9" stroke-dasharray="3 3"/>' % fiber_base)
    b.append('<line x1="704" x2="932" y1="286" y2="286" stroke="%s" stroke-opacity="0.28" stroke-width="0.9" stroke-dasharray="3 3"/>' % fiber_pulse2)

    for sx_c, dx_led, slabel, scol, scls in (
        (164, 78, '01 · RAW VECTOR DATA', pkt_raw, 'led1'),
        (604, 496, '02 · RAG / LLM ENGINE', pkt_vec, 'led2'),
        (1042, 954, '03 · CLASSIFIED OUTPUT', pkt_llm, 'led3'),
    ):
        b.append('<circle class="%s" cx="%d" cy="285.5" r="2.6" fill="%s"/>' % (scls, dx_led, scol))
        b.append(mono_text(sx_c, 289, slabel, 8.8, label_ink, 'middle', extra=' style="letter-spacing:1.05px"'))

    # Fast rising aerator bubbles
    for bx, by, br, bdel, bdur in (
        (146, 182, 2.0, 0.0, 3.2), (176, 180, 2.8, -1.2, 3.6),
        (586, 162, 1.9, -0.5, 3.3), (614, 162, 2.6, -1.8, 3.7),
        (1024, 174, 2.1, -0.9, 3.4), (1054, 174, 2.9, -2.3, 3.8),
    ):
        b.append(
            '<circle class="bub" cx="%d" cy="%d" r="%.1f" fill="%s" fill-opacity="0.14" '
            'stroke="%s" stroke-opacity="0.70" stroke-width="1" style="animation-delay:%.1fs;animation-duration:%.1fs"/>'
            % (bx, by, br, bubble_stroke, bubble_stroke, bdel, bdur)
        )

    for dy_t in (70, 124, 178, 232):
        b.append('<line x1="8" x2="15" y1="%d" y2="%d" stroke="%s" stroke-opacity="0.26" stroke-width="1"/>' % (dy_t, dy_t, label_muted))
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#glassEdge)"/>' % (tx, ty, tw, th))
    b.append('</g>')

    # Rimless beveled glass frame + plinth
    b.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="12" fill="none" stroke="%s" stroke-width="1.2"/>'
             % (tx + 0.5, ty + 0.5, tw - 1, th - 1, glass_stroke))
    b.append('<rect x="28" y="%d" width="%d" height="3.5" rx="1.75" fill="%s" stroke="%s" stroke-width="0.7"/>' % (ty + th + 2.5, W - 56, plinth_bg, glass_stroke))

    return svg(H, 'Executive glass aquarium with two fast koi carrying files in their mouths into an AI/RAG processor and classified outputs.', ''.join(b), css, defs, gap=0)
