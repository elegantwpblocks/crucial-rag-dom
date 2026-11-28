"""Call Request - animated vector illustration (800x510).
Flow: choose country -> type email -> type phone -> toggle Call / SMS / WhatsApp -> Send -> success message. Loops (13 s).
Usage: python3 make-call-scene.py <out_dir>"""
import math, os, subprocess, sys, tempfile
import cairosvg
from PIL import ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out-call'
W, H, FPS, T = 800, 510, 16, 13.0
BG, BAND = '#ecedfa', '#dadbf6'
IND, NAVY, INK, GREY, LINE = '#4a4adb', '#0b1a4f', '#171832', '#6b7280', '#dfe1f2'
PH, GREEN = '#8a8fa8', '#16a34a'
EMAIL, PHONE, COUNTRY = 'john@example.com', '+1 555 010 2030', 'United States'
OPTS = ['United States', 'United Kingdom', 'Canada', 'Bangladesh']
CLK = dict(sel=1.0, us=2.0, email=2.8, phone=4.9, sms=6.9, wa=7.6, call=8.3, send=9.2)
T_EMAIL, T_PHONE, CPS = 3.0, 5.1, 12
PROC, SUCCESS, FADE_OUT, RESET = 9.3, 9.9, 12.0, 12.3
ACTIONS = [(CLK['sel'], (560, 150)), (CLK['us'], (430, 195)), (CLK['email'], (540, 216)), (CLK['phone'], (540, 282)), (CLK['sms'], (470, 329)), (CLK['wa'], (572, 329)), (CLK['call'], (390, 329)), (CLK['send'], (532, 380))]
_FONT = '/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf'

def tw(s, size): return ImageFont.truetype(_FONT, int(size * 20)).getlength(s) / 20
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
    s = s.replace('&', '&amp;')
    return f'<text x="{x:.2f}" y="{y:.2f}" font-family="Poppins" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def G(c, tr='', op=1): return f'<g transform="{tr}" opacity="{op:.3f}">{c}</g>'
def popg(c, cx, cy, s, op=1): return G(c, f'translate({cx:.2f},{cy:.2f}) scale({s:.3f}) translate({-cx:.2f},{-cy:.2f})', op)
def star(cx, cy, r, fill):
    pts = []
    for i in range(10):
        a = i * math.pi / 5 - math.pi / 2; rad = r if i % 2 == 0 else r * .45; pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    return POLY(pts, fill, fill, 1.2)

def channel(t):
    ch = 0
    for k, i in (('sms', 1), ('wa', 2), ('call', 0)):
        if t >= CLK[k]: ch = i
    last = max([CLK[k] for k in ('sms', 'wa', 'call') if t >= CLK[k]] or [-10]); return ch, t - last

def cursor_pos(t):
    start = (640, 470)
    for k, (tc, pos) in enumerate(ACTIONS):
        t0 = (ACTIONS[k - 1][0] + .12) if k else .3; src = ACTIONS[k - 1][1] if k else start
        if t <= tc - .04:
            kk = ease((t - t0) / max(.05, tc - .04 - t0)); d = math.hypot(pos[0] - src[0], pos[1] - src[1])
            return (lerp(src[0], pos[0], kk), lerp(src[1], pos[1], kk) - (math.sin(kk * math.pi) * 12 if d > 10 else 0))
    kk = ease((t - CLK['send'] - .3) / .7); return (lerp(532, 620, kk), lerp(380, 440, kk))
CUR_PTS = [(2, 2), (2, 24), (8, 18), (12, 28), (17, 26), (13, 17), (21, 17)]

def tshirt(t):
    body = [(-22, -62), (0, -38), (22, -62), (58, -48), (86, -6), (62, 10), (50, -8), (50, 70), (-50, 70), (-50, -8), (-62, 10), (-86, -6), (-58, -48)]
    s = POLY(body, '#d3d3d8', '#d3d3d8', 5) + POLY([(-22, -62), (0, -38), (22, -62), (14, -66), (0, -54), (-14, -66)], '#a9a9b3', '#a9a9b3', 3)
    s += POLY([(50, -8), (62, 10), (86, -6), (79, -20)], '#b9b9c2') + POLY([(-50, -8), (-62, 10), (-86, -6), (-79, -20)], '#b9b9c2') + R(-50, 62, 100, 8, 2, '#b9b9c2')
    s += P('M-26,-6 L-20,38', 'none', '#eeeef2', 3) + P('M28,6 L30,44', 'none', '#e6e6ec', 2.5)
    bob = 3 * math.sin(2 * math.pi * 2 * t / T)
    return G(s, f'translate(172,{208 + bob:.2f}) scale(.95)')

