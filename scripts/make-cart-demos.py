"""Motion-vector demos (original artwork, fixed camera):
  free-shipping-threshold : bar starts half full; cursor clicks Add to cart every 2 s and the bar fills until 'You qualify for free shipping!'
  share-cart              : click Share Cart -> button shows check + 'Copied!' -> second window: paste URL in the address bar, Enter -> cart loads the products
Usage: python3 scripts/make-cart-demos.py [free-shipping-threshold|share-cart]   (needs cairosvg, Pillow, ffmpeg)"""
import importlib.machinery, math, os, subprocess, sys, tempfile
import cairosvg
HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda n, f: importlib.machinery.SourceFileLoader(n, os.path.join(HERE, f)).load_module()
v = load('vec', 'make-vector-demos.py'); md = load('md', 'make-module-demos.py')
T, R, nav, star5, cart, pop, ease, clamp, lerp, cursor, ripple = v.T, v.R, v.nav, v.star5, v.cart, v.pop, v.ease, v.clamp, v.lerp, v.cursor, v.ripple
BRAND, INK, GREY, LINE, TINT, NAVY, GREEN, W, H = v.BRAND, v.INK, v.GREY, v.LINE, v.TINT, v.NAVY, v.GREEN, v.W, v.H
OUT = os.path.join(os.path.dirname(HERE), 'public', 'gifs'); FPS = 20; fS = v.F('Inter-SemiBold.otf', 12)
OKG = '#12a150'

def stage3(inner, urls, op=1.0, pre='', extra=''):
    """Like vec.stage but with an un-clipped top layer (`extra`: cursor, key chips, progress bar) and an address-bar overlay (`pre`)."""
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8ecff"/><stop offset="1" stop-color="#f7f8ff"/></linearGradient><clipPath id="view"><rect x="41" y="76" width="878" height="501"/></clipPath></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', R(40, 42, 880, 544, 18, BRAND, op=.08), R(40, 34, 880, 544, 18, '#fff', LINE, 1),
         '<circle cx="68" cy="56" r="6" fill="#fca5a5"/><circle cx="88" cy="56" r="6" fill="#fcd34d"/><circle cx="108" cy="56" r="6" fill="#86efac"/>', R(140, 45, 420, 22, 11, '#f3f4fb'), pre]
    s += [T(156, 60, u, fill=GREY if c == 0 else INK, sz=12, op=o) for u, o, c in urls]
    s += [f'<g clip-path="url(#view)" opacity="{op:.2f}">{inner}</g>', extra, '</svg>']
    return ''.join(s)
def path_xy(pts, t):
    x, y = pts[0][1]
    for (ta, a), (tb, b) in zip(pts, pts[1:]):
        if ta <= t <= tb: k = ease((t - ta) / (tb - ta)); x, y = lerp(a[0], b[0], k), lerp(a[1], b[1], k) - math.sin(k * math.pi) * (18 if a != b else 0)
        elif t > tb: x, y = b
    return x, y
def corner(text, u):
    if u <= 0: return ''
    text = text.replace(' ', '\u00a0'); w = fS.getlength(text) + 34
    return f'<g transform="translate({838 - w / 2 + 40:.1f} 56) scale({pop(u):.3f})">' + R(-w / 2, -14, w, 28, 14, BRAND) + T(0, 4.5, text, 'middle', 700, '#fff', 12, ls=.3) + '</g>'
def truck(x, y, col, s=1.0):
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><rect x="-13" y="-14" width="16" height="12" rx="2" fill="{col}"/><path d="M3 -10 H9 L13 -5 V-2 H3Z" fill="{col}"/><circle cx="-7" cy="-1.5" r="3" fill="{INK}"/><circle cx="8" cy="-1.5" r="3" fill="{INK}"/></g>'

