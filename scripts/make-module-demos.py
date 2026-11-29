"""Motion-vector demos for the two Divi modules (original artwork, fixed camera).
  product-carousel : arrow nav x2 -> bullet pagination -> Add to cart (fly to cart) -> Quick view modal (gallery left, details right)
  product-grid     : [Number Pagination] click page 2 -> Add to cart -> wishlist heart
                     [Load More] click -> new row appended   [Infinity Scroll] scroll to the end -> new row loads
Usage: python3 scripts/make-module-demos.py [product-carousel|product-grid]   (needs cairosvg, Pillow, ffmpeg)"""
import importlib.machinery, math, os, subprocess, sys, tempfile
import cairosvg
HERE = os.path.dirname(os.path.abspath(__file__))
v = importlib.machinery.SourceFileLoader('vec', os.path.join(HERE, 'make-vector-demos.py')).load_module()
T, R, hoodie, cart, star5, spinner, cursor, ripple = v.T, v.R, v.hoodie, v.cart, v.star5, v.spinner, v.cursor, v.ripple
pop, ease, clamp, lerp = v.pop, v.ease, v.clamp, v.lerp
BRAND, INK, GREY, LINE, TINT, NAVY, GREEN = v.BRAND, v.INK, v.GREY, v.LINE, v.TINT, v.NAVY, v.GREEN
OUT = os.path.join(os.path.dirname(HERE), 'public', 'gifs')
W, H, FPS, OW = 1120, 700, 16, 960
fS = v.F('Inter-SemiBold.otf', 12)

# ---------- vector products (200x200 box) ----------
def art(kind, cx, cy, s, col, dk, flip=False):
    b = {
     'hoodie': f'<path d="M62 62 L38 74 L18 152 L44 160 L56 112 L56 186 L144 186 L144 112 L156 160 L182 152 L162 74 L138 62Z" fill="{col}"/><path d="M62 62 Q100 14 138 62 Q100 84 62 62Z" fill="{dk}"/><path d="M78 62 Q100 36 122 62 Q100 76 78 62Z" fill="{INK}" opacity=".35"/><path d="M76 138 H124 L130 168 H70Z" fill="{dk}" opacity=".55"/><path d="M92 74 V104 M108 74 V104" stroke="#fff" stroke-width="3" stroke-linecap="round"/>',
     'tee': f'<path d="M66 46 L34 64 L46 98 L66 90 L66 164 L134 164 L134 90 L154 98 L166 64 L134 46 Q100 72 66 46Z" fill="{col}"/><path d="M66 46 Q100 72 134 46" fill="none" stroke="{dk}" stroke-width="6"/>',
     'mug': f'<path d="M128 84 q30 0 30 28 q0 28 -30 28" fill="none" stroke="{dk}" stroke-width="11"/><rect x="58" y="62" width="74" height="92" rx="12" fill="{col}"/><ellipse cx="95" cy="64" rx="37" ry="9" fill="{dk}"/><rect x="58" y="96" width="74" height="10" fill="#fff" opacity=".35"/>',
     'headphones': f'<path d="M48 124 V102 A52 52 0 0 1 152 102 V124" fill="none" stroke="{dk}" stroke-width="11" stroke-linecap="round"/><rect x="36" y="108" width="30" height="50" rx="13" fill="{col}"/><rect x="134" y="108" width="30" height="50" rx="13" fill="{col}"/><rect x="40" y="118" width="12" height="30" rx="6" fill="{dk}" opacity=".6"/><rect x="148" y="118" width="12" height="30" rx="6" fill="{dk}" opacity=".6"/>',
     'backpack': f'<path d="M80 58 Q100 28 120 58" fill="none" stroke="{dk}" stroke-width="8" stroke-linecap="round"/><rect x="54" y="54" width="92" height="116" rx="30" fill="{col}"/><rect x="70" y="112" width="60" height="44" rx="10" fill="{dk}" opacity=".6"/><path d="M70 100 H130" stroke="{dk}" stroke-width="4" stroke-linecap="round"/>',
     'sneaker': f'<path d="M28 132 Q32 96 68 92 L88 112 Q122 112 142 118 Q170 124 174 144 L174 152 L28 152Z" fill="{col}"/><rect x="26" y="150" width="150" height="12" rx="6" fill="{INK}" opacity=".85"/><path d="M72 100 L84 116 M88 98 L98 112 M104 100 L112 112" stroke="#fff" stroke-width="4" stroke-linecap="round"/><path d="M28 132 Q32 120 50 116" stroke="{dk}" stroke-width="4" fill="none"/>',
     'bottle': f'<rect x="84" y="34" width="32" height="18" rx="6" fill="{dk}"/><path d="M86 52 H114 L124 70 V160 Q124 172 112 172 H88 Q76 172 76 160 V70Z" fill="{col}"/><rect x="76" y="96" width="48" height="34" fill="#fff" opacity=".4"/>',
     'lamp': f'<ellipse cx="86" cy="170" rx="36" ry="7" fill="{dk}"/><path d="M86 168 V104 L128 60" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/><path d="M108 56 L152 40 L160 82 L124 90Z" fill="{col}"/><circle cx="140" cy="92" r="7" fill="#ffe08a"/>',
     'cap': f'<path d="M48 122 Q48 60 100 60 Q152 60 152 122Z" fill="{col}"/><path d="M116 114 Q176 112 180 130 Q150 130 118 126Z" fill="{dk}"/><circle cx="100" cy="58" r="6" fill="{dk}"/><path d="M100 60 V120" stroke="{dk}" stroke-width="3" opacity=".5"/>'}[kind]
    fl = ' scale(-1 1) translate(-200 0)' if flip else ''
    return f'<g transform="translate({cx - 100 * s:.1f} {cy - 100 * s:.1f}) scale({s})"><ellipse cx="100" cy="184" rx="62" ry="7" fill="{INK}" opacity=".07"/><g transform="{fl}">{b}</g></g>'
