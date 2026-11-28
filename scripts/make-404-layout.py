"""404 page layout - animated vector preview (original artwork, generic 'YourBrand' placeholder text).
Usage: python3 scripts/make-404-layout.py [out_dir]   (needs cairosvg, Pillow, ffmpeg)
Story (6 s, seamless loop): cart-planet bobs between two 4s while a magnifier orbits; the visitor types in the search bar,
helpful-link chips pop in, a cursor clicks "Back to home" (press + ripple), then the content fades for the loop."""
import math, os, subprocess, sys, tempfile
import cairosvg
from PIL import ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'public', 'gifs')
W, H, FPS, T = 960, 612, 20, 6.0
BRAND, INK, GREY, LINE, TINT = '#2130b7', '#0e1330', '#5b6280', '#e4e7f5', '#eef1ff'
FD = '/usr/share/fonts/opentype/inter/'
f_reg = ImageFont.truetype(FD + 'Inter-Regular.otf', 16); f_semi = ImageFont.truetype(FD + 'Inter-SemiBold.otf', 13)
clamp = lambda x: min(1, max(0, x)); ease = lambda x: (lambda c: c * c * (3 - 2 * c))(clamp(x))
def pop(u):
    if u <= 0: return 0
    if u >= .5: return 1
    x = u / .5; c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
QUERY = 'product grid'
CHIPS = [('Home', 0), ('Extensions', 0), ('Pricing', 0), ('Docs', 0)]
def star(x, y, s, op):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 -10 L2.4 -2.4 L10 0 L2.4 2.4 L0 10 L-2.4 2.4 L-10 0 L-2.4 -2.4Z" fill="#7683f2" opacity="{op:.2f}"/>'
def magnifier(x, y):
    return f'<g transform="translate({x:.1f} {y:.1f})"><circle r="17" fill="#fff" fill-opacity=".4" stroke="{INK}" stroke-width="4.5"/><line x1="12" y1="12" x2="28" y2="28" stroke="{INK}" stroke-width="6" stroke-linecap="round"/></g>'

