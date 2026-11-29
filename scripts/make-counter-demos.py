"""Motion-vector demos for the two social-proof extensions (original artwork, fixed camera):
  live-visitor           : '25 people are viewing this product' -> 28 -> 33 -> 35, one step every 0.5 s
  sales-activity-counter : '33 units sold in last 24 hours'     -> 35 -> 38,      one step every 0.5 s
Usage: python3 scripts/make-counter-demos.py [live-visitor|sales-activity-counter]   (needs cairosvg, Pillow, ffmpeg)"""
import importlib.machinery, math, os, subprocess, sys, tempfile
import cairosvg
HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda n, f: importlib.machinery.SourceFileLoader(n, os.path.join(HERE, f)).load_module()
v = load('vec', 'make-vector-demos.py'); md = load('md', 'make-module-demos.py')
T, R, nav, star5, pop, ease, clamp = v.T, v.R, v.nav, v.star5, v.pop, v.ease, v.clamp
BRAND, INK, GREY, W, H = v.BRAND, v.INK, v.GREY, v.W, v.H
OUT = os.path.join(os.path.dirname(HERE), 'public', 'gifs'); FPS = 20
LIVE = dict(prod=md.P[3], url='yourstore.com/product/wireless-headphones', suffix='people are viewing this product', unit=None, T=6.0, poster=3.2,
            vals=[(0, 25), (2.0, 28), (2.5, 33), (3.0, 35)], bg='#e8f7ef', line='#b5e3c9', ink='#0b7a3b', dot='#12a150')
SALES = dict(prod=md.P[5], url='yourstore.com/product/trail-sneakers', suffix='units sold in last 24 hours', unit=None, T=5.5, poster=2.7,
             vals=[(0, 33), (2.0, 35), (2.5, 38)], bg='#fff1e4', line='#ffd0a6', ink='#b84a0c', dot='#f97316')

def eye_icon(t, c):
    blink = 1 - .85 * math.exp(-((t % 2.4 - 1.1) ** 2) / .004)           # quick blink every 2.4 s
    return (f'<g transform="scale(1 {blink:.2f})" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><path d="M-10 0 Q0 -9 10 0 Q0 9 -10 0Z"/><circle r="3" fill="#fff"/></g>')
def flame_icon(t):
    k = 1 + .06 * math.sin(t * 9); sk = 1 + .05 * math.sin(t * 7 + 1)
    return (f'<g transform="translate(0 2) scale({sk:.3f} {k:.3f})"><path d="M0 -12 C4 -6 10 -3 10 4 C10 10 5 13 0 13 C-5 13 -10 10 -10 4 C-10 0 -7 -3 -5 -7 C-4 -4 -2 -3 0 -4 C1.5 -7 0 -9 0 -12Z" fill="#fff"/><path d="M0 0 C2 3 5 4 5 8 C5 11 2.5 12 0 12 C-2.5 12 -5 11 -5 8 C-5 5 -2 3 0 0Z" fill="#f97316"/></g>')

