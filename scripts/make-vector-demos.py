"""Motion-vector demos (original artwork, fixed camera - no zoom):
  buy-now         : product page -> cursor clicks Buy Now -> slide to the direct checkout page
  sticky-product  : scroll a product page -> sticky bar slides up -> cursor clicks Add to cart -> button becomes View cart
Usage: python3 scripts/make-vector-demos.py [buy-now|sticky-product ...]   (needs cairosvg, Pillow, ffmpeg)
Output: public/gifs/<slug>.gif / .webm / .poster.jpg"""
import math, os, subprocess, sys, tempfile
import cairosvg
from PIL import ImageFont
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'public', 'gifs')
W, H, FPS = 960, 612, 20
BRAND, INK, GREY, LINE, TINT, NAVY, GREEN = '#2130b7', '#0e1330', '#5b6280', '#e4e7f5', '#eef1ff', '#0b1038', '#0b7a3b'
FD = '/usr/share/fonts/opentype/inter/'
F = lambda n, s: ImageFont.truetype(FD + n, s)
f13 = F('Inter-SemiBold.otf', 14); f16 = F('Inter-Regular.otf', 15)
clamp = lambda x: min(1, max(0, x)); ease = lambda x: (lambda c: c * c * (3 - 2 * c))(clamp(x))
lerp = lambda a, b, k: a + (b - a) * k
def pop(u):
    if u <= 0: return 0
    if u >= .5: return 1
    x = u / .5; c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

def T(x, y, s, a='start', w=400, fill=INK, sz=15, op=1, ls=0):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Inter" font-weight="{w}" font-size="{sz}" fill="{fill}" opacity="{op:.2f}" letter-spacing="{ls}">{s}</text>'
def R(x, y, w, h, r, fill='none', stroke=None, sw=1.5, op=1):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}"{st} opacity="{op:.2f}"/>'
def hoodie(cx, cy, s, col='#f47b63', dk='#d9604a'):
    return (f'<g transform="translate({cx - 100 * s:.1f} {cy - 100 * s:.1f}) scale({s})"><ellipse cx="100" cy="190" rx="70" ry="8" fill="{INK}" opacity=".08"/>'
            f'<path d="M62 62 L38 74 L18 152 L44 160 L56 112 L56 186 L144 186 L144 112 L156 160 L182 152 L162 74 L138 62Z" fill="{col}"/>'
            f'<path d="M62 62 Q100 14 138 62 Q100 84 62 62Z" fill="{dk}"/><path d="M78 62 Q100 36 122 62 Q100 76 78 62Z" fill="{INK}" opacity=".35"/>'
            f'<path d="M76 138 H124 L130 168 H70Z" fill="{dk}" opacity=".55"/><path d="M92 74 V104 M108 74 V104" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
            f'<circle cx="92" cy="106" r="3.5" fill="#fff"/><circle cx="108" cy="106" r="3.5" fill="#fff"/><path d="M56 150 H144" stroke="{dk}" stroke-width="5" opacity=".7"/></g>')
def cart(x, y, s, col='#fff'):
    return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M-12 -9 h4 l3 13 h15 l3 -10 h-20"/><circle cx="-3" cy="9" r="2" fill="{col}"/><circle cx="10" cy="9" r="2" fill="{col}"/></g>'
def star5(x, y, fill):
    return f'<path transform="translate({x} {y})" d="M0 -7 L2 -2.2 L7 -2.2 L3 1 L4.5 6 L0 3.2 L-4.5 6 L-3 1 L-7 -2.2 L-2 -2.2Z" fill="{fill}"/>'
def spinner(cx, cy, t, col='#fff'):
    return f'<g transform="translate({cx} {cy}) rotate({t * 520 % 360:.0f})"><circle r="9" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="26 40" stroke-linecap="round"/></g>'
def cursor(x, y, press=False, op=1):
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({.88 if press else 1})" opacity="{op:.2f}"><path d="M0 0 L0 22 L5.5 16.5 L9.5 26 L14 24 L10 15 L17.5 15Z" fill="{INK}" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></g>'
def ripple(x, y, u):
    return f'<circle cx="{x}" cy="{y}" r="{12 + 62 * ease(u):.1f}" fill="none" stroke="{BRAND}" stroke-width="3" opacity="{(1 - u) * .7:.2f}"/>' if 0 < u < 1 else ''
def nav(right_cart=True):
    s = [f'<circle cx="72" cy="105" r="10" fill="{BRAND}"/>', R(90, 100, 74, 10, 5, INK)]
    s += [R(x, 101, w, 8, 4, '#cbd0e6') for x, w in [(330, 52), (402, 52), (474, 40), (534, 46)]]
    if right_cart: s += [R(840, 92, 50, 26, 13, TINT), cart(865, 105, .9, BRAND)]
    return ''.join(s) + f'<line x1="40" y1="134" x2="920" y2="134" stroke="#eef0fa"/>'