P = [('Everyday Hoodie', 'hoodie', 45, '#fdeee9', '#f47b63', '#d9604a'), ('Classic Tee', 'tee', 24, '#eef1ff', '#2130b7', '#1a2796'), ('Ceramic Mug', 'mug', 18, '#e8f7f1', '#5ec7a4', '#3fa886'),
     ('Wireless Headphones', 'headphones', 89, '#f1ecfd', '#8b6cf0', '#6a4fd0'), ('Canvas Backpack', 'backpack', 64, '#fff4de', '#f2a93b', '#d28a1f'), ('Trail Sneakers', 'sneaker', 79, '#e6f6f8', '#27a9c0', '#1b8aa0'),
     ('Steel Water Bottle', 'bottle', 28, '#eaf2ff', '#4b7bec', '#3a62c4'), ('Adjustable Desk Lamp', 'lamp', 52, '#fdf3e3', '#e9a23b', '#c8841f'), ('Baseball Cap', 'cap', 22, '#fde9ee', '#e5546f', '#c23f58'),
     ('Merino Hoodie', 'hoodie', 59, '#e8f7f1', '#3fa886', '#2d8a6c'), ('Graphic Tee', 'tee', 29, '#fff4de', '#e9a23b', '#c8841f'), ('Travel Mug', 'mug', 21, '#eef1ff', '#4b5ad6', '#2130b7'),
     ('Studio Headphones', 'headphones', 129, '#fdeee9', '#e8604a', '#c24630'), ('Daypack', 'backpack', 72, '#e6f6f8', '#27a9c0', '#1b8aa0'), ('Road Sneakers', 'sneaker', 95, '#f1ecfd', '#6a4fd0', '#4f37b0'),
     ('Sport Bottle', 'bottle', 24, '#fde9ee', '#e5546f', '#c23f58'), ('Floor Lamp', 'lamp', 88, '#e8f7f1', '#5ec7a4', '#3fa886'), ('Trucker Cap', 'cap', 26, '#eaf2ff', '#2130b7', '#1a2796'),
     ('Linen Tote Hoodie', 'hoodie', 66, '#fff4de', '#f2a93b', '#d28a1f'), ('Pocket Tee', 'tee', 27, '#fde9ee', '#e5546f', '#c23f58'), ('Enamel Mug', 'mug', 23, '#fdf3e3', '#e9a23b', '#c8841f'),
     ('Sport Headphones', 'headphones', 99, '#e6f6f8', '#27a9c0', '#1b8aa0'), ('Roll-top Pack', 'backpack', 84, '#eaf2ff', '#4b7bec', '#3a62c4'), ('Court Sneakers', 'sneaker', 85, '#e8f7f1', '#3fa886', '#2d8a6c'), ('Insulated Bottle', 'bottle', 32, '#fdeee9', '#f47b63', '#d9604a')]

