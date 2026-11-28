"""Variation Swatches - animated vector illustration (800x510, ratio of the feature image).
Flow: click each colour -> image changes, click each size -> image changes, Add to cart x2 (cart count goes up),
View cart appears -> click -> cart page. Loops seamlessly.   Usage: python3 make-swatches-scene.py <out_dir>"""
import math, os, subprocess, sys, tempfile
import cairosvg

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out-sw'
W, H, FPS, T = 800, 510, 16, 14.0
BG, BAND = '#ecedfa', '#dadbf6'
IND, NAVY, INK, GREY, LINE = '#4a4adb', '#0b1a4f', '#171832', '#6b7280', '#e3e5f0'
LAV = (234, 239, 243)
SW_COL = [(30, 111, 191), (126, 211, 33), (224, 49, 49)]
SH_COL = [(58, 124, 224), (116, 200, 62), (238, 78, 78)]
COL_N, SZ_N, SZ_SC = ['Blue', 'Green', 'Red'], ['Large', 'Medium', 'Small'], [1.1, .95, .8]
EVENTS = [(-10, 0, None), (1.2, 1, None), (2.1, 2, None), (3.0, 0, None), (4.0, 0, 0), (4.9, 0, 1), (5.8, 0, 2)]
ACTIONS = [(1.2, (407, 233)), (2.1, (457, 233)), (3.0, (357, 233)), (4.0, (365, 284)), (4.9, (446, 284)), (5.8, (529, 284)), (6.9, (464, 344)), (7.9, (464, 344)), (9.2, (627, 344))]
ARRIVE = [7.45, 8.45]; VIEW_T = 7.55; GO_CART, BACK = 9.5, 13.4