def product_block(extra=''):
    """Left image card + right info column. Buy/Add buttons are drawn by the caller (they animate)."""
    s = [R(72, 156, 368, 320, 22, TINT), hoodie(256, 318, 1.55)]
    s += [R(480, 160, 120, 8, 4, '#cbd0e6'), T(480, 208, 'Everyday Hoodie', w=800, sz=31, ls=-.8)]
    s += [star5(486 + i * 17, 232, '#f5a524' if i < 4 else '#d8dcec') for i in range(5)] + [T(580, 237, '(128 reviews)', fill=GREY, sz=13)]
    s += [T(480, 282, '$45.00', w=800, sz=29, fill=BRAND), T(480, 312, 'Heavyweight cotton fleece, relaxed fit.', fill=GREY, sz=14)]
    s += [f'<circle cx="{492 + i * 30}" cy="344" r="11" fill="{c}"/>' for i, c in enumerate(['#f47b63', '#2130b7', '#5ec7a4'])] + [f'<circle cx="492" cy="344" r="15" fill="none" stroke="{BRAND}" stroke-width="2"/>']
    s += [R(480, 380, 48, 48, 12, '#f3f4fb'), T(504, 410, '1', 'middle', 600, GREY, 16)]
    s += [T(480, 468, 'Free shipping over $50  ·  30-day returns', fill=GREY, sz=13)]
    return ''.join(s) + extra

def stage(inner, urls, op=1.0):
    """Browser window; `urls` = [(text, opacity)]; inner is clipped to the viewport."""
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8ecff"/><stop offset="1" stop-color="#f7f8ff"/></linearGradient><clipPath id="view"><rect x="41" y="76" width="878" height="501"/></clipPath></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', R(40, 42, 880, 544, 18, BRAND, op=.08), R(40, 34, 880, 544, 18, '#fff', LINE, 1),
         '<circle cx="68" cy="56" r="6" fill="#fca5a5"/><circle cx="88" cy="56" r="6" fill="#fcd34d"/><circle cx="108" cy="56" r="6" fill="#86efac"/>', R(140, 45, 420, 22, 11, '#f3f4fb')]
    s += [T(156, 60, u, fill=GREY, sz=12, op=o) for u, o in urls]
    s += [f'<g clip-path="url(#view)" opacity="{op:.2f}">{inner}</g></svg>']
    return ''.join(s)