# ---------- shared pieces ----------
def heart(x, y, s, fill, stroke):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 7 C-14 -2 -11 -13 -3.5 -11 C-1.5 -10 0 -8 0 -7 C0 -8 1.5 -10 3.5 -11 C11 -13 14 -2 0 7Z" fill="{fill}" stroke="{stroke}" stroke-width="1.8" stroke-linejoin="round"/>'
def eye(x, y, c=INK):
    return f'<g transform="translate({x} {y})" fill="none" stroke="{c}" stroke-width="1.9" stroke-linecap="round"><path d="M-9 0 Q0 -8 9 0 Q0 8 -9 0Z"/><circle r="2.6" fill="{c}"/></g>'
def bezier(p0, p1, p2, u): return ((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1])
def fly(t, t0, dur, a, b, p):
    u = (t - t0) / dur
    if not 0 < u < 1: return ''
    x, y = bezier(a, ((a[0] + b[0]) / 2, min(a[1], b[1]) - 90), b, ease(u)); s = lerp(1, .45, ease(u))
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{1 - clamp((u - .85) / .15):.2f}"><circle r="26" fill="{p[3]}" stroke="{BRAND}" stroke-width="3"/>{art(p[1], 0, 2, .26, p[4], p[5])}</g>'
def badge(x, y, n, u, col=BRAND):
    if n <= 0: return ''
    return f'<g transform="translate({x} {y}) scale({max(.01, pop(u)):.2f})"><circle r="9" fill="{col}" stroke="#fff" stroke-width="2"/>' + T(0, 4, str(n), 'middle', 800, '#fff', 11) + '</g>'
def icons(t, cn, cu, wn, wu, bounce=0.0, show_heart=True):
    s = (R(978, 94, 40, 36, 18, TINT) + heart(998, 112, 1.0, 'none', BRAND) + badge(1012, 98, wn, (t - wu) / .5)) if show_heart else ''
    s += f'<g transform="translate(1062 112) scale({1 + .18 * math.sin(clamp(bounce) * math.pi):.3f})">' + R(-22, -18, 44, 36, 18, TINT) + cart(0, 0, 1.0, BRAND) + '</g>' + badge(1076, 98, cn, (t - cu) / .5)
    return s
def stage(inner, label, op=1.0, url='yourstore.com/shop'):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8ecff"/><stop offset="1" stop-color="#f7f8ff"/></linearGradient><clipPath id="view"><rect x="33" y="72" width="1054" height="599"/></clipPath></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#bg)"/>', R(32, 36, 1056, 644, 18, BRAND, op=.08), R(32, 28, 1056, 644, 18, '#fff', LINE, 1),
         '<circle cx="60" cy="50" r="6" fill="#fca5a5"/><circle cx="80" cy="50" r="6" fill="#fcd34d"/><circle cx="100" cy="50" r="6" fill="#86efac"/>', R(132, 39, 440, 22, 11, '#f3f4fb'), T(148, 54, url, fill=GREY, sz=12),
         f'<g clip-path="url(#view)" opacity="{op:.2f}">{inner}</g>', label, '</svg>']
    return ''.join(s)
def label(text, t0, t1):
    """Corner pill (top right of the canvas) that pops in at t0 and out at t1."""
    return lambda t: ''
def pill(text, u):
    if u <= 0: return ''
    text = text.replace(' ', '\u00a0'); w = fS.getlength(text) + 36; s = pop(u); return f'<g transform="translate({1060 - w / 2:.1f} 50) scale({s:.3f})">' + R(-w / 2, -15, w, 30, 15, BRAND) + T(0, 4.5, text, 'middle', 700, '#fff', 12, ls=.4) + '</g>'