def chan_icon(ch, t, u):
    wig = 10 * math.sin(u * 30) * math.exp(-u * 5) if u < 1.2 else 0
    if ch == 0:
        col = IND; ic = R(-6, -10, 12, 20, 3, 'none', col, 2) + R(-2, 6, 4, 1.6, .8, col) + P('M10,-6 C13,-3 13,3 10,6', 'none', col, 2) + P('M14,-9 C19,-4 19,4 14,9', 'none', col, 2)
    elif ch == 1:
        col = '#f59e0b'; ic = R(-11, -9, 22, 15, 5, 'none', col, 2) + P('M-5,6 L-6,12 L1,6', col, col, 2) + C(-5, -2, 1.5, col) + C(0, -2, 1.5, col) + C(5, -2, 1.5, col)
    else:
        col = '#25d366'; ic = C(0, 0, 10.5, 'none', col, 2) + P('M-8,9 L-10,13 L-5,11', col, col, 2) + P('M-3,-4 C-3,2 2,5 5,4 L5,2 L2,1 L0,2 C-1,1 -2,0 -2,-2 L-1,-4 L-3,-6 Z', col, col, 1)
    pk = 1 + .15 * math.sin(math.pi * clamp(u / .35)) if u < .35 else 1
    return popg(C(262, 122, 22, '#fff', col, 2.5) + G(ic, f'translate(262,122) rotate({wig:.1f})'), 262, 122, pk)

def input_box(x, y, w, h, text, placeholder, focus, t, n):
    s = ''
    if focus: s += R(x - 3, y - 3, w + 6, h + 6, 17, 'none', IND, 5, .18)
    s += R(x, y, w, h, 14, '#fff', IND if focus else LINE, 2)
    shown = text[:n]
    if shown: s += TX(x + 12, y + 23, shown, 13.5, 400, INK)
    elif placeholder: s += TX(x + 12, y + 23, placeholder, 13.5, 400, PH)
    if focus and int(t * 3) % 2 == 0:
        cx = x + 12 + (tw(shown, 13.5) if shown else 0) + 1.5; s += R(cx, y + 8, 1.6, 20, .8, IND)
    return s

def form(t):
    s = ''
    open_t = CLK['sel']; close_t = CLK['us'] + .1; opened = open_t <= t < close_t
    sel_done = t >= CLK['us'] + .05
    s += TX(344, 118, 'Request a Call', 17, 700, INK)
    foc_sel = opened
    if foc_sel: s += R(341, 129, 382, 42, 17, 'none', IND, 5, .18)
    s += R(344, 132, 376, 36, 14, '#fff', IND if foc_sel else LINE, 2) + TX(356, 155, COUNTRY if sel_done else 'Select Country', 13.5, 400, INK if sel_done else '#4a4b60')
    rot = 180 * ease((t - open_t) / .2) if t < close_t else 180 * (1 - ease((t - close_t) / .2))
    s += G(P('M-6,-3 L0,3 L6,-3', 'none', '#4a4b60', 2), f'translate(702,150) rotate({rot:.1f})')
    s += TX(344, 192, 'Your Email', 12.5, 400, INK) + TX(344 + tw('Your Email', 12.5) + 4, 192, '*', 12.5, 400, '#e03131')
    ne = int(min(len(EMAIL), (t - T_EMAIL) * CPS)) if t >= T_EMAIL else 0
    s += input_box(344, 198, 376, 36, EMAIL, 'Email', CLK['email'] <= t < CLK['phone'], t, ne)
    s += TX(344, 258, 'Your Phone Number', 12.5, 400, INK) + TX(344 + tw('Your Phone Number', 12.5) + 4, 258, '*', 12.5, 400, '#e03131')
    npn = int(min(len(PHONE), (t - T_PHONE) * CPS)) if t >= T_PHONE else 0
    s += input_box(344, 264, 376, 36, PHONE, 'Phone Number', CLK['phone'] <= t < CLK['sms'], t, npn)
    ch, u = channel(t); xs = [(352, 364, 53, 'Call'), (432, 444, 53, 'SMS'), (512, 524, 92, 'Whatsapp')]
    for i, (rx, px, pw, lab) in enumerate(xs):
        sel = ch == i; k = 1 + .18 * math.sin(math.pi * clamp(u / .35)) if sel and u < .35 else 1
        s += popg(C(rx, 328, 8.5, 'none', IND if sel else '#8d92ad', 2) + (C(rx, 328, 4.6, IND) if sel else ''), rx, 328, k)
        s += popg(R(px, 311, pw, 34, 17, '#eef0ff' if sel else '#fff', IND if sel else LINE, 2) + TX(px + pw / 2, 333, lab, 13.5, 400, IND if sel else INK, 'middle'), px + pw / 2, 328, k)
    # send button
    press = .97 if 0 <= t - CLK['send'] < .12 else 1
    if t < PROC: lab = TX(532, 385, 'Send', 15, 700, '#fff', 'middle')
    else: lab = G(P('M-8,0 A8,8 0 1 1 0,-8', 'none', '#fff', 2.8), f'translate(532,380) rotate({(t - PROC) * 540:.0f})')
    s += popg(R(344, 360, 376, 40, 20, NAVY) + lab, 532, 380, press)
    # dropdown list
    if opened:
        k = ease((t - open_t) / .2); hov = t > CLK['us'] - .5
        items = R(344, 174, 376, 138, 14, '#fff', LINE, 2)
        if hov: items += R(350, 179, 364, 30, 10, '#eef0ff')
        for i, o in enumerate(OPTS): items += TX(362, 199 + 32 * i, o, 13, 400, IND if (i == 0 and hov) else INK)
        s += G(items, f'translate(0,{-10 * (1 - k):.2f})', k)
    return s