# ================= FREE SHIPPING THRESHOLD (9 s) =================
FT = 9.0; FP = ('Ceramic Mug', 'mug', 10, '#e8f7f1', '#5ec7a4', '#3fa886'); CLICKS = [2.0, 4.0, 6.0]; GOAL = 50
def free_shipping(t):
    op = ease(t / .4) * (1 - ease((t - 8.5) / .5)); tg = [.5, .7, .9, 1.0]; pct = tg[0]
    for i, c in enumerate(CLICKS):
        if t >= c + .1: pct = lerp(tg[i], tg[i + 1], ease((t - c - .1) / .7))
    sub = 25 + 10 * sum(t >= c + .25 for c in CLICKS); rem = max(0, GOAL - sub); ok = ease((t - 6.8) / .4); items = 2 + sum(t >= c + .25 for c in CLICKS)
    bx, bw = 498, 364; fillw = bw * pct
    s = [nav(), R(72, 156, 368, 320, 22, FP[3]), md.art(FP[1], 256, 316, 1.55, FP[4], FP[5]), R(480, 160, 120, 8, 4, '#cbd0e6'), T(480, 208, FP[0], w=800, sz=30, ls=-.8)]
    s += [star5(486 + i * 17, 232, '#f5a524' if i < 4 else '#d8dcec') for i in range(5)] + [T(580, 237, '(128 reviews)', fill=GREY, sz=13), T(480, 278, f'${FP[2]}.00', w=800, sz=29, fill=BRAND)]
    # shipping bar card
    s += [R(480, 296, 400, 92, 16, '#f9faff', LINE, 1.5)]
    s += [T(498, 326, f'Only <tspan font-weight="800" fill="{BRAND}">${rem:.2f}</tspan> away from free shipping', w=600, sz=14.5, op=1 - ok), T(862, 326, 'Goal $50.00', 'end', 600, GREY, 12, op=1 - ok)]
    s += [f'<g opacity="{ok:.2f}"><circle cx="507" cy="320" r="9" fill="{OKG}"/><path d="M502.5 320 L505.5 323.2 L511.5 316.8" fill="none" stroke="#fff" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/></g>', T(524, 326, 'You qualify for free shipping!', w=700, sz=14.5, fill=GREEN, op=ok)]
    s += [R(bx, 358, bw, 12, 6, '#e4e7f5'), f'<clipPath id="fillc"><rect x="{bx}" y="358" width="{bw}" height="12" rx="6"/></clipPath>', f'<g clip-path="url(#fillc)"><rect x="{bx}" y="358" width="{fillw:.1f}" height="12" fill="{OKG}"/>']
    if ok > 0: s.append(f'<rect x="{bx - 80 + (bw + 160) * ((t - 6.9) / 1.2 % 1):.1f}" y="358" width="60" height="12" fill="#fff" opacity="{.35 * ok:.2f}" transform="skewX(-20)" />'.replace('transform="skewX(-20)" ', ''))
    s.append('</g>')
    s.append(truck(bx + fillw - 4, 357 - (3 * abs(math.sin((t - 6.8) * 9)) if 6.8 < t < 7.6 else 0), OKG if ok > .5 else BRAND))
    if t > 6.8:                                                                  # confetti burst
        for i in range(12):
            a = i * math.pi / 6 + .3; r_ = clamp((t - 6.8) / .9)
            if r_ < 1: s.append(f'<rect x="{bx + bw - 4 + math.cos(a) * 44 * ease(r_):.1f}" y="{346 + math.sin(a) * 30 * ease(r_) - 12 * r_:.1f}" width="6" height="6" rx="1.5" fill="{["#f97316", "#2130b7", "#12a150", "#f5a524"][i % 4]}" opacity="{1 - r_:.2f}" transform="rotate({i * 40 + r_ * 200:.0f} {bx + bw - 4:.1f} 346)"/>')
    # buttons
    press = any(c < t < c + .14 for c in CLICKS); hov = 1.6 < t < 8.4
    s += [R(480, 404, 48, 48, 12, '#f3f4fb'), T(504, 434, '1', 'middle', 600, GREY, 16),
          f'<g transform="translate(655 428) scale({.96 if press else 1})">' + R(-115, -24, 230, 48, 14, NAVY if hov else BRAND) + T(0, 6, 'Add to cart', 'middle', 700, '#fff', 15.5) + '</g>', T(480, 486, 'Free shipping over $50  ·  30-day returns', fill=GREY, sz=13)]
    for c in CLICKS:                                                              # +$10 chip + cart badge pop
        r = (t - c - .05) / .9
        if 0 < r < 1: s.append(f'<g opacity="{min(1, r * 6) * (1 - clamp((r - .6) / .4)):.2f}">' + R(780, 388 - 26 * ease(r), 86, 26, 13, BRAND) + T(823, 406 - 26 * ease(r), '+ $10.00', 'middle', 800, '#fff', 13) + '</g>')
    s.append(f'<g transform="translate(876 95) scale({max(.01, pop((t - [c for c in CLICKS if t >= c + .25][-1] - .25) / .5) if any(t >= c + .25 for c in CLICKS) else 1):.2f})"><circle r="9" fill="{BRAND}" stroke="#fff" stroke-width="2"/>' + T(0, 4, str(items), 'middle', 800, '#fff', 11) + '</g>')
    cx, cy = path_xy([(0, (620, 540)), (.6, (620, 540)), (1.8, (655, 430)), (8.6, (655, 430))], t)
    cur = cursor(cx, cy, press, clamp((t - .6) / .2) * (1 - clamp((t - 8.2) / .3))) if t > .6 else ''
    rip = ''.join(ripple(655, 428, (t - c) / .55) for c in CLICKS)
    return stage3(''.join(s), [('yourstore.com/product/ceramic-mug', 1, 1)], op, extra=rip + cur)