def card(p, x, y, w, h, img_h, hover=0.0, wish=0.0, add=0, big=False, op=1.0, dy=0.0):
    """add: 0 normal, 1 spinner, 2 added. Returns svg; geometry: btn centre = (x+w/2, y+h-8-bh/2)."""
    bh = 44 if big else 32; name, kind, price, tint, col, dk = p
    s = [f'<g opacity="{op:.2f}" transform="translate(0 {dy:.1f})">', R(x, y, w, h, 18, '#fff', LINE, 1.5), R(x + 8, y + 8, w - 16, img_h, 12, tint), art(kind, x + w / 2, y + 8 + img_h / 2, img_h / 190, col, dk)]
    ty = y + 8 + img_h
    if big: s += [T(x + 16, ty + 28, 'Home &amp; Style', fill=GREY, sz=12), T(x + 16, ty + 50, name, w=700, sz=16)]; py = ty + 76
    else: s += [T(x + 14, ty + 24, name, w=700, sz=13.5)]; py = ty + 44
    s += [T(x + 14 if not big else x + 16, py, f'${price}.00', w=800, sz=15 if not big else 17, fill=BRAND)] + [star5(x + w - 74 + i * 13, py - 5, '#f5a524' if i < 4 else '#d8dcec') for i in range(5)]
    by = y + h - 8 - bh
    if add == 2: s += [R(x + 12, by, w - 24, bh, 11, GREEN), T(x + w / 2, by + bh / 2 + 5, '✓ Added'.replace('✓ ', ''), 'middle', 700, '#fff', 13.5), f'<path transform="translate({x + w / 2 - 36} {by + bh / 2})" d="M-5 0 L-1.5 4 L5 -4" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>']
    else: s += [R(x + 12, by, w - 24, bh, 11, NAVY if hover > .5 else BRAND), spinner(x + w / 2, by + bh / 2, 0.0) if False else '', (v.spinner(x + w / 2, by + bh / 2, add_t[0]) if add == 1 else T(x + w / 2, by + bh / 2 + 5, 'Add to cart', 'middle', 700, '#fff', 13.5))]
    if hover > 0:
        o = clamp(hover); s += [f'<g opacity="{o:.2f}">' + f'<circle cx="{x + w - 28}" cy="{y + 32}" r="16" fill="#fff" stroke="{LINE}"/>' + heart(x + w - 28, y + 33, .85, '#ef4444' if wish > .5 else 'none', '#ef4444' if wish > .5 else INK) + f'<circle cx="{x + w - 28}" cy="{y + 70}" r="16" fill="#fff" stroke="{LINE}"/>' + eye(x + w - 28, y + 70) + '</g>']
    if wish > .5 and hover <= 0: s += [f'<circle cx="{x + w - 28}" cy="{y + 32}" r="16" fill="#fff" stroke="{LINE}"/>' + heart(x + w - 28, y + 33, .85, '#ef4444', '#ef4444')]
    return ''.join(s) + '</g>'
add_t = [0.0]

# ================= PRODUCT CAROUSEL (17.5 s) =================
CT = 17.5; CW, CH, PITCH, X0 = 236, 392, 256, 62; CY = 150
def track_o(t):
    o = 0.0
    for t0, t1, a, b in [(2.05, 2.75, 0, 1), (3.1, 3.8, 1, 2), (5.15, 6.15, 2, 4)]:
        if t >= t0: o = lerp(a, b, ease((t - t0) / (t1 - t0)))
    return o