def success(t):
    u = t - SUCCESS; s = ''
    k = pop(u / .6)
    s += popg(C(532, 202, 36 + 14 * ease(u / 1.2), 'none', GREEN, 3, .35 * (1 - ease(u / 1.2))), 532, 202, 1)
    s += popg(C(532, 202, 34, GREEN), 532, 202, max(k, .01))
    tk = ease((u - .3) / .35)
    if tk > 0:
        pts = [(517, 203), (527, 213), (548, 191)]
        seg1 = clamp(tk * 2); seg2 = clamp(tk * 2 - 1); d = f'M517,203 L{lerp(517, 527, seg1):.1f},{lerp(203, 213, seg1):.1f}'
        if seg2 > 0: d += f' L{lerp(527, 548, seg2):.1f},{lerp(213, 191, seg2):.1f}'
        s += P(d, 'none', '#fff', 5)
    for i in range(10):                                           # confetti
        if 0 < u < 1.3:
            ang = i / 10 * 2 * math.pi + .3; v = 90 + (i % 3) * 30; r = u; x = 532 + v * math.cos(ang) * r; y = 202 + v * math.sin(ang) * r + 40 * r * r
            s += G(R(-4, -2, 8, 4, 1, ['#4a4adb', '#f47b63', '#5ec7a4', '#fbbf24', '#8b5cf6'][i % 5]), f'translate({x:.1f},{y:.1f}) rotate({r * 300 + i * 30:.0f})', 1 - ease((u - .6) / .7))
    ta = ease((u - .45) / .35)
    s += G(TX(532, 276, 'Request Sent Successfully!', 19, 700, INK, 'middle') + TX(532, 300, 'Thank you! Our team will call you shortly.', 13, 400, GREY, 'middle'), f'translate(0,{12 * (1 - ta):.1f})', ta)
    tb = ease((u - .75) / .35); lab = f'{EMAIL}  ·  {PHONE}'; w = tw(lab, 11) + 28
    s += G(R(532 - w / 2, 322, w, 26, 13, '#eef0ff') + TX(532, 339.5, lab, 11, 400, IND, 'middle'), f'translate(0,{10 * (1 - tb):.1f})', tb)
    return s

def page(t, live=True):
    s = R(32, 52, 736, 446, 40, BAND) + R(32, 32, 736, 446, 40, '#fff')
    s += R(60, 96, 224, 224, 20, '#e9eef3') + tshirt(t)
    ch, u = channel(t); s += chan_icon(ch, t, u)
    s += TX(60, 356, 'T-Shirt', 27, 700, INK)
    for i in range(5): s += star(66 + 17 * i, 378, 8.5, '#f5b81c' if i < 2 else '#d4d6e6')
    s += TX(157, 383, '(1 customer review)', 12.5, 400, IND) + TX(60, 409, '$18.00', 24, 700, IND) + TX(60, 432, 'This is a simple product.', 13, 400, '#4a4b60')
    s += R(320, 83, 425, 342, 24, '#f6f7fc', LINE, 2)
    s += success(t) if t >= SUCCESS else form(t)
    if live and .2 < t < 10.6:
        x, y = cursor_pos(t); fd = ease((t - .2) / .3) * (1 - ease((t - 10.0) / .5)); kk = .86 if any(0 <= t - a[0] < .12 for a in ACTIONS) else 1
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
            if i == int(10.9 * FPS): os.system(f'ffmpeg -y -loglevel error -i {td}/f{i:04d}.png -q:v 2 {OUT}/call-request.poster.jpg')
        run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True); pal = f'{td}/p.png'
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-vf', 'palettegen=max_colors=96:stats_mode=diff', pal)
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-i', pal, '-lavfi', 'paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle', '-loop', '0', f'{OUT}/call-request.gif')
        run('-framerate', str(FPS), '-i', f'{td}/f%04d.png', '-c:v', 'libvpx-vp9', '-crf', '32', '-b:v', '0', '-pix_fmt', 'yuv420p', '-an', f'{OUT}/call-request.webm')
    for fn in ('call-request.gif', 'call-request.webm', 'call-request.poster.jpg'): print(fn, os.path.getsize(f'{OUT}/{fn}') // 1024, 'KB')

if __name__ == '__main__':
    main()
