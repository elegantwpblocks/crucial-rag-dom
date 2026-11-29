"""Product card layout tutorial video (real screenshots, not vector art).
Flow per layout: click 'Card Layout' select (right sidebar) -> choose Card N -> layout switches -> cursor hovers each product card.
Usage: python3 make-card-tutorial.py <screenshots_dir> <out_dir> [--frames A:B]"""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

SRC = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'tut-out'
VW, VH, FPS = 1280, 720, 30
W0, H0, PAD = 1720, 740, 220
INTRO, CYC, OUTRO = 3.2, 6.8, 3.6
N = 7
TOTAL = INTRO + CYC * N + OUTRO
ACC, INK, GREY = (74, 74, 219), (23, 24, 50), (107, 114, 128)
UI_ACC, UI_INK = (66, 98, 238), (38, 42, 64)
COLX = [(51, 335), (356, 640), (660, 945), (965, 1250)]
TOP = 28
BOTTOMS = {1: [632] * 4, 2: [574] * 4, 3: [312] * 4, 4: [490] * 4, 5: [464] * 4, 6: [612, 612, 476, 476], 7: [636] * 4}
SEL = (1469, 132, 1715, 158); LIST_TOP, ITEM_H = 160, 26
FP = '/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'
UIF = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
_fc = {}
def font(path, size):
    k = (path, int(size))
    if k not in _fc: _fc[k] = ImageFont.truetype(path, int(size))
    return _fc[k]