def carousel(t):
    op = ease(t / .4) * (1 - ease((t - 17.0) / .5)); o = track_o(t); add_t[0] = t
    # cursor script
    pts = [(0.0, (640, 640)), (0.9, (640, 640)), (1.9, (998, 114)), (3.6, (998, 114)), (4.9, (610, 578)), (6.6, (610, 578)), (7.7, (436, 524)), (9.4, (436, 524)), (10.5, (1040, 226)), (11.9, (1040, 226)), (12.8, (402, 428)), (15.7, (402, 428)), (16.3, (402, 428))]
    cx, cy = pts[0][1]
    for (ta, a), (tb, b) in zip(pts, pts[1:]):
        if ta <= t <= tb: k = ease((t - ta) / (tb - ta)); cx, cy = lerp(a[0], b[0], k), lerp(a[1], b[1], k) - math.sin(k * math.pi) * (22 if a != b else 0)
    presses = [(2.0, 2.14), (3.0, 3.14), (5.1, 5.24), (7.7, 7.84), (10.6, 10.74), (12.9, 13.04)]
    pr = any(a < t < b for a, b in presses)
    # header
    cn = 1 if t > 8.5 else 0; wn = 0
    s = [T(62, 122, 'Featured products', w=800, sz=26, ls=-.6), icons(t, cn, 8.5, 0, 99, (t - 8.45) / .5, False)]
    for i, (px, dx) in enumerate([(950, '‹'), (998, '›')]):
        act = (i == 1 and (1.95 < t < 3.9)) or (i == 0 and False)
        s.append(f'<g transform="translate({px} 112) scale({.92 if (i == 1 and (2.0 < t < 2.14 or 3.0 < t < 3.14)) else 1})"><circle r="20" fill="{BRAND if act else "#fff"}" stroke="{BRAND if act else "#cbd0e6"}" stroke-width="1.6"/><path d="M{4 if i == 0 else -4} -7 L{-4 if i == 0 else 4} 0 L{4 if i == 0 else -4} 7" fill="none" stroke="{"#fff" if act else INK}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>')
    # track
    for i, p in enumerate(P[:8]):
        x = X0 + (i - o) * PITCH
        if x > 1100 or x < -260: continue
        hv = 1 if (i == 5 and 7.5 < t < 9.5) or (i == 7 and 10.3 < t < 11.0) or (i == 5 and False) else 0
        ad = 1 if (i == 5 and 7.84 < t < 8.4) else (2 if (i == 5 and 8.4 <= t < 9.6) else 0)
        s.append(card(p, x, CY, CW, CH, 252, hover=hv, add=ad, big=True))
    # bullets
    act = round(o) if abs(o - round(o)) < .5 else round(o)
    for i in range(5):
        on = abs(i - o) < .5; hx = 560 + (i - 2) * 24
        s.append(f'<circle cx="{hx}" cy="578" r="{6.5 if on else 5}" fill="{BRAND if on else "#cbd0e6"}"/>')
        if on: s.append(f'<circle cx="{hx}" cy="578" r="10.5" fill="none" stroke="{BRAND}" stroke-width="1.5" opacity=".35"/>')
    s.append(fly(t, 7.9, .7, (436, 524), (1062, 112), P[5]))
    # modal
    mu = clamp((t - 10.7) / .55) * (1 - clamp((t - 16.4) / .5))
    if mu > 0:
        sc = lerp(.9, 1, pop((t - 10.7) / .6)) if t < 16.4 else lerp(.96, 1, mu)
        item = P[7]; thumb = 1 if t > 13.0 else 0; sw = ease((t - 12.95) / .35)
        m = [f'<rect x="33" y="72" width="1054" height="599" fill="{INK}" opacity="{.5 * mu:.2f}"/>', f'<g opacity="{mu:.2f}" transform="translate(560 371) scale({sc:.3f}) translate(-560 -371)">', R(180, 122, 760, 500, 22, '#fff'),
             R(204, 146, 340, 340, 16, item[3] if sw < .5 else '#eef1ff'), (art(item[1], 374, 316, 1.55, item[4], item[5]) if sw < .5 else art(item[1], 374, 316, 1.55, '#2130b7', '#1a2796', True)),
             R(900, 140, 28, 28, 14, '#f3f4fb'), '<path d="M908 148 L920 160 M920 148 L908 160" stroke="#5b6280" stroke-width="2" stroke-linecap="round"/>']
        for i, (bg, c, d, fl) in enumerate([(item[3], item[4], item[5], False), ('#eef1ff', '#2130b7', '#1a2796', True), ('#f3f4fb', '#8b93b5', '#6b7396', False)]):
            m += [R(204 + i * 84, 500, 72, 72, 12, bg, BRAND if i == thumb else '#e4e7f5', 3 if i == thumb else 1.5), art(item[1], 240 + i * 84, 538, .34, c, d, fl)]
        m += [T(580, 168, 'Home &amp; Style', w=700, fill=BRAND, sz=12, ls=.8), T(580, 208, 'Adjustable Desk Lamp', w=800, sz=27, ls=-.6)] + [star5(586 + i * 17, 236, '#f5a524' if i < 4 else '#d8dcec') for i in range(5)] + [T(680, 241, '(128 reviews)', fill=GREY, sz=13)]
        m += [T(580, 286, '$52.00', w=800, sz=30, fill=BRAND), T(670, 285, '$64.00', w=500, sz=16, fill='#9aa0b8'), '<line x1="670" y1="280" x2="718" y2="280" stroke="#9aa0b8" stroke-width="1.5"/>',
              T(580, 322, 'Warm, dimmable LED light with a flexible arm.', fill=GREY, sz=14), T(580, 344, 'Perfect for desks, reading nooks and workspaces.', fill=GREY, sz=14), '<line x1="580" y1="366" x2="916" y2="366" stroke="#e4e7f5"/>',
              T(580, 394, 'Color', w=600, sz=13)] + [f'<circle cx="{594 + i * 32}" cy="420" r="11" fill="{c}"/>' for i, c in enumerate(['#e9a23b', '#2130b7', '#5ec7a4'])] + [f'<circle cx="594" cy="420" r="15" fill="none" stroke="{BRAND}" stroke-width="2"/>']
        m += [R(580, 456, 112, 46, 12, '#f3f4fb'), T(603, 486, '−', 'middle', 600, GREY, 20), T(636, 485, '1', 'middle', 700, INK, 16), T(669, 486, '+', 'middle', 600, GREY, 20), R(704, 456, 164, 46, 12, BRAND), T(786, 485, 'Add to cart', 'middle', 700, '#fff', 15), R(876, 456, 46, 46, 12, '#fff', '#cbd0e6', 1.5), heart(899, 480, 1, 'none', INK),
              T(580, 534, 'SKU: LAMP-007   ·   Category: Home &amp; Style', fill=GREY, sz=12.5), T(580, 558, 'Free shipping over $50  ·  30-day returns', fill=GREY, sz=12.5), '</g>']
        s.append(''.join(m))
    s.append(ripple(998, 112, (t - 2.0) / .5)); s.append(ripple(998, 112, (t - 3.0) / .5)); s.append(ripple(610, 578, (t - 5.1) / .5)); s.append(ripple(436, 524, (t - 7.7) / .5)); s.append(ripple(1040, 226, (t - 10.6) / .5)); s.append(ripple(402, 428, (t - 12.9) / .5))
    if 0.9 < t < 16.4: s.append(cursor(cx, cy, pr, clamp((t - .9) / .2) * (1 - clamp((t - 16.0) / .3))))
    return stage(''.join(s), '', op)