# ================= SHARE CART (13 s) =================
ST = 13.0; ROWS = [(md.P[0], 1), (md.P[1], 2)]; SHARE = 'yourstore.com/cart/?share=8Kq3xA'
def cart_page(t, rows_pop, copied, empty_op, badge_n, share=True):
    s = [nav()]
    if badge_n: s.append(f'<g transform="translate(876 95) scale({max(.01, pop(rows_pop[0] if False else (t - 7.5) / .5)):.2f})"><circle r="9" fill="{BRAND}" stroke="#fff" stroke-width="2"/>' + T(0, 4, str(badge_n), 'middle', 800, '#fff', 11) + '</g>')
    s.append(T(72, 184, 'Cart', w=800, sz=30, ls=-.8))
    if share:
        sc = lerp(1, 1.0, 0) if not copied else 1 + .08 * math.sin(clamp((t - 1.75) / .35) * math.pi)
        press = 1.7 < t < 1.84; sc *= .95 if press else 1
        s.append(f'<g transform="translate(795 170) scale({sc:.3f})">' + R(-77, -24, 154, 48, 13, GREEN if copied else NAVY))
        if copied: s.append(f'<path d="M-52 0 L-46 6 L-35 -6" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' + T(6, 5.5, 'Copied!', 'middle', 700, '#fff', 15))
        else: s.append('<g transform="translate(-50 0)" fill="#fff"><circle cx="-6" cy="0" r="3.4"/><circle cx="6" cy="-7" r="3.4"/><circle cx="6" cy="7" r="3.4"/></g><path d="M-56 0 L-44 -7 M-56 0 L-44 7" stroke="#fff" stroke-width="1.8"/>' + T(8, 5.5, 'Share Cart', 'middle', 700, '#fff', 15))
        s.append('</g>')
    s.append(R(72, 212, 816, 258, 18, '#fff', LINE, 1.5))
    s.append(''.join(T(x, 244, l, a, 700, GREY, 11.5, ls=.8) for x, l, a in [(100, 'PRODUCT', 'start'), (520, 'PRICE', 'middle'), (640, 'QUANTITY', 'middle'), (850, 'SUBTOTAL', 'end')]) + '<line x1="72" y1="256" x2="888" y2="256" stroke="#eef0fa"/>')
    for i, ((p, q), u) in enumerate(zip(ROWS, rows_pop)):
        y = 270 + i * 82; uu = clamp(u)
        if uu <= 0: continue
        s.append(f'<g opacity="{clamp(uu * 1.6):.2f}" transform="translate(0 {(1 - uu) * 16:.1f})">' + R(100, y, 62, 62, 12, p[3]) + md.art(p[1], 131, y + 31, .3, p[4], p[5]) + T(182, y + 28, p[0], w=700, sz=15.5) + T(182, y + 48, 'Home & Style'.replace('&', '&amp;'), fill=GREY, sz=12)
                 + T(520, y + 36, f'${p[2]}.00', 'middle', 600, INK, 14.5) + R(612, y + 14, 56, 36, 10, '#f3f4fb') + T(640, y + 38, str(q), 'middle', 700, INK, 15) + T(850, y + 36, f'${p[2] * q}.00', 'end', 800, BRAND, 15) + ('<line x1="100" y1="' + str(y + 72) + '" x2="860" y2="' + str(y + 72) + '" stroke="#eef0fa"/>' if i == 0 else '') + '</g>')
    if rows_pop[-1] > 0:
        a = clamp(rows_pop[-1] * 1.6); tot = sum(p[2] * q for p, q in ROWS)
        s.append(f'<g opacity="{a:.2f}">' + T(100, 448, 'Cart total', w=600, fill=GREY, sz=14) + T(850, 450, f'${tot}.00', 'end', 800, INK, 20) + '</g>')
    if empty_op > 0:
        s.append(f'<g opacity="{empty_op:.2f}">' + cart(480, 316, 3.4, '#cbd0e6') + T(480, 382, 'Your cart is currently empty.', 'middle', 700, INK, 18) + R(400, 404, 160, 40, 12, '#fff', BRAND, 1.8) + T(480, 429, 'Return to shop', 'middle', 700, BRAND, 14) + '</g>')
    return ''.join(s)

