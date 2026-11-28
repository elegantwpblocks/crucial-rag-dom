"""Woo Toolbox hero - flat character illustration with Lottie-style motion (original artwork).
Usage: python3 make-hero-scene.py <out_dir>   (needs cairosvg + ffmpeg)
Scene: presenter beside a floating storefront window; extension cards pop in, cursor clicks Buy Now,
confetti + celebration, then loops seamlessly (8 s)."""
import math, os, subprocess, sys, tempfile
import cairosvg

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out-scene'
W, H, FPS, T = 960, 612, 20, 8.0
BRAND, INK, GREY = '#2130b7', '#0e1330', '#6b7280'
LAV = '#e8edf5'; GREEN = '#16a34a'
COLS = [(244, 123, 99), (94, 199, 164), (91, 104, 224)]
SKIN, SKIN_D, HAIR = '#f0be96', '#e2a67c', '#3a2630'
CONF = ['#2130b7', '#f47b63', '#5ec7a4', '#fbbf24', '#8b5cf6']

def clamp(x): return min(1, max(0, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k
def lerpc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def hexc(c): return '#%02x%02x%02x' % c
def dark(c, f): return tuple(int(v * f) for v in c)
def pop(u):
    if u <= 0: return 0
    if u >= .5: return 1
    x = u / .5; c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def vis(t, a, b):
    if t < a or t > b + .3: return 0, 0
    if t <= b: return pop(t - a), clamp((t - a) / .2)
    x = ease((t - b) / .3); return 1 - .2 * x, 1 - x

def R(x, y, w, h, r=0, fill='none', stroke=None, sw=1.5, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" fill="{fill}"{s} opacity="{op}"/>'
def C(x, y, r, fill='none', stroke=None, sw=1.5, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{max(r, 0):.2f}" fill="{fill}"{s} opacity="{op}"/>'
def E(x, y, rx, ry, fill='none', stroke=None, sw=1.5, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx}" ry="{max(ry, 0):.2f}" fill="{fill}"{s} opacity="{op}"/>'
def P(d, fill='none', stroke=None, sw=1.5, cap='round', op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="{cap}" stroke-linejoin="round"' if stroke else ''
    return f'<path d="{d}" fill="{fill}"{s} opacity="{op}"/>'
def POLY(pts, fill, stroke=None, sw=1, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ''
    return f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" fill="{fill}"{s} opacity="{op}"/>'
def TX(x, y, s, size, weight, fill, anchor='start'):
    return f'<text x="{x:.2f}" y="{y:.2f}" font-family="Poppins" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def G(content, tr='', op=1):
    o = f' opacity="{op:.3f}"' if op < 1 else ''
    return f'<g transform="{tr}"{o}>{content}</g>'
def flat_shadow(x, y, w, h, r, dy=8):         # flat vector drop shadow (two offset layers)
    return R(x, y + dy, w, h, r, BRAND, op=.07) + R(x, y + dy * .5, w, h, r, BRAND, op=.08)

# ------------------------------------------------------------------ satellite cards (centred local coords)
def card(w, h, r, fill, stroke, sw=1.5, body=''):
    return flat_shadow(-w / 2, -h / 2, w, h, r) + R(-w / 2, -h / 2, w, h, r, fill, stroke, sw) + body
def c_live(t):
    ph = t % 1.0; w = 214
    b = E(-w / 2 + 26, 0, 11, 7, 'none', '#15803d', 2) + C(-w / 2 + 26, 0, 4, '#15803d') + TX(-w / 2 + 46, 4.5, '3 people viewing this', 12, 400, '#166534')
    b += C(w / 2 - 18, 0, 3 + 3.5 * ph, 'none', '#22c55e', 2, 1 - ph) + C(w / 2 - 18, 0, 3, '#22c55e')
    return card(w, 44, 22, '#e8f8ee', '#96d7af', 1.5, b)
def c_stock(u):
    p = .78 * ease(u / 1.1); b = TX(-97, -37 + 27, 'Only 5 pc left', 13, 700, INK) + R(-97, 3, 194, 12, 6, '#e5e7f0') + TX(-97, 31, 'Selling fast', 9, 400, GREY)
    if p > .03: b += R(-97, 3, 194 * p, 12, 6, GREEN)
    return card(230, 74, 16, '#fff', '#e2e5f6', 1.5, b)
def c_bell(u):
    ang = 18 * math.sin(u * 16) * max(0, 1 - ((u % 1.8) / 1.2))
    bell = (E(0, -5, 10, 10, BRAND) + POLY([(-10, -4), (10, -4), (14, 8), (-14, 8)], BRAND) + R(-15, 6, 30, 4, 2, BRAND) + C(0, 12, 3.5, '#fabe3c') + C(0, -19, 2, BRAND))
    b = R(-104, -20, 40, 40, 12, '#eef0ff') + G(bell, f'translate(-84,2) rotate({ang:.2f} 0 -19)')
    b += TX(-52, -3, 'Price dropped!', 13, 700, INK) + TX(-52, 15, 'V-Neck T-Shirt · now $12', 10, 400, GREY)
    b += R(72, -20, 34, 18, 9, '#fee2e2') + TX(89, -7.5, '-20%', 10, 700, '#dc2626', 'middle')
    return card(232, 64, 16, '#fff', '#e2e5f6', 1.5, b)
def c_ship(u):
    p = ease(u / 1.3); b = TX(-132, -9, 'You qualify for free shipping!', 12, 700, INK) + TX(132, -9, 'GOAL: $5.00', 9, 400, GREY, 'end') + R(-132, 5, 264, 14, 7, '#dcfce7')
    if p > .03: b += R(-132, 5, 264 * p, 14, 7, GREEN)
    return card(300, 70, 16, '#fff', '#86d6a0', 2, b)
def c_sales(t):
    fl = 1 + .12 * math.sin(2 * math.pi * 4 * t / T)
    fire = E(0, 2, 8, 10, '#f97316') + POLY([(-7, -1), (1, -14 * fl), (7, -1)], '#f97316') + E(0, 6, 4, 5 * fl, '#fde047')
    return card(240, 44, 22, '#fff4e6', '#fdcd96', 1.5, G(fire, 'translate(-96,2)') + TX(-74, 4.5, '12 sold in last 5 hours', 12, 400, '#9a3412'))
def c_toast(u):
    b = C(-62, 0, 13, GREEN) + P('M-69,0 L-64,5 L-55,-5', 'none', '#fff', 3) + TX(-40, 4.5, 'Order placed!', 13, 700, INK)
    return card(190, 44, 22, '#fff', '#86d6a0', 2, b)

# ------------------------------------------------------------------ storefront window (local origin = top-left)
def shirt(col):
    body = [(-22, -62), (0, -38), (22, -62), (58, -48), (86, -6), (62, 10), (50, -8), (50, 70), (-50, 70), (-50, -8), (-62, 10), (-86, -6), (-58, -48)]
    dk = hexc(dark(col, .8)); c = hexc(col)
    s = POLY(body, c, c, 5) + POLY([(-22, -62), (0, -38), (22, -62), (14, -66), (0, -54), (-14, -66)], dk, dk, 3)
    s += POLY([(50, -8), (62, 10), (86, -6), (79, -20)], dk) + POLY([(-50, -8), (-62, 10), (-86, -6), (-79, -20)], dk) + R(-50, 62, 100, 8, 2, dk)
    s += P('M-24,-8 L-20,40', 'none', hexc(lerpc(col, (255, 255, 255), .3)), 3) + P('M29,6 L30,44', 'none', hexc(lerpc(col, (255, 255, 255), .2)), 2.5)
    return s
def window(t):
    tt = t / T; seg = T / 3; idx = int(t // seg) % 3; loc = t - idx * seg; tr = clamp((loc - (seg - .45)) / .45)
    col = lerpc(COLS[idx], COLS[(idx + 1) % 3], ease(tr)); sx = [252 + 32 * i for i in range(3)]
    ring = sx[idx] + (sx[(idx + 1) % 3] - sx[idx]) * ease(tr)
    s = flat_shadow(0, 0, 540, 380, 22, 12) + R(0, 0, 540, 380, 22, '#fff')
    s += R(0, 0, 540, 36, 22, '#e4e8f8') + R(0, 20, 540, 16, 0, '#e4e8f8') + C(24, 18, 5, '#ff9aa8') + C(42, 18, 5, '#ffd27a') + C(60, 18, 5, '#8be0b0') + R(150, 9, 240, 18, 9, '#fff')
    s += R(24, 58, 180, 184, 18, LAV)
    for i in range(3): s += R(24 + 69 * i, 256, 42 + 0, 40, 10, LAV, BRAND if i == 0 else None, 2) if False else R(24 + 64 * i, 256, 52, 38, 10, LAV, BRAND if i == 0 else None, 2)
    bob = 5 * math.sin(2 * math.pi * 2 * tt); sc = 1 + .09 * math.sin(math.pi * tr) if tr > 0 else 1
    s += E(114, 226, 58 - 3 * math.sin(2 * math.pi * 2 * tt + math.pi), 6, '#7884be', op=.28)
    s += G(shirt(col), f'translate(114,{148 + bob:.2f}) rotate({2.5 * math.sin(2 * math.pi * 2 * tt):.2f}) scale({sc:.3f}) scale(.92)')
    if tr > 0:
        for ang, rad, sz in ((-40, 96, 9), (30, 104, 7), (150, 92, 8), (215, 100, 6)):
            cx = 114 + rad * math.cos(math.radians(ang)); cy = 150 + rad * math.sin(math.radians(ang)); z = sz * (1 + tr)
            s += POLY([(cx, cy - z), (cx + z * .28, cy - z * .28), (cx + z, cy), (cx + z * .28, cy + z * .28), (cx, cy + z), (cx - z * .28, cy + z * .28), (cx - z, cy), (cx - z * .28, cy - z * .28)], BRAND, op=1 - tr)
    s += TX(232, 84, 'V-Neck T-Shirt', 20, 700, INK) + TX(232, 112, '$15.00 – $20.00', 16, 700, BRAND) + TX(232, 134, 'This is a variable product.', 10.5, 400, GREY)
    for i in range(3): s += C(sx[i], 164, 12, hexc(COLS[i]))
    s += C(ring, 164, 17, 'none', BRAND, 2.5)
    x = 232
    for lab, w in (('Large', 54), ('Medium', 64), ('Small', 52)):
        s += R(x, 190, w, 24, 12, 'none', '#cdd1e0', 1.5) + TX(x + w / 2, 206, lab, 10.5, 400, INK, 'middle'); x += w + 8
    s += R(232, 232, 30, 36, 8, '#f3f4f8') + TX(247, 255, '1', 12, 400, INK, 'middle') + R(270, 232, 92, 36, 10, INK) + TX(316, 255, 'Add to cart', 12, 700, '#fff', 'middle')
    tc = 5.9; press = .94 if tc < t < tc + .12 else 1; pulse = 1 + .05 * math.sin(math.pi * clamp((t - 5.3) / 1.2)) if 5.3 < t < 6.5 else 1
    buy = R(-48, -18, 96, 36, 10, BRAND) + POLY([(-30, -9), (-36, 3), (-30, 3), (-33, 13), (-23, -1), (-29, -1), (-25, -9)], '#fff') + TX(-14, 4.5, 'Buy Now', 12, 700, '#fff')
    sh = (t - 5.5) / .8
    if 0 < sh < 1:
        x0 = -70 + 140 * sh; buy += f'<clipPath id="bc"><rect x="-48" y="-18" width="96" height="36" rx="10"/></clipPath><g clip-path="url(#bc)">' + POLY([(x0, -20), (x0 + 22, -20), (x0 + 4, 20), (x0 - 18, 20)], '#fff', op=.35) + '</g>'
    s += G(buy, f'translate(414,250) scale({pulse * press:.3f})')
    s += R(232, 288, 18, 14, 0, 'none') + P('M241,305 C233,298 232,291 237,289 C240,288 241,291 241,291 C241,291 242,288 245,289 C250,291 249,298 241,305 Z', '#ec486a') + TX(258, 301, 'Add to wishlist', 10.5, 400, BRAND)
    s += R(24, 316, 492, 2, 1, '#e4e7f2') + TX(24, 336, 'SKU: woo-vneck-tee   Category: Tshirts', 9, 400, GREY)
    s += TX(24, 360, 'Description', 11, 700, INK) + R(24, 364, 66, 2, 1, BRAND) + TX(110, 360, 'Reviews (1)', 11, 400, GREY)
    if 4.9 < t < 7.05:                                                   # in-window cursor
        mv = ease((t - 4.9) / .95); fd = 1 - ease((t - 6.6) / .45)
        cx = 330 + 86 * mv + 14 * ease((t - 6.6) / .45); cy = 330 - 70 * mv - math.sin(mv * math.pi) * 20 + 14 * ease((t - 6.6) / .45)
        k = .88 if tc < t < tc + .12 else 1
        s += G(POLY([(2, 2), (2, 24), (8, 18), (12, 28), (17, 26), (13, 17), (21, 17)], INK, '#fff', 1.8, fd) , f'translate({cx + 3:.1f},{cy + 4:.1f}) scale({k})') if False else ''
        s += G(f'<g opacity="{fd * .25:.2f}">' + POLY([(2, 2), (2, 24), (8, 18), (12, 28), (17, 26), (13, 17), (21, 17)], '#000') + '</g>', f'translate({cx + 3:.1f},{cy + 4:.1f}) scale({k})')
        s += G(POLY([(2, 2), (2, 24), (8, 18), (12, 28), (17, 26), (13, 17), (21, 17)], INK, '#fff', 1.8), f'translate({cx:.1f},{cy:.1f}) scale({k})', fd)
    if tc < t < tc + .55:
        r = clamp((t - tc) / .55); a = 1 - r; rad = 10 + 52 * ease(r)
        s += C(422, 256, rad, 'none', BRAND, 3, a)
    return s

# ------------------------------------------------------------------ character
def arm(sh, th1, th2, side):
    sgn = 1 if side == 'R' else -1; d = lambda th: (sgn * math.cos(math.radians(th)), -math.sin(math.radians(th)))
    p0 = sh; a = d(th1); p1 = (p0[0] + 58 * a[0], p0[1] + 58 * a[1]); b = d(th2); p2 = (p1[0] + 54 * b[0], p1[1] + 54 * b[1])
    hand = (p2[0] + 9 * b[0], p2[1] + 9 * b[1])
    return P(f'M{p0[0]:.1f},{p0[1]:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f}', 'none', BRAND, 22) + C(p1[0], p1[1], 11, BRAND) + C(hand[0], hand[1], 11, SKIN)
def character(t, jump):
    tt = t / T; cw = ease((t - 5.75) / .35) * (1 - ease((t - 6.95) / .5))                    # celebrate weight
    wv = math.sin(2 * math.pi * 2 * tt); wv2 = math.sin(2 * math.pi * 6 * tt)
    r1 = lerp(12 + 4 * wv, 58 + 5 * wv2, cw); r2 = lerp(40 + 8 * math.sin(2 * math.pi * 2 * tt + 1), 84 + 8 * wv2, cw)
    l1 = lerp(-65, 58 - 5 * wv2, cw); l2 = lerp(-140, 84 - 8 * wv2, cw)
    br = 1.5 * math.sin(2 * math.pi * 2 * tt + .5); blink = (2.95 < t < 3.1) or (7.0 < t < 7.12) or (0.9 < t < 1.0)
    happy = cw > .5
    g = ''
    g += R(-34, -142, 30, 130, 8, '#262c5c') + R(4, -142, 30, 130, 8, '#262c5c')
    g += E(-22, -6, 22, 8, '#fff', INK, 2.5) + E(22, -6, 22, 8, '#fff', INK, 2.5)
    body = R(-44, -240, 88, 108, 28, BRAND) + R(-44, -170, 88, 38, 10, BRAND) + R(-44, -146, 88, 6, 0, '#3a4ad0') + POLY([(-13, -240), (13, -240), (0, -218)], SKIN)
    body += P('M-13,-240 L0,-218 L13,-240', 'none', '#e8ecff', 4)
    hd = E(0, -266, 34, 34, HAIR) + R(-8, -248, 16, 18, 4, SKIN_D) + C(0, -266, 30, SKIN) + C(-30, -262, 5, SKIN_D) + C(30, -262, 5, SKIN_D)
    hd += P('M-32,-268 C-34,-304 34,-306 33,-266 C24,-284 -2,-290 -32,-268 Z', HAIR, HAIR, 2) + C(6, -306, 14, HAIR)
    hd += C(-14, -250, 5, '#ff9aa2', op=.55) + C(14, -250, 5, '#ff9aa2', op=.55)
    if blink: hd += P('M-15,-262 Q-11,-259 -7,-262', 'none', INK, 2.2) + P('M7,-262 Q11,-259 15,-262', 'none', INK, 2.2)
    else: hd += E(-11, -262, 2.8, 3.4, INK) + E(11, -262, 2.8, 3.4, INK)
    hd += P('M-15,-271 Q-11,-274 -7,-271', 'none', HAIR, 2) + P('M7,-271 Q11,-274 15,-271', 'none', HAIR, 2)
    hd += P('M-9,-252 Q0,-236 9,-252 Z', '#c23a5a', '#c23a5a', 1.5) + P('M-5,-250 Q0,-246 5,-250', 'none', '#fff', 2.4) if happy else P('M-7,-252 Q0,-245 7,-252', 'none', '#b14a5e', 2.4)
    hd = G(hd, f'rotate({2.2 * math.sin(2 * math.pi * 2 * tt + 1) + 3 * cw:.2f} 0 -240)')
    arms = arm((-38, -224), l1, l2, 'L') + arm((38, -224), r1, r2, 'R')
    return G(G(g + G(body + hd + arms, f'translate(0,{br:.2f})')), f'translate(150,{528 - jump:.1f})')

# ------------------------------------------------------------------ plant, background, confetti
def plant(t):
    tt = t / T; g = ''
    for ang, ln, col, ph in ((-38, 70, '#4fb98a', 0), (-14, 96, '#6fcaa0', 1), (12, 104, '#4fb98a', 2), (36, 74, '#6fcaa0', 3), (-62, 52, '#7dd3a8', 4)):
        sw = 3 * math.sin(2 * math.pi * 2 * tt + ph); k = ln / 100
        leaf = P(f'M0,0 C{-14 * k:.1f},{-30 * k:.1f} {-10 * k:.1f},{-70 * k:.1f} 0,{-100 * k:.1f} C{10 * k:.1f},{-70 * k:.1f} {14 * k:.1f},{-30 * k:.1f} 0,0 Z', col) + P(f'M0,-6 L0,{-88 * k:.1f}', 'none', 'rgba(255,255,255,.45)', 2)
        g += G(leaf, f'translate(0,-56) rotate({ang + sw:.2f})')
    g += POLY([(-26, -2), (26, -2), (21, -52), (-21, -52)], '#e88a62') + R(-25, -62, 50, 12, 4, '#d4764f')
    return G(g, 'translate(890,528)')
def confetti(t, tc=5.9):
    if not (tc < t < tc + 1.4): return ''
    tau = t - tc; s = ''
    for i in range(18):
        ang = (i / 18) * 2 * math.pi + i * .35; v = 150 + (i % 5) * 38; x = 704 + v * math.cos(ang) * tau; y = 322 + v * math.sin(ang) * tau * .8 - 110 * tau + 260 * tau * tau
        op = 1 - ease((tau - .7) / .7); rot = tau * (260 + i * 40)
        shape = R(-5, -2.5, 10, 5, 1, CONF[i % 5]) if i % 3 else C(0, 0, 3.5, CONF[i % 5])
        s += G(shape, f'translate({x:.1f},{y:.1f}) rotate({rot:.0f})', op)
    return s
def decor(t):
    tt = t / T; s = ''
    for x, y, k, ph, z in [(60, 300, 'plus', 0, 9), (920, 300, 'plus', 1.7, 8), (70, 60, 'dot', 3.1, 6), (930, 40, 'dot', 4.4, 7), (400, 580, 'plus', 2.2, 8), (580, 590, 'dot', 5.3, 6), (930, 560, 'dot', .9, 5), (250, 30, 'plus', 3.9, 7)]:
        yy = y + 6 * math.sin(2 * math.pi * 2 * tt + ph)
        s += (R(x - z, yy - 1.5, 2 * z, 3, 1.5, BRAND, op=.28) + R(x - 1.5, yy - z, 3, 2 * z, 1.5, BRAND, op=.28)) if k == 'plus' else C(x, yy, z / 2, BRAND, op=.22)
    return s

def scene(t):
    tt = t / T; hop = 0
    if 5.95 < t < 6.6: hop = 34 * math.sin(math.pi * (t - 5.95) / .65)
    wb = 6 * math.sin(2 * math.pi * 2 * tt)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1f3ff"/><stop offset="1" stop-color="#dde2fa"/></linearGradient></defs>'
    svg += f'<rect width="{W}" height="{H}" fill="url(#bg)"/>' + C(110, 120, 150, BRAND, op=.06) + C(850, 540, 190, BRAND, op=.06) + C(500, 300, 270, '#fff', op=.45) + decor(t)
    svg += E(480, 534, 430, 20, BRAND, op=.09) + E(150, 534, 70 - hop * .5, 9, BRAND, op=.18)
    svg += plant(t) + G(window(t), f'translate(300,{70 + wb:.2f})') + character(t, hop)
    fl = lambda ph: 4 * math.sin(2 * math.pi * tt + ph)
    for (a, b, pos, fn, ph) in ((.5, 5.0, (330, 40), lambda: c_live(t), 0), (1.2, 5.6, (835, 56), lambda: c_stock(t - 1.2), 1.2), (1.6, 6.0, (170, 118), lambda: c_sales(t), 3.6),
                                (2.0, 6.2, (430, 478), lambda: c_bell(t - 2.0), 2.4), (2.8, 6.8, (735, 500), lambda: c_ship(t - 2.8), 4.8), (6.05, 7.5, (690, 400), lambda: c_toast(t - 6.05), 0)):
        s, al = vis(t, a, b)
        if s > 0: svg += G(fn(), f'translate({pos[0]},{pos[1] + (fl(ph) if a < 6 else wb):.2f}) scale({s:.3f})', al)
    svg += confetti(t) + '</svg>'
    return svg

def main():
    os.makedirs(OUT, exist_ok=True); n = int(T * FPS)
    with tempfile.TemporaryDirectory() as td:
        for i in range(n):
            cairosvg.svg2png(bytestring=scene(i / FPS).encode(), write_to=f'{td}/f{i:04d}.png')
            if i == int(4.6 * FPS): os.system(f'ffmpeg -y -loglevel error -i {td}/f{i:04d}.png -q:v 2 {OUT}/hero.poster.jpg')
        run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True); pal = f'{td}/p.png'
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-vf', 'palettegen=max_colors=96:stats_mode=diff', pal)
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-i', pal, '-lavfi', 'paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle', '-loop', '0', f'{OUT}/hero.gif')
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-c:v', 'libvpx-vp9', '-crf', '32', '-b:v', '0', '-pix_fmt', 'yuv420p', '-an', f'{OUT}/hero.webm')
    for fn in ('hero.gif', 'hero.webm', 'hero.poster.jpg'): print(fn, os.path.getsize(f'{OUT}/{fn}') // 1024, 'KB')

if __name__ == '__main__':
    main()