# ================= PRODUCT GRID (21 s) =================
GT = 21.0; GW, GH, GP, GX, GY = 236, 208, 256, 62, 150; RP = 224
def gpos(c, r, sy=0.0): return GX + c * GP, GY + r * RP - sy
def grid(t):
    op = ease(t / .4) * (1 - ease((t - 20.4) / .5)); add_t[0] = t
    mode = 'num' if t < 7.9 else ('more' if t < 12.9 else 'inf')
    pts = [(0.0, (700, 400)), (1.0, (700, 400)), (2.0, (594, 628)), (3.6, (594, 628)), (4.6, (672, 336)), (6.0, (672, 336)), (6.8, (1002, 300)), (7.9, (1002, 300)),
           (8.9, (700, 400)), (10.0, (560, 628)), (11.9, (560, 628)), (13.6, (700, 420)), (20.0, (700, 420))]
    cx, cy = pts[0][1]
    for (ta, a), (tb, b) in zip(pts, pts[1:]):
        if ta <= t <= tb: k = ease((t - ta) / (tb - ta)); cx, cy = lerp(a[0], b[0], k), lerp(a[1], b[1], k) - math.sin(k * math.pi) * (20 if a != b else 0)
    presses = [(2.1, 2.25), (4.7, 4.85), (6.9, 7.05), (10.1, 10.25)]; pr = any(a < t < b for a, b in presses)
    cn = 1 if t > 5.3 else 0; wn = 1 if t > 7.0 else 0
    hdr = [R(33, 72, 1054, 70, 0, '#fff'), T(62, 122, 'Shop products', w=800, sz=26, ls=-.6), icons(t, cn, 5.3, wn, 7.0, (t - 5.25) / .5)]
    s = list(hdr) if t < 7.9 else []
    ph = lambda ts: pop((t - ts) / .6) if t > ts else 0
    if mode == 'num':
        page2 = t > 2.5; ft = clamp((t - 2.15) / .35)
        for idx in range(8):
            c, r = idx % 4, idx // 4; x, y = gpos(c, r)
            if t < 2.5: opc, dy, base = 1 - ft, -14 * ft, 0
            else: u = clamp(ph(2.5 + idx * .07)); opc, dy, base = clamp(u * 1.6), (1 - u) * 18, 8
            hv = 1 if (page2 and idx == 1 and 4.5 < t < 5.8) or (page2 and idx == 7 and 6.6 < t < 7.9) else 0
            ad = 1 if (idx == 1 and page2 and 4.85 < t < 5.35) else (2 if idx == 1 and page2 and t >= 5.35 else 0)
            wi = 1 if (idx == 7 and page2 and t > 7.0) else 0
            s.append(card(P[idx + base], x, y, GW, GH, 104, hover=hv, wish=wi, add=ad, op=opc, dy=dy))
        s.append(fly(t, 4.9, .7, (gpos(1, 0)[0] + GW / 2, gpos(1, 0)[1] + GH - 24), (1062, 112), P[9]))
        s.append(ripple(*(gpos(1, 0)[0] + GW / 2, gpos(1, 0)[1] + GH - 24), (t - 4.7) / .5)); s.append(ripple(*(gpos(3, 1)[0] + GW - 28, gpos(3, 1)[1] + 32), (t - 6.9) / .5))
        if t > 6.9: s.append(''.join(f'<circle cx="{gpos(3, 1)[0] + GW - 28 + math.cos(a) * 26 * ease((t - 6.95) / .5):.1f}" cy="{gpos(3, 1)[1] + 32 + math.sin(a) * 26 * ease((t - 6.95) / .5):.1f}" r="2.6" fill="#ef4444" opacity="{(1 - clamp((t - 6.95) / .5)):.2f}"/>' for a in [i * math.pi / 3 for i in range(6)]) if t < 7.5 else '')
        act = 2 if page2 else 1
        for i, lab in enumerate(['‹', '1', '2', '3', '›']):
            px = 560 + (i - 2) * 46; on = (i == act); hv = i == 2 and 1.9 < t < 2.4
            s.append(R(px - 18, 610, 36, 36, 10, BRAND if on else '#fff', BRAND if on else '#cbd0e6', 1.5) + T(px, 634, lab, 'middle', 700, '#fff' if on else INK, 15))
        s.append(ripple(594, 628, (t - 2.1) / .5))
    elif mode == 'more':
        t2 = t - 8.0; fade = ease((t - 7.9) / .5)
        sy = 224 * ease((t - 10.7) / .8)
        for idx in range(12):
            c, r = idx % 4, idx // 4; x, y = gpos(c, r, sy)
            if r == 2:
                u = clamp(ph(10.7 + c * .12)); opc, dy = clamp(u * 1.6), (1 - u) * 24
            else: opc, dy = fade, 0
            if y > 700: continue
            s.append(card(P[idx], x, y, GW, GH, 104, op=opc, dy=dy))
        by = GY + 2 * RP + 18 - sy + (224 if t > 10.7 else 0) * 0
        by = 606 if t < 10.7 else 606 + 224 * (1 - ease((t - 10.7) / .8)) - 224 * (1 - 1) + (0)
        by = (150 + 2 * RP + 8 - sy) if t < 10.7 else (150 + 3 * RP + 8 - sy)
        ld = 10.15 < t < 10.7; bw = 200
        s.append(f'<g transform="translate(560 {by + 22:.1f}) scale({.96 if 10.1 < t < 10.25 else 1})" opacity="{fade:.2f}">' + R(-bw / 2, -22, bw, 44, 22, '#fff', BRAND, 2) + (spinner(0, 0, t, BRAND) if ld else T(0, 5.5, 'Load more', 'middle', 700, BRAND, 15)) + '</g>')
        s.append(ripple(560, 628, (t - 10.1) / .5))
    else:
        fade = ease((t - 12.9) / .5); sy = 0.0
        sy = 182 * ease((t - 14.2) / 1.8) + 224 * ease((t - 17.7) / 1.0) * 0.55
        loader = 16.0 < t < 16.9; show4 = t >= 16.9
        for idx in range(16):
            c, r = idx % 4, idx // 4
            if r == 3 and not show4: continue
            x, y = gpos(c, r, sy)
            if r == 3: u = clamp(ph(16.9 + c * .12)); opc, dy = clamp(u * 1.6), (1 - u) * 26
            else: opc, dy = fade, 0
            if y > 700 or y < -240: continue
            s.append(card(P[(idx + 4) % len(P)], x, y, GW, GH, 104, op=opc, dy=dy))
        if loader:
            ly = GY + 3 * RP + 26 - sy
            s.append(''.join(f'<circle cx="{560 + (i - 1) * 22}" cy="{ly - abs(math.sin(t * 7 + i * .8)) * 10:.1f}" r="6" fill="{BRAND}"/>' for i in range(3)))
        thumb = 90 + 420 * clamp(sy / 360)
        s.append(R(1068, 90, 6, 560, 3, '#eef0fa') + R(1068, thumb, 6, 90, 3, '#b9c0e0'))
        cue = clamp((t - 13.8) / .3) * (1 - clamp((t - 18.8) / .3)); wy = (t * 3.2 % 1) * 9
        if cue > 0: s.append(f'<g opacity="{cue:.2f}" transform="translate(1030 360) scale(.78)"><circle r="30" fill="#fff" stroke="{LINE}"/>' + R(-9, -16, 18, 30, 9, 'none', INK, 2.2) + f'<circle cx="0" cy="{-9 + wy * .8:.1f}" r="2.4" fill="{BRAND}"/></g>')
    if t >= 7.9: s += hdr
    if t > 1.0 and t < 20.2: s.append(cursor(cx, cy, pr, clamp((t - 1.0) / .2) * (1 - clamp((t - 19.8) / .3)) * (0 if mode == 'inf' and t > 13.6 and False else 1)))
    lb = ''
    for (a, b, text) in [(0.3, 7.7, 'Number Pagination'), (8.1, 12.7, 'Load More'), (13.1, 20.2, 'Infinity Scroll')]:
        u = ease(clamp((t - a) / .35)) * (1 - ease((t - (b - .3)) / .3)) if a <= t <= b else 0
        if u > 0: lb += pill(text, clamp(u))
    return stage(''.join(s), lb, op, 'yourstore.com/shop')

