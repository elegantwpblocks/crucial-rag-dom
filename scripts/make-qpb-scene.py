"""Quantity Progress Bar - animated vector illustration (800x510).
Flow: click Add to cart twice -> stock left 5 -> 4 -> 3, the bar shrinks and turns red. Loops seamlessly (8 s).
Usage: python3 make-qpb-scene.py <out_dir>"""
import math, os, subprocess, sys, tempfile
import cairosvg

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out-qpb'
W, H, FPS, T = 800, 510, 16, 8.0
BG, BAND = '#ecedfa', '#dadbf6'
IND, NAVY, INK, GREY, LINE = '#4a4adb', '#0b1a4f', '#171832', '#6b7280', '#e3e5f0'
GREEN_C, RED_C = (26, 138, 90), (226, 52, 62)
CLICKS = [1.5, 3.3]; ARRIVE = [c + .55 for c in CLICKS]; DEC = [c + .2 for c in CLICKS]
FADE_OUT, RESET = 7.1, 7.35
BTN = (454, 284)

def clamp(x): return min(1, max(0, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k
def lerpc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def hexc(c): return '#%02x%02x%02x' % tuple(c)
def dark(c, f): return tuple(int(v * f) for v in c)
def R(x, y, w, h, r=0, fill='none', stroke=None, sw=1.5, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{max(w, .01):.2f}" height="{h:.2f}" rx="{r}" fill="{fill}"{s} opacity="{op:.3f}"/>'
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
def star(cx, cy, r, fill):
    pts = []
    for i in range(10):
        a = i * math.pi / 5 - math.pi / 2; rad = r if i % 2 == 0 else r * .45; pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    return POLY(pts, fill, fill, 1.2)

def shirt_icon(col):
    body = [(-22, -62), (0, -38), (22, -62), (58, -48), (86, -6), (62, 10), (50, -8), (50, 70), (-50, 70), (-50, -8), (-62, 10), (-86, -6), (-58, -48)]
    return POLY(body, hexc(col), hexc(dark(col, .8)), 5)

# ---------------------------------------------------------------- product illustration (panel local coords 208x312)
def model(t):
    tt = t / T; br = 1.6 * math.sin(2 * math.pi * 2 * tt); fid = 3 * math.sin(2 * math.pi * 4 * tt)
    CREAM, CREAM_D, TEE, SKIN, SKIN_D = '#f1ede2', '#ddd6c4', '#d8bfa6', '#b27a58', '#9a6446'
    s = R(0, 0, 208, 312, 20, '#c4c7c9') + R(0, 0, 70, 312, 0, '#b9bcc0', op=.5)
    s += R(60, 262, 120, 50, 6, '#1d1b21') + R(52, 244, 112, 24, 8, '#1d1b21')                 # trousers
    body = POLY([(88, 36), (150, 36), (152, 264), (86, 264)], TEE)                              # tee
    body += POLY([(88, 36), (120, 52), (150, 36), (136, 30), (120, 40), (104, 30)], '#c8aa90')  # neckline
    body += POLY([(98, 28), (62, 36), (22, 56), (10, 146), (18, 238), (92, 270), (90, 150)], CREAM, CREAM_D, 2)    # left panel
    body += POLY([(116, 28), (152, 36), (190, 58), (198, 150), (194, 236), (120, 270), (124, 150)], CREAM, CREAM_D, 2)  # right panel
    for x in (36, 52, 68, 84): body += R(x, 62, 1.6, 170 - (x - 36) * .3, .8, '#fff', op=.55)                         # corduroy
    for x in (150, 164, 178, 190): body += R(x, 66, 1.6, 150, .8, '#fff', op=.55)
    body += R(26, 84, 44, 40, 5, 'none', CREAM_D, 2) + R(146, 84, 44, 40, 5, 'none', CREAM_D, 2)                       # pockets
    for y in (74, 112, 150, 188, 226): body += C(106, y, 3, '#fff', CREAM_D, 1.4)                                      # buttons
    s += G(body, f'translate(0,{br:.2f})')
    # left sleeve + cuff + hand
    s += G(P('M34,70 L66,210', 'none', CREAM_D, 46) + P('M34,70 L66,210', 'none', CREAM, 41) + P('M30,92 L44,150', 'none', '#fff', 2.5, op=.5) + R(40, 198, 52, 16, 6, CREAM_D, None) + E(74, 226, 17, 13, SKIN) + P('M66,236 L82,246', 'none', SKIN_D, 5), f'translate(0,{br:.2f})')
    # right sleeve + cuff + fiddling hand
    s += G(P('M178,74 L130,188', 'none', CREAM_D, 44) + P('M178,74 L130,188', 'none', CREAM, 39) + P('M182,96 L162,146', 'none', '#fff', 2.5, op=.5) + R(104, 178, 50, 16, 6, CREAM_D) + E(118, 206, 20, 14, SKIN) + R(96, 194 + fid * .4, 34, 12, 6, SKIN) + R(94, 204 + fid * .4, 30, 10, 5, SKIN_D) + R(100, 214 + fid * .4, 26, 9, 4.5, SKIN), f'translate({fid * .6:.2f},{br:.2f})')
    return s

# ---------------------------------------------------------------- page
def stock_state(t):
    cnt = 5 if t < DEC[0] else (4 if t < DEC[1] else 3)
    frac = 1.0
    if t >= DEC[0]: frac = lerp(1.0, .8, ease((t - DEC[0]) / .5))
    if t >= DEC[1]: frac = lerp(.8, .6, ease((t - DEC[1]) / .5))
    k = ease((t - DEC[1]) / .5) if t >= DEC[1] else 0
    return cnt, frac, lerpc(GREEN_C, RED_C, k), k

def cursor_pos(t):
    start = (640, 455); t0 = .3
    if t <= CLICKS[0] - .05:
        kk = ease((t - t0) / (CLICKS[0] - .05 - t0)); return (lerp(start[0], BTN[0], kk), lerp(start[1], BTN[1], kk) - math.sin(kk * math.pi) * 16)
    if t >= 4.3:
        kk = ease((t - 4.3) / .6); return (lerp(BTN[0], 600, kk), lerp(BTN[1], 410, kk))
    return BTN
CUR_PTS = [(2, 2), (2, 24), (8, 18), (12, 28), (17, 26), (13, 17), (21, 17)]

def page(t, live=True):
    s = R(32, 52, 736, 446, 40, BAND) + R(32, 32, 736, 446, 40, '#fff')
    s += G(model(t), 'translate(60,98)') if False else ''
    s += '<clipPath id="mc"><rect x="60" y="98" width="208" height="312" rx="20"/></clipPath>' + f'<g clip-path="url(#mc)">' + G(model(t), 'translate(60,98)') + '</g>'
    s += TX(316, 126, 'Shirt – Cream', 29, 700, INK)
    for i in range(5): s += star(324 + 17 * i, 145, 8.5, '#f5b81c' if i < 3 else '#d4d6e6')
    s += TX(413, 150, '(1 customer review)', 12.5, 400, IND) + TX(316, 188, '$25.00', 25, 700, IND) + TX(316, 208, 'This is a simple product.', 13, 400, '#4a4b60')
    # progress bar
    cnt, frac, col, k = stock_state(t)
    s += R(316, 224, 292, 14, 7, '#e6e8f3')
    glow = 0
    if t > DEC[1] + .6:
        ph = ((t - DEC[1] - .6) % 1.2) / 1.2; s += R(316 - 4 * ph, 224 - 4 * ph, 292 * frac + 8 * ph, 14 + 8 * ph, 7 + 4 * ph, hexc(col), op=.28 * (1 - ph))
    s += R(316, 224, 292 * frac, 14, 7, hexc(col))
    lp = 1 + .12 * math.sin(math.pi * clamp((t - DEC[1]) / .4)) if DEC[1] <= t < DEC[1] + .4 else (1 + .1 * math.sin(math.pi * clamp((t - DEC[0]) / .4)) if DEC[0] <= t < DEC[0] + .4 else 1)
    s += popg(TX(624, 236.5, f'Only {cnt} pc left', 13, 700, hexc(lerpc((23, 24, 50), RED_C, k))), 690, 231, lp)
    if t >= DEC[1] + .15:
        hp = pop((t - DEC[1] - .15) / .6); s += popg(R(624, 246, 68, 18, 9, '#fee2e2') + TX(658, 259, 'Hurry up!', 10, 700, '#dc2626', 'middle'), 658, 255, max(hp, .01))
    # qty + add to cart
    press = .94 if any(0 <= t - c < .13 for c in CLICKS) else 1
    s += R(316, 260, 44, 48, 12, '#f0f1f6') + TX(338, 290, '1', 15, 400, GREY, 'middle') + popg(R(372, 260, 164, 48, 12, NAVY) + TX(454, 290, 'Add to cart', 16, 700, '#fff', 'middle'), 454, 284, press)
    s += P('M324,358 C315,351 314,343 320,341 C323,340 324,343 324,343 C324,343 325,340 328,341 C334,343 333,351 324,358 Z', 'none', INK, 2) + TX(344, 357, 'Add to wishlist', 14, 400, IND)
    s += R(316, 368, 424, 2, 1, LINE) + TX(316, 393, 'SKU: woo-fashion-shirt-cream Category: <tspan fill="' + IND + '">Shirts</tspan>', 11.5, 400, '#4a4b60')
    # cart pill
    ccount = sum(1 for a in ARRIVE if t >= a); bp = 1
    for a in ARRIVE:
        if 0 <= t - a < .4: bp = 1 + .4 * math.sin(math.pi * (t - a) / .4)
    icon = P('M-10,-9 L-6,-9 L-3,5 L9,5 L11,-4 L-5,-4', 'none', INK, 2.2) + C(-1, 10, 2, INK) + C(7, 10, 2, INK)
    s += R(668, 50, 66, 34, 17, '#fff', LINE, 2) + G(icon, 'translate(699,66)') + popg(C(730, 52, 11, IND) + TX(730, 56.5, str(ccount), 12, 700, '#fff', 'middle'), 730, 52, bp)
    for a in CLICKS:
        kk = (t - a) / .55
        if 0 < kk < 1:
            e = ease(kk); x = (1 - e) ** 2 * 454 + 2 * (1 - e) * e * 520 + e * e * 699; y = (1 - e) ** 2 * 280 + 2 * (1 - e) * e * 110 + e * e * 66
            s += G(C(0, 0, 19, '#fff', IND, 2) + G(shirt_icon((226, 214, 188)), 'scale(.17)'), f'translate({x:.1f},{y:.1f}) scale({1 - .35 * e:.3f})')
        if 0 <= t - a < .5:
            r = (t - a) / .5
            for j in range(8):
                ang = j * math.pi / 4; rr = 22 + 34 * ease(r); s += C(454 + rr * math.cos(ang), 284 + rr * math.sin(ang) * .7, 3 * (1 - r) + 1, [IND, '#f47b63', '#5ec7a4', '#fbbf24'][j % 4], op=1 - r)
    if live and .2 < t < 4.95:
        x, y = cursor_pos(t); fd = ease((t - .2) / .3) * (1 - ease((t - 4.5) / .45)); kk = .86 if any(0 <= t - c < .12 for c in CLICKS) else 1
        for c in CLICKS:
            if 0 <= t - c < .5:
                r = (t - c) / .5; s += C(BTN[0], BTN[1], 6 + 34 * ease(r), 'none', IND, 3, 1 - r) + C(BTN[0], BTN[1], 4 + 16 * ease(r), IND, op=.18 * (1 - r))
        s += G(POLY(CUR_PTS, '#000'), f'translate({x + 1:.1f},{y + 2:.1f}) scale({kk}) translate(-2,-2)', .22 * fd) + G(POLY(CUR_PTS, INK, '#fff', 1.8), f'translate({x:.1f},{y:.1f}) scale({kk}) translate(-2,-2)', fd)
    return s

def pop(u):
    if u <= 0: return 0
    if u >= 1: return 1
    c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2

def scene(t):
    sv = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{BG}"/>'
    if t < FADE_OUT: sv += page(t)
    elif t < RESET: sv += G(page(t), '', 1 - ease((t - FADE_OUT) / (RESET - FADE_OUT)))
    else:
        tp = 0.0 if t >= RESET + .25 else 0.0
        sv += G(page(0.0), '', ease((t - RESET) / .25)) if t < RESET + .25 else page(0.0)
    return sv + '</svg>'

def main():
    os.makedirs(OUT, exist_ok=True); n = int(T * FPS)
    with tempfile.TemporaryDirectory() as td:
        for i in range(n):
            cairosvg.svg2png(bytestring=scene(i / FPS).encode(), write_to=f'{td}/f{i:04d}.png')
            if i == int(4.9 * FPS): os.system(f'ffmpeg -y -loglevel error -i {td}/f{i:04d}.png -q:v 2 {OUT}/quantity-progress-bar.poster.jpg')
        run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True); pal = f'{td}/p.png'
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-vf', 'palettegen=max_colors=96:stats_mode=diff', pal)
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-i', pal, '-lavfi', 'paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle', '-loop', '0', f'{OUT}/quantity-progress-bar.gif')
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-c:v', 'libvpx-vp9', '-crf', '32', '-b:v', '0', '-pix_fmt', 'yuv420p', '-an', f'{OUT}/quantity-progress-bar.webm')
    for fn in ('quantity-progress-bar.gif', 'quantity-progress-bar.webm', 'quantity-progress-bar.poster.jpg'): print(fn, os.path.getsize(f'{OUT}/{fn}') // 1024, 'KB')

if __name__ == '__main__':
    main()