def clamp(x, a=0.0, b=1.0): return min(b, max(a, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k
def track(kf, t):
    """kf: [(time, value-tuple)]; smoothstep between consecutive keys, hold outside."""
    if t <= kf[0][0]: return kf[0][1]
    for (t0, v0), (t1, v1) in zip(kf, kf[1:]):
        if t <= t1:
            k = ease((t - t0) / max(1e-6, t1 - t0)); return tuple(lerp(a, b, k) for a, b in zip(v0, v1))
    return kf[-1][1]

# ------------------------------------------------------------------ assets
OFFS = {int(k): v for k, v in json.load(open('tut/offs.json')).items()} if os.path.exists('tut/offs.json') else None
_IM = {}
def aligned(i):
    if i not in _IM:
        im = Image.open(f'tut/al{i}.png').convert('RGB'); can = Image.new('RGB', (W0 + 2 * PAD, H0 + 2 * PAD), (255, 255, 255)); can.paste(im, (PAD, PAD)); _IM[i] = can
    return _IM[i]

# ------------------------------------------------------------------ camera + cursor timeline
OVER = (860.0, 368.0, 1720.0)
SIDE = (1340.0, 190.0, 760.0)
def card_rect(layout, k): x0, x1 = COLX[k]; return (x0, TOP, x1, BOTTOMS[layout][k])
def hover_cam(layout, k):
    x0, y0, x1, y1 = card_rect(layout, k); h = y1 - y0; w = clamp(h * 1.9, 800, 1280); vh = w * 9 / 16
    cx = clamp((x0 + x1) / 2, w / 2, W0 - w / 2); cy = (y0 + y1) / 2 if vh >= h + 40 else y0 + vh / 2 - 20
    return (cx, cy, w)
def hover_pt(layout, k): x0, y0, x1, y1 = card_rect(layout, k); return ((x0 + x1) / 2 + 6, 178.0)
def opt_pt(i): return (1585.0, LIST_TOP + 4 + ITEM_H * (i - 1) + ITEM_H / 2)

def build_tracks():
    cam, cur = [(0.0, (OVER[0], OVER[1], OVER[2] * .97)), (INTRO, OVER)], [(0.0, (1000.0, 420.0)), (INTRO, (1000.0, 420.0))]
    for i in range(1, N + 1):
        t0 = INTRO + (i - 1) * CYC; s0 = t0 + 2.9
        cam += [(t0 + .9, SIDE), (t0 + 2.0, SIDE), (t0 + 2.9, OVER)]
        cur += [(t0 + .9, (1610.0, 146.0)), (t0 + 1.2, (1610.0, 146.0)), (t0 + 1.9, opt_pt(i)), (t0 + 2.3, opt_pt(i))]
        for k in range(4):
            sk = s0 + .85 * k; cam += [(sk + .4, hover_cam(i, k)), (sk + .85, hover_cam(i, k))] if k < 3 else [(sk + .4, hover_cam(i, k)), (sk + .75, hover_cam(i, k))]
            cur += [(sk + .35, hover_pt(i, k)), (sk + .85, hover_pt(i, k))]
        cam += [(t0 + CYC, OVER)]; cur += [(t0 + CYC - .001, hover_pt(i, 3))]
    end = INTRO + CYC * N
    cam += [(end + .6, OVER)]; cur += [(end + .6, (1000.0, 420.0))]
    # drop non-increasing keys
    def clean(kf):
        out = [kf[0]]
        for t, v in kf[1:]:
            if t > out[-1][0] + 1e-4: out.append((t, v))
        return out
    return clean(cam), clean(cur)
CAM, CUR = build_tracks()

def cycle(t):
    if t < INTRO or t >= INTRO + CYC * N: return None, 0
    i = int((t - INTRO) // CYC) + 1; return i, t - (INTRO + (i - 1) * CYC)

def applied_layout(t):
    """(from, to, crossfade k)"""
    cur = 1; nxt = 1; k = 1.0
    for i in range(1, N + 1):
        ts = INTRO + (i - 1) * CYC + 1.95
        if t >= ts: cur = i
        if ts <= t < ts + .35: nxt, cur, k = i, (i - 1 if i > 1 else 1), (t - ts) / .35; return cur, nxt, ease(k)
    return cur, cur, 1.0

# ------------------------------------------------------------------ drawing helpers (2x overlay)
class Ov:
    def __init__(self, cam):
        self.cx, self.cy, self.w = cam; self.s = VW / self.w; self.x0 = self.cx - self.w / 2; self.y0 = self.cy - (self.w * 9 / 16) / 2
        self.im = Image.new('RGBA', (VW * 2, VH * 2), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.im)
    def X(self, x): return (x - self.x0) * self.s * 2
    def Y(self, y): return (y - self.y0) * self.s * 2
    def box(self, b): return [self.X(b[0]), self.Y(b[1]), self.X(b[2]), self.Y(b[3])]
    def rr(self, b, r, fill=None, outline=None, width=1): self.d.rounded_rectangle(self.box(b), r * self.s * 2, fill=fill, outline=outline, width=max(1, int(width * 2)))
    def rr_screen(self, b, r, fill=None, outline=None, width=1): self.d.rounded_rectangle([v * 2 for v in b], r * 2, fill=fill, outline=outline, width=max(1, int(width * 2)))
    def text(self, xy, s, f, fill, anchor='la'): self.d.text(xy, s, font=f, fill=fill, anchor=anchor)

def shadow_layer(b, r, blur, alpha, dy=6):
    from PIL import ImageFilter
    l = Image.new('RGBA', (VW * 2, VH * 2), (0, 0, 0, 0)); ImageDraw.Draw(l).rounded_rectangle([b[0] * 2, (b[1] + dy) * 2, b[2] * 2, (b[3] + dy) * 2], r * 2, fill=(30, 35, 80, alpha))
    return l.filter(ImageFilter.GaussianBlur(blur * 2))

def draw_cursor(ov, x, y, press):
    sc = 1.25 * (.88 if press else 1)
    pts = [(2, 2), (2, 24), (8, 18), (12, 28), (17, 26), (13, 17), (21, 17)]
    sh = [((x + (px - 2) * sc + 2) * 2, (y + (py - 2) * sc + 3) * 2) for px, py in pts]; ov.d.polygon(sh, fill=(0, 0, 0, 60))
    pp = [((x + (px - 2) * sc) * 2, (y + (py - 2) * sc) * 2) for px, py in pts]; ov.d.polygon(pp, fill=(20, 22, 40, 255), outline=(255, 255, 255, 255), width=3)

def caption(ov, text, step, alpha):
    if alpha <= 0: return
    f = font(FP % 'Medium' if os.path.exists(FP % 'Medium') else FP % 'Regular', 22 * 2); tw = ov.d.textlength(text, font=f) / 2; w = tw + 96; x0 = (VW - w) / 2; y0 = 636; h = 52
    a = int(255 * alpha)
    layer = shadow_layer((x0, y0, x0 + w, y0 + h), 26, 10, int(70 * alpha)); ov.im.alpha_composite(layer); ov.d = ImageDraw.Draw(ov.im)
    ov.rr_screen((x0, y0, x0 + w, y0 + h), 26, (255, 255, 255, a), (225, 228, 244, a), 1.5)
    ov.d.ellipse([(x0 + 10) * 2, (y0 + 9) * 2, (x0 + 44) * 2, (y0 + 43) * 2], fill=ACC + (a,)); ov.text(((x0 + 27) * 2, (y0 + 26) * 2), str(step), font(FP % 'Bold', 19 * 2), (255, 255, 255, a), 'mm')
    ov.text(((x0 + 56) * 2, (y0 + 27) * 2), text, f, INK + (a,), 'lm')

def pop(u):
    if u <= 0: return 0
    if u >= 1: return 1
    c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2

# ------------------------------------------------------------------ frame
def frame(t):
    cam = track(CAM, t); cur = track(CUR, t); ov = Ov(cam)
    a, b, k = applied_layout(t)
    s, x0, y0 = ov.s, ov.x0, ov.y0; box = (x0 + PAD, y0 + PAD, x0 + PAD + ov.w, y0 + PAD + ov.w * 9 / 16)
    base = aligned(a).resize((VW, VH), Image.LANCZOS, box=box)
    if k < 1.0: base = Image.blend(base, aligned(b).resize((VW, VH), Image.LANCZOS, box=box), k)
    i, u = cycle(t); layout = b
    # refresh flash on switch
    if i is not None and 1.95 <= u < 2.35:
        fl = Image.new('RGB', (VW, VH), (255, 255, 255)); base = Image.blend(base, fl, .35 * math.sin(math.pi * (u - 1.95) / .4))
    base = base.convert('RGBA')
    # ---- spotlight on hovered card
    if i is not None:
        s0 = 2.9
        for kk in range(4):
            sk = s0 + .85 * kk; hl = ease((u - sk - .2) / .3) * (1 - ease((u - sk - .72) / .2)) if kk < 3 else ease((u - sk - .2) / .3) * (1 - ease((u - sk - .62) / .2))
            if hl > 0:
                r = card_rect(layout, kk); r = (r[0] - 2, r[1] - 2, r[2] + 2, r[3] + 2)
                sc = Image.new('RGBA', (VW * 2, VH * 2), (24, 28, 60, int(58 * hl))); ImageDraw.Draw(sc).rounded_rectangle(ov.box(r), 12 * s * 2, fill=(0, 0, 0, 0))
                base.alpha_composite(sc.resize((VW, VH), Image.LANCZOS))
                ov.rr((r[0] - 3, r[1] - 3, r[2] + 3, r[3] + 3), 14, None, (74, 74, 219, int(60 * hl)), 8); ov.rr(r, 12, None, ACC + (int(255 * hl),), 3)
    # ---- dropdown
    if i is not None and .9 <= u < 2.15:
        o = ease((u - .9) / .2) * (1 - ease((u - 1.95) / .2)) if u > 1.9 else ease((u - .9) / .2)
        if o > 0:
            ov.rr((SEL[0] - 2, SEL[1] - 2, SEL[2] + 2, SEL[3] + 2), 8, None, UI_ACC + (int(255 * min(1, o * 2)),), 2)
            lb = (SEL[0], LIST_TOP, SEL[2], LIST_TOP + 8 + ITEM_H * N); ov.im.alpha_composite(shadow_layer(ov.box(lb) and [v / 2 for v in ov.box(lb)], 6 * s, 8, int(60 * o), 5)); ov.d = ImageDraw.Draw(ov.im)
            ov.rr(lb, 6, (255, 255, 255, int(255 * o)), (200, 204, 222, int(255 * o)), 1.2)
            hov = None
            if cur[0] >= SEL[0] and cur[1] >= LIST_TOP + 4: hov = int((cur[1] - LIST_TOP - 4) // ITEM_H) + 1
            fi = font(UUF if False else UIF, 13 * s * 2)
            for n in range(1, N + 1):
                yy = LIST_TOP + 4 + ITEM_H * (n - 1); sel = n == hov; prev = n == (a if a else 1)
                if sel: ov.rr((SEL[0] + 3, yy, SEL[2] - 3, yy + ITEM_H), 4, UI_ACC + (int(255 * o),))
                elif prev: ov.rr((SEL[0] + 3, yy, SEL[2] - 3, yy + ITEM_H), 4, (232, 234, 242, int(255 * o)))
                ov.text((ov.X(SEL[0] + 14), ov.Y(yy + ITEM_H / 2)), f'Card {n}', fi, ((255, 255, 255) if sel else UI_INK) + (int(255 * o),), 'lm')
    # ---- chip + dots + caption
    chip_k = a if k >= 1 else b
    if t >= INTRO - .2:
        al = ease((t - INTRO + .2) / .4) * (1 - ease((t - (INTRO + CYC * N) - .1) / .4))
        txt = f'Card Layout  ·  Card {chip_k}'; f = font(FP % 'Bold', 20 * 2); w = ov.d.textlength(txt, font=f) / 2 + 40
        pp = 1 + .08 * math.sin(math.pi * clamp((u - 2.0) / .35)) if i is not None and 2.0 < u < 2.35 else 1
        cx0, cy0 = 28, 22; ov.rr_screen((cx0, cy0, cx0 + w * pp, cy0 + 40), 20, ACC + (int(255 * al),))
        ov.text(((cx0 + 20) * 2, (cy0 + 21) * 2), txt, f, (255, 255, 255, int(255 * al)), 'lm')
        for n in range(1, N + 1):
            cxn = VW - 30 - (N - n) * 22; cyn = 42; done = chip_k >= n and t >= INTRO + 2.3
            cur_on = n == chip_k
            ov.d.ellipse([(cxn - 7) * 2, (cyn - 7) * 2, (cxn + 7) * 2, (cyn + 7) * 2], fill=(ACC if done else (205, 208, 232)) + (int(255 * al),))
            if cur_on and done: ov.d.ellipse([(cxn - 11) * 2, (cyn - 11) * 2, (cxn + 11) * 2, (cyn + 11) * 2], outline=ACC + (int(160 * al),), width=3)
    if i is not None:
        if u < 2.3: txt1 = f'Open the “Card Layout” select and choose “Card {i}”'; al1 = ease(u / .3) * (1 - ease((u - 2.0) / .3)); cap = (txt1, al1)
        else: cap = (f'Card {i} is applied — hover over each product card', ease((u - 2.3) / .3) * (1 - ease((u - CYC + .5) / .4)))
        caption(ov, cap[0], i, cap[1])
    # ---- cursor + ripple
    show_cur = t > .6 and t < INTRO + CYC * N + .3
    if show_cur:
        cx_, cy_ = ov.X(cur[0]) / 2, ov.Y(cur[1]) / 2; ca = 1.0
        press = False
        if i is not None:
            for tc in (.9, 1.9):
                if 0 <= u - tc < .5:
                    r = (u - tc) / .5; ov.d.ellipse([(cx_ - 8 - 30 * ease(r)) * 2, (cy_ - 8 - 30 * ease(r)) * 2, (cx_ + 8 + 30 * ease(r)) * 2, (cy_ + 8 + 30 * ease(r)) * 2], outline=ACC + (int(230 * (1 - r)),), width=4)
                if 0 <= u - tc < .12: press = True
        draw_cursor(ov, cx_, cy_, press)
    # ---- intro / outro scrim
    if t < INTRO:
        al = 1 - ease((t - 2.3) / .8); ov.d.rectangle([0, 0, VW * 2, VH * 2], fill=(255, 255, 255, int(235 * al)))
        tp = ease((t - .2) / .5); f1 = font(FP % 'Bold', 66 * 2); f2 = font(FP % 'Regular', 28 * 2)
        ov.text((VW, (330 - 14 * (1 - tp)) * 2), 'Product Card Layouts', f1, INK + (int(255 * tp * al),), 'mm')
        ov.text((VW, 400 * 2), 'Visual Builder tutorial  ·  Card 1 – Card 7', f2, GREY + (int(255 * ease((t - .6) / .5) * al),), 'mm')
        ov.rr_screen((VW / 2 - 60, 440, VW / 2 + 60, 446), 3, ACC + (int(255 * tp * al),))
    if t > INTRO + CYC * N:
        e = t - INTRO - CYC * N; al = ease(e / .6); ov.d.rectangle([0, 0, VW * 2, VH * 2], fill=(255, 255, 255, int(240 * al)))
        tp = ease((e - .1) / .5); f1 = font(FP % 'Bold', 56 * 2); f2 = font(FP % 'Regular', 26 * 2)
        ov.text((VW, (320 - 12 * (1 - tp)) * 2), '7 card layouts, one setting', f1, INK + (int(255 * tp),), 'mm')
        ov.text((VW, 388 * 2), 'General Settings  >  Card Layout  >  Card 1 – Card 7', f2, GREY + (int(255 * ease((e - .5) / .5)),), 'mm')
        for n in range(1, N + 1):
            cxn = VW / 2 + (n - 4) * 46; ov.d.ellipse([(cxn - 14) * 2, 440 * 2 - 28, (cxn + 14) * 2, 440 * 2 + 28], fill=ACC + (int(255 * ease((e - .8 - .08 * n) / .3)),))
            ov.text((cxn * 2, 440 * 2), str(n), font(FP % 'Bold', 15 * 2), (255, 255, 255, int(255 * ease((e - .8 - .08 * n) / .3))), 'mm')
    base.alpha_composite(ov.im.resize((VW, VH), Image.LANCZOS))
    return base.convert('RGB')

UUF = UIF

def main():
    os.makedirs(OUT, exist_ok=True); n = int(TOTAL * FPS)
    a, b = 0, n
    if '--frames' in sys.argv:
        s = sys.argv[sys.argv.index('--frames') + 1]; a, b = [int(v) for v in s.split(':')]
    os.makedirs(f'{OUT}/frames', exist_ok=True)
    for i in range(a, min(b, n)): frame(i / FPS).save(f'{OUT}/frames/f{i:05d}.png', compress_level=1)
    print('rendered', a, min(b, n), 'of', n)

if __name__ == '__main__':
    main()