# ---------------- BUY NOW (7 s) ----------------
BN_T = 7.0
def buy_now(t):
    op = ease(t / .4) * (1 - ease((t - 6.5) / .5))
    k = ease((t - 3.1) / .7)                                   # slide product -> checkout
    cx_, cy_ = lerp(440, 790, ease((t - .8) / 1.5)), lerp(545, 414, ease((t - .8) / 1.5)) - math.sin(ease((t - .8) / 1.5) * math.pi) * 40
    press = 2.3 < t < 2.45; hover = t > 2.1 and t < 3.2; load = 2.45 < t < 3.45
    bx = 692; bw = 170
    buy = (f'<g transform="translate({bx + bw / 2} 404) scale({.96 if press else 1})">' + R(-bw / 2, -24, bw, 48, 14, NAVY) + (R(-bw / 2 - 4, -28, bw + 8, 56, 17, 'none', '#c6cdff', 4, op=.9 if hover else 0))
           + (spinner(0, 0, t) if load else f'<path transform="translate(-40 0) scale(1)" d="M4 -10 L-6 2 H0 L-2 10 L8 -2 H2Z" fill="#fbbf24"/>' + T(6, 6, 'Buy Now', 'middle', 700, '#fff', 16)) + '</g>')
    add = R(540, 380, 140, 48, 14, '#fff', BRAND, 2) + T(610, 410, 'Add to cart', 'middle', 600, BRAND, 15)
    page1 = f'<g transform="translate({-880 * k:.1f} 0)">{nav()}{product_block(add + buy)}</g>'
    # checkout page
    e = lambda a: pop(t - a) if t > 3.6 else 0
    emailp = clamp((t - 4.2) / 1.0); em = 'you@email.com'[:int(emailp * 13)]
    fld = lambda x, y, w, label, val='': R(x, y, w, 46, 12, '#fff', '#cbd0e6', 1.5) + (T(x + 16, y + 29, val, fill=INK, sz=15) if val else R(x + 16, y + 20, 60, 7, 3.5, '#d8dcec')) + T(x, y - 8, label, w=600, fill=GREY, sz=12)
    chips = ''.join(f'<circle cx="{x}" cy="160" r="11" fill="{BRAND if i < 2 else "#e4e7f5"}"/>' + (T(x, 165, '✓' if i == 0 else str(i + 1), 'middle', 700, '#fff' if i < 2 else GREY, 12)) + T(x + 18, 165, l, w=600, fill=INK if i < 2 else GREY, sz=13) for i, (x, l) in enumerate([(72, 'Cart'), (170, 'Checkout'), (292, 'Done')]))
    form = ''.join(f'<g opacity="{clamp(e(a)):.2f}" transform="translate(0 {(1 - clamp(e(a))) * 14:.1f})">{b}</g>' for a, b in [(3.6, fld(72, 218, 448, 'Email', em)), (3.75, fld(72, 290, 214, 'First name') + fld(306, 290, 214, 'Last name')), (3.9, fld(72, 362, 448, 'Address')), (4.05, fld(72, 434, 214, 'City') + fld(306, 434, 214, 'Postal code'))])
    sp = clamp(e(3.8))
    summary = (f'<g opacity="{sp:.2f}" transform="translate(0 {(1 - sp) * 18:.1f})">' + R(570, 196, 320, 312, 20, '#f9faff', LINE, 1.5) + T(594, 232, 'Order summary', w=700, sz=16)
               + R(594, 252, 64, 64, 14, TINT) + hoodie(626, 284, .34) + T(674, 276, 'Everyday Hoodie', w=600, sz=14) + T(674, 296, 'Qty 1', fill=GREY, sz=12) + T(866, 276, '$45.00', 'end', 700, INK, 14)
               + '<line x1="594" y1="334" x2="866" y2="334" stroke="#e4e7f5"/>' + T(594, 358, 'Subtotal', fill=GREY, sz=14) + T(866, 358, '$45.00', 'end', 600, INK, 14) + T(594, 382, 'Shipping', fill=GREY, sz=14) + T(866, 382, 'Free', 'end', 600, GREEN, 14)
               + '<line x1="594" y1="398" x2="866" y2="398" stroke="#e4e7f5"/>' + T(594, 424, 'Total', w=800, sz=16) + T(866, 424, '$45.00', 'end', 800, BRAND, 18)
               + f'<g transform="translate(730 468) scale({1 + .018 * math.sin(t * 5):.3f})">' + R(-136, -22, 272, 44, 12, BRAND) + T(0, 6, 'Place order', 'middle', 700, '#fff', 15) + '</g></g>')
    page2 = (f'<g transform="translate({880 * (1 - k):.1f} 0)">' + f'<circle cx="72" cy="105" r="10" fill="{BRAND}"/>' + R(90, 100, 74, 10, 5, INK) + T(890, 110, '🔒 Secure checkout', 'end', 600, GREY, 13).replace('🔒 ', '') + '<line x1="40" y1="134" x2="920" y2="134" stroke="#eef0fa"/>' + chips + form + summary + '</g>')
    cur = cursor(cx_, cy_, press, clamp((t - .8) / .2) * (1 - clamp((t - 3.3) / .3))) if t < 3.7 else ''
    inner = page1 + page2 + ripple(777, 404, (t - 2.35) / .6) + cur
    u1, u2 = 'yourstore.com/product/everyday-hoodie', 'yourstore.com/checkout'
    return stage(inner, [(u1, 1 - ease((t - 3.2) / .3)), (u2, ease((t - 3.2) / .3))], op)

