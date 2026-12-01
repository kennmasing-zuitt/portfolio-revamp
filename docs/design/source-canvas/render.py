from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import math, random
random.seed(11)
import os
F = os.environ.get('CANVAS_FONTS', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')) + '/'
W, H, M = 3000, 4200, 240
PAPER = (243, 237, 224)
CARD = (250, 247, 239)
INK = (33, 37, 41)
VIOLET = (112, 105, 147)
VIOLET_L = (196, 191, 214)
YELLOW = (242, 211, 120)
TEAL = (46, 76, 70)
SLATE = (92, 107, 115)
SLATE_L = (200, 198, 190)

img = Image.new('RGB', (W, H), PAPER)
d = ImageDraw.Draw(img)

def font(n, s): return ImageFont.truetype(F + n, s)
SANS = 'InstrumentSans-Regular.ttf'
SANSB = 'InstrumentSans-Bold.ttf'

def tracked_w(t, f, tr):
    return sum(f.getlength(c) + tr for c in t) - tr
def tracked(dr, x, y, t, f, fill, tr=0, anchor='l'):
    if anchor == 'r': x -= tracked_w(t, f, tr)
    if anchor == 'm': x -= tracked_w(t, f, tr) / 2
    for c in t:
        dr.text((x, y), c, font=f, fill=fill)
        x += f.getlength(c) + tr

def paste_color(base, color, mask):
    base.paste(Image.new('RGB', base.size, color), (0, 0), mask)

def rrect_mask(size, box, r):
    m = Image.new('L', size, 0)
    ImageDraw.Draw(m).rounded_rectangle(box, r, fill=255)
    return m

# ---------- faint drafting grid on paper ----------
grid = Image.new('L', (W, H), 0); g = ImageDraw.Draw(grid)
step = 60
for x in range(M, W - M + 1, step):
    g.line([(x, M), (x, H - M)], fill=22 if (x - M) % 300 else 40, width=2)
for y in range(M, H - M + 1, step):
    g.line([(M, y), (W - M, y)], fill=22 if (y - M) % 300 else 40, width=2)
# fade grid: strong at left (drafting) -> dissolves right
fade = Image.linear_gradient('L').rotate(90, expand=True).resize((W, H))  # 255 left? check below
fade = ImageChops.invert(fade) if fade.getpixel((10, 10)) < 128 else fade
grid = ImageChops.multiply(grid, fade)
paste_color(img, SLATE, grid)

# ---------- top: the loop (11 drafted cards) ----------
top_y = 420
n = 11; gap = 30
cw = (W - 2 * M - (n - 1) * gap) / n
roles = ['me', 'ai', 'ai', 'go', 'ai', 'ai', 'me', 'me', 'ai', 'ai', 'loop']
SH = 12
nf = font(SANS, 30)
for i, r in enumerate(roles):
    x0 = M + i * (cw + gap); y0 = top_y; x1 = x0 + cw; y1 = y0 + cw
    fill = {'me': VIOLET, 'ai': CARD, 'go': YELLOW, 'loop': TEAL}[r]
    if r == 'go':
        # the one deviation: a tilted card, the single human "go"
        S = int(cw * 1.6)
        lay = Image.new('RGBA', (S, S), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        o = (S - cw) / 2
        ld.rounded_rectangle([o + SH, o + SH, o + cw + SH, o + cw + SH], 24, fill=INK + (255,))
        ld.rounded_rectangle([o, o, o + cw, o + cw], 24, fill=fill + (255,), outline=INK + (255,), width=5)
        ld.ellipse([o + cw / 2 - 9, o + cw / 2 - 9, o + cw / 2 + 9, o + cw / 2 + 9], fill=INK + (255,))
        lay = lay.rotate(-7, resample=Image.BICUBIC)
        img.paste(lay, (int(x0 - o), int(y0 - o - 26)), lay)
        continue
    d.rounded_rectangle([x0 + SH, y0 + SH, x1 + SH, y1 + SH], 24, fill=INK)
    d.rounded_rectangle([x0, y0, x1, y1], 24, fill=fill, outline=INK, width=5)
    tc = CARD if r in ('me', 'loop') else SLATE
    tracked(d, x0 + 22, y0 + 18, f'{i+1:02d}', nf, tc, 3)
    if r == 'loop':
        cx, cy, rr = (x0 + x1) / 2, (y0 + y1) / 2 + 8, cw * 0.2
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=CARD, width=6)
        d.ellipse([cx + rr - 13, cy - 13, cx + rr + 13, cy + 13], fill=YELLOW)
# thread through the loop (hairline under cards)
ly = top_y + cw + 70
d.line([(M, ly), (W - M, ly)], fill=INK, width=2)
for i in range(n):
    cx = M + i * (cw + gap) + cw / 2
    d.line([(cx, ly - 14), (cx, ly + 14)], fill=INK, width=2)

# ---------- the monumental word ----------
WORD = 'BUILD'
blocks = [0, 0, 14, 34, 66]          # architect -> software
GY0, GY1 = 980, 3330
GH = GY1 - GY0
GAP = 34
gf = font('Gloock-Regular.ttf', 900)
masks = []
for ch in WORD:
    bb = gf.getbbox(ch)
    m = Image.new('L', (bb[2] - bb[0] + 20, bb[3] - bb[1] + 20), 0)
    ImageDraw.Draw(m).text((10 - bb[0], 10 - bb[1]), ch, font=gf, fill=255)
    m = m.crop(m.getbbox())
    masks.append(m)
natw = sum(m.width for m in masks)
avail = W - 2 * M - GAP * (len(WORD) - 1)
kx = avail / natw
letters = []
OFFS = []
x = M
for m, b in zip(masks, blocks):
    w = round(m.width * kx)
    m = m.resize((w, GH), Image.LANCZOS)
    if b:
        sm = m.resize((max(1, w // b), max(1, GH // b)), Image.BOX).point(lambda v: 255 if v > 118 else 0)
        m = sm.resize((sm.width * b, sm.height * b), Image.NEAREST)
        # recentre the pixel grid on the letter box
        offx, offy = (w - m.width) // 2, (GH - m.height) // 2
        mm = Image.new('L', (w, GH), 0); mm.paste(m, (offx, offy)); m = mm
    else:
        offx = offy = 0
    OFFS.append((offx, offy))
    letters.append((x, m, b))
    x += w + GAP

full = Image.new('L', (W, H), 0)
for x0, m, b in letters: full.paste(m, (int(x0), GY0))

# construction drawing behind the serif letters (architect half)
con = Image.new('L', (W, H), 0); c = ImageDraw.Draw(con)
for x0, m, b in letters[:2]:
    bx = m.getbbox(); cx = x0 + (bx[0] + bx[2]) / 2
    c.line([(cx, GY0 - 120), (cx, GY1 + 120)], fill=255, width=2)            # axis
    r = (bx[2] - bx[0]) / 2
    for k, yy in enumerate([GY0 + GH * 0.25, GY0 + GH * 0.72]):
        c.ellipse([cx - r, yy - r, cx + r, yy + r], outline=255, width=2)   # compass bowls
        c.ellipse([cx - 7, yy - 7, cx + 7, yy + 7], outline=255, width=2)
    # diagonal proportion lines
    c.line([(x0, GY1), (x0 + m.width, GY0)], fill=255, width=2)
    c.line([(x0, GY0), (x0 + m.width, GY1)], fill=255, width=2)
paste_color(img, VIOLET_L, con)

# pixel lattice behind the digital letters (software half)
lat = Image.new('L', (W, H), 0); l = ImageDraw.Draw(lat)
for x0, m, b in letters[2:]:
    if not b: continue
    ox = x0 + (m.width - (m.width // b) * b) // 2
    for gx in range(int(ox), int(x0 + m.width) + 1, b):
        for gy in range(GY0 + (GH - (GH // b) * b) // 2, GY1 + 1, b):
            l.rectangle([gx - 2, gy - 2, gx + 2, gy + 2], fill=255)
paste_color(img, SLATE_L, lat)

# guide lines across the whole word: continuous at left, dissolving into dashes at right
gl = ImageDraw.Draw(img)
for yy in [GY0, GY0 + GH * 0.5, GY1]:
    xx = M
    while xx < W - M:
        t = (xx - M) / (W - 2 * M)
        seg = 1e9 if t < 0.4 else max(18, 160 * (1 - (t - 0.4) / 0.6))
        sp = 0 if t < 0.4 else 16 + 30 * (t - 0.4) / 0.6
        x1 = min(xx + seg, W - M)
        gl.line([(xx, yy), (x1, yy)], fill=SLATE, width=2)
        xx = x1 + sp

# hollow outline: outer stroke, hard violet offset shadow + ink line
def outline(mask, k):
    return ImageChops.subtract(mask.filter(ImageFilter.MaxFilter(k)), mask)
stroke = outline(full, 9)
shadow = ImageChops.offset(stroke, 16, 16)
# keep word interior clean (paper) so the letters read as blocks
paste_color(img, PAPER, full.filter(ImageFilter.MaxFilter(3)))
paste_color(img, VIOLET, shadow)
paste_color(img, INK, stroke)

# inside the last letter: a few rendered blocks (the build running)
D = letters[-1]; x0, m, b = D
cells = []
offx, offy = OFFS[-1]
for gy in range(offy, GH - b + 1, b):
    for gx in range(offx, m.width - b + 1, b):
        if m.getpixel((min(gx + b // 2, m.width - 1), min(gy + b // 2, GH - 1))) == 255:
            cells.append((gx, gy))
rows = sorted({gy for gx, gy in cells}, reverse=True)
keep = set(rows[:3])
for gx, gy in [p for p in cells if p[1] in keep]:
    X, Y = x0 + gx + 10, GY0 + gy + 10
    d.rectangle([X, Y, X + b - 20, Y + b - 20], fill=TEAL)

# ---------- small essentials ----------
L = font(SANS, 38); LB = font(SANSB, 38); S = font(SANS, 30)
tracked(d, M, 250, 'TENDER TECTONICS', LB, INK, 12)
tracked(d, W - M, 250, '14.5794 N   121.0359 E', L, SLATE, 8, 'r')
d.line([(M, 330), (W - M, 330)], fill=INK, width=3)

# lower register
by = 3520
tracked(d, M, by, 'DRAWN', S, VIOLET, 10)
tracked(d, M, by + 50, '2015', font(SANS, 96), INK, 4)
tracked(d, M, by + 170, 'PRC  /  UST ARCHITECTURE', S, SLATE, 6)
mid = W / 2
tracked(d, mid, by, 'BUILT', S, TEAL, 10, 'm')
tracked(d, mid, by + 50, '2026', font(SANS, 96), INK, 4, 'm')
tracked(d, mid, by + 170, 'TYPESCRIPT  /  PYTHON', S, SLATE, 6, 'm')

# 98 approved pull requests: a field of teal squares, 14 x 7
q, qg = 26, 16
fx1 = W - M; fx0 = fx1 - 14 * q - 13 * qg
for k in range(98):
    r_, c_ = divmod(k, 14)
    X = fx0 + c_ * (q + qg); Y = by + 6 + r_ * (q + qg)
    d.rectangle([X, Y, X + q, Y + q], fill=TEAL)
tracked(d, W - M, by + 6 + 7 * (q + qg) + 8, '98 APPROVED', S, SLATE, 10, 'r')

d.line([(M, H - M - 80), (W - M, H - M - 80)], fill=INK, width=3)
tracked(d, M, H - M - 40, 'K. M. MASING', L, INK, 12)
tracked(d, W - M, H - M - 40, 'PLAN  /  APPROVE  /  BUILD  /  SHIP', L, SLATE, 8, 'r')

# ---------- paper grain ----------
noise = Image.effect_noise((W, H), 40).filter(ImageFilter.GaussianBlur(0.6))
noise = noise.point(lambda v: 128 + (v - 128) * 0.35)
img = ImageChops.add(img, Image.merge('RGB', [noise] * 3), 1, -128)

img.save(os.environ.get('OUT', 'poster.png'), optimize=True)

print('letters', [(int(x0), m.width) for x0, m, b in letters])
print('lower field', fx0, by, 'labels end', by + 6 + 7 * (q + qg) + 8 + 40, 'footer', H - M - 80)
