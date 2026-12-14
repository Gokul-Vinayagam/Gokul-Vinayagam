"""Dual-theme architectural rimless glass aquarium with synchronized LLM/RAG data transfer.

Zero text clutter, zero HUD boxes, zero seam lines. Two sculpted silk-veiled koi
with internal neural spine circuits physically retrieve luminous vector shards from
the left Crystal Vault, synchronize nose-to-nose across the center RAG Optical Prism
& Transformer Attention web (triggering optical uplink beams and sonar shockwaves),
and deliver synthesized output shards to the right Sanctuary across a unified 16s loop.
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


def _packet_shard(fill_col, halo_col, size=5.5):
    """Crisp luminescent diamond vector shard with soft optical halo (pure geometry)."""
    h = size * 1.45
    pts = '0,-%.1f %.1f,0 0,%.1f -%.1f,0' % (size, h, size, h)
    inner = '0,-%.1f %.1f,0 0,%.1f -%.1f,0' % (size * 0.45, h * 0.45, size * 0.45, h * 0.45)
    return (
        '<circle cx="0" cy="0" r="%.1f" fill="%s" fill-opacity="0.22"/>'
        '<polygon points="%s" fill="%s" stroke="#FFFFFF" stroke-opacity="0.82" stroke-width="0.75"/>'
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
    core_col,
    scale,
    tail_cls,
    pec_cls,
    dorsal_cls,
    carry_cls,
    wake_cls,
    variant='emperor',
):
    """Sculptural silk-veil koi with active neural spine, carried data core & trailing shards."""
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
            # Precision lateral neural circuit + pulsing dorsal core
            '<path d="M21 -0.5 L-22 -0.5" fill="none" stroke="%s" stroke-opacity="0.58" stroke-width="1.0" stroke-dasharray="3 2"/>'
            '<circle cx="13" cy="-0.5" r="1.5" fill="%s" fill-opacity="0.82"/>'
            '<circle cx="-1" cy="-0.5" r="1.5" fill="%s" fill-opacity="0.82"/>'
            '<circle cx="-15" cy="-0.5" r="1.3" fill="%s" fill-opacity="0.72"/>'
            '<g class="%s" style="transform-origin:10px -1px">'
            '<circle cx="10" cy="-1" r="7.5" fill="%s" fill-opacity="0.32"/>'
            '<polygon points="10,-5.5 14.5,-1 10,3.5 5.5,-1" fill="%s" stroke="#FFFFFF" stroke-width="0.75"/>'
            '</g>'
            # Iridescent scale lattice
            '<path d="M10 -7 A5 5 0 0 1 10 5 M4 -8 A5.5 5.5 0 0 1 4 6 M-2 -7.5 A5 5 0 0 1 -2 5.5 M-8 -6.5 A4.5 4.5 0 0 1 -8 4.5" '
            'fill="none" stroke="#FFFFFF" stroke-opacity="0.22" stroke-width="0.85" stroke-linecap="round"/>'
            # Flowing koi barbels
            '<path d="M42 2.2 C45 6.8 43 10.5 39 11.5 M40.5 3.2 C41.5 7.5 38.5 11 35 11.8" '
            'fill="none" stroke="%s" stroke-opacity="0.75" stroke-width="1.0" stroke-linecap="round"/>'
            % (accent_col, accent_col, spine_col, spine_col, spine_col, spine_col, carry_cls, core_col, core_col, eye_outer)
        )
        wake = (
            '<g class="%s">'
            '<g transform="translate(-49 -5)">%s</g>'
            '<g transform="translate(-66 4) scale(0.76)">%s</g>'
            '<g transform="translate(-81 -2) scale(0.55)">%s</g>'
            '</g>'
            % (wake_cls, _packet_shard(core_col, core_col, 3.3), _packet_shard(core_col, core_col, 3.0), _packet_shard(core_col, core_col, 2.7))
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
            % (accent_col, spine_col, spine_col, spine_col, carry_cls, core_col, core_col)
        )
        wake = (
            '<g class="%s">'
            '<g transform="translate(-44 -4)">%s</g>'
            '<g transform="translate(-59 3.5) scale(0.75)">%s</g>'
            '<g transform="translate(-72 -1.5) scale(0.55)">%s</g>'
            '</g>'
            % (wake_cls, _packet_shard(core_col, core_col, 3.1), _packet_shard(core_col, core_col, 2.8), _packet_shard(core_col, core_col, 2.5))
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
    """Build dual-theme rimless aquarium with synchronized RAG/LLM data-transfer choreography."""
    H = 304
    tx, ty, tw, th = 1, 8, W - 2, H - 16  # 1198 x 288 seamless rimless tank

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
        node_fill = '#58A6FF'
        node_hot = '#86EFAC'
        rag_beam = '#79C0FF'
        pkt_ingest = '#58A6FF'
        pkt_synth = '#3FB950'
        pkt_gold = '#FDE68A'
        sand_back = '#101925'
        sand_front = '#172230'
        rock_col = '#212D3E'
        rock_hi = '#3A4B63'
        crys1_a, crys1_b = '#79C0FF', '#1F6FEB'
        crys2_a, crys2_b = '#86EFAC', '#238636'
        kelp_a, kelp_b, kelp_c = '#196127', '#2EA043', '#1F6FEB'
        coral_col = '#58A6FF'
        f1_body = ('#F0F6FC', '#79C0FF', '#1F6FEB')
        f1_fin = ('#BAE6FD', '#58A6FF')
        f1_acc, f1_spine, f1_core = '#0969DA', '#FFFFFF', '#79C0FF'
        f2_body = ('#86EFAC', '#3FB950', '#166534')
        f2_fin = ('#FDE68A', '#3FB950')
        f2_acc, f2_spine, f2_core = '#F2B35B', '#FEF08A', '#FDE68A'
        bubble_stroke = '#A5D6FF'
        mote_col = '#79C0FF'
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
        node_fill = '#0969DA'
        node_hot = '#1A7F37'
        rag_beam = '#0969DA'
        pkt_ingest = '#0969DA'
        pkt_synth = '#1A7F37'
        pkt_gold = '#D97706'
        sand_back = '#D7E1ED'
        sand_front = '#C7D4E3'
        rock_col = '#AEBDCE'
        rock_hi = '#EBF1F8'
        crys1_a, crys1_b = '#54AEFF', '#0969DA'
        crys2_a, crys2_b = '#4AC26B', '#1A7F37'
        kelp_a, kelp_b, kelp_c = '#1A7F37', '#2DA44E', '#0969DA'
        coral_col = '#0969DA'
        f1_body = ('#54AEFF', '#0969DA', '#0550AE')
        f1_fin = ('#93C5FD', '#0969DA')
        f1_acc, f1_spine, f1_core = '#FFFFFF', '#DBEAFE', '#54AEFF'
        f2_body = ('#4AC26B', '#1A7F37', '#116329')
        f2_fin = ('#F59E0B', '#1A7F37')
        f2_acc, f2_spine, f2_core = '#FEF3C7', '#FFFFFF', '#F59E0B'
        bubble_stroke = '#0969DA'
        mote_col = '#0969DA'

    defs = (
        '<clipPath id="aqClip"><rect x="%d" y="%d" width="%d" height="%d" rx="12"/></clipPath>'
        '<linearGradient id="waterG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s"/><stop offset="0.55" stop-color="%s"/><stop offset="1" stop-color="%s"/>'
        '</linearGradient>'
        '<linearGradient id="topWash" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.20"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<linearGradient id="rayG" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="%s" stop-opacity="0"/><stop offset="0.18" stop-color="%s" stop-opacity="0.14"/><stop offset="0.74" stop-color="%s" stop-opacity="0.03"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<linearGradient id="ragBeamG" x1="0" x2="0" y1="1" y2="0">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.55"/>'
        '<stop offset="0.45" stop-color="%s" stop-opacity="0.34"/>'
        '<stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</linearGradient>'
        '<radialGradient id="auraBlue" cx="0.5" cy="0.5" r="0.5">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.52"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
        '</radialGradient>'
        '<radialGradient id="auraGreen" cx="0.5" cy="0.5" r="0.5">'
        '<stop offset="0" stop-color="%s" stop-opacity="0.52"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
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
            fiber_pulse2, rag_beam, rag_beam,
            pkt_ingest, pkt_ingest,
            pkt_synth, pkt_synth,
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

    # Pure CSS choreography — built via plain string concatenation so % never breaks Python formatting!
    css_blocks = [
        '.wv1{animation:wv1 7.5s linear infinite}@keyframes wv1{0%{transform:translateX(0)}100%{transform:translateX(-240px)}}',
        '.wv2{animation:wv2 11s linear infinite}@keyframes wv2{0%{transform:translateX(-240px)}100%{transform:translateX(0)}}',
        '.cur1{animation:cur1 18s linear infinite}@keyframes cur1{0%{transform:translateX(0)}100%{transform:translateX(-360px)}}',
        '.cur2{animation:cur2 24s linear infinite}@keyframes cur2{0%{transform:translateX(-360px)}100%{transform:translateX(0)}}',
        '.ray{animation:ray 7s ease-in-out infinite}@keyframes ray{0%,100%{opacity:.40;transform:skewX(-12deg) translateX(0)}50%{opacity:.88;transform:skewX(-8deg) translateX(16px)}}',
        '.caustic{animation:caus 6s ease-in-out infinite}@keyframes caus{0%,100%{opacity:.10;transform:scaleX(.92)}50%{opacity:.28;transform:scaleX(1.12)}}',
        '.kelp{transform-box:fill-box;transform-origin:bottom center;animation:kelp 5.5s ease-in-out infinite}',
        '@keyframes kelp{0%,100%{transform:rotate(-4.5deg)}50%{transform:rotate(5.5deg)}}',
        # Synchronized 16s Optical Fiber + RAG Attention Network
        '.fiber-a{stroke-dasharray:26 220;animation:fiba 16s linear infinite}',
        '@keyframes fiba{0%,12%{stroke-dashoffset:246;opacity:0}16%{opacity:1}46%{stroke-dashoffset:-246;opacity:.95}50%,100%{stroke-dashoffset:-246;opacity:0}}',
        '.fiber-b{stroke-dasharray:26 220;animation:fibb 16s linear infinite}',
        '@keyframes fibb{0%,50%{stroke-dashoffset:246;opacity:0}54%{opacity:1}84%{stroke-dashoffset:-246;opacity:.95}88%,100%{stroke-dashoffset:-246;opacity:0}}',
        '.att-flow1{stroke-dasharray:18 170;animation:att1 5.33s linear infinite}@keyframes att1{from{stroke-dashoffset:188}to{stroke-dashoffset:0}}',
        '.att-flow2{stroke-dasharray:14 146;animation:att2 4.0s linear infinite}@keyframes att2{from{stroke-dashoffset:160}to{stroke-dashoffset:0}}',
        # Node cascades synchronized with RAG handoff at 47%-58%
        '.n-in{animation:nin 16s ease-in-out infinite}@keyframes nin{0%,100%{opacity:.32}14%,26%{opacity:1}}',
        '.n-mid{animation:nmid 16s ease-in-out infinite}@keyframes nmid{0%,38%{opacity:.30}49%,58%{opacity:1}72%,100%{opacity:.30}}',
        '.n-out{animation:nout 16s ease-in-out infinite}@keyframes nout{0%,64%{opacity:.30}76%,90%{opacity:1}98%,100%{opacity:.30}}',
        # Left vault, Center RAG Core optical pillar & sonar rings, Right sanctuary aura
        '.vault-glow{animation:vglow 16s ease-in-out infinite}@keyframes vglow{0%,18%{opacity:.28}8%{opacity:1}30%,100%{opacity:.28}}',
        '.synth-glow{animation:sglow 16s ease-in-out infinite}@keyframes sglow{0%,74%{opacity:.25}85%{opacity:1}96%,100%{opacity:.25}}',
        '.rag-beam{animation:rbeam 16s ease-out infinite}@keyframes rbeam{0%,45%{opacity:0;transform:scaleY(.25)}50%{opacity:.92;transform:scaleY(1.0)}62%,100%{opacity:0;transform:scaleY(1.04)}}',
        '.rag-arc{stroke-dasharray:80 120;animation:rarc 16s ease-in-out infinite}@keyframes rarc{0%,45%{opacity:0;stroke-dashoffset:80}49%{opacity:.92;stroke-dashoffset:20}55%{opacity:.85;stroke-dashoffset:-50}58%,100%{opacity:0;stroke-dashoffset:-80}}',
        '.rag-ring1{transform-box:fill-box;transform-origin:center;animation:rr1 16s cubic-bezier(.16,1,.3,1) infinite}',
        '@keyframes rr1{0%,46%{transform:scale(.15);opacity:0}48%{opacity:.88}64%{transform:scale(1.25);opacity:0}100%{opacity:0}}',
        '.rag-ring2{transform-box:fill-box;transform-origin:center;animation:rr2 16s cubic-bezier(.16,1,.3,1) infinite}',
        '@keyframes rr2{0%,49%{transform:scale(.15);opacity:0}51%{opacity:.72}69%{transform:scale(1.55);opacity:0}100%{opacity:0}}',
        '.led-p{transform-box:fill-box;transform-origin:center;animation:ledp 2.6s ease-out infinite}@keyframes ledp{0%{transform:scale(.9);opacity:.9}78%,100%{transform:scale(2.6);opacity:0}}',
        # Koi fin propulsion
        '.tail1{animation:tail1 .72s ease-in-out infinite}@keyframes tail1{0%,100%{transform:scaleX(1) skewY(-4deg)}50%{transform:scaleX(.72) skewY(5deg)}}',
        '.tail2{animation:tail2 .60s ease-in-out infinite}@keyframes tail2{0%,100%{transform:scaleX(1) skewY(4deg)}50%{transform:scaleX(.70) skewY(-5deg)}}',
        '.pec1{animation:pec1 1.0s ease-in-out infinite}@keyframes pec1{0%,100%{transform:rotate(0deg)}50%{transform:rotate(14deg)}}',
        '.dor1{animation:dor1 1.4s ease-in-out infinite}@keyframes dor1{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.84)}}',
        # Carried core glow & wake shards on Fish 1 (lit 12%..48%) & Fish 2 (lit 51%..86%)
        '.f1-carry{animation:f1c 16s ease-in-out infinite}@keyframes f1c{0%,5%{opacity:.15}14%,46%{opacity:1}53%,100%{opacity:.15}}',
        '.f1-wake{animation:f1w 16s ease-in-out infinite}@keyframes f1w{0%,11%{opacity:0}18%,45%{opacity:.95}52%,100%{opacity:0}}',
        '.f2-carry{animation:f2c 16s ease-in-out infinite}@keyframes f2c{0%,47%{opacity:.15}54%,84%{opacity:1}91%,100%{opacity:.15}}',
        '.f2-wake{animation:f2w 16s ease-in-out infinite}@keyframes f2w{0%,51%{opacity:0}57%,82%{opacity:.95}89%,100%{opacity:0}}',
        # FISH 1 (16s synchronized vector retriever):
        # 0%-14%: Hovers & loads at Left Vault (190,174), 14%-47%: swims to Center RAG (505,152) nose @ x=566
        # 47%-53%: Holds nose-to-nose across x=600 for RAG handoff, 53%-75%: glides low-right to (935,204)
        # 75%-78%: Brisk 0.48s pivot left, 78%-96%: returns cleanly to (190,174), 96%-99%: brisk pivot right
        '.f1x{animation:f1x 16s cubic-bezier(.42,0,.58,1) infinite}',
        '@keyframes f1x{0%,14%{transform:translateX(190px)}47%,53%{transform:translateX(505px)}74%,78%{transform:translateX(935px)}96%,100%{transform:translateX(190px)}}',
        '.f1y{animation:f1y 16s ease-in-out infinite}',
        '@keyframes f1y{0%,14%{transform:translateY(176px)}30%{transform:translateY(122px)}47%,53%{transform:translateY(152px)}64%{transform:translateY(210px)}76%{transform:translateY(196px)}88%{transform:translateY(144px)}100%{transform:translateY(176px)}}',
        '.f1rot{animation:f1r 16s ease-in-out infinite}',
        '@keyframes f1r{0%,14%{transform:rotate(-3deg)}30%{transform:rotate(-5deg)}47%,53%{transform:rotate(0deg)}64%{transform:rotate(5deg)}76%{transform:rotate(-1deg)}88%{transform:rotate(4deg)}100%{transform:rotate(-3deg)}}',
        '.f1flip{animation:f1fl 16s ease-in-out infinite}',
        '@keyframes f1fl{0%,74.5%{transform:scaleX(1)}75.8%{transform:scaleX(0.45)}76.8%{transform:scaleX(-0.45)}78%,96%{transform:scaleX(-1)}97.4%{transform:scaleX(-0.45)}98.4%{transform:scaleX(0.45)}99.5%,100%{transform:scaleX(1)}}',
        # FISH 2 (16s synchronized synthesizer koi):
        # 0%-46%: Sweeps from Right-Center (910,128) cleanly left to (678,154) facing LEFT nose @ x=638
        # 46%-53%: Holds nose-to-nose across x=600 receiving handoff, 53%-56%: brisk pivot right
        # 56%-84%: Accelerates cleanly to Right Output Sanctuary (970,174) nose @ x=1010
        # 84%-88%: Deposits synthesized output, 88%-91%: brisk pivot left, 91%-100%: glides back to (910,128)
        '.f2x{animation:f2x 16s cubic-bezier(.42,0,.58,1) infinite}',
        '@keyframes f2x{0%{transform:translateX(910px)}46%,53%{transform:translateX(678px)}84%,89%{transform:translateX(970px)}100%{transform:translateX(910px)}}',
        '.f2y{animation:f2y 16s ease-in-out infinite}',
        '@keyframes f2y{0%{transform:translateY(128px)}22%{transform:translateY(196px)}46%,53%{transform:translateY(154px)}68%{transform:translateY(114px)}84%,89%{transform:translateY(172px)}100%{transform:translateY(128px)}}',
        '.f2rot{animation:f2r 16s ease-in-out infinite}',
        '@keyframes f2r{0%{transform:rotate(-4deg)}22%{transform:rotate(5deg)}46%,53%{transform:rotate(0deg)}68%{transform:rotate(-6deg)}84%,89%{transform:rotate(3deg)}100%{transform:rotate(-4deg)}}',
        '.f2flip{animation:f2fl 16s ease-in-out infinite}',
        '@keyframes f2fl{0%,53%{transform:scaleX(-1)}54.3%{transform:scaleX(-0.45)}55.3%{transform:scaleX(0.45)}56.5%,87.5%{transform:scaleX(1)}88.8%{transform:scaleX(0.45)}89.8%{transform:scaleX(-0.45)}91%,100%{transform:scaleX(-1)}}',
        # Transfer packets Stage 1: Left Crystal Spire (164,224) -> Fish 1 Dock (210,174) [2%-16%]
        '.p-in1{animation:pin1 16s ease-out infinite}@keyframes pin1{0%,2%{transform:translate(164px,226px) scale(.5);opacity:0}5%{opacity:1}14%{transform:translate(208px,174px) scale(1);opacity:1}17%,100%{transform:translate(216px,172px) scale(.3);opacity:0}}',
        '.p-in2{animation:pin2 16s ease-out infinite}@keyframes pin2{0%,4%{transform:translate(158px,228px) scale(.4);opacity:0}8%{opacity:.95}16%{transform:translate(204px,178px) scale(.9);opacity:.95}19%,100%{transform:translate(212px,174px) scale(.25);opacity:0}}',
        '.p-in3{animation:pin3 16s ease-out infinite}@keyframes pin3{0%,6%{transform:translate(170px,226px) scale(.4);opacity:0}10%{opacity:.9}18%{transform:translate(214px,170px) scale(.85);opacity:.9}21%,100%{transform:translate(222px,166px) scale(.2);opacity:0}}',
        # Transfer packets Stage 2: Fish 1 Nose (566,152) -> Center RAG Core -> Fish 2 Nose (638,154) [46%-56%]
        '.p-tx1{animation:ptx1 16s cubic-bezier(.35,.0,.25,1) infinite}@keyframes ptx1{0%,46%{transform:translate(566px,152px) scale(.5);opacity:0}47.5%{opacity:1}51%{transform:translate(600px,138px) scale(1.18);opacity:1}55%{transform:translate(638px,154px) scale(.9);opacity:1}57%,100%{transform:translate(646px,154px) scale(.2);opacity:0}}',
        '.p-tx2{animation:ptx2 16s cubic-bezier(.35,.0,.25,1) infinite}@keyframes ptx2{0%,47.5%{transform:translate(566px,156px) scale(.4);opacity:0}49%{opacity:.95}52%{transform:translate(602px,164px) scale(1.05);opacity:1}56%{transform:translate(638px,154px) scale(.85);opacity:.95}58%,100%{transform:translate(646px,154px) scale(.2);opacity:0}}',
        '.p-tx3{animation:ptx3 16s cubic-bezier(.35,.0,.25,1) infinite}@keyframes ptx3{0%,48.5%{transform:translate(564px,150px) scale(.4);opacity:0}50%{opacity:.9}53%{transform:translate(600px,124px) scale(.95);opacity:.95}56.5%{transform:translate(638px,152px) scale(.8);opacity:.9}58.5%,100%{opacity:0}}',
        '.p-uplink{animation:pup 16s ease-out infinite}@keyframes pup{0%,47%{transform:translate(600px,246px) scale(.6);opacity:0}49%{opacity:1}55%{transform:translate(600px,132px) scale(1.1);opacity:1}58%,100%{transform:translate(600px,112px) scale(.2);opacity:0}}',
        # Transfer packets Stage 3: Fish 2 Nose (1010,174) -> Right Crystal Sanctuary (1030,224) [80%-92%]
        '.p-out1{animation:pout1 16s ease-in-out infinite}@keyframes pout1{0%,80%{transform:translate(1008px,174px) scale(.5);opacity:0}82%{opacity:1}89%{transform:translate(1030px,220px) scale(1.05);opacity:1}93%,100%{transform:translate(1030px,232px) scale(.2);opacity:0}}',
        '.p-out2{animation:pout2 16s ease-in-out infinite}@keyframes pout2{0%,82%{transform:translate(1004px,176px) scale(.4);opacity:0}84%{opacity:.95}91%{transform:translate(1024px,224px) scale(.95);opacity:.95}95%,100%{transform:translate(1024px,236px) scale(.2);opacity:0}}',
        # Bubbles & water motes
        '.bub{animation:bub 4.6s ease-in infinite}',
        '@keyframes bub{0%{transform:translate(0,0) scale(.65);opacity:0}12%{opacity:.78}45%{transform:translate(-5px,-82px) scale(.9)}75%{transform:translate(4px,-158px) scale(1.05);opacity:.6}95%{transform:translate(-2px,-214px) scale(1.15);opacity:.18}100%{transform:translate(0,-230px) scale(1.2);opacity:0}}',
        '.wbub{animation:wb 2.8s ease-out infinite}@keyframes wb{0%{transform:translate(0,0) scale(.7);opacity:.65}100%{transform:translate(-14px,-34px) scale(1.15);opacity:0}}',
        '.mote{animation:mote 9s ease-in-out infinite}@keyframes mote{0%,100%{transform:translate(0,0);opacity:.16}50%{transform:translate(18px,-12px);opacity:.48}}',
        '@media (prefers-reduced-motion:reduce){*{animation:none!important}}',
    ]
    css = ''.join(css_blocks)

    b = []
    b.append('<g clip-path="url(#aqClip)">')
    b.append('<rect x="%d" y="%d" width="%d" height="%d" fill="url(#waterG)"/>' % (tx, ty, tw, th))
    # Full-width seamless surface lighting field (zero sharp horizontal or vertical seams)
    b.append('<rect x="%d" y="%d" width="%d" height="68" fill="url(#topWash)"/>' % (tx, ty, tw))

    # 1. Distant reef ridge + underwater bathymetric current ribbons
    b.append('<path d="M0 236 Q180 202 390 226 T810 212 Q1020 198 1200 228 L1200 304 L0 304 Z" fill="%s" fill-opacity="0.55"/>' % bg_ridge_col)
    b.append('<g opacity="0.13">')
    b.append('<path class="cur1" d="%s" fill="none" stroke="%s" stroke-width="1"/>' % (smooth_ribbon(106, 12, 2 * math.pi / 360.0, 0.0), bg_curve_col))
    b.append('<path class="cur2" d="%s" fill="none" stroke="%s" stroke-width="0.9"/>' % (smooth_ribbon(148, 15, 2 * math.pi / 360.0, 1.4), bg_curve_col))
    b.append('<path class="cur1" d="%s" fill="none" stroke="%s" stroke-width="0.8"/>' % (smooth_ribbon(188, 10, 2 * math.pi / 360.0, 2.8), wave_col2))
    b.append('</g>')

    # 2. Submerged Transformer / RAG Neural Knowledge Graph (pure translucent curved optics, zero text)
    in_nodes = [(340, 102), (326, 148), (344, 192)]
    mid_nodes = [(515, 86), (600, 74), (685, 86), (535, 166), (665, 166)]
    out_nodes = [(856, 104), (874, 148), (854, 190)]

    in_op = '0.32' if mode == 'dark' else '0.36'
    b.append('<g opacity="%s">' % in_op)
    # Curved optic splines: Ingest -> Hidden Attention -> Projection
    for ix, iy in in_nodes:
        for mx, my in mid_nodes[:3] + [mid_nodes[3]]:
            cx1, cx2 = ix + 82, mx - 82
            d = 'M%d %d C%d %d %d %d %d %d' % (ix, iy, cx1, iy, cx2, my, mx, my)
            b.append('<path d="%s" fill="none" stroke="%s" stroke-width="0.85" stroke-opacity="0.45"/>' % (d, fiber_base))
            b.append('<path class="att-flow1" d="%s" fill="none" stroke="%s" stroke-width="1.35" stroke-linecap="round"/>' % (d, fiber_pulse1))
    for mx, my in mid_nodes:
        for ox, oy in out_nodes:
            cx1, cx2 = mx + 82, ox - 82
            d = 'M%d %d C%d %d %d %d %d %d' % (mx, my, cx1, my, cx2, oy, ox, oy)
            b.append('<path d="%s" fill="none" stroke="%s" stroke-width="0.85" stroke-opacity="0.45"/>' % (d, fiber_base))
            b.append('<path class="att-flow2" d="%s" fill="none" stroke="%s" stroke-width="1.35" stroke-linecap="round"/>' % (d, fiber_pulse2))
    # Attention feedback cross-links converging on Center RAG Core (600, 248)
    for mx, my in mid_nodes:
        b.append('<line x1="%d" y1="%d" x2="600" y2="246" stroke="%s" stroke-opacity="0.34" stroke-width="0.85" stroke-dasharray="3 4"/>' % (mx, my, fiber_pulse2))

    # Tier nodes pulsing in synchronized left -> center -> right cascade
    for k, (nx_c, ny_c) in enumerate(in_nodes):
        b.append('<circle class="n-in" cx="%d" cy="%d" r="3.4" fill="%s" stroke="#FFFFFF" stroke-width="0.7" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, node_fill, k * 0.2))
    for k, (nx_c, ny_c) in enumerate(mid_nodes):
        b.append('<circle class="n-mid" cx="%d" cy="%d" r="9.5" fill="%s" fill-opacity="0.22" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, node_hot, k * 0.12))
        b.append('<circle class="n-mid" cx="%d" cy="%d" r="4.0" fill="%s" stroke="#FFFFFF" stroke-width="0.8" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, node_hot, k * 0.15))
    for k, (nx_c, ny_c) in enumerate(out_nodes):
        b.append('<circle class="n-out" cx="%d" cy="%d" r="3.4" fill="%s" stroke="#FFFFFF" stroke-width="0.7" style="animation-delay:%.2fs"/>' % (nx_c, ny_c, pkt_gold, k * 0.2))
    b.append('</g>')

    # Volumetric light rays descending cleanly from full water surface
    for rx, rw, r_del, r_dur in ((145, 76, 0.0, 7.0), (415, 98, -2.2, 8.4), (725, 66, -4.1, 6.6), (965, 86, -1.3, 7.8)):
        b.append(
            '<polygon class="ray" points="%d,%d %d,%d %d,%d %d,%d" fill="url(#rayG)" style="animation-delay:%.1fs;animation-duration:%.1fs"/>'
            % (rx, ty, rx + rw, ty, rx + rw + 68, ty + th, rx + 42, ty + th, r_del, r_dur)
        )

    # Center RAG Optical Handoff Column + Nose-to-Nose Fiber Bridges + Expanding Sonar Shockwaves
    b.append('<rect class="rag-beam" x="584" y="68" width="32" height="188" rx="16" fill="url(#ragBeamG)" style="transform-origin:600px 256px"/>')
    b.append('<circle class="n-mid" cx="600" cy="153" r="42" fill="url(#auraGreen)"/>')
    b.append('<path class="rag-arc" d="M566 152 Q600 130 638 154" fill="none" stroke="%s" stroke-width="1.5" stroke-linecap="round"/>' % fiber_pulse1)
    b.append('<path class="rag-arc" d="M566 154 Q600 174 638 154" fill="none" stroke="%s" stroke-width="1.5" stroke-linecap="round"/>' % fiber_pulse2)
    b.append('<circle class="rag-ring1" cx="600" cy="153" r="64" fill="none" stroke="%s" stroke-width="1.6"/>' % fiber_pulse1)
    b.append('<circle class="rag-ring2" cx="600" cy="153" r="82" fill="none" stroke="%s" stroke-width="1.4"/>' % fiber_pulse2)

    # Dual sinusoidal water surface waves + clean specular meniscus
    b.append('<path class="wv2" d="%s" fill="%s" fill-opacity="0.06"/>' % (wave_path(ty + 28, 4.0), wave_col2))
    b.append('<path class="wv1" d="%s" fill="%s" fill-opacity="0.07"/>' % (wave_path(ty + 30, 5.2), wave_col1))
    wave_line = wave_path(ty + 29, 4.5).split(' L1680')[0]
    b.append('<path class="wv1" d="%s" fill="none" stroke="%s" stroke-opacity="0.38" stroke-width="1.4"/>' % (wave_line, wave_col1))

    # Coral & veined kelp flora framing both edges
    b.append(_coral_fan(196, 266, coral_col, 'kelp', -0.9))
    b.append(_coral_fan(998, 268, kelp_b, 'kelp', -2.3))
    back_kelp = [
        (78, 276, 134, 14, 15, kelp_a, -0.4, 6.2),
        (102, 278, 162, -12, 17, kelp_b, -1.9, 5.4),
        (128, 280, 114, 16, 13, kelp_c, -3.1, 6.8),
        (1078, 280, 148, -16, 16, kelp_a, -1.2, 5.9),
        (1108, 276, 178, 12, 18, kelp_b, -2.8, 6.4),
        (1134, 278, 124, -10, 14, kelp_c, -0.7, 5.1),
    ]
    for kx, ky, kh, kl, kw, kc, kdel, kdur in back_kelp:
        b.append(_kelp_blade(kx, ky, kh, kl, kw, kc + '44', t['ink'], 'kelp', kdel, kdur))

    # Back seabed contour ridge
    b.append('<path d="M0 270 Q240 248 520 264 T1040 256 Q1140 252 1200 264 L1200 304 L0 304 Z" fill="%s"/>' % sand_back)

    # Seabed Fiber-Optic Data Trunks: Left Vault (164, 258) -> Center RAG Core (600, 258) -> Right Sanctuary (1030, 258)
    trunk_l = 'M164 260 Q382 246 600 260'
    trunk_r = 'M600 260 Q815 246 1030 260'
    b.append('<path d="%s" fill="none" stroke="%s" stroke-opacity="0.24" stroke-width="2.2" stroke-linecap="round"/>' % (trunk_l, fiber_base))
    b.append('<path d="%s" fill="none" stroke="%s" stroke-opacity="0.24" stroke-width="2.2" stroke-linecap="round"/>' % (trunk_r, fiber_base))
    b.append('<path class="fiber-a" d="%s" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>' % (trunk_l, fiber_pulse1))
    b.append('<path class="fiber-b" d="%s" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>' % (trunk_r, fiber_pulse2))

    # LEFT VECTOR VAULT: Basalt + Sapphire Data Crystal Cluster + Pulsing Pickup Aura
    b.append('<polygon points="74,280 112,244 152,262 172,284" fill="%s" stroke="%s" stroke-width="0.9"/>' % (rock_col, glass_stroke))
    b.append('<polygon points="112,244 132,258 152,262" fill="%s" fill-opacity="0.45"/>' % rock_hi)
    b.append('<circle class="vault-glow" cx="164" cy="242" r="34" fill="url(#auraBlue)"/>')
    b.append('<g>')
    b.append('<polygon points="150,268 164,224 176,268" fill="%s" stroke="%s" stroke-width="0.8"/>' % (crys1_a, glass_stroke))
    b.append('<polygon points="164,224 176,268 165,268" fill="%s" fill-opacity="0.80"/>' % crys1_b)
    b.append('<polygon points="140,270 148,242 155,270" fill="%s" stroke="%s" stroke-width="0.7"/>' % (crys1_a, glass_stroke))
    b.append('<polygon points="172,270 180,245 186,270" fill="%s" stroke="%s" stroke-width="0.7"/>' % (crys1_a, glass_stroke))
    b.append('</g>')

    # CENTER RAG OPTICAL PRISM CORE: Bevelled titanium chassis + glowing octahedron crystal prism
    b.append('<polygon points="562,282 572,254 628,254 638,282" fill="%s" stroke="%s" stroke-width="0.95"/>' % (rock_col, glass_stroke))
    b.append('<rect x="578" y="260" width="44" height="9" rx="2.5" fill="%s" stroke="%s" stroke-width="0.75"/>' % (sand_back, glass_stroke))
    b.append('<circle class="led-p" cx="587" cy="264.5" r="2.2" fill="%s"/>' % t['emerald'])
    b.append('<circle cx="587" cy="264.5" r="2.2" fill="%s"/>' % t['emerald'])
    b.append('<line x1="595" x2="614" y1="264.5" y2="264.5" stroke="%s" stroke-opacity="0.65" stroke-width="1.3" stroke-linecap="round"/>' % wave_col1)
    # Hovering octahedron prism just above center hub (591..609, 232..252)
    b.append('<polygon points="600,231 609,243 600,252 591,243" fill="%s" stroke="#FFFFFF" stroke-width="0.85"/>' % crys1_a)
    b.append('<polygon points="600,231 609,243 600,252" fill="%s" fill-opacity="0.78"/>' % crys2_b)

    # RIGHT SYNTHESIS SANCTUARY: Basalt + Emerald-Gold Synthesis Crystal Spire + Aura
    b.append('<polygon points="1050,282 1086,240 1126,258 1144,284" fill="%s" stroke="%s" stroke-width="0.9"/>' % (rock_col, glass_stroke))
    b.append('<polygon points="1086,240 1104,256 1126,258" fill="%s" fill-opacity="0.45"/>' % rock_hi)
    b.append('<circle class="synth-glow" cx="1030" cy="242" r="34" fill="url(#auraGreen)"/>')
    b.append('<g>')
    b.append('<polygon points="1018,268 1030,224 1042,268" fill="%s" stroke="%s" stroke-width="0.8"/>' % (crys2_a, glass_stroke))
    b.append('<polygon points="1030,224 1042,268 1031,268" fill="%s" fill-opacity="0.80"/>' % crys2_b)
    b.append('<polygon points="1008,270 1015,244 1022,270" fill="%s" stroke="%s" stroke-width="0.7"/>' % (crys2_a, glass_stroke))
    b.append('<polygon points="1038,270 1045,246 1051,270" fill="%s" stroke="%s" stroke-width="0.7"/>' % (pkt_gold, glass_stroke))
    b.append('</g>')

    # Caustics & suspended water motes
    for cx_c, cy_c, rx_c, cdel in ((270, 282, 52, 0.0), (505, 284, 64, -1.8), (810, 280, 58, -3.4), (990, 284, 44, -4.9)):
        b.append('<ellipse class="caustic" cx="%d" cy="%d" rx="%d" ry="4" fill="%s" style="animation-delay:%.1fs"/>' % (cx_c, cy_c, rx_c, ray_col, cdel))
    for mx, my, mr, mdel in ((265, 108, 1.5, 0.0), (485, 148, 1.8, -2.5), (695, 96, 1.4, -5.1), (865, 160, 1.6, -1.8), (375, 216, 1.4, -3.7), (925, 108, 1.5, -6.2)):
        b.append('<circle class="mote" cx="%d" cy="%d" r="%.1f" fill="%s" style="animation-delay:%.1fs"/>' % (mx, my, mr, mote_col, mdel))

    # SYNCHRONIZED DATA TRANSFER PACKETS (Left Pickup -> RAG Handoff -> Right Synthesis)
    for cls_p, fill_p, halo_p, sz_p in (
        ('p-in1', pkt_ingest, pkt_ingest, 4.6),
        ('p-in2', pkt_ingest, pkt_ingest, 3.9),
        ('p-in3', '#FFFFFF' if mode == 'dark' else pkt_ingest, pkt_ingest, 3.5),
        ('p-tx1', pkt_gold, pkt_synth, 5.0),
        ('p-tx2', pkt_synth, pkt_synth, 4.4),
        ('p-tx3', pkt_ingest, pkt_ingest, 3.9),
        ('p-uplink', pkt_gold, fiber_pulse2, 4.4),
        ('p-out1', pkt_synth, pkt_synth, 4.6),
        ('p-out2', pkt_gold, pkt_synth, 4.0),
    ):
        b.append('<g class="%s">%s</g>' % (cls_p, _packet_shard(fill_p, halo_p, sz_p)))

    # FISH 2: Emerald-Gold Synthesizer Koi (receives data @ x=600 nose-to-nose, delivers to Right Crystal Reef)
    f2_markup = _koi_svg(
        'f2B', 'f2F', t['surface'], '#0D1117', f2_acc, f2_spine, f2_core,
        scale=1.12, tail_cls='tail2', pec_cls='pec1', dorsal_cls='dor1',
        carry_cls='f2-carry', wake_cls='f2-wake', variant='companion',
    )
    b.append('<g class="f2x"><g class="f2y">')
    b.append('<g class="f2rot"><g class="f2flip">%s</g></g>' % f2_markup)
    b.append('<circle class="wbub" cx="0" cy="-6" r="1.7" fill="none" stroke="%s" stroke-opacity="0.6" stroke-width="0.8"/>' % bubble_stroke)
    b.append('</g></g>')

    # FISH 1: Platinum-Sapphire Emperor Retriever Koi (loads vector shards @ Left Vault, transfers @ Center RAG Core)
    f1_markup = _koi_svg(
        'f1B', 'f1F', '#FFFFFF', '#0D1117', f1_acc, f1_spine, f1_core,
        scale=1.38, tail_cls='tail1', pec_cls='pec1', dorsal_cls='dor1',
        carry_cls='f1-carry', wake_cls='f1-wake', variant='emperor',
    )
    b.append('<g class="f1x"><g class="f1y">')
    b.append('<g class="f1rot"><g class="f1flip">%s</g></g>' % f1_markup)
    b.append('<circle class="wbub" cx="0" cy="-8" r="2.1" fill="none" stroke="%s" stroke-opacity="0.65" stroke-width="0.9" style="animation-delay:-1.2s"/>' % bubble_stroke)
    b.append('</g></g>')

    # Foreground seabed terrain + river pebbles + foreground kelp
    b.append('<path d="M0 280 Q190 264 430 280 T900 274 Q1080 270 1200 282 L1200 304 L0 304 Z" fill="%s"/>' % sand_front)
    for px_s, py_s, rx_s, ry_s in ((205, 284, 11, 4.5), (228, 287, 7, 3.2), (656, 286, 13, 4.5), (682, 289, 7, 3.0), (960, 284, 12, 4.5), (988, 288, 7, 3)):
        b.append('<ellipse cx="%d" cy="%d" rx="%.1f" ry="%.1f" fill="%s" stroke="%s" stroke-width="0.8"/>' % (px_s, py_s, rx_s, ry_s, rock_col, glass_stroke))
    b.append(_kelp_blade(64, 290, 94, 12, 12, 'url(#kelpG)', t['ink'], 'kelp', -1.5, 5.2))
    b.append(_kelp_blade(1148, 290, 104, -14, 12, 'url(#kelpG)', t['ink'], 'kelp', -2.6, 5.8))

    # Aerator bubble streams at Vault, Core, and Sanctuary
    bubbles = [
        (158, 264, 2.2, 0.0, 4.4), (165, 266, 3.2, -1.5, 4.8), (152, 268, 1.8, -3.0, 4.1),
        (596, 260, 2.0, -0.5, 4.6), (605, 262, 3.0, -2.4, 5.1), (599, 261, 1.6, -3.6, 4.2),
        (1026, 262, 2.4, -1.1, 4.5), (1034, 264, 3.5, -2.9, 5.2), (1022, 266, 1.9, -4.0, 4.3),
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

    return svg(H, 'Executive glass aquarium with two koi transferring neural data.', ''.join(b), css, defs, gap=0)