# ---------------- STICKY PRODUCT (7.5 s) ----------------
ST_T = 7.5
def sticky(t):
    op = ease(t / .4) * (1 - ease((t - 7.0) / .5))
    s = 360 * ease((t - 1.0) / 2.0)                              # page scroll (px)
    # long page content
    tabs = R(72, 504, 160, 38, 12, TINT) + T(152, 528, 'Description', 'middle', 700, BRAND, 14) + T(262, 528, 'Reviews (128)', fill=GREY, w=600, sz=14) + '<line x1="72" y1="548" x2="888" y2="548" stroke="#e4e7f5"/>'
    lines = ''.join(R(72, 572 + i * 22, w, 9, 4.5, '#dfe3f2') for i, w in enumerate([780, 740, 690]))
    rel = T(72, 690, 'Related products', w=800, sz=22, ls=-.4) + ''.join(R(72 + i * 282, 712, 252, 190, 18, '#f9faff', LINE, 1.5) + R(88 + i * 282, 728, 220, 110, 14, c) + hoodie(198 + i * 282, 786, .5, col, dk) + R(88 + i * 282, 852, 120, 9, 4.5, INK, op=.8) + T(88 + i * 282, 884, '$39.00', w=700, sz=14, fill=BRAND) for i, (c, col, dk) in enumerate([('#eef1ff', '#2130b7', '#1a2796'), ('#e8f7f1', '#5ec7a4', '#3fa886'), ('#fdeee9', '#f47b63', '#d9604a')]))
    add = R(540, 380, 140, 48, 14, BRAND) + T(610, 410, 'Add to cart', 'middle', 700, '#fff', 15)
    page = f'<g transform="translate(0 {-s:.1f})">{nav()}{product_block(add)}{tabs}{lines}{rel}</g>'
    # scrollbar + wheel cue
    thumb = 90 + (480 - 130) * (s / 360)
    bar = R(908, 90, 6, 480, 3, '#eef0fa') + R(908, thumb, 6, 130, 3, '#b9c0e0')
    cue_o = clamp((t - .6) / .3) * (1 - clamp((t - 3.1) / .3)); wy = (t * 3.2 % 1) * 9
    cue = (f'<g opacity="{cue_o:.2f}" transform="translate(864 462) scale(.78)"><circle r="30" fill="#fff" stroke="{LINE}"/>' + R(-9, -16, 18, 30, 9, 'none', INK, 2.2) + f'<circle cx="0" cy="{-9 + wy * .8:.1f}" r="2.4" fill="{BRAND}"/>'
           + f'<path d="M-5 20 l5 5 l5 -5" fill="none" stroke="{BRAND}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" opacity="{.4 + .6 * (wy / 9):.2f}"/></g>') if cue_o > 0 else ''
    # sticky bar
    u = pop((t - 2.25) / .6) if t > 2.25 else 0; by = (1 - clamp(u)) * 96 if u < 1 else 0
    cl = ease((t - 4.95) / .45); spin = 4.85 < t < 5.2; swap = ease((t - 5.15) / .3)
    bw = lerp(150, 164, swap); bcol = BRAND if swap < .5 else NAVY
    btn = (f'<g transform="translate(814 542) scale({.95 if 4.7 < t < 4.85 else 1})">' + R(-bw / 2, -22, bw, 44, 13, bcol)
           + (spinner(0, 0, t) if spin else (T(0, 5.5, 'Add to cart', 'middle', 700, '#fff', 15, op=1 - swap) if swap < 1 else '') + (cart(-36, 0, 1, '#fff') + T(8, 5.5, 'View cart', 'middle', 700, '#fff', 15, op=swap) if swap > 0 else '')) + '</g>')
    barsvg = (f'<g transform="translate(0 {by:.1f})" opacity="{clamp(u * 2):.2f}">' + R(41, 506, 878, 72, 0, '#fff') + '<line x1="41" y1="506" x2="919" y2="506" stroke="#e4e7f5"/>'
              + R(41, 498, 878, 8, 0, INK, op=.03) + R(64, 518, 48, 48, 12, TINT) + hoodie(88, 544, .26) + T(128, 539, 'Everyday Hoodie', w=700, sz=16) + T(128, 559, '$45.00', w=700, sz=14, fill=BRAND) + btn + '</g>')
    cp = ease((t - 3.4) / 1.2); cx_, cy_ = lerp(560, 818, cp), lerp(300, 548, cp) - math.sin(cp * math.pi) * 36
    cur = cursor(cx_, cy_, 4.7 < t < 4.85, clamp((t - 3.4) / .2) * (1 - clamp((t - 6.2) / .3))) if 3.4 < t < 6.6 else ''
    inner = page + bar + cue + barsvg + ripple(814, 542, (t - 4.75) / .6) + cur
    return stage(inner, [('yourstore.com/product/everyday-hoodie', 1)], op)

JOBS = {'buy-now': (buy_now, BN_T, 2.3), 'sticky-product': (sticky, ST_T, 4.7)}
def build(slug):
    fn, dur, poster = JOBS[slug]; n = int(FPS * dur)
    with tempfile.TemporaryDirectory() as td:
        for i in range(n): cairosvg.svg2png(bytestring=fn(i / FPS).encode(), write_to=f'{td}/f{i:03d}.png', output_width=W)
        pal = f'{td}/p.png'; c = ['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{td}/f%03d.png']
        subprocess.run(c + ['-vf', 'palettegen=max_colors=96:stats_mode=diff', pal], check=True)
        subprocess.run(c + ['-i', pal, '-lavfi', 'paletteuse=dither=bayer:bayer_scale=5', '-loop', '0', f'{OUT}/{slug}.gif'], check=True)
        subprocess.run(c + ['-c:v', 'libvpx-vp9', '-b:v', '0', '-crf', '34', '-pix_fmt', 'yuv420p', '-an', f'{OUT}/{slug}.webm'], check=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{td}/f{int(poster * FPS):03d}.png', '-q:v', '3', f'{OUT}/{slug}.poster.jpg'], check=True)
    print(slug, {e: os.path.getsize(f'{OUT}/{slug}.{e}') // 1024 for e in ('gif', 'webm', 'poster.jpg')}, 'KB')
if __name__ == '__main__':
    for s in (sys.argv[1:] or list(JOBS)): build(s)