def frame(t):
    p = t / T; bob = math.sin(2 * math.pi * p); th = 2 * math.pi * p
    fade = 1 - ease((t - 5.55) / .4)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8ecff"/><stop offset="1" stop-color="#f7f8ff"/></linearGradient>'
         '<linearGradient id="pl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4b5ad6"/><stop offset="1" stop-color="#2130b7"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
         f'<rect x="40" y="42" width="880" height="544" rx="18" fill="{BRAND}" opacity=".08"/><rect x="40" y="34" width="880" height="544" rx="18" fill="#fff" stroke="{LINE}"/>',
         # chrome
         '<circle cx="68" cy="56" r="6" fill="#fca5a5"/><circle cx="88" cy="56" r="6" fill="#fcd34d"/><circle cx="108" cy="56" r="6" fill="#86efac"/>',
         f'<rect x="140" y="45" width="420" height="22" rx="11" fill="#f3f4fb"/><text x="156" y="60" font-family="Inter" font-size="12" fill="{GREY}">yourstore.com/old-page</text>',
         '<rect x="486" y="48" width="64" height="16" rx="8" fill="#fee2e2"/><text x="518" y="60" text-anchor="middle" font-family="Inter" font-weight="700" font-size="10" fill="#dc2626">404</text>',
         # nav
         f'<circle cx="72" cy="105" r="10" fill="{BRAND}"/><rect x="90" y="100" width="74" height="10" rx="5" fill="{INK}"/>',
         *[f'<rect x="{x}" y="101" width="{w}" height="8" rx="4" fill="#cbd0e6"/>' for x, w in [(330, 52), (402, 52), (474, 40), (534, 46)]],
         f'<rect x="790" y="92" width="100" height="26" rx="13" fill="{BRAND}"/><rect x="812" y="102" width="56" height="7" rx="3.5" fill="#fff" opacity=".85"/>',
         f'<line x1="40" y1="134" x2="920" y2="134" stroke="#eef0fa"/>']
    # ---- right illustration
    cx, cy = 700, 300 + bob * 8
    s.append(f'<ellipse cx="700" cy="458" rx="{92 - bob * 8:.1f}" ry="10" fill="{INK}" opacity="{.07 - bob * .015:.3f}"/>')
    s.append(f'<ellipse cx="700" cy="300" rx="160" ry="54" fill="none" stroke="#c6cdff" stroke-width="2" stroke-dasharray="3 9" stroke-linecap="round"/>')
    for x, d in [(580, 1), (820, -1)]:
        s.append(f'<text x="{x}" y="{372 - d * bob * 6:.1f}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="196" fill="#dfe4ff">4</text>')
    mx, my = 700 + 160 * math.cos(th), 300 + 54 * math.sin(th); back = math.sin(th) < 0
    if back: s.append(magnifier(mx, my))
    s.append(f'<circle cx="{cx}" cy="{cy:.1f}" r="80" fill="url(#pl)"/><circle cx="{cx}" cy="{cy:.1f}" r="64" fill="none" stroke="#fff" stroke-width="2" opacity=".25"/>')
    s.append(f'<g transform="translate({cx} {cy:.1f}) scale(1.9)" fill="none" stroke="#fff" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"><path d="M-24 -17 h8 l6 25 h30 l5 -19 h-39"/><circle cx="-6" cy="17" r="3.6" fill="#fff"/><circle cx="19" cy="17" r="3.6" fill="#fff"/></g>')
    if not back: s.append(magnifier(mx, my))
    for (x, y, ph, rot) in [(588, 196, 0, -12), (830, 214, 2.1, 10), (636, 430, 4.2, 8)]:
        by = math.sin(2 * math.pi * p + ph) * 8
        s.append(f'<g transform="translate({x} {y + by:.1f}) rotate({rot})"><rect x="-22" y="-14" width="44" height="28" rx="7" fill="#fff" stroke="{BRAND}" stroke-width="2"/><circle cx="-12" cy="0" r="2.4" fill="{BRAND}"/><text x="6" y="6" text-anchor="middle" font-family="Inter" font-weight="800" font-size="17" fill="{BRAND}">?</text></g>')
    for i, (x, y) in enumerate([(540, 250), (870, 330), (760, 190), (610, 330), (850, 420)]):
        k = .5 + .5 * math.sin(2 * math.pi * (t / 3) + i * 1.3); s.append(star(x, y, .45 + .5 * k, .35 + .65 * k))
    # ---- left content
    s.append(f'<rect x="72" y="158" width="100" height="26" rx="13" fill="{TINT}"/><text x="122" y="175.5" text-anchor="middle" font-family="Inter" font-weight="700" font-size="11" letter-spacing="1.2" fill="{BRAND}">ERROR 404</text>')
    s.append(f'<text x="70" y="236" font-family="Inter" font-weight="800" font-size="48" letter-spacing="-1.4" fill="{INK}">This page</text><text x="70" y="288" font-family="Inter" font-weight="800" font-size="48" letter-spacing="-1.4" fill="{BRAND}">wandered off.</text>')
    s.append(f'<text x="72" y="322" font-family="Inter" font-size="15" fill="{GREY}">The link may be broken or the page has moved.</text><text x="72" y="344" font-family="Inter" font-size="15" fill="{GREY}">Search below or jump to a popular page.</text>')
    n = int(clamp((t - .8) / 1.5) * len(QUERY)); typed = QUERY[:n]; focus = .8 < t < 5.5
    s.append(f'<rect x="72" y="366" width="400" height="48" rx="24" fill="#fff" stroke="{BRAND if focus else "#cbd0e6"}" stroke-width="2"/>')
    s.append(f'<circle cx="99" cy="388" r="7" fill="none" stroke="{GREY}" stroke-width="2"/><line x1="104" y1="393" x2="110" y2="399" stroke="{GREY}" stroke-width="2" stroke-linecap="round"/>')
    if not typed and t > .3: s.append(f'<text x="124" y="395" font-family="Inter" font-size="16" fill="#a3a9c2">Search the site…</text>')
    tw = f_reg.getlength(typed)
    s.append(f'<g opacity="{fade:.2f}"><text x="124" y="395" font-family="Inter" font-size="16" fill="{INK}">{typed}</text></g>')
    if focus and int(t * 2.4) % 2 == 0: s.append(f'<rect x="{125 + tw:.1f}" y="378" width="2" height="22" rx="1" fill="{BRAND}"/>')
    x = 72
    for i, (lab, _) in enumerate(CHIPS):
        w = f_semi.getlength(lab) + 28; u = pop(t - (2.9 + i * .18)) * fade
        if u > 0: s.append(f'<g transform="translate({x + w / 2:.1f} 448) scale({u:.3f})" opacity="{clamp(u):.2f}"><rect x="{-w / 2:.1f}" y="-15" width="{w:.1f}" height="30" rx="15" fill="{TINT}"/><text y="5" text-anchor="middle" font-family="Inter" font-weight="600" font-size="13" fill="{BRAND}">{lab}</text></g>')
        x += w + 10
    press = 4.8 < t < 4.95; bs = .96 if press else 1
    s.append(f'<g transform="translate(157 504) scale({bs})"><rect x="-85" y="-24" width="170" height="48" rx="24" fill="{BRAND}"/><text y="5.5" text-anchor="middle" font-family="Inter" font-weight="700" font-size="15" fill="#fff">Back to home</text></g>')
    s.append(f'<text x="262" y="510" font-family="Inter" font-weight="600" font-size="14" fill="{BRAND}">Contact support →</text>')
    # ripple + cursor
    if 4.85 < t < 5.5:
        r = (t - 4.85) / .65; s.append(f'<circle cx="150" cy="506" r="{12 + 70 * ease(r):.1f}" fill="none" stroke="{BRAND}" stroke-width="3" opacity="{(1 - r) * .7:.2f}"/>')
    if 3.5 < t < 5.75:
        k = ease((t - 3.5) / 1.2); curx = 430 + (150 - 430) * k; cury = 470 + (506 - 470) * k - math.sin(k * math.pi) * 30
        op = clamp((t - 3.5) / .2) * (1 - clamp((t - 5.5) / .25))
        s.append(f'<g transform="translate({curx:.1f} {cury:.1f}) scale({.88 if press else 1})" opacity="{op:.2f}"><path d="M0 0 L0 22 L5.5 16.5 L9.5 26 L14 24 L10 15 L17.5 15Z" fill="{INK}" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></g>')
    s.append('</svg>')
    return '\n'.join(s)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); n = int(FPS * T)
    with tempfile.TemporaryDirectory() as td:
        for i in range(n): cairosvg.svg2png(bytestring=frame(i / FPS).encode(), write_to=f'{td}/f{i:03d}.png', output_width=W)
        pal = f'{td}/p.png'; common = ['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{td}/f%03d.png']
        subprocess.run(common + ['-vf', 'palettegen=max_colors=96:stats_mode=diff', pal], check=True)
        subprocess.run(common + ['-i', pal, '-lavfi', 'paletteuse=dither=bayer:bayer_scale=5', '-loop', '0', f'{OUT}/404-layout.gif'], check=True)
        subprocess.run(common + ['-c:v', 'libvpx-vp9', '-b:v', '0', '-crf', '34', '-pix_fmt', 'yuv420p', '-an', f'{OUT}/404-layout.webm'], check=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{td}/f{int(4.4 * FPS):03d}.png', '-q:v', '3', f'{OUT}/404-layout.poster.jpg'], check=True)
    for e in ('gif', 'webm', 'poster.jpg'): print(e, os.path.getsize(f'{OUT}/404-layout.{e}') // 1024, 'KB')
