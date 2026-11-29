"""Price Drop Notifier - animated vector illustration (800x510).
Flow: email -> expected price (below current) -> pick 'wait until' date -> Subscribe -> loading -> success. Loops (12.6 s).
Usage: python3 make-pricedrop-scene.py <out_dir>"""
import math, os, subprocess, sys, tempfile
import cairosvg
from PIL import ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out-pd'
W, H, FPS, T = 800, 510, 16, 12.6
BG, BAND = '#ecedfa', '#dadbf6'
IND, NAVY, INK, GREY, LINE = '#4a4adb', '#0b1a4f', '#171832', '#6b7280', '#dfe1f2'
PHC, GREEN = '#8a8fa8', '#16a34a'
EMAIL, PRICE, DATE = 'john@example.com', '$ 12.00', '12/31/2026'
CK = dict(email=1.0, price=3.0, date=4.6, day=6.2, sub=7.2)
T_EMAIL, T_PRICE, CPS = 1.2, 3.2, 12
POP_OPEN, POP_CLOSE = 4.6, 6.3
LOAD, SUCCESS, FADE_OUT, RESET = 7.3, 8.8, 11.6, 11.9
DAY_POS = (629, 298)
ACTIONS = [(CK['email'], (520, 154)), (CK['price'], (520, 272)), (CK['date'], (520, 336)), (CK['day'], DAY_POS), (CK['sub'], (532, 392))]
_F, _FB = '/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf', '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'

