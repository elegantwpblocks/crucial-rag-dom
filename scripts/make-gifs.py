"""Generate motion GIFs (cursor glide -> click ripple -> highlight) from the static screenshots.
Usage: python3 scripts/make-gifs.py   (needs Pillow + ffmpeg). Targets are full-res pixel coords of the CTA."""
import math, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{ROOT}/public/images"; OUT = f"{ROOT}/public/gifs"
BRAND = (33, 48, 183)
# slug: (file, target_x, target_y, zoom_on_target)
JOBS = {
 'buy-now': ('features/04-buy-now.png', 1295, 533, 1.5),
 'variation-swatches': ('features/05-variation-swatches.png', 1100, 381, 1.6),
 'price-drop-notifier': ('features/06-price-drop-notifier.png', 905, 786, 1.5),
 'product-stock-notifier': ('features/07-product-stock-notifier.png', 819, 481, 1.6),
 'live-visitor': ('features/08-live-visitor.png', 905, 590, 1.5),
 'sales-activity-counter': ('features/09-sales-activity-counter.png', 905, 500, 1.5),
 'quantity-progress-bar': ('features/10-quantity-progress-bar.png', 848, 567, 1.5),
 'sticky-product': ('features/11-sticky-product.png', 1343, 852, 1.4),
 'free-shipping-threshold': ('features/12-free-shipping-threshold.png', 905, 486, 1.5),
 'share-cart': ('features/13-share-cart.png', 1324, 267, 1.6),
 'call-request': ('features/14-call-request.png', 1057, 757, 1.5),
 'product-grid': ('modules/01-product-grid-frontend.png', 1112, 405, 1.8),
 'product-carousel': ('modules/02-product-carousel-frontend.png', 172, 233, 1.8),
}
def ease(t): return t*t*(3-2*t)
def cursor_sprite(s=3):
    n = 28*s; im = Image.new('RGBA', (n, n)); d = ImageDraw.Draw(im)
    pts = [(2,2),(2,21),(7,16),(11,25),(15,23),(11,15),(18,15)]
    pts = [(x*s, y*s) for x, y in pts]
    d.polygon(pts, fill=(14,19,48,255), outline=(255,255,255,255)); d.line(pts+[pts[0]], fill=(255,255,255,255), width=2*s)
    return im.resize((28, 28), Image.LANCZOS)
CUR = cursor_sprite()
def render(slug, f, tx, ty, zoom, W=720, fps=15, secs=4):
    src = Image.open(f"{IMG}/{f}").convert('RGB'); sw, sh = src.size
    H = round(W*sh/sw); n = int(fps*secs); frames = []
    sx, sy = 0.18*sw, 0.9*sh        # cursor start (full-res)
    for i in range(n):
        t = i/(n-1)
        move = ease(min(1, max(0, (t-.12)/.38)))                    # 12-50% glide
        z = 1 + (zoom-1)*ease(min(1, max(0, (t-.05)/.45))) - (zoom-1)*ease(min(1, max(0, (t-.88)/.12)))
        cx = sx+(tx-sx)*move; cy = sy+(ty-sy)*move - math.sin(move*math.pi)*0.06*sh   # arc path
        press = 1 if .52 < t < .60 else 0
        vw, vh = sw/z, sh/z                                         # viewport centred between centre & target
        fx = (0.5*sw)*(1-ease(min(1,max(0,(t-.05)/.45))))+tx*ease(min(1,max(0,(t-.05)/.45)))
        fy = (0.5*sh)*(1-ease(min(1,max(0,(t-.05)/.45))))+ty*ease(min(1,max(0,(t-.05)/.45)))
        if t > .88: k = ease((t-.88)/.12); fx, fy = fx+(0.5*sw-fx)*k, fy+(0.5*sh-fy)*k
        x0 = min(max(fx-vw/2, 0), sw-vw); y0 = min(max(fy-vh/2, 0), sh-vh)
        fr = src.crop((int(x0), int(y0), int(x0+vw), int(y0+vh))).resize((W, H), Image.LANCZOS).convert('RGBA')
        px, py = (cx-x0)/vw*W, (cy-y0)/vh*H
        ov = Image.new('RGBA', fr.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
        if t >= .52:                                                # click ripple + target glow
            r = (t-.52)/.30
            if r < 1:
                rad = 10+70*ease(r); a = int(190*(1-r))
                d.ellipse((px-rad, py-rad, px+rad, py+rad), outline=BRAND+(a,), width=4)
                d.ellipse((px-rad*.5, py-rad*.5, px+rad*.5, py+rad*.5), fill=BRAND+(int(a*.25),))
        fr = Image.alpha_composite(fr, ov)
        s = .85 if press else 1; cur = CUR.resize((int(28*s*1.4), int(28*s*1.4)), Image.LANCZOS)
        sh_ = Image.new('RGBA', fr.size, (0,0,0,0)); sh_.paste(cur, (int(px)+2, int(py)+3), cur)
        fr.alpha_composite(sh_.filter(ImageFilter.GaussianBlur(2)).point(lambda v: v//3)); fr.alpha_composite(cur, (int(px), int(py)))
        frames.append(fr.convert('RGB'))
    with tempfile.TemporaryDirectory() as td:
        for i, fr in enumerate(frames): fr.save(f"{td}/f{i:03d}.png")
        pal = f"{td}/p.png"
        subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(fps),'-i',f'{td}/f%03d.png','-vf','palettegen=max_colors=64:stats_mode=diff',pal], check=True)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(fps),'-i',f'{td}/f%03d.png','-i',pal,'-lavfi','paletteuse=dither=bayer:bayer_scale=5','-loop','0',f'{OUT}/{slug}.gif'], check=True)
        frames[int(n*.45)].save(f"{OUT}/{slug}.poster.jpg", quality=82)
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for slug, job in JOBS.items(): render(slug, *job); print('ok', slug, os.path.getsize(f"{OUT}/{slug}.gif")//1024, 'KB')
