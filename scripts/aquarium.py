"""Dual-theme architectural aquarium illustrating an end-to-end AI / RAG data pipeline.

Stage 01 (RAW VECTOR DATA): Left crystal storage hopper feeds un-classified cyan shards
to Koi 1, which carries and deposits them into the left INTAKE funnel of the central
submerged Processing Machine.
Stage 02 (RAG / LLM ENGINE): Inside the transparent containment core, rotating vector
rings, spiking telemetry bars, and the overhead Transformer web visibly process raw
cyan shards into classified Emerald, Gold, and Sapphire outputs, ejected via OUT.
Stage 03 (CLASSIFIED OUTPUT): Koi 2 receives processed shards from the right nozzle
and delivers them into the 3 classified output bays (VEC / LLM / API) on the right.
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


def _packet_shard(fill_col, halo_col, size=5.0, shape='diamond'):
    """Crisp luminescent geometric data packet."""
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
    scale,
    tail_cls,
    pec_cls,
    dorsal_cls,
    carry_cls,
    wake_cls,
    variant='emperor',
):
    """Sculptural silk-veil koi with glowing neural carry core & trailing packets."""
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
        ornament = (
            '<path d="M22 -10 C12 -12 5 -7 7 1 C9 7 17 7 23 1.5 C27 -3 26 -9 22 -10 Z" fill="%s" fill-opacity="0.30"/>'
            '<path d="M-4 -11 C-12 -10 -16 -4.5 -13.5 2 C-10 5.5 -3 3.5 -1 -2 C0 -6.5 -1 -10 -4 -11 Z" fill="%s" fill-opacity="0.22"/>'
            '<path d="M21 -0.5 L-22 -0.5" fill="none" stroke="%s" stroke-opacity="0.58" stroke-width="1.0" stroke-dasharray="3 2"/>'
            '<circle cx="13" cy="-0.5" r="1.5" fill="%s" fill-opacity="0.82"/>'
            '<circle cx="-1" cy="-0.5" r="1.5" fill="%s" fill-opacity="0.82"/>'
            '<circle cx="-15" cy="-0.5" r="1.3" fill="%s" fill-opacity="0.72"/>'
            '<g class="%s" style="transform-origin:10px -1px">'
            '<circle cx="10" cy="-1" r="7.5" fill="%s" fill-opacity="0.32"/>'
            '<polygon points="10,-5.5 14.5,-1 10,3.5 5.5,-1" fill="%s" stroke="#FFFFFF" stroke-width="0.75"/>'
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
        ornament = (
            '<path d="M25 -2.2 L-18 -2.2 C-19 -1 -19 1 -18 2.2 L25 2.2 C28 1 28 -1 25 -2.2 Z" fill="%s" fill-opacity="0.34"/>'
            '<path d="M16 -0.2 L-14 -0.2" fill="none" stroke="%s" stroke-opacity="0.58" stroke-width="0.95" stroke-dasharray="2.5 2"/>'
            '<circle cx="9" cy="-0.2" r="1.3" fill="%s" fill-opacity="0.82"/>'
            '<circle cx="-5" cy="-0.2" r="1.2" fill="%s" fill-opacity="0.78"/>'
            '<g class="%s" style="transform-origin:6px -0.5px">'
            '<circle cx="6" cy="-0.5" r="6.8" fill="%s" fill-opacity="0.34"/>'
            '<polygon points="6,-4.8 10.2,-0.5 6,3.8 1.8,-0.5" fill="%s" stroke="#FFFFFF" stroke-width="0.75"/>'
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
        )
    )


def aquarium(t, mode):
    """Build dual-theme rimless aquarium featuring Koi 1 -> Processing Machine -> Koi 2 -> Classified Output."""
    H = 312
    tx, ty, tw, th = 1, 8, W - 2, H - 16  # 1198 x 296 seamless tank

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
        '<stop offset="0" stop-color="%s" stop-opacity="0.52"/><stop offset="0.55" stop-color="%s" stop-opacity="0.24"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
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

    css_blocks = [
        font_css(sans=(), mono=True),
        '.wv1{animation:wv1 7.5s linear infinite}@keyframes wv1{0%{transform:translateX(0)}100%{transform:translateX(-240px)}}',
        '.wv2{animation:wv2 11s linear infinite}@keyframes wv2{0%{transform:translateX(-240px)}100%{transform:translateX(0)}}',
        '.cur1{animation:cur1 18s linear infinite}@keyframes cur1{0%{transform:translateX(0)}100%{transform:translateX(-360px)}}',
        '.cur2{animation:cur2 24s linear infinite}@keyframes cur2{0%{transform:translateX(-360px)}100%{transform:translateX(0)}}',
        '.ray{animation:ray 7s ease-in-out infinite}@keyframes ray{0%,100%{opacity:.40;transform:skewX(-12deg) translateX(0)}50%{opacity:.86;transform:skewX(-8deg) translateX(16px)}}',
        '.kelp{transform-box:fill-box;transform-origin:bottom center;animation:kelp 5.5s ease-in-out infinite}',
        '@keyframes kelp{0%,100%{transform:rotate(-4.5deg)}50%{transform:rotate(5.5deg)}}',
        # Transformer web continuous light pulses + center RAG spike
        '.att-flow1{stroke-dasharray:16 172;animation:att1 5.33s linear infinite}@keyframes att1{from{stroke-dashoffset:188}to{stroke-dashoffset:0}}',
        '.att-flow2{stroke-dasharray:14 146;animation:att2 4.0s linear infinite}@keyframes att2{from{stroke-dashoffset:160}to{stroke-dashoffset:0}}',
        '.n-in{animation:nin 16s ease-in-out infinite}@keyframes nin{0%,100%{opacity:.34}8%,24%{opacity:1}}',
        '.n-mid{animation:nmid 16s ease-in-out infinite}@keyframes nmid{0%,42%{opacity:.28}48%,58%{opacity:1}66%,100%{opacity:.28}}',
        '.n-out{animation:nout 16s ease-in-out infinite}@keyframes nout{0%,72%{opacity:.30}80%,94%{opacity:1}98%,100%{opacity:.30}}',
        # Machine internals: continuous orbital turbine + surge on RAG cycle (46%-58%)
        '.orb-spin{transform-box:fill-box;transform-origin:center;animation:orb 6s linear infinite}@keyframes orb{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}',
        '.orb-spin2{transform-box:fill-box;transform-origin:center;animation:orb2 9s linear infinite}@keyframes orb2{from{transform:rotate(360deg)}to{transform:rotate(0deg)}}',
        '.proc-glow{animation:pglow 16s ease-in-out infinite}@keyframes pglow{0%,42%{opacity:.20}49%,57%{opacity:1}64%,100%{opacity:.20}}',
        '.proc-beam{animation:pbeam 16s ease-out infinite}@keyframes pbeam{0%,46%{opacity:0;transform:scaleY(.35)}51%{opacity:.95;transform:scaleY(1.0)}60%,100%{opacity:0;transform:scaleY(1.05)}}',
        '.proc-ring{transform-box:fill-box;transform-origin:center;animation:pring 16s cubic-bezier(.16,1,.3,1) infinite}@keyframes pring{0%,46%{transform:scale(.25);opacity:0}49%{opacity:.90}62%{transform:scale(1.38);opacity:0}100%{opacity:0}}',
        '.eq1{transform-box:fill-box;transform-origin:bottom center;animation:eq1 16s ease-in-out infinite}@keyframes eq1{0%,43%,62%,100%{transform:scaleY(.35)}48%{transform:scaleY(1.0)}53%{transform:scaleY(.55)}57%{transform:scaleY(.92)}}',
        '.eq2{transform-box:fill-box;transform-origin:bottom center;animation:eq2 16s ease-in-out infinite}@keyframes eq2{0%,44%,62%,100%{transform:scaleY(.45)}49%{transform:scaleY(.70)}54%{transform:scaleY(1.0)}58%{transform:scaleY(.62)}}',
        '.eq3{transform-box:fill-box;transform-origin:bottom center;animation:eq3 16s ease-in-out infinite}@keyframes eq3{0%,43%,62%,100%{transform:scaleY(.30)}48%{transform:scaleY(.95)}52%{transform:scaleY(.48)}56%{transform:scaleY(1.0)}}',
        # Station plinth status LEDs & Right Classification Bays (VEC / LLM / API)
        '.led1{animation:l1 16s ease-in-out infinite}@keyframes l1{0%,15%{opacity:1}25%,100%{opacity:.32}}',
        '.led2{animation:l2 16s ease-in-out infinite}@keyframes l2{0%,42%{opacity:.32}48%,58%{opacity:1}65%,100%{opacity:.32}}',
        '.led3{animation:l3 16s ease-in-out infinite}@keyframes l3{0%,80%{opacity:.32}85%,96%{opacity:1}100%{opacity:.32}}',
        '.bay1{animation:bay1 16s ease-in-out infinite}@keyframes bay1{0%,80%{opacity:.48}85%,95%{opacity:1}99%,100%{opacity:.48}}',
        '.bay2{animation:bay2 16s ease-in-out infinite}@keyframes bay2{0%,82%{opacity:.48}87%,96%{opacity:1}99%,100%{opacity:.48}}',
        '.bay3{animation:bay3 16s ease-in-out infinite}@keyframes bay3{0%,84%{opacity:.48}89%,97%{opacity:1}99%,100%{opacity:.48}}',
        # Seabed directional pulses synced to active lane
        '.fiber-a{stroke-dasharray:20 280;animation:fiba 16s linear infinite}@keyframes fiba{0%,12%{stroke-dashoffset:300;opacity:0}16%{opacity:1}44%{stroke-dashoffset:-300;opacity:1}48%,100%{stroke-dashoffset:-300;opacity:0}}',
        '.fiber-b{stroke-dasharray:20 280;animation:fibb 16s linear infinite}@keyframes fibb{0%,56%{stroke-dashoffset:300;opacity:0}60%{opacity:1}86%{stroke-dashoffset:-300;opacity:1}90%,100%{stroke-dashoffset:-300;opacity:0}}',
        # Koi fin propulsion
        '.tail1{animation:tail1 .72s ease-in-out infinite}@keyframes tail1{0%,100%{transform:scaleX(1) skewY(-4deg)}50%{transform:scaleX(.72) skewY(5deg)}}',
        '.tail2{animation:tail2 .60s ease-in-out infinite}@keyframes tail2{0%,100%{transform:scaleX(1) skewY(4deg)}50%{transform:scaleX(.70) skewY(-5deg)}}',
        '.pec1{animation:pec1 1.0s ease-in-out infinite}@keyframes pec1{0%,100%{transform:rotate(0deg)}50%{transform:rotate(14deg)}}',
        '.dor1{animation:dor1 1.4s ease-in-out infinite}@keyframes dor1{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.84)}}',
        # Fish carry cores & trailing wake
        '.f1-carry{animation:f1c 16s ease-in-out infinite}@keyframes f1c{0%,5%{opacity:.18}12%,44%{opacity:1}49%,100%{opacity:.18}}',
        '.f1-wake{animation:f1w 16s ease-in-out infinite}@keyframes f1w{0%,10%{opacity:0}15%,43%{opacity:.95}48%,100%{opacity:0}}',
        '.f2-carry{animation:f2c 16s ease-in-out infinite}@keyframes f2c{0%,52%{opacity:.18}58%,85%{opacity:1}91%,100%{opacity:.18}}',
        '.f2-wake{animation:f2w 16s ease-in-out infinite}@keyframes f2w{0%,56%{opacity:0}61%,84%{opacity:.95}89%,100%{opacity:0}}',
        # KOI 1 (RAW INGEST CARRIER): left lane ONLY (x=242 -> x=462 -> x=242), ultra-crisp 0.24s pivot turns
        '.f1x{animation:f1x 16s cubic-bezier(.42,0,.58,1) infinite}',
        '@keyframes f1x{0%,13%{transform:translateX(242px)}43%,49%{transform:translateX(462px)}54%{transform:translateX(432px)}75%{transform:translateX(305px)}96%,100%{transform:translateX(242px)}}',
        '.f1y{animation:f1y 16s ease-in-out infinite}',
        '@keyframes f1y{0%,13%{transform:translateY(170px)}28%{transform:translateY(144px)}43%,49%{transform:translateY(206px)}54%{transform:translateY(146px)}75%{transform:translateY(120px)}96%,100%{transform:translateY(170px)}}',
        '.f1rot{animation:f1r 16s ease-in-out infinite}',
        '@keyframes f1r{0%,13%{transform:rotate(-2deg)}28%{transform:rotate(-5deg)}43%,49%{transform:rotate(3deg)}53%,55%{transform:rotate(-4deg)}75%{transform:rotate(4deg)}96%,100%{transform:rotate(-2deg)}}',
        '.f1flip{animation:f1fl 16s ease-in-out infinite}',
        '@keyframes f1fl{0%,51.5%{transform:scaleX(1)}52.2%{transform:scaleX(0.42)}52.8%{transform:scaleX(-0.42)}53.5%,96.0%{transform:scaleX(-1)}96.7%{transform:scaleX(-0.42)}97.3%{transform:scaleX(0.42)}98%,100%{transform:scaleX(1)}}',
        # KOI 2 (CLASSIFIED OUTPUT CARRIER): right lane ONLY (x=722..958), ultra-crisp 0.24s pivot turns
        '.f2x{animation:f2x 16s cubic-bezier(.42,0,.58,1) infinite}',
        '@keyframes f2x{0%{transform:translateX(956px)}25%{transform:translateX(840px)}52%,57.5%{transform:translateX(722px)}60%{transform:translateX(738px)}84%,90%{transform:translateX(958px)}100%{transform:translateX(956px)}}',
        '.f2y{animation:f2y 16s ease-in-out infinite}',
        '@keyframes f2y{0%{transform:translateY(132px)}25%{transform:translateY(118px)}52%,57.5%{transform:translateY(206px)}61%{transform:translateY(194px)}72%{transform:translateY(148px)}84%,90%{transform:translateY(202px)}100%{transform:translateY(132px)}}',
        '.f2rot{animation:f2r 16s ease-in-out infinite}',
        '@keyframes f2r{0%{transform:rotate(4deg)}25%{transform:rotate(-4deg)}52%,57.5%{transform:rotate(0deg)}61%{transform:rotate(-5deg)}84%,90%{transform:rotate(3deg)}100%{transform:rotate(4deg)}}',
        '.f2flip{animation:f2fl 16s ease-in-out infinite}',
        '@keyframes f2fl{0%,57.8%{transform:scaleX(-1)}58.4%{transform:scaleX(-0.42)}59.0%{transform:scaleX(0.42)}59.6%,90.5%{transform:scaleX(1)}91.1%{transform:scaleX(0.42)}91.7%{transform:scaleX(-0.42)}92.4%,100%{transform:scaleX(-1)}}',
        # 1) Left Station -> Koi 1 pickup [2%-14%]: (182,188) -> curving ahead to dorsal slot (256,166)
        '.pk-load1{animation:pl1 16s ease-out infinite}@keyframes pl1{0%,2%{transform:translate(184px,188px) scale(.55);opacity:0}5%{opacity:1}12%{transform:translate(254px,168px) scale(1);opacity:1}15%,100%{transform:translate(262px,168px) scale(.2);opacity:0}}',
        '.pk-load2{animation:pl2 16s ease-out infinite}@keyframes pl2{0%,4%{transform:translate(180px,192px) scale(.45);opacity:0}7%{opacity:.95}14%{transform:translate(244px,172px) scale(.92);opacity:.95}17%,100%{transform:translate(254px,170px) scale(.2);opacity:0}}',
        # 2) Koi 1 drops into Machine IN [43%-49%]: (516,206) -> (552,208)
        '.pk-drop{animation:pdr 16s ease-in infinite}@keyframes pdr{0%,43%{transform:translate(514px,206px) scale(.6);opacity:0}44.5%{opacity:1}48.5%{transform:translate(556px,208px) scale(1);opacity:1}50%,100%{transform:translate(566px,208px) scale(.2);opacity:0}}',
        # 3) INSIDE Machine Processing Reactor [48%-55%]: travels through Core (556 -> 600 -> 646)
        '.pk-core-in{animation:pci 16s linear infinite}@keyframes pci{0%,47.5%{transform:translate(554px,208px) scale(.5);opacity:0}49%{transform:translate(578px,208px) scale(1.1);opacity:1}51.5%{transform:translate(600px,208px) scale(1.25);opacity:1}53%,100%{transform:translate(600px,208px) scale(.2);opacity:0}}',
        '.pk-core-out{animation:pco 16s linear infinite}@keyframes pco{0%,50.5%{transform:translate(600px,208px) scale(.4);opacity:0}52%{transform:translate(602px,208px) scale(1.25);opacity:1}55%{transform:translate(646px,208px) scale(1.05);opacity:1}56.5%,100%{transform:translate(656px,208px) scale(.2);opacity:0}}',
        # 4) Machine OUT -> Koi 2 intake [53.5%-58.5%]
        '.pk-disp1{animation:pdp1 16s ease-out infinite}@keyframes pdp1{0%,53.5%{transform:translate(650px,206px) scale(.5);opacity:0}55%{opacity:1}58%{transform:translate(684px,206px) scale(1.0);opacity:1}60%,100%{transform:translate(692px,206px) scale(.2);opacity:0}}',
        '.pk-disp2{animation:pdp2 16s ease-out infinite}@keyframes pdp2{0%,54.5%{transform:translate(650px,210px) scale(.4);opacity:0}56%{opacity:.95}59%{transform:translate(686px,202px) scale(.92);opacity:.95}61%,100%{transform:translate(694px,202px) scale(.2);opacity:0}}',
        # 5) Koi 2 delivers Classified Trio -> left LED socket of VEC/LLM/API bays (x=1025, NEVER occludes bay text @ 1046!)
        '.pk-out-v{animation:pov 16s ease-out infinite}@keyframes pov{0%,83%{transform:translate(996px,202px) scale(.5);opacity:0}84.5%{opacity:1}89.5%{transform:translate(1025px,195px) scale(.95);opacity:1}92%,100%{transform:translate(1026px,195px) scale(.2);opacity:0}}',
        '.pk-out-l{animation:pol 16s ease-out infinite}@keyframes pol{0%,84%{transform:translate(996px,204px) scale(.5);opacity:0}85.5%{opacity:1}90.5%{transform:translate(1025px,215px) scale(.95);opacity:1}93%,100%{transform:translate(1026px,215px) scale(.2);opacity:0}}',
        '.pk-out-a{animation:poa 16s ease-out infinite}@keyframes poa{0%,85%{transform:translate(996px,206px) scale(.5);opacity:0}86.5%{opacity:1}91.5%{transform:translate(1025px,235px) scale(.95);opacity:1}94%,100%{transform:translate(1026px,235px) scale(.2);opacity:0}}',
        # Bubbles
        '.bub{animation:bub 4.6s ease-in infinite}',
        '@keyframes bub{0%{transform:translate(0,0) scale(.65);opacity:0}12%{opacity:.78}45%{transform:translate(-5px,-82px) scale(.9)}75%{transform:translate(4px,-158px) scale(1.05);opacity:.6}95%{transform:translate(-2px,-214px) scale(1.15);opacity:.18}100%{transform:translate(0,-230px) scale(1.2);opacity:0}}',
        '.wbub{animation:wb 2.8s ease-out infinite}@keyframes wb{0%{transform:translate(0,0) scale(.7);opacity:.65}100%{transform:translate(-14px,-34px) scale(1.15);opacity:0}}',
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
        b.append('<circle class="n-in" cx="%d" cy="%d" r="3.2" fill="%s" stroke="#FFFFFF" stroke-width="0.7" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, pkt_raw, k * 0.2))
    for k, (nx_c, ny_c) in enumerate(mid_nodes):
        b.append('<circle class="n-mid" cx="%d" cy="%d" r="8.5" fill="%s" fill-opacity="0.22" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, pkt_vec, k * 0.12))
        b.append('<circle class="n-mid" cx="%d" cy="%d" r="3.8" fill="%s" stroke="#FFFFFF" stroke-width="0.8" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, pkt_vec, k * 0.15))
    for k, (nx_c, ny_c) in enumerate(out_nodes):
        b.append('<circle class="n-out" cx="%d" cy="%d" r="3.2" fill="%s" stroke="#FFFFFF" stroke-width="0.7" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, pkt_llm, k * 0.2))
    b.append('</g>')

    # Vertical Optical Projection Beam + Core Sonar Ring emitted above Center Machine
    b.append('<rect class="proc-beam" x="582" y="64" width="36" height="106" rx="18" fill="url(#ragBeamG)" style="transform-origin:600px 170px"/>')
    b.append('<circle class="proc-ring" cx="600" cy="208" r="54" fill="none" stroke="%s" stroke-width="1.5"/>' % fiber_pulse2)

    # Volumetric rays & surface waves
    for rx, rw, r_del, r_dur in ((145, 76, 0.0, 7.0), (415, 98, -2.2, 8.4), (725, 66, -4.1, 6.6), (965, 86, -1.3, 7.8)):
        b.append(
            '<polygon class="ray" points="%d,%d %d,%d %d,%d %d,%d" fill="url(#rayG)" style="animation-delay:%.1fs;animation-duration:%.1fs"/>'
            % (rx, ty, rx + rw, ty, rx + rw + 68, ty + th, rx + 42, ty + th, r_del, r_dur)
        )
    b.append('<path class="wv2" d="%s" fill="%s" fill-opacity="0.06"/>' % (wave_path(ty + 28, 4.0), wave_col2))
    b.append('<path class="wv1" d="%s" fill="%s" fill-opacity="0.07"/>' % (wave_path(ty + 30, 5.2), wave_col1))
    wave_line = wave_path(ty + 29, 4.5).split(' L1680')[0]
    b.append('<path class="wv1" d="%s" fill="none" stroke="%s" stroke-opacity="0.38" stroke-width="1.4"/>' % (wave_line, wave_col1))

    # Flanking kelp & coral
    b.append(_coral_fan(96, 266, coral_col, 'kelp', -0.9))
    b.append(_coral_fan(1108, 268, kelp_b, 'kelp', -2.3))
    for kx, ky, kh, kl, kw, kc, kdel, kdur in (
        (52, 276, 134, 14, 14, kelp_a, -0.4, 6.2),
        (76, 278, 158, -12, 16, kelp_b, -1.9, 5.4),
        (1126, 278, 154, -14, 16, kelp_b, -2.8, 6.4),
        (1148, 280, 122, 10, 14, kelp_c, -0.7, 5.1),
    ):
        b.append(_kelp_blade(kx, ky, kh, kl, kw, kc + '44', t['ink'], 'kelp', kdel, kdur))

    # Back sand ridge
    b.append('<path d="M0 272 Q240 256 520 266 T1040 260 Q1140 256 1200 268 L1200 312 L0 312 Z" fill="%s"/>' % sand_back)

    # Seabed Fiber-Optic Conduits connecting Stage 01 -> 02 -> 03
    tr_l = 'M198 258 Q362 248 530 258'
    tr_r = 'M670 258 Q836 248 1004 258'
    b.append('<path d="%s" fill="none" stroke="%s" stroke-opacity="0.28" stroke-width="2" stroke-linecap="round"/>' % (tr_l, fiber_base))
    b.append('<path d="%s" fill="none" stroke="%s" stroke-opacity="0.28" stroke-width="2" stroke-linecap="round"/>' % (tr_r, fiber_base))
    b.append('<path class="fiber-a" d="%s" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>' % (tr_l, fiber_pulse1))
    b.append('<path class="fiber-b" d="%s" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>' % (tr_r, fiber_pulse2))

    # =========================================================================
    # STAGE 01 HARDWARE (LEFT, cx=160): RAW VECTOR INGEST SILO
    # =========================================================================
    b.append('<circle class="led1" cx="160" cy="218" r="38" fill="url(#auraBlue)"/>')
    # Metallic chassis + beveled frame
    b.append('<polygon points="122,270 130,190 190,190 198,270" fill="%s" stroke="%s" stroke-width="1.1"/>' % (mach_body, mach_stroke))
    b.append('<rect x="134" y="180" width="52" height="14" rx="2.5" fill="%s" stroke="%s" stroke-width="0.9"/>' % (mach_trim, mach_stroke))
    # Right-shoulder emitter turret cleanly clear of RAW label
    b.append('<polygon points="184,185 198,182 194,196 184,196" fill="%s" stroke="%s" stroke-width="0.8"/>' % (pkt_raw, mach_stroke))
    # Glass hopper window + queued raw diamond shards
    b.append('<rect x="138" y="200" width="44" height="54" rx="4" fill="%s" stroke="%s" stroke-width="0.9"/>' % (mach_glass, mach_stroke))
    for rx_s, ry_s in ((150, 214), (170, 218), (156, 232), (168, 244)):
        b.append('<g transform="translate(%d %d) scale(0.75)">%s</g>' % (rx_s, ry_s, _packet_shard(pkt_raw, pkt_raw, 4.2, 'diamond')))
    b.append(mono_text(160, 189.5, 'RAW', 7.4, pkt_raw, 'middle'))

    # =========================================================================
    # STAGE 02 HARDWARE (CENTER, cx=600): SUBMERGED RAG / LLM PROCESSING MACHINE
    # =========================================================================
    b.append('<circle class="proc-glow" cx="600" cy="208" r="56" fill="url(#auraGreen)"/>')
    # Left Intake Chute (x=518..548, y=194..220) + Right Dispenser Chute (x=652..682, y=194..220)
    b.append('<polygon points="518,194 550,198 550,218 518,222 524,208" fill="%s" stroke="%s" stroke-width="1.0"/>' % (mach_trim, mach_stroke))
    b.append('<line x1="523" x2="523" y1="196" y2="220" stroke="%s" stroke-width="2.2" stroke-linecap="round"/>' % pkt_raw)
    b.append('<polygon points="650,198 682,194 676,208 682,222 650,218" fill="%s" stroke="%s" stroke-width="1.0"/>' % (mach_trim, mach_stroke))
    b.append('<line x1="677" x2="677" y1="196" y2="220" stroke="%s" stroke-width="2.2" stroke-linecap="round"/>' % pkt_vec)
    # Main Bevelled Processing Reactor Body
    b.append('<polygon points="540,270 548,176 566,166 634,166 652,176 660,270" fill="%s" stroke="%s" stroke-width="1.2"/>' % (mach_body, mach_stroke))
    b.append('<rect x="572" y="162" width="56" height="8" rx="2" fill="%s" stroke="%s" stroke-width="0.9"/>' % (mach_trim, mach_stroke))
    # Labels ON left intake & right dispenser collars
    b.append(mono_text(535, 190, 'IN', 7.2, pkt_raw, 'middle'))
    b.append(mono_text(665, 190, 'OUT', 7.2, pkt_vec, 'middle'))
    # Circular Transparent Core Viewport (cx=600, cy=208, r=28)
    b.append('<circle cx="600" cy="208" r="29" fill="%s" stroke="%s" stroke-width="1.2"/>' % (mach_glass, mach_stroke))
    b.append('<circle cx="600" cy="208" r="23" fill="none" stroke="%s" stroke-width="1.8" stroke-dasharray="14 8 6 8" class="orb-spin" stroke-opacity="0.78"/>' % pkt_raw)
    b.append('<circle cx="600" cy="208" r="16" fill="none" stroke="%s" stroke-width="1.4" stroke-dasharray="10 6" class="orb-spin2" stroke-opacity="0.82"/>' % pkt_vec)
    # Central Tensor Core Octahedron
    b.append('<polygon points="600,196 610,208 600,220 590,208" fill="%s" fill-opacity="0.28" stroke="%s" stroke-width="1.1"/>' % (pkt_vec, pkt_vec))
    # Lower 5-Bar Classifier Equalizer Bezel (y=244..260)
    b.append('<rect x="564" y="242" width="72" height="18" rx="3" fill="%s" stroke="%s" stroke-width="0.8"/>' % (mach_glass, mach_stroke))
    for bx_e, bcls_e, bcol_e in (
        (574, 'eq1', pkt_raw),
        (586, 'eq2', pkt_raw),
        (598, 'eq3', pkt_vec),
        (610, 'eq2', pkt_llm),
        (622, 'eq1', pkt_vec),
    ):
        b.append('<rect class="%s" x="%d" y="245" width="6" height="12" rx="1.5" fill="%s"/>' % (bcls_e, bx_e, bcol_e))

    # =========================================================================
    # STAGE 03 HARDWARE (RIGHT, cx=1040): CLASSIFIED OUTPUT TERMINAL (VEC/LLM/API)
    # =========================================================================
    b.append('<circle class="led3" cx="1040" cy="218" r="42" fill="url(#auraGreen)"/>')
    # Left intake funnel open toward Koi 2 (nose @ 998 -> intake @ 1002)
    b.append('<polygon points="1000,192 1016,196 1016,214 1000,218 1004,205" fill="%s" stroke="%s" stroke-width="1.0"/>' % (mach_trim, mach_stroke))
    b.append('<line x1="1003" x2="1003" y1="194" y2="216" stroke="%s" stroke-width="2.2" stroke-linecap="round"/>' % pkt_vec)
    # Glass Sorting Tower Chassis
    b.append('<polygon points="1004,270 1010,174 1070,174 1076,270" fill="%s" stroke="%s" stroke-width="1.1"/>' % (mach_body, mach_stroke))
    b.append('<rect x="1014" y="182" width="52" height="72" rx="4" fill="%s" stroke="%s" stroke-width="0.9"/>' % (mach_glass, mach_stroke))
    # 3 Distinct Output Classification Bays inside the glass tower!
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

    # Internal Machine Core Transformation Shards (inside reactor glass chamber)
    b.append('<g class="pk-core-in">%s</g>' % _packet_shard(pkt_raw, pkt_raw, 4.8, 'diamond'))
    b.append('<g class="pk-core-out">%s</g>' % _packet_shard(pkt_llm, pkt_vec, 5.0, 'tri'))

    # FISH 2: Emerald Synthesizer Koi (picks up processed output from Machine OUT @ x=678 -> delivers to Right Classified Terminal @ x=1002)
    f2_markup = _koi_svg(
        'f2B', 'f2F', t['surface'], '#0D1117', f2_acc, f2_spine,
        (pkt_llm, pkt_vec, pkt_llm, pkt_api),
        scale=1.12, tail_cls='tail2', pec_cls='pec1', dorsal_cls='dor1',
        carry_cls='f2-carry', wake_cls='f2-wake', variant='companion',
    )
    b.append('<g class="f2x"><g class="f2y">')
    b.append('<g class="f2rot"><g class="f2flip">%s</g></g>' % f2_markup)
    b.append('<circle class="wbub" cx="0" cy="-6" r="1.7" fill="none" stroke="%s" stroke-opacity="0.6" stroke-width="0.8"/>' % bubble_stroke)
    b.append('</g></g>')

    # FISH 1: Sapphire Emperor Carrier Koi (loads raw data @ x=184 -> feeds into Machine IN @ x=522)
    f1_markup = _koi_svg(
        'f1B', 'f1F', '#FFFFFF', '#0D1117', f1_acc, f1_spine,
        (pkt_raw, pkt_raw, fiber_pulse1, pkt_raw),
        scale=1.24, tail_cls='tail1', pec_cls='pec1', dorsal_cls='dor1',
        carry_cls='f1-carry', wake_cls='f1-wake', variant='emperor',
    )
    b.append('<g class="f1x"><g class="f1y">')
    b.append('<g class="f1rot"><g class="f1flip">%s</g></g>' % f1_markup)
    b.append('<circle class="wbub" cx="0" cy="-8" r="2.1" fill="none" stroke="%s" stroke-opacity="0.65" stroke-width="0.9" style="animation-delay:-1.2s"/>' % bubble_stroke)
    b.append('</g></g>')

    # External Synchronized Transfer Shards rendered ON TOP of fish silhouettes so pickups/deliveries pop clearly!
    b.append('<g class="pk-load1">%s</g>' % _packet_shard(pkt_raw, pkt_raw, 4.4, 'diamond'))
    b.append('<g class="pk-load2">%s</g>' % _packet_shard(pkt_raw, pkt_raw, 3.8, 'diamond'))
    b.append('<g class="pk-drop">%s</g>' % _packet_shard(pkt_raw, pkt_raw, 4.6, 'diamond'))
    b.append('<g class="pk-disp1">%s</g>' % _packet_shard(pkt_vec, pkt_vec, 4.4, 'diamond'))
    b.append('<g class="pk-disp2">%s</g>' % _packet_shard(pkt_llm, pkt_llm, 4.0, 'tri'))
    b.append('<g class="pk-out-v">%s</g>' % _packet_shard(pkt_vec, pkt_vec, 4.2, 'diamond'))
    b.append('<g class="pk-out-l">%s</g>' % _packet_shard(pkt_llm, pkt_llm, 4.0, 'tri'))
    b.append('<g class="pk-out-a">%s</g>' % _packet_shard(pkt_api, pkt_api, 3.8, 'hex'))

    # Clean Foreground Seabed Strip with Recessed Architectural Classifications (ZERO pill boxes!)
    b.append('<path d="M0 272 Q260 264 600 268 T1200 272 L1200 312 L0 312 Z" fill="%s"/>' % sand_front)
    b.append('<line x1="256" x2="492" y1="286" y2="286" stroke="%s" stroke-opacity="0.28" stroke-width="0.9" stroke-dasharray="3 3"/>' % fiber_base)
    b.append('<line x1="704" x2="932" y1="286" y2="286" stroke="%s" stroke-opacity="0.28" stroke-width="0.9" stroke-dasharray="3 3"/>' % fiber_pulse2)

    for sx_c, dx_led, slabel, scol, scls in (
        (164, 78, '01 · RAW VECTOR DATA', pkt_raw, 'led1'),
        (604, 496, '02 · RAG / LLM ENGINE', pkt_vec, 'led2'),
        (1042, 954, '03 · CLASSIFIED OUTPUT', pkt_llm, 'led3'),
    ):
        b.append('<circle class="%s" cx="%d" cy="285.5" r="2.6" fill="%s"/>' % (scls, dx_led, scol))
        b.append(mono_text(sx_c, 289, slabel, 8.8, label_ink, 'middle', extra=' style="letter-spacing:1.05px"'))

    # Subtle aerator bubbles rising behind hardware vents
    for bx, by, br, bdel, bdur in (
        (146, 182, 2.0, 0.0, 4.4), (176, 180, 2.8, -1.7, 4.9),
        (586, 162, 1.9, -0.6, 4.6), (614, 162, 2.6, -2.5, 5.0),
        (1024, 174, 2.1, -1.2, 4.5), (1054, 174, 2.9, -3.1, 5.1),
    ):
        b.append(
            '<circle class="bub" cx="%d" cy="%d" r="%.1f" fill="%s" fill-opacity="0.14" '
            'stroke="%s" stroke-opacity="0.70" stroke-width="1" style="animation-delay:%.1fs;animation-duration:%.1fs"/>'
            % (bx, by, br, bubble_stroke, bubble_stroke, bdel, bdur)
        )

    # Depth ticks + diagonal glass sheen
    for dy_t in (70, 124, 178, 232):
        b.append('<line x1="8" x2="15" y1="%d" y2="%d" stroke="%s" stroke-opacity="0.26" stroke-width="1"/>' % (dy_t, dy_t, label_muted))
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#glassEdge)"/>' % (tx, ty, tw, th))
    b.append('</g>')

    # Rimless beveled glass frame + plinth
    b.append('<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="12" fill="none" stroke="%s" stroke-width="1.2"/>'
             % (tx + 0.5, ty + 0.5, tw - 1, th - 1, glass_stroke))
    b.append('<rect x="28" y="%d" width="%d" height="3.5" rx="1.75" fill="%s" stroke="%s" stroke-width="0.7"/>' % (ty + th + 2.5, W - 56, plinth_bg, glass_stroke))

    return svg(H, 'Executive glass aquarium showing raw data ingested by Koi 1 into the RAG/LLM processor and classified output delivered by Koi 2.', ''.join(b), css, defs, gap=0)
