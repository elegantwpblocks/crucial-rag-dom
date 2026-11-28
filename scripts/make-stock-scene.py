"""Product Stock Notifier - animated vector illustration (800x510).
Flow: type email -> click Notify Me -> success message (no spinner). Loops (8.4 s).
Usage: python3 make-stock-scene.py <out_dir>"""
import math, os, subprocess, sys, tempfile
import cairosvg
from PIL import ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out-stock'
W, H, FPS, T = 800, 510, 16, 8.4
BG, BAND = '#ecedfa', '#dadbf6'
IND, NAVY, INK, GREY, LINE = '#4a4adb', '#0b1a4f', '#171832', '#6b7280', '#dfe1f2'
PHC, GREEN = '#9499b3', '#16a34a'
EMAIL = 'john@example.com'
CLICK_IN, CLICK_BTN, T_TYPE, CPS = 1.0, 3.4, 1.25, 12
LOAD, SUCCESS, FADE_OUT, RESET = 999, 3.7, 7.4, 7.7
ACTIONS = [(CLICK_IN, (520, 194)), (CLICK_BTN, (532, 244))]
_FONT = '/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf'
_FONTB = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'

def tw(s, size, bold=False): return ImageFont.truetype(_FONTB if bold else _FONT, int(size * 20)).getlength(s) / 20
def clamp(x): return min(1, max(0, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k
def pop(u):
    if u <= 0: return 0
    if u >= 1: return 1
    c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2
def R(x, y, w, h, r=0, fill='none', stroke=None, sw=1.5, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{max(w, .01):.2f}" height="{h:.2f}" rx="{r}" fill="{fill}"{s} opacity="{op:.3f}"/>'
def C(x, y, r, fill='none', stroke=None, sw=1.5, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{max(r, .01):.2f}" fill="{fill}"{s} opacity="{op:.3f}"/>'
def P(d, fill='none', stroke=None, sw=1.5, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ''
    return f'<path d="{d}" fill="{fill}"{s} opacity="{op:.3f}"/>'
def E(x, y, rx, ry, fill='none', op=1): return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx:.2f}" ry="{max(ry, .01):.2f}" fill="{fill}" opacity="{op:.3f}"/>'
def POLY(pts, fill, stroke=None, sw=1, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ''
    return f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" fill="{fill}"{s} opacity="{op:.3f}"/>'
def TX(x, y, s, size, weight, fill, anchor='start'):
    s = s.replace('&', '&amp;').replace("'", '&#39;')
    return f'<text x="{x:.2f}" y="{y:.2f}" font-family="Poppins" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def G(c, tr='', op=1): return f'<g transform="{tr}" opacity="{op:.3f}">{c}</g>'
def popg(c, cx, cy, s, op=1): return G(c, f'translate({cx:.2f},{cy:.2f}) scale({s:.3f}) translate({-cx:.2f},{-cy:.2f})', op)

def bell(col='#fff', sc=1.0):
    return G(E(0, -4, 8, 8, col) + POLY([(-8, -3), (8, -3), (11, 7), (-11, 7)], col) + R(-12, 5, 24, 3.4, 1.7, col) + C(0, 11, 2.8, col) + C(0, -13, 1.6, col), f'scale({sc})')

def hoodie(t):
    M, MD, ML = '#8fd6c2', '#62b8a2', '#b4e8da'
    s = P('M-30,-60 C-34,-96 34,-96 30,-60 Z', MD)                                           # hood back
    s += POLY([(-48, -50), (-84, 36), (-64, 46), (-40, -4)], M, M, 6) + POLY([(48, -50), (84, 36), (64, 46), (40, -4)], M, M, 6)       # sleeves
    s += R(-88, 34, 28, 14, 5, MD) + R(60, 34, 28, 14, 5, MD)                                  # cuffs
    s += POLY([(-48, -50), (-22, -62), (22, -62), (48, -50), (46, 62), (-46, 62)], M, M, 6)    # body
    s += R(-46, 56, 92, 12, 5, MD)                                                              # hem
    s += POLY([(-26, 14), (26, 14), (32, 52), (-32, 52)], ML, MD, 2.5)                          # pocket
    s += P('M-26,-62 C-24,-44 -8,-36 0,-36 C8,-36 24,-44 26,-62', MD, MD, 4)                    # hood opening
    s += P('M0,-36 L0,56', 'none', '#fff', 2.6, .9) + R(-3, -36, 6, 9, 2, '#fff')               # zipper
    s += P('M-9,-34 L-11,-8', 'none', '#fff', 2) + C(-11, -6, 2.4, '#fff') + P('M9,-34 L11,-8', 'none', '#fff', 2) + C(11, -6, 2.4, '#fff')
    s += P('M-38,-30 L-40,20', 'none', ML, 3, .8) + P('M38,-30 L40,20', 'none', ML, 3, .8)
    bob = 3 * math.sin(2 * math.pi * 2 * t / T)
    return G(s, f'translate(172,{222 + bob:.2f}) scale(1.0)')

def cursor_pos(t):
    start = (650, 440)
    if t <= CLICK_IN - .04:
        k = ease((t - .3) / (CLICK_IN - .04 - .3)); return (lerp(start[0], 520, k), lerp(start[1], 194, k) - math.sin(k * math.pi) * 14)
    if t <= CLICK_BTN - .04:
        k = ease((t - CLICK_IN - .12) / (CLICK_BTN - .04 - CLICK_IN - .12)); return (lerp(520, 532, k), lerp(194, 244, k) - math.sin(k * math.pi) * 8)
    k = ease((t - CLICK_BTN - .3) / .8); return (lerp(532, 640, k), lerp(244, 360, k))
CUR_PTS = [(2, 2), (2, 24), (8, 18), (12, 28), (17, 26), (13, 17), (21, 17)]

def notify_form(t):
    s = R(320, 107, 424, 181, 18, '#edf2ff', '#d5e2fa', 2)
    s += R(344, 124, 32, 32, 10, IND) + R(344, 124, 32, 16, 10, '#6a78f2', op=.55) + G(bell('#fff', .8), 'translate(360,140)')
    s += TX(388, 136, 'Want to be notified when this product is', 14.5, 700, INK) + TX(388, 155, 'back in stock?', 14.5, 700, INK)
    foc = CLICK_IN <= t < CLICK_BTN; loading = t >= LOAD; dim = .6 if loading else 1
    n = int(min(len(EMAIL), (t - T_TYPE) * CPS)) if t >= T_TYPE else 0; shown = EMAIL[:n]
    if foc: s += R(341, 173, 382, 42, 15, 'none', IND, 5, .18)
    s += R(344, 176, 376, 36, 12, '#fff', IND if foc else '#dde1f0', 2, dim)
    if shown: s += TX(356, 199, shown, 14, 400, INK) if not loading else G(TX(356, 199, shown, 14, 400, INK), '', .6)
    else: s += TX(356, 199, 'example@divimise.com', 14, 400, PHC)
    if foc and int(t * 3) % 2 == 0: s += R(356 + (tw(shown, 14) if shown else 0) + 1.5, 184, 1.6, 20, .8, IND)
    press = .97 if 0 <= t - CLICK_BTN < .12 else 1
    if not loading: lab = TX(532, 249, 'Notify Me', 15, 700, '#fff', 'middle')
    else:
        lab = G(P('M-9,0 A9,9 0 1 1 0,-9', 'none', '#fff', 3), f'translate(500,244) rotate({(t - LOAD) * 600:.0f})') + TX(517, 249, 'Please wait…', 14, 700, '#fff')
    s += popg(R(344, 224, 376, 40, 12, '#5b5be0' if loading else IND) + lab, 532, 244, press)
    return s

def success_box(t):
    u = t - SUCCESS; k = ease(u / .35)
    s = R(320, 107, 424, 181, 18, '#e8f9ef', '#9bdcb5', 2)
    s += popg(R(344, 124, 32, 32, 10, GREEN), 360, 140, max(pop(u / .5), .01))
    tk = ease((u - .25) / .35)
    if tk > 0:
        a = clamp(tk * 2); b = clamp(tk * 2 - 1); d = f'M352,140 L{lerp(352, 358, a):.1f},{lerp(140, 146, a):.1f}'
        if b > 0: d += f' L{lerp(358, 369, b):.1f},{lerp(146, 134, b):.1f}'
        s += P(d, 'none', '#fff', 3.2)
    for i in range(8):
        if 0 < u < 1.0:
            ang = i / 8 * 2 * math.pi; r = ease(u / 1.0) * 34; s += C(360 + r * math.cos(ang), 140 + r * math.sin(ang), 2.4 * (1 - u), ['#16a34a', '#fbbf24', '#4a4adb', '#f47b63'][i % 4], op=1 - u)
    s += G(TX(388, 146, "You're on the list!", 16, 700, INK), f'translate({8 * (1 - ease((u - .2) / .35)):.1f},0)', ease((u - .2) / .35))
    t2 = ease((u - .5) / .35); lab = EMAIL; w = tw(lab, 12.5, True) + 52
    s += G(TX(344, 192, "Thank you! We'll send an email to", 12.5, 400, '#2f3a4a') + R(344, 202, w, 28, 14, '#fff', '#9bdcb5', 1.5) + P('M358,211 L358,221 L372,221 L372,211 Z M358,211 L365,217 L372,211', 'none', GREEN, 1.8) + TX(380, 220, lab, 12.5, 700, IND) + TX(344, 252, 'as soon as Hoodie with Zipper is back in stock.', 12.5, 400, '#2f3a4a'), f'translate(0,{10 * (1 - t2):.1f})', t2)
    return s

def page(t, live=True):
    s = R(32, 52, 736, 446, 40, BAND) + R(32, 32, 736, 446, 40, '#fff')
    s += R(60, 104, 224, 224, 20, '#eaeff3') + hoodie(t)
    if t >= SUCCESS:
        u = t - SUCCESS; k = max(pop((u - .3) / .5), .01); wig = 14 * math.sin(u * 24) * math.exp(-(u - .3) * 4) if u > .3 else 0
        s += popg(C(256, 130, 22, IND, '#fff', 3) + G(bell('#fff', .9), f'translate(256,130) rotate({wig:.1f} 0 -12)'), 256, 130, k)
        for ang, rr_, z in ((-50, 36, 5), (10, 38, 4), (-110, 36, 4)):
            if u > .4: s += C(256 + rr_ * math.cos(math.radians(ang)) * ease((u - .4) / .5), 130 + rr_ * math.sin(math.radians(ang)) * ease((u - .4) / .5), z * (1 - clamp((u - .6) / .6)), '#fbbf24', op=1 - clamp((u - .6) / .6))
    s += TX(60, 366, 'Hoodie with Zipper', 24, 700, INK) + TX(60, 396, '$45.00', 21, 700, IND) + TX(60, 418, 'This is a simple product.', 12, 400, '#4a4b60') + TX(60, 438, 'Out of stock', 12, 400, '#b91c1c')
    s += success_box(t) if t >= SUCCESS else notify_form(t)
    s += P('M328,339 C319,332 318,324 324,322 C327,321 328,324 328,324 C328,324 329,321 332,322 C338,324 337,332 328,339 Z', 'none', INK, 2) + TX(348, 336, 'Add to wishlist', 14, 400, IND)
    s += R(320, 353, 424, 2, 1, LINE) + TX(320, 378, 'SKU: woo-hoodie-with-zipper Category: <tspan fill="' + IND + '">Hoodies</tspan>', 11, 400, '#4a4b60')
    if live and .2 < t < 4.6:
        x, y = cursor_pos(t); fd = ease((t - .2) / .3) * (1 - ease((t - 3.95) / .5)); kk = .86 if any(0 <= t - a[0] < .12 for a in ACTIONS) else 1
        for tc, pos in ACTIONS:
            if 0 <= t - tc < .5:
                r = (t - tc) / .5; s += C(pos[0], pos[1], 6 + 32 * ease(r), 'none', IND, 3, 1 - r) + C(pos[0], pos[1], 4 + 14 * ease(r), IND, op=.18 * (1 - r))
        s += G(POLY(CUR_PTS, '#000'), f'translate({x + 1:.1f},{y + 2:.1f}) scale({kk}) translate(-2,-2)', .22 * fd) + G(POLY(CUR_PTS, INK, '#fff', 1.8), f'translate({x:.1f},{y:.1f}) scale({kk}) translate(-2,-2)', fd)
    return s

def scene(t):
    sv = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{BG}"/>'
    if t < FADE_OUT: sv += page(t)
    elif t < RESET: sv += G(page(t), '', 1 - ease((t - FADE_OUT) / (RESET - FADE_OUT)))
    elif t < RESET + .25: sv += G(page(0.0), '', ease((t - RESET) / .25))
    else: sv += page(0.0)
    return sv + '</svg>'

def main():
    os.makedirs(OUT, exist_ok=True); n = int(T * FPS)
    with tempfile.TemporaryDirectory() as td:
        for i in range(n):
            cairosvg.svg2png(bytestring=scene(i / FPS).encode(), write_to=f'{td}/f{i:04d}.png')
            if i == int(5.4 * FPS): os.system(f'ffmpeg -y -loglevel error -i {td}/f{i:04d}.png -q:v 2 {OUT}/product-stock-notifier.poster.jpg')
        run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True); pal = f'{td}/p.png'
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-vf', 'palettegen=max_colors=96:stats_mode=diff', pal)
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-i', pal, '-lavfi', 'paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle', '-loop', '0', f'{OUT}/product-stock-notifier.gif')
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-c:v', 'libvpx-vp9', '-crf', '32', '-b:v', '0', '-pix_fmt', 'yuv420p', '-an', f'{OUT}/product-stock-notifier.webm')
    for fn in ('product-stock-notifier.gif', 'product-stock-notifier.webm', 'product-stock-notifier.poster.jpg'): print(fn, os.path.getsize(f'{OUT}/{fn}') // 1024, 'KB')

if __name__ == '__main__':
    main()