JOBS = {'product-carousel': (carousel, CT, 12.2), 'product-grid': (grid, GT, 7.3)}
def build(slug):
    fn, dur, poster = JOBS[slug]; n = int(FPS * dur)
    with tempfile.TemporaryDirectory() as td:
        for i in range(n): cairosvg.svg2png(bytestring=fn(i / FPS).encode(), write_to=f'{td}/f{i:03d}.png', output_width=OW)
        pal = f'{td}/p.png'; c = ['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{td}/f%03d.png']
        subprocess.run(c + ['-vf', 'palettegen=max_colors=96:stats_mode=diff', pal], check=True)
        subprocess.run(c + ['-i', pal, '-lavfi', 'paletteuse=dither=bayer:bayer_scale=5', '-loop', '0', f'{OUT}/{slug}.gif'], check=True)
        subprocess.run(c + ['-c:v', 'libvpx-vp9', '-b:v', '0', '-crf', '36', '-pix_fmt', 'yuv420p', '-an', f'{OUT}/{slug}.webm'], check=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{td}/f{int(poster * FPS):03d}.png', '-q:v', '3', f'{OUT}/{slug}.poster.jpg'], check=True)
    print(slug, {e: os.path.getsize(f'{OUT}/{slug}.{e}') // 1024 for e in ('gif', 'webm', 'poster.jpg')}, 'KB')
if __name__ == '__main__':
    for s_ in (sys.argv[1:] or list(JOBS)): build(s_)