def share_cart(t):
    op = ease(t / .4) * (1 - ease((t - 12.5) / .5)); k = ease((t - 3.4) / .7)
    copied = t > 1.75
    p1 = f'<g transform="translate({-880 * k:.1f} 0)">{cart_page(t, [1, 1], copied, 0, 0)}</g>'
    loaded = 7.35; rp = [pop((t - (loaded + .1 + i * .22)) / .6) if t > loaded + .1 + i * .22 else 0 for i in range(2)]
    eo = clamp(1 - (t - 7.1) / .3) if t > 7.1 else 1
    p2 = f'<g transform="translate({880 * (1 - k):.1f} 0)">{cart_page(t, rp, False, eo, 3 if t > loaded + .3 else 0, share=False)}</g>'
    # address bar: window 1 shows /cart; window 2 starts empty, then pasted link
    pasted = t > 5.7; focus = 5.1 < t < 7.05; flash = clamp(1 - (t - 5.7) / .5) if pasted else 0
    urls = [('yourstore.com/cart', 1 - ease((t - 3.5) / .3), 1)]
    if t > 3.5:
        a = ease((t - 3.5) / .3)
        urls += [('Search or enter address', a * (0 if pasted or focus and False else 1) * (0 if pasted else 1), 0), (SHARE, a * (1 if pasted else 0), 1)]
    pre = ''
    if focus: pre += R(140, 45, 420, 22, 11, 'none', BRAND, 2)
    if flash > 0: pre += R(152, 48, v.F('Inter-Regular.otf', 12).getlength(SHARE) + 8, 16, 4, BRAND, op=.22 * flash)
    if focus and not pasted and int(t * 2.5) % 2 == 0: pre += R(152, 48, 1.6, 16, .8, BRAND)
    ex = ''
    if 6.55 < t < 7.45:                                                       # page-load progress bar
        pg = ease((t - 6.55) / .75); ex += R(41, 72, 878 * pg, 3.5, 1.7, BRAND, op=1 - clamp((t - 7.2) / .25))
    for (a, b, label, w_) in [(5.55, 6.2, 'Ctrl + V', 78), (6.4, 7.0, 'Enter  ↵', 84)]:
        if a < t < b:
            u = pop((t - a) / .25); ex += f'<g transform="translate({572 + w_ / 2} 56) scale({u:.3f})" opacity="{1 - clamp((t - (b - .2)) / .2):.2f}">' + R(-w_ / 2, -14, w_, 28, 9, INK) + T(0, 4.5, label.replace(' ', '\u00a0'), 'middle', 700, '#fff', 12) + '</g>'
    cur_pts = [(0, (470, 540)), (.6, (470, 540)), (1.6, (795, 172)), (3.0, (795, 172)), (3.9, (560, 430)), (4.3, (560, 430)), (5.0, (352, 57)), (7.3, (352, 57)), (8.6, (610, 440)), (13, (610, 440))]
    cx, cy = path_xy(cur_pts, t); press = (1.7 < t < 1.84) or (5.05 < t < 5.19)
    cur = cursor(cx, cy, press, clamp((t - .6) / .2) * (1 - clamp((t - 12.0) / .3))) if t > .6 else ''
    ex += ripple(795, 172, (t - 1.7) / .55) + ripple(352, 57, (t - 5.05) / .5) + cur
    ex += corner('1. Copy the cart link', ease((t - .4) / .3) * (1 - ease((t - 3.3) / .2))) + corner('2. Open the link', ease((t - 4.3) / .3) * (1 - ease((t - 12.2) / .2)) if t > 4.3 else 0)
    return stage3(p1 + p2, urls, op, pre, ex)

JOBS = {'free-shipping-threshold': (free_shipping, FT, 7.4), 'share-cart': (share_cart, ST, 8.4)}
def build(slug):
    fn, dur, poster = JOBS[slug]; n = int(FPS * dur)
    with tempfile.TemporaryDirectory() as td:
        for i in range(n): cairosvg.svg2png(bytestring=fn(i / FPS).encode(), write_to=f'{td}/f{i:03d}.png', output_width=W)
        pal = f'{td}/p.png'; cm = ['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{td}/f%03d.png']
        subprocess.run(cm + ['-vf', 'palettegen=max_colors=96:stats_mode=diff', pal], check=True)
        subprocess.run(cm + ['-i', pal, '-lavfi', 'paletteuse=dither=bayer:bayer_scale=5', '-loop', '0', f'{OUT}/{slug}.gif'], check=True)
        subprocess.run(cm + ['-c:v', 'libvpx-vp9', '-b:v', '0', '-crf', '34', '-pix_fmt', 'yuv420p', '-an', f'{OUT}/{slug}.webm'], check=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{td}/f{int(poster * FPS):03d}.png', '-q:v', '3', f'{OUT}/{slug}.poster.jpg'], check=True)
    print(slug, {e: os.path.getsize(f'{OUT}/{slug}.{e}') // 1024 for e in ('gif', 'webm', 'poster.jpg')}, 'KB')
if __name__ == '__main__':
    for s_ in (sys.argv[1:] or list(JOBS)): build(s_)