def clamp(x): return min(1, max(0, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k
def lerpc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def hexc(c): return '#%02x%02x%02x' % tuple(c)
def dark(c, f): return tuple(int(v * f) for v in c)
def R(x, y, w, h, r=0, fill='none', stroke=None, sw=1.5, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" fill="{fill}"{s} opacity="{op:.3f}"/>'
def C(x, y, r, fill='none', stroke=None, sw=1.5, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{max(r, .01):.2f}" fill="{fill}"{s} opacity="{op:.3f}"/>'
def E(x, y, rx, ry, fill='none', op=1): return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx:.2f}" ry="{max(ry, .01):.2f}" fill="{fill}" opacity="{op:.3f}"/>'
def P(d, fill='none', stroke=None, sw=1.5, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ''
    return f'<path d="{d}" fill="{fill}"{s} opacity="{op:.3f}"/>'
def POLY(pts, fill, stroke=None, sw=1, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ''
    return f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" fill="{fill}"{s} opacity="{op:.3f}"/>'
def TX(x, y, s, size, weight, fill, anchor='start'):
    return f'<text x="{x:.2f}" y="{y:.2f}" font-family="Poppins" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def G(c, tr='', op=1): return f'<g transform="{tr}" opacity="{op:.3f}">{c}</g>'
def popg(c, cx, cy, s, op=1): return G(c, f'translate({cx:.2f},{cy:.2f}) scale({s:.3f}) translate({-cx:.2f},{-cy:.2f})', op)

def shirt(col):
    body = [(-22, -62), (0, -38), (22, -62), (58, -48), (86, -6), (62, 10), (50, -8), (50, 70), (-50, 70), (-50, -8), (-62, 10), (-86, -6), (-58, -48)]
    c, dk = hexc(col), hexc(dark(col, .8))
    s = POLY(body, c, c, 5) + POLY([(-22, -62), (0, -38), (22, -62), (14, -66), (0, -54), (-14, -66)], dk, dk, 3)
    s += POLY([(50, -8), (62, 10), (86, -6), (79, -20)], dk) + POLY([(-50, -8), (-62, 10), (-86, -6), (-79, -20)], dk) + R(-50, 62, 100, 8, 2, dk)
    return s + P('M-24,-8 L-20,40', 'none', hexc(lerpc(col, (255, 255, 255), .32)), 3) + P('M29,6 L30,44', 'none', hexc(lerpc(col, (255, 255, 255), .22)), 2.5)

def state(t):
    i = max(k for k, e in enumerate(EVENTS) if e[0] <= t); ev, pv = EVENTS[i], EVENTS[max(0, i - 1)]; u = t - ev[0]
    sz = lambda e: SZ_SC[e[2]] if e[2] is not None else 1.0
    col = lerpc(SH_COL[pv[1]], SH_COL[ev[1]], ease(u / .25)); sc = lerp(sz(pv), sz(ev), ease(u / .3))
    return dict(idx=ev[1], size=ev[2], u=u, col=col, sc=sc, changed=ev[1] != pv[1], ev_i=i)

def cursor_pos(t):
    start = (615, 475)
    if t < ACTIONS[0][0] - .9: return start
    pts = [(0.3, start)] + [(a[0], a[1]) for a in ACTIONS]
    for k, (tc, pos) in enumerate(ACTIONS):
        t0 = (ACTIONS[k - 1][0] + .15) if k else .3; src = ACTIONS[k - 1][1] if k else start
        if t <= tc - .05:
            kk = ease((t - t0) / max(.05, tc - .05 - t0)); d = math.hypot(pos[0] - src[0], pos[1] - src[1])
            return (lerp(src[0], pos[0], kk), lerp(src[1], pos[1], kk) - (math.sin(kk * math.pi) * 14 if d > 10 else 0))
    return ACTIONS[-1][1]

CUR_PTS = [(2, 2), (2, 24), (8, 18), (12, 28), (17, 26), (13, 17), (21, 17)]

def product_page(t, live=True):
    st = state(t); s = R(32, 52, 736, 446, 40, BAND) + R(32, 32, 736, 446, 40, '#fff')
    u, col, idx = st['u'], st['col'], st['idx']; panel = hexc(lerpc(LAV, col, .1 + .0))
    # image panel
    s += R(60, 94, 236, 236, 20, panel) + '<clipPath id="pc"><rect x="60" y="94" width="236" height="236" rx="20"/></clipPath>'
    pulse_ev = st['ev_i'] > 0 and u < .6
    if pulse_ev and st['changed']: s += f'<g clip-path="url(#pc)">' + C(178, 212, 20 + 170 * ease(u / .6), hexc(lerpc(col, (255, 255, 255), .35)), op=.55 * (1 - u / .6)) + '</g>'
    bounce = 1 + .13 * math.sin(math.pi * clamp(u / .45)) if st['ev_i'] > 0 else 1
    rot = 7 * math.sin(u * 22) * math.exp(-u * 7) if st['ev_i'] > 0 else 0
    s += E(178, 296, 58 * st['sc'], 7, '#7a86b8', .28)
    s += G(shirt(col), f'translate(178,{212 + 2 * math.sin(2 * math.pi * 2 * t / T):.2f}) rotate({rot:.2f}) scale({st["sc"] * bounce * .98:.3f})')
    if pulse_ev and st['changed']:
        for ang, rad, z in ((-40, 96, 9), (30, 104, 7), (150, 92, 8), (215, 100, 6)):
            cx, cy = 178 + rad * math.cos(math.radians(ang)), 212 + rad * math.sin(math.radians(ang)); z *= (1 + u)
            s += POLY([(cx, cy - z), (cx + z * .28, cy - z * .28), (cx + z, cy), (cx + z * .28, cy + z * .28), (cx, cy + z), (cx - z * .28, cy + z * .28), (cx - z, cy), (cx - z * .28, cy - z * .28)], IND, op=max(0, 1 - u / .6))
    label = COL_N[idx] + ('' if st['size'] is None else f' · {SZ_N[st["size"]]}'); lw = 14 * len(label) * .6 + 26
    cp = 1 + .12 * math.sin(math.pi * clamp(u / .4)) if st['ev_i'] > 0 and u < .4 else 1
    s += popg(R(178 - lw / 2, 296, lw, 24, 12, IND) + TX(178, 312.5, label, 11.5, 700, '#fff', 'middle'), 178, 308, cp)
    # thumbs
    for k in range(3):
        sel = k == idx; s += R(60 + 84 * k, 345, 70, 70, 14, '#f0f4fa', IND if sel else None, 3) + G(shirt(SH_COL[k]), f'translate({95 + 84 * k},{381}) scale(.27)')
    # text column
    s += TX(332, 132, 'V-Neck T-Shirt', 27, 700, INK) + TX(332, 166, '$15.00 – $20.00', 20, 700, IND) + TX(332, 192, 'This is a variable product.', 13, 400, '#3a3b52')
    for k in range(3):
        x = 332 + 50 * k; sel = k == idx; p = 1 + .13 * math.sin(math.pi * clamp(u / .4)) if sel and st['ev_i'] > 0 and st['changed'] and u < .4 else 1
        s += popg(R(x, 212, 42, 42, 12, '#fff', IND if sel else LINE, 3 if sel else 2) + R(x + 8, 220, 26, 26, 8, hexc(SW_COL[k])), x + 21, 233, p)
    x = 332
    for k, (lab, w) in enumerate((('Large', 66), ('Medium', 78), ('Small', 66))):
        sel = st['size'] == k; p = 1 + .1 * math.sin(math.pi * clamp(u / .35)) if sel and u < .35 else 1
        s += popg(R(x, 268, w, 31, 15.5, IND if sel else '#fff', IND if sel else LINE, 2) + TX(x + w / 2, 288, lab, 13, 400, '#fff' if sel else INK, 'middle'), x + w / 2, 283, p); x += w + 9
    # qty / add to cart / view cart
    s += R(332, 320, 44, 48, 12, '#f0f1f6') + TX(354, 350, '1', 15, 400, GREY, 'middle')
    press = [abs(t - a) for a in (6.9, 7.9)]; pr = .94 if any(0 <= t - a < .13 for a in (6.9, 7.9)) else 1
    s += popg(R(388, 320, 152, 48, 12, NAVY) + TX(464, 350, 'Add to cart', 16, 700, '#fff', 'middle'), 464, 344, pr)
    if t >= VIEW_T:
        vp = pop((t - VIEW_T) / 1.0) ; vp = 1 + (vp - 1) if vp else 0; vpress = .94 if 9.2 <= t < 9.33 else 1
        vb = R(552, 320, 150, 48, 12, '#fff', IND, 2.5) + TX(618, 350, 'View cart', 15, 700, IND, 'middle') + P('M664,344 L672,344 M668,339 L673,344 L668,349', 'none', IND, 2.4)
        s += popg(vb, 552, 344, max(.01, vp) * vpress)
    hx = 99; s += G(P('M241,305 C233,298 232,291 237,289 C240,288 241,291 241,291 C241,291 242,288 245,289 C250,291 249,298 241,305 Z', 'none', INK, 2), f'translate({hx},{97})') + TX(360, 397, 'Add to wishlist', 14, 400, IND)
    s += R(332, 414, 404, 2, 1, LINE) + TX(332, 441, 'SKU: woo-vneck-tee  Category: <tspan fill="' + IND + '">Tshirts</tspan>', 11, 400, '#3a3b52')
    # cart pill + badge
    cnt = sum(1 for a in ARRIVE if t >= a); bp = 1
    for a in ARRIVE:
        if 0 <= t - a < .4: bp = 1 + .4 * math.sin(math.pi * (t - a) / .4)
    icon = P('M-10,-9 L-6,-9 L-3,5 L9,5 L11,-4 L-5,-4', 'none', INK, 2.2) + C(-1, 10, 2, INK) + C(7, 10, 2, INK)
    s += R(668, 50, 66, 34, 17, '#fff', LINE, 2) + G(icon, f'translate(699,66)') + popg(C(730, 52, 11, IND) + TX(730, 56.5, str(cnt), 12, 700, '#fff', 'middle'), 730, 52, bp)
    # fly items + burst
    for a in (6.9, 7.9):
        k = (t - a) / .55
        if 0 < k < 1:
            e = ease(k); x = (1 - e) ** 2 * 464 + 2 * (1 - e) * e * 520 + e * e * 699; y = (1 - e) ** 2 * 340 + 2 * (1 - e) * e * 120 + e * e * 66
            s += G(C(0, 0, 19, '#fff', IND, 2) + G(shirt(SH_COL[0]), 'scale(.17)'), f'translate({x:.1f},{y:.1f}) scale({1 - .35 * e:.3f})')
        if 0 <= t - a < .5:
            r = (t - a) / .5
            for j in range(8):
                ang = j * math.pi / 4; rr = 20 + 34 * ease(r); s += C(464 + rr * math.cos(ang), 344 + rr * math.sin(ang) * .8, 3 * (1 - r) + 1, [IND, '#f47b63', '#5ec7a4', '#fbbf24'][j % 4], op=1 - r)
    # cursor
    if live and .2 < t < 9.85:
        x, y = cursor_pos(t); fd = ease((t - .2) / .3) * (1 - ease((t - 9.55) / .3)); kk = .86 if any(0 <= t - a[0] < .12 for a in ACTIONS) else 1
        for tc, pos in ACTIONS:
            if 0 <= t - tc < .5:
                r = (t - tc) / .5; s += C(pos[0], pos[1], 6 + 34 * ease(r), 'none', IND, 3, 1 - r) + C(pos[0], pos[1], 4 + 16 * ease(r), IND, op=.18 * (1 - r))
        s += G(POLY(CUR_PTS, '#000'), f'translate({x + 1:.1f},{y + 2:.1f}) scale({kk}) translate(-2,-2)', .22 * fd) + G(POLY(CUR_PTS, INK, '#fff', 1.8), f'translate({x:.1f},{y:.1f}) scale({kk}) translate(-2,-2)', fd)
    return s

def cart_page(tc):
    s = R(32, 52, 736, 446, 40, BAND) + R(32, 32, 736, 446, 40, '#fff') + TX(400, 76, 'Cart', 21, 700, IND, 'middle')
    na = ease((tc - .2) / .35); s += G(R(56, 90, 688, 30, 10, '#dcfce7') + C(76, 105, 8, GREEN) + P('M72,105 L75,108 L80,102', 'none', '#fff', 2) + TX(92, 109, '“V-Neck T-Shirt – Blue, Small” × 2 have been added to your cart.', 11, 400, '#166534'), f'translate(0,{-14 * (1 - na):.1f})', na)
    hd = lambda x, tx, a='start': TX(x, 154, tx, 11, 700, GREY, a)
    s += hd(90, 'Product') + hd(400, 'Price') + hd(520, 'Quantity') + hd(640, 'Subtotal') + R(56, 164, 688, 2, 1, LINE)
    ra = ease((tc - .5) / .4)
    row = TX(66, 211, '×', 18, 400, '#e03131', 'middle') + R(90, 176, 56, 56, 12, hexc(lerpc(LAV, SH_COL[0], .1))) + G(shirt(SH_COL[0] if False else SH_COL[0]), 'translate(118,204) scale(.27)')
    row += TX(158, 200, 'V-Neck T-Shirt –', 12, 400, IND) + TX(158, 217, 'Blue, Small', 12, 400, IND) + TX(400, 209, '$15.00', 13, 400, INK)
    row += R(520, 188, 62, 36, 10, '#f0f1f6') + TX(551, 211, '2', 14, 700, INK, 'middle') + TX(640, 209, '$%.2f' % (30 * ease((tc - .9) / .6)), 13, 700, INK)
    s += G(row, f'translate({30 * (1 - ra):.1f},0)', ra) + R(56, 244, 688, 2, 1, LINE)
    s += R(56, 262, 150, 38, 10, '#fff', LINE, 2) + TX(70, 285, 'Coupon code', 12, 400, '#9aa0b4') + R(214, 262, 120, 38, 19, '#fff', IND, 2) + TX(274, 285, 'Apply coupon', 12, 700, IND, 'middle')
    s += R(604, 262, 140, 38, 19, '#eceef6') + TX(674, 285, 'Update cart', 12, 700, '#a3a8bd', 'middle')
    ta = pop((tc - 1.3) / 1.0) if tc > 1.3 else 0
    tot = R(470, 318, 274, 146, 18, '#f7f8fd', LINE, 2) + TX(490, 344, 'Cart totals', 14, 700, INK) + TX(490, 368, 'Subtotal', 12, 400, GREY) + TX(724, 368, '$30.00', 12, 700, INK, 'end') + R(490, 376, 234, 1.5, 1, LINE)
    tot += TX(490, 396, 'Total', 13, 700, INK) + TX(724, 396, '$30.00', 14, 700, IND, 'end') + R(490, 410, 234, 40, 12, NAVY) + TX(607, 435, 'Proceed to checkout', 13, 700, '#fff', 'middle')
    sh = (tc - 2.0) / .7
    if 0 < sh < 1:
        x0 = 480 + 260 * sh; tot += f'<clipPath id="tb"><rect x="490" y="410" width="234" height="40" rx="12"/></clipPath><g clip-path="url(#tb)">' + POLY([(x0, 408), (x0 + 24, 408), (x0 + 6, 452), (x0 - 18, 452)], '#fff', op=.3) + '</g>'
    if ta > 0: s += popg(tot, 607, 391, ta)
    return s

def scene(t):
    sv = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{BG}"/>'
    if t < GO_CART: sv += G(product_page(t), 'translate(0,0)')
    elif t < GO_CART + .6:
        e = ease((t - GO_CART) / .6); sv += G(product_page(GO_CART - .01, False), f'translate({-W * e:.1f},0)') + G(cart_page(0), f'translate({W * (1 - e):.1f},0)')
    elif t < BACK: sv += cart_page(t - GO_CART - .6)
    else:
        e = ease((t - BACK) / .6); sv += G(cart_page(BACK - GO_CART - .6), f'translate({-W * e:.1f},0)') + G(product_page(0, False), f'translate({W * (1 - e):.1f},0)')
    return sv + '</svg>'

def pop(u):
    if u <= 0: return 0
    if u >= 1: return 1
    c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2
GREEN = '#16a34a'

def main():
    os.makedirs(OUT, exist_ok=True); n = int(T * FPS)
    with tempfile.TemporaryDirectory() as td:
        for i in range(n):
            cairosvg.svg2png(bytestring=scene(i / FPS).encode(), write_to=f'{td}/f{i:04d}.png')
            if i == int(8.3 * FPS): os.system(f'ffmpeg -y -loglevel error -i {td}/f{i:04d}.png -q:v 2 {OUT}/variation-swatches.poster.jpg')
        run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True); pal = f'{td}/p.png'
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-vf', 'palettegen=max_colors=96:stats_mode=diff', pal)
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-i', pal, '-lavfi', 'paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle', '-loop', '0', f'{OUT}/variation-swatches.gif')
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-c:v', 'libvpx-vp9', '-crf', '32', '-b:v', '0', '-pix_fmt', 'yuv420p', '-an', f'{OUT}/variation-swatches.webm')
    for fn in ('variation-swatches.gif', 'variation-swatches.webm', 'variation-swatches.poster.jpg'): print(fn, os.path.getsize(f'{OUT}/{fn}') // 1024, 'KB')

if __name__ == '__main__':
    main()