def badge(t, c, sales):
    x0, y0, w, h = 480, 338, 372, 46
    u = pop((t - .7) / .6) if t > .7 else 0
    if u <= 0: return ''
    vals = c['vals']; idx = max(i for i, (tt, _) in enumerate(vals) if tt <= t); t0, cur = vals[idx]
    prev = vals[idx - 1][1] if idx else cur; p = ease((t - t0) / .26) if idx else 1
    s = [f'<g transform="translate({x0 + w / 2} {y0 + h / 2}) scale({u:.3f}) translate({-(x0 + w / 2)} {-(y0 + h / 2)})" opacity="{clamp(u * 1.5):.2f}">']
    for (tt, val) in vals[1:]:                                        # expanding ring on every change
        r = (t - tt) / .55
        if 0 < r < 1: s.append(R(x0 - 14 * ease(r), y0 - 14 * ease(r), w + 28 * ease(r), h + 28 * ease(r), 23 + 14 * ease(r), 'none', c['dot'], 2.5, op=(1 - r) * .55))
    s += [R(x0, y0, w, h, 23, c['bg'], c['line'], 1.5), f'<circle cx="{x0 + 26}" cy="{y0 + h / 2}" r="17" fill="{c["dot"]}"/>']
    s.append(f'<g transform="translate({x0 + 26} {y0 + h / 2})">' + (flame_icon(t) if sales else eye_icon(t, c)) + '</g>')
    tx = x0 + 54; by = y0 + h / 2 + 6
    s.append(f'<defs><clipPath id="slot"><rect x="{tx - 4}" y="{by - 21}" width="38" height="29"/></clipPath></defs><g clip-path="url(#slot)">')
    if idx and p < 1:
        s += [T(tx, by - 24 * p, str(prev), w=800, sz=19, fill=c['ink'], op=1 - p), T(tx, by + 24 * (1 - p), str(cur), w=800, sz=19, fill=c['ink'], op=p)]
    else: s.append(T(tx, by, str(cur), w=800, sz=19, fill=c['ink']))
    s.append('</g>')
    s.append(T(tx + 30, by, c['suffix'], w=600, sz=15, fill=INK))
    if not sales: s.append(f'<circle cx="{x0 + w - 24}" cy="{y0 + h / 2}" r="{4.5 + 1.5 * math.sin(t * 6):.2f}" fill="{c["dot"]}"/><circle cx="{x0 + w - 24}" cy="{y0 + h / 2}" r="{9 + 3 * (t * 1.6 % 1):.1f}" fill="none" stroke="{c["dot"]}" stroke-width="1.6" opacity="{.5 * (1 - t * 1.6 % 1):.2f}"/>')
    for (tt, val) in vals[1:]:                                        # floating +N chip
        r = (t - tt) / .9
        if 0 < r < 1:
            d = val - vals[[q for q, _ in vals].index(tt) - 1][1]; fy = y0 - 8 - 22 * ease(r)
            s.append(f'<g opacity="{min(1, r * 6) * (1 - clamp((r - .6) / .4)):.2f}">' + R(x0 + w - 78, fy - 14, 50, 26, 13, c['dot']) + T(x0 + w - 53, fy + 5, f'+{d}', 'middle', 800, '#fff', 14) + '</g>')
    return ''.join(s) + '</g>'

def scene(t, c, sales):
    name, kind, price, tint, col, dk = c['prod']; op = ease(t / .4) * (1 - ease((t - (c['T'] - .5)) / .5)); bob = 3 * math.sin(t * 2.2)
    s = [nav(), R(72, 156, 368, 320, 22, tint), md.art(kind, 256, 314 + bob, 1.55, col, dk), R(480, 160, 120, 8, 4, '#cbd0e6'), T(480, 208, name, w=800, sz=30, ls=-.8)]
    s += [star5(486 + i * 17, 232, '#f5a524' if i < 4 else '#d8dcec') for i in range(5)] + [T(580, 237, '(128 reviews)', fill=GREY, sz=13)]
    s += [T(480, 282, f'${price}.00', w=800, sz=29, fill=BRAND), T(480, 312, 'Designed for everyday comfort and style.', fill=GREY, sz=14)]
    s += [badge(t, c, sales), R(480, 404, 48, 48, 12, '#f3f4fb'), T(504, 434, '1', 'middle', 600, GREY, 16), R(540, 404, 230, 48, 14, BRAND), T(655, 434, 'Add to cart', 'middle', 700, '#fff', 15), T(480, 486, 'Free shipping over $50  ·  30-day returns', fill=GREY, sz=13)]
    return v.stage(''.join(s), [(c['url'], 1)], op)

JOBS = {'live-visitor': (LIVE, False), 'sales-activity-counter': (SALES, True)}
def build(slug):
    c, sales = JOBS[slug]; n = int(FPS * c['T'])
    with tempfile.TemporaryDirectory() as td:
        for i in range(n): cairosvg.svg2png(bytestring=scene(i / FPS, c, sales).encode(), write_to=f'{td}/f{i:03d}.png', output_width=W)
        pal = f'{td}/p.png'; cm = ['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{td}/f%03d.png']
        subprocess.run(cm + ['-vf', 'palettegen=max_colors=96:stats_mode=diff', pal], check=True)
        subprocess.run(cm + ['-i', pal, '-lavfi', 'paletteuse=dither=bayer:bayer_scale=5', '-loop', '0', f'{OUT}/{slug}.gif'], check=True)
        subprocess.run(cm + ['-c:v', 'libvpx-vp9', '-b:v', '0', '-crf', '34', '-pix_fmt', 'yuv420p', '-an', f'{OUT}/{slug}.webm'], check=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{td}/f{int(c["poster"] * FPS):03d}.png', '-q:v', '3', f'{OUT}/{slug}.poster.jpg'], check=True)
    print(slug, {e: os.path.getsize(f'{OUT}/{slug}.{e}') // 1024 for e in ('gif', 'webm', 'poster.jpg')}, 'KB')
if __name__ == '__main__':
    for s_ in (sys.argv[1:] or list(JOBS)): build(s_)