def tw(s, size, bold=False): return ImageFont.truetype(_FB if bold else _F, int(size * 20)).getlength(s) / 20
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
def lerpc(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def hexc(c): return '#%02x%02x%02x' % tuple(c)

def tag_icon(col=IND, bg='#fff'):
    return G(P('M-8,-6 L4,-6 L10,0 L4,6 L-8,6 Z', col, col, 3) + C(-3.5, 0, 1.8, bg), 'rotate(-45)')

def shirt(col, sc=1.0):
    body = [(-22, -62), (0, -38), (22, -62), (58, -48), (86, -6), (62, 10), (50, -8), (50, 70), (-50, 70), (-50, -8), (-62, 10), (-86, -6), (-58, -48)]
    c, dk = hexc(col), hexc(tuple(int(v * .8) for v in col))
    s = POLY(body, c, c, 5) + POLY([(-22, -62), (0, -38), (22, -62), (14, -66), (0, -54), (-14, -66)], dk, dk, 3)
    s += POLY([(50, -8), (62, 10), (86, -6), (79, -20)], dk) + POLY([(-50, -8), (-62, 10), (-86, -6), (-79, -20)], dk) + R(-50, 62, 100, 8, 2, dk)
    s += P('M-24,-8 L-20,40', 'none', hexc(lerpc(col, (255, 255, 255), .3)), 3) + P('M29,6 L30,44', 'none', hexc(lerpc(col, (255, 255, 255), .2)), 2.5)
    return G(s, f'scale({sc})')

def cursor_pos(t):
    start = (650, 450)
    for k, (tc, pos) in enumerate(ACTIONS):
        t0 = (ACTIONS[k - 1][0] + .12) if k else .3; src = ACTIONS[k - 1][1] if k else start
        if t <= tc - .04:
            kk = ease((t - t0) / max(.05, tc - .04 - t0)); d = math.hypot(pos[0] - src[0], pos[1] - src[1])
            return (lerp(src[0], pos[0], kk), lerp(src[1], pos[1], kk) - (math.sin(kk * math.pi) * 12 if d > 10 else 0))
    kk = ease((t - CK['sub'] - .3) / .7); return (lerp(532, 630, kk), lerp(392, 460, kk))
CUR_PTS = [(2, 2), (2, 24), (8, 18), (12, 28), (17, 26), (13, 17), (21, 17)]

def input_box(x, y, w, h, text, ph, focus, t, n, dim=1):
    s = ''
    if focus: s += R(x - 3, y - 3, w + 6, h + 6, 15, 'none', IND, 5, .18)
    s += R(x, y, w, h, 12, '#fff', IND if focus else LINE, 2, dim)
    shown = text[:n]
    if shown: s += G(TX(x + 12, y + 21, shown, 13.5, 400, INK), '', dim)
    elif ph: s += TX(x + 12, y + 21, ph, 13.5, 400, PHC)
    if focus and int(t * 3) % 2 == 0: s += R(x + 12 + (tw(shown, 13.5) if shown else 0) + 1.5, y + 7, 1.6, 18, .8, IND)
    return s

def calendar(t):
    k = ease((t - POP_OPEN - .1) / .2) if t < POP_CLOSE else 1 - ease((t - POP_CLOSE) / .15)
    if k <= 0: return ''
    s = R(470, 160, 250, 156, 14, '#fff', LINE, 2) + TX(595, 180, 'December 2026', 12, 700, INK, 'middle') + P('M488,175 L483,180 L488,185', 'none', GREY, 2) + P('M702,175 L707,180 L702,185', 'none', GREY, 2)
    for i, d in enumerate('SMTWTFS'): s += TX(493 + 34 * i, 199, d, 9.5, 700, '#9aa0b4', 'middle')
    hover = CK['day'] - .6 < t < CK['day']; chosen = t >= CK['day']
    for d in range(1, 32):
        idx = d + 1; r_, c_ = idx // 7, idx % 7; cx, cy = 493 + 34 * c_, 214 + 20 * r_
        if d == 31 and (hover or chosen):
            s += C(cx, cy - 3.5, 10.5, IND if chosen else '#dfe3ff')
        s += TX(cx, cy, str(d), 10.5, 400 if not (d == 31 and chosen) else 700, '#fff' if (d == 31 and chosen) else INK, 'middle')
    return G(s, f'translate(720,316) scale({.92 + .08 * k:.3f}) translate(-720,-316)', k)

def form(t):
    dim = .6 if t >= LOAD else 1
    s = R(320, 68, 425, 373, 24, '#f6f7fc', LINE, 2) + G(tag_icon(), 'translate(352,99)') + TX(368, 105, 'Notify me when price drops', 16, 700, INK)
    s += TX(344, 129, 'Email Address *', 12.5, 400, INK)
    ne = int(min(len(EMAIL), (t - T_EMAIL) * CPS)) if t >= T_EMAIL else 0
    s += input_box(344, 138, 376, 32, EMAIL, 'example@divimise.com', CK['email'] <= t < CK['price'], t, ne, dim)
    s += TX(344, 205, 'Current Price', 12.5, 400, INK) + TX(344, 223, '$15.00', 12, 400, GREY) + TX(344, 251, 'Expected Price (Optional)', 12.5, 400, INK)
    npn = int(min(len(PRICE), (t - T_PRICE) * CPS)) if t >= T_PRICE else 0
    s += input_box(344, 256, 376, 32, PRICE, 'e.g. $ 10.00', CK['price'] <= t < CK['date'], t, npn, dim)
    done = T_PRICE + len(PRICE) / CPS + .15
    if t >= done:
        cp = max(pop((t - done) / .5), .01); s += popg(R(560, 236, 160, 20, 10, '#dcfce7') + P('M572,241 L572,251 M568,247 L572,251 L576,247', 'none', GREEN, 1.8) + TX(584, 250, '$3.00 below current', 10.5, 700, '#15803d'), 640, 246, cp)
    s += TX(344, 315, 'I will wait until (Optional)', 12.5, 400, INK)
    foc = POP_OPEN <= t < POP_CLOSE; chosen = t >= CK['day'] + .05
    s += input_box(344, 320, 376, 32, DATE, 'mm/dd/yyyy', foc, t, len(DATE) if chosen else 0, dim) + R(703, 328, 16, 15, 3.5, 'none', '#4a4b60', 1.8) + R(703, 328, 16, 5, 3, '#4a4b60')
    if chosen and t < CK['day'] + .5: s += popg(R(345, 321, 374, 30, 10, IND, op=.12 * (1 - (t - CK['day'] - .05) / .45)), 532, 336, 1)
    press = .97 if 0 <= t - CK['sub'] < .12 else 1
    if t < LOAD: lab = TX(532, 397, 'Subscribe', 15, 700, '#fff', 'middle')
    else: lab = G(P('M-9,0 A9,9 0 1 1 0,-9', 'none', '#fff', 3), f'translate(486,392) rotate({(t - LOAD) * 600:.0f})') + TX(504, 397, 'Subscribing…', 14, 700, '#fff')
    s += popg(R(344, 372, 376, 40, 20, '#5b5be0' if t >= LOAD else IND) + lab, 532, 392, press)
    s += calendar(t)
    return s

def success(t):
    u = t - SUCCESS; s = R(320, 68, 425, 373, 24, '#f2fbf5', '#a7e0bc', 2)
    s += popg(C(532, 142, 36 + 14 * ease(u / 1.2), 'none', GREEN, 3, .35 * (1 - ease(u / 1.2))), 532, 142, 1) + popg(C(532, 142, 34, GREEN), 532, 142, max(pop(u / .6), .01))
    tk = ease((u - .3) / .35)
    if tk > 0:
        a, b = clamp(tk * 2), clamp(tk * 2 - 1); d = f'M517,143 L{lerp(517, 527, a):.1f},{lerp(143, 153, a):.1f}'
        if b > 0: d += f' L{lerp(527, 548, b):.1f},{lerp(153, 131, b):.1f}'
        s += P(d, 'none', '#fff', 5)
    for i in range(10):
        if 0 < u < 1.3:
            ang = i / 10 * 2 * math.pi + .3; v = 90 + (i % 3) * 30; r = u; x = 532 + v * math.cos(ang) * r; y = 142 + v * math.sin(ang) * r + 40 * r * r
            s += G(R(-4, -2, 8, 4, 1, ['#4a4adb', '#f47b63', '#5ec7a4', '#fbbf24', '#8b5cf6'][i % 5]), f'translate({x:.1f},{y:.1f}) rotate({r * 300 + i * 30:.0f})', 1 - ease((u - .6) / .7))
    ta = ease((u - .4) / .35)
    s += G(TX(532, 216, "You're subscribed!", 20, 700, INK, 'middle') + TX(532, 240, "We'll email you as soon as the price", 12.5, 400, GREY, 'middle') + TX(532, 258, 'drops to your target.', 12.5, 400, GREY, 'middle'), f'translate(0,{12 * (1 - ta):.1f})', ta)
    tb = ease((u - .7) / .35); w = tw(EMAIL, 12, True) + 52
    s += G(R(532 - w / 2, 278, w, 28, 14, '#fff', '#a7e0bc', 1.5) + P(f'M{532 - w / 2 + 14:.1f},287 L{532 - w / 2 + 14:.1f},297 L{532 - w / 2 + 28:.1f},297 L{532 - w / 2 + 28:.1f},287 Z M{532 - w / 2 + 14:.1f},287 L{532 - w / 2 + 21:.1f},293 L{532 - w / 2 + 28:.1f},287', 'none', GREEN, 1.8) + TX(532 - w / 2 + 36, 296.5, EMAIL, 12, 700, IND), f'translate(0,{10 * (1 - tb):.1f})', tb)
    tc_ = ease((u - 1.0) / .35); l1, l2 = 'Target: $12.00', 'Until 12/31/2026'; w1, w2 = tw(l1, 11.5, True) + 28, tw(l2, 11.5, True) + 28; x0 = 532 - (w1 + w2 + 10) / 2
    s += G(R(x0, 318, w1, 26, 13, '#dcfce7') + TX(x0 + w1 / 2, 335.5, l1, 11.5, 700, '#15803d', 'middle') + R(x0 + w1 + 10, 318, w2, 26, 13, '#eef0ff') + TX(x0 + w1 + 10 + w2 / 2, 335.5, l2, 11.5, 700, IND, 'middle'), f'translate(0,{10 * (1 - tc_):.1f})', tc_)
    return s

def page(t, live=True):
    tt = t / T; bob = 3 * math.sin(2 * math.pi * 2 * tt)
    s = R(32, 52, 736, 446, 40, BAND) + R(32, 32, 736, 446, 40, '#fff') + R(60, 96, 224, 224, 20, '#e9eef3')
    s += E(172, 292, 56, 6, '#7a86b8', .25) + G(shirt((244, 128, 104)), f'translate(172,{204 + bob:.2f}) scale(.98)')
    ob = -3 * math.sin(2 * math.pi * 2 * tt)
    s += G(R(206, 224, 110, 110, 24, '#ecedfa') + R(198, 214, 110, 110, 24, '#fff') + R(212, 228, 82, 82, 10, '#edf4f6') + E(253, 292, 26, 3.5, '#9fb0b0', .3) + G(shirt((172, 226, 208), .38), 'translate(253,268)'), f'translate(0,{ob:.2f})')
    if t >= SUCCESS:
        u = t - SUCCESS; k = max(pop((u - .3) / .5), .01); wig = 14 * math.sin(u * 24) * math.exp(-(u - .3) * 4) if u > .3 else 0
        s += popg(C(262, 124, 22, IND, '#fff', 3) + G(tag_icon('#fff', IND), f'translate(262,124) rotate({wig:.1f}) scale(1.25)'), 262, 124, k)
    s += TX(60, 360, 'V-Neck T-Shirt', 26, 700, INK) + TX(60, 391, '$15.00', 22, 700, IND) + TX(60, 415, 'This is a variable product.', 13, 400, '#4a4b60')
    s += success(t) if t >= SUCCESS else form(t)
    if live and .2 < t < 8.7:
        x, y = cursor_pos(t); fd = ease((t - .2) / .3) * (1 - ease((t - 8.1) / .5)); kk = .86 if any(0 <= t - a[0] < .12 for a in ACTIONS) else 1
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
            if i == int(10.2 * FPS): os.system(f'ffmpeg -y -loglevel error -i {td}/f{i:04d}.png -q:v 2 {OUT}/price-drop-notifier.poster.jpg')
        run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True); pal = f'{td}/p.png'
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-vf', 'palettegen=max_colors=96:stats_mode=diff', pal)
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-i', pal, '-lavfi', 'paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle', '-loop', '0', f'{OUT}/price-drop-notifier.gif')
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-c:v', 'libvpx-vp9', '-crf', '32', '-b:v', '0', '-pix_fmt', 'yuv420p', '-an', f'{OUT}/price-drop-notifier.webm')
    for fn in ('price-drop-notifier.gif', 'price-drop-notifier.webm', 'price-drop-notifier.poster.jpg'): print(fn, os.path.getsize(f'{OUT}/{fn}') // 1024, 'KB')

if __name__ == '__main__':
    main()
