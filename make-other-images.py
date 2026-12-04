#!/usr/bin/env python3
"""Pure-graphic (no writings) companions for the Starlink bootloop series.
Deliberately no ImageFont import and no text calls: any accidental writing
crashes with NameError instead of shipping a labelled image."""
import os
import math
from PIL import Image, ImageDraw

OUT = "/mnt/d/k/internetworking/owlman/Starlink/other_images"
os.makedirs(OUT, exist_ok=True)
W, H = 1200, 675
BG = (13, 15, 20); PANEL = (24, 28, 40); PANEL2 = (32, 37, 54); GRID = (28, 33, 47)
BLUE = (96, 165, 250); CYAN = (80, 200, 230); RED = (240, 72, 62)
AMBER = (245, 184, 61); GREEN = (74, 222, 128); VIOLET = (139, 124, 246)
WHITE = (240, 242, 248); GREY = (150, 158, 178)


def new():
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    for x in range(0, W, 40): d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, 40): d.line([(0, y), (W, y)], fill=GRID, width=1)
    d.rectangle([0, 0, W, 12], fill=(20, 22, 30)); d.rectangle([0, H - 12, W, H], fill=(20, 22, 30))
    return img, d


def panel(d, x, y, w, h, fill=PANEL, outline=(52, 60, 84), width=2, radius=16):
    d.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=fill, outline=outline, width=width)


def arrow(d, x1, y1, x2, y2, col=BLUE, w=4, size=12):
    d.line([(x1, y1), (x2, y2)], fill=col, width=w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a - math.pi / 6), y2 - size * math.sin(a - math.pi / 6))
    p2 = (x2 - size * math.cos(a + math.pi / 6), y2 - size * math.sin(a + math.pi / 6))
    d.polygon([p1, (x2, y2), p2], fill=col)


def link(d, x1, y1, x2, y2, col=GREY, w=3, dash=10):
    ln = math.hypot(x2 - x1, y2 - y1)
    if ln == 0: return
    ux, uy = (x2 - x1) / ln, (y2 - y1) / ln
    t = 0
    while t < ln:
        e = min(t + dash, ln)
        d.line([(x1 + ux * t, y1 + uy * t), (x1 + ux * e, y1 + uy * e)], fill=col, width=w)
        t += dash * 2


def save(img, n): img.save(os.path.join(OUT, n), quality=92)


def dish(d, x, y, w, h, col=CYAN, stand=True, cols=7):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=PANEL2, outline=col, width=4)
    pw, ph = (w - 28) / cols, (h - 28) / 3
    for r in range(3):
        for c_ in range(cols):
            ex = x + 14 + c_ * pw; ey = y + 14 + r * ph
            d.rectangle([ex + 2, ey + 2, ex + pw - 4, ey + ph - 4], outline=(70, 78, 104), width=1, fill=(26, 30, 44))
    if stand:
        d.line([(x + w / 2, y + h), (x + w / 2, y + h + 30)], fill=GREY, width=6)
        d.line([(x + w / 2 - 40, y + h + 30), (x + w / 2 + 40, y + h + 30)], fill=GREY, width=6)


def sat(d, cx, cy, s=1.0, col=GREY):
    bw, bh = 20 * s, 15 * s
    d.rounded_rectangle([cx - bw, cy - bh, cx + bw, cy + bh], radius=4, fill=PANEL2, outline=col, width=3)
    for side in (-1, 1):
        x1 = cx + side * (bw + 5 * s); x2 = cx + side * (bw + 48 * s)
        d.rectangle([min(x1, x2), cy - 8 * s, max(x1, x2), cy + 8 * s], outline=col, width=2, fill=(26, 30, 44))
        d.line([(cx + side * bw, cy), (x1, cy)], fill=col, width=2)


def cone(d, x1, y1, x2, y2, col=(70, 110, 150), w=2, spread=34):
    d.polygon([(x1 - spread, y1), (x1 + spread, y1), (x2 + 8, y2), (x2 - 8, y2)], outline=col, width=w)


# 1 — sealed panel, no port: a closed case with a missing socket and a red cross
img, d = new()
panel(d, 60, 80, 1080, 520)
dish(d, 130, 150, 460, 290, CYAN, True, 8)
# sealed case outline around the dish
d.rounded_rectangle([100, 120, 620, 500], radius=20, outline=GREY, width=3)
# port stub that is not there: dashed socket + red cross
d.rounded_rectangle([660, 230, 760, 300], radius=8, outline=RED, width=4, fill=PANEL2)
d.line([(680, 250), (740, 280)], fill=RED, width=7)
d.line([(680, 280), (740, 250)], fill=RED, width=7)
link(d, 620, 265, 660, 265, col=RED, w=4, dash=8)
# three closed doors: console, usb, jtag — all sealed with plates
for i in range(3):
    x = 800 + i * 110
    d.rounded_rectangle([x, 230, x + 84, 300], radius=8, outline=(70, 78, 104), width=3, fill=PANEL2)
    d.line([(x + 20, 250), (x + 64, 250)], fill=GREY, width=5)
    d.line([(x + 20, 272), (x + 64, 272)], fill=GREY, width=5)
    d.line([(x + 8, 236), (x + 76, 294)], fill=RED, width=4)
# cable to the sky only
arrow(d, 350, 150, 350, 104, col=CYAN, w=5, size=14)
save(img, "part1.jpg")

# 2 — a hub of terminals with a long fading tail and one dead node
img, d = new()
panel(d, 60, 80, 1080, 520)
cx, cy = 300, 330
for a in range(0, 360, 30):
    x = cx + 150 * math.cos(math.radians(a)); y = cy + 150 * math.sin(math.radians(a))
    d.line([(cx + 90 * math.cos(math.radians(a)), cy + 90 * math.sin(math.radians(a))), (x, y)], fill=GREY, width=2)
    d.rounded_rectangle([x - 26, y - 18, x + 26, y + 18], radius=4, outline=CYAN, width=3, fill=PANEL2)
d.ellipse([cx - 88, cy - 88, cx + 88, cy + 88], outline=VIOLET, width=6, fill=PANEL2)
d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], outline=BLUE, width=4, fill=PANEL2)
# tail
tail = [(560, 330), (660, 300), (760, 340), (860, 290), (960, 330), (1060, 300)]
for i, (x, y) in enumerate(tail):
    col = [BLUE, BLUE, GREY, (120, 126, 146), (95, 100, 120), RED][i]
    if i == 5:
        d.ellipse([x - 30, y - 30, x + 30, y + 30], outline=RED, width=5)
        d.line([(x - 12, y - 12), (x + 12, y + 12)], fill=RED, width=5)
        d.line([(x - 12, y + 12), (x + 12, y - 12)], fill=RED, width=5)
    else:
        d.rounded_rectangle([x - 30, y - 22, x + 30, y + 22], radius=5, outline=col, width=4, fill=PANEL2)
    if i == 0:
        d.line([(cx + 88, cy), (x - 32, y)], fill=GREY, width=3)
    else:
        link(d, tail[i - 1][0] + 32, tail[i - 1][1], x - 32, y, col=(120, 126, 146) if i < 4 else RED, w=2, dash=6)
save(img, "part2.jpg")

# 3 — one dish, beams to satellites, terrestrial paths severed
img, d = new()
panel(d, 60, 80, 1080, 520)
dish(d, 120, 300, 300, 190, CYAN, True, 6)
for i, (sx, sy) in enumerate([(600, 150), (760, 110), (920, 160)]):
    sat(d, sx, sy, 1.0, GREY)
    cone(d, 330 + i * 30, 300, sx, sy + 18, (60, 100, 140), 2, 30)
# terrestrial glyphs severed
for i, gx in enumerate([600, 760, 920]):
    gy = 500
    d.line([(gx, gy), (gx, gy - 90)], fill=(95, 100, 120), width=4)
    d.line([(gx - 26, gy - 60), (gx + 26, gy - 60)], fill=(95, 100, 120), width=3)
    d.ellipse([gx - 8, gy - 98, gx + 8, gy - 82], fill=(95, 100, 120))
    d.line([(gx - 24, gy - 20), (gx + 24, gy - 100)], fill=RED, width=6)
link(d, 470, 420, 560, 470, col=RED, w=4, dash=8)
d.line([(520, 452), (548, 480)], fill=RED, width=6)
d.line([(548, 452), (520, 480)], fill=RED, width=6)
# far side: one path only
arrow(d, 420, 395, 560, 395, col=GREEN, w=4, size=10)
save(img, "part3.jpg")

# 4 — balance: one heavy sealed terminal vs four light alternative glyphs
img, d = new()
panel(d, 60, 80, 1080, 520)
d.line([(600, 140), (600, 520)], fill=GREY, width=8)
d.line([(280, 220), (920, 220)], fill=BLUE, width=8)
d.polygon([(600, 520), (520, 570), (680, 570)], fill=GREY)
d.rounded_rectangle([180, 250, 380, 400], radius=10, outline=AMBER, width=6, fill=PANEL2)
for k in range(3):
    d.line([(205, 285 + k * 30), (355, 285 + k * 30)], fill=GREY, width=4)
d.ellipse([255, 240, 305, 290], outline=AMBER, width=4)
d.line([(255, 240), (280, 218)], fill=GREY, width=3)
d.line([(305, 240), (280, 218)], fill=GREY, width=3)
# four alternative glyphs
for k in range(4):
    x = 740 + (k % 2) * 100; y = 250 + (k // 2) * 80
    d.rounded_rectangle([x, y, x + 72, y + 60], radius=6, outline=[GREEN, CYAN, VIOLET, BLUE][k], width=4, fill=PANEL2)
d.line([(920, 220), (870, 248)], fill=GREY, width=3)
d.line([(900, 220), (900, 250)], fill=GREY, width=3)
save(img, "part4.jpg")

# 5 — exploded terminal: panel, layers, single cable, no service header
img, d = new()
panel(d, 60, 80, 1080, 520)
dish(d, 110, 120, 360, 170, CYAN, False, 7)
for i in range(4):
    y = 330 + i * 56
    d.rounded_rectangle([110, y, 470, y + 40], radius=6, outline=[CYAN, BLUE, AMBER, VIOLET][i], width=4, fill=PANEL2)
    for k in range(6):
        d.line([(130 + k * 56, y + 10), (130 + k * 56, y + 30)], fill=GREY, width=2)
link(d, 470, 210, 560, 210, col=GREY, w=4, dash=8)
# slots: two, one active one dead
for i in range(2):
    y = 330 + i * 90
    d.rounded_rectangle([600, y, 1010, y + 70], radius=8, outline=GREEN if i == 0 else RED, width=4, fill=PANEL2)
    for k in range(8):
        d.rectangle([630 + k * 44, y + 22, 656 + k * 44, y + 48], outline=GREY, width=2)
d.line([(805, 330), (805, 316)], fill=GREEN, width=5)
d.line([(805, 420), (805, 434)], fill=RED, width=5)
# cable enters at one point only
d.line([(1010, 365), (1080, 365)], fill=GREY, width=6)
d.ellipse([1070, 357, 1090, 373], outline=GREY, width=3)
save(img, "part5.jpg")

# 6 — two lanes: clean recovery vs a closed cycle, with an ordinary-fault branch
img, d = new()
panel(d, 60, 80, 1080, 520)
# top lane: cause -> three candidate paths -> a fix
d.rounded_rectangle([110, 130, 320, 200], radius=8, outline=CYAN, width=4, fill=PANEL2)
arrow(d, 320, 165, 420, 165, col=GREY, w=4, size=10)
for i in range(3):
    d.rounded_rectangle([430, 110 + i * 68, 620, 162 + i * 68], radius=8, outline=GREEN, width=4, fill=PANEL2)
arrow(d, 620, 165, 700, 165, col=GREEN, w=5, size=12)
d.polygon([(720, 122), (820, 165), (720, 208)], fill=PANEL2, outline=GREEN, width=5)
d.line([(745, 165), (770, 153), (800, 177)], fill=GREEN, width=7)
# bottom lane: a closed ring with a blocked exit
cx, cy = 560, 470
d.ellipse([cx - 110, cy - 80, cx + 110, cy + 80], outline=RED, width=9)
arrow(d, cx + 100, cy - 40, cx + 78, cy - 74, col=RED, w=8, size=14)
d.rounded_rectangle([cx - 38, cy - 24, cx + 38, cy + 24], radius=8, outline=RED, width=4, fill=PANEL2)
link(d, cx + 112, cy, cx + 250, cy, col=(120, 126, 146), w=3, dash=8)
d.line([(cx + 176, cy - 22), (cx + 202, cy + 22)], fill=RED, width=6)
d.line([(cx + 202, cy - 22), (cx + 176, cy + 22)], fill=RED, width=6)
save(img, "part6.jpg")

# 7 — two linked rings that cannot be cut: the dependency loop
img, d = new()
panel(d, 60, 80, 1080, 520)
d.ellipse([180, 200, 560, 500], outline=CYAN, width=10)
d.ellipse([500, 200, 880, 500], outline=AMBER, width=10)
# the crossing point sealed with a red bolt
d.ellipse([500, 310, 580, 390], fill=(34, 20, 24), outline=RED, width=6)
d.line([(518, 330), (562, 370)], fill=RED, width=6)
d.line([(518, 370), (562, 330)], fill=RED, width=6)
# a key approaches but cannot enter
d.ellipse([930, 300, 990, 360], outline=GREY, width=5)
d.line([(990, 330), (1070, 330)], fill=GREY, width=7)
d.line([(1046, 330), (1046, 356)], fill=GREY, width=7)
arrow(d, 990, 372, 640, 356, col=RED, w=4, size=12)
# severed dashed bridge on the left
link(d, 120, 350, 176, 350, col=RED, w=4, dash=8)
save(img, "part7.jpg")

# 8 — terminal fleet as a band of boxes, one red build, a padlock chain
img, d = new()
panel(d, 60, 80, 1080, 520)
shades = [(42, 49, 68), (52, 61, 84), (64, 76, 104), (78, 92, 124), (44, 60, 88), RED]
for i in range(6):
    x = 100 + i * 120
    y = 200
    d.rounded_rectangle([x, y, x + 96, y + 150], radius=8,
                        outline=RED if i == 5 else CYAN, width=4, fill=(46, 24, 26) if i == 5 else shades[i])
    for k in range(3):
        d.rectangle([x + 16, y + 24 + k * 34, x + 80, y + 46 + k * 34], outline=(90, 98, 120), width=2)
    if i == 5:
        d.line([(x + 24, y + 124), (x + 72, y + 124)], fill=RED, width=5)
        d.line([(x + 48, y + 100), (x + 48, y + 148)], fill=RED, width=5)
# padlock chain across the band: version control absent
for i in range(4):
    x = 140 + i * 150
    d.rounded_rectangle([x, 420, x + 70, 500], radius=8, outline=AMBER, width=5, fill=PANEL2)
    d.arc([x + 18, 386, x + 52, 430], 180, 360, fill=AMBER, width=5)
    if i < 3:
        d.line([(x + 70, 460), (x + 150, 460)], fill=AMBER, width=5)
d.line([(110, 550), (540, 550)], fill=RED, width=6)
d.line([(150, 530), (190, 570)], fill=RED, width=5)
d.line([(190, 530), (150, 570)], fill=RED, width=5)
# a distribution curve at the right
d.line([(700, 520), (1080, 520)], fill=GREY, width=3)
pts = [(700, 520), (760, 470), (820, 430), (880, 440), (940, 480), (1000, 500), (1060, 512)]
for i in range(len(pts) - 1):
    d.line([pts[i], pts[i + 1]], fill=BLUE, width=5)
save(img, "part8.jpg")

# 9 — two chains converging on one dead terminal; a cut timeline
img, d = new()
panel(d, 60, 80, 1080, 520)
for col_i, col in enumerate([CYAN, AMBER]):
    x = 110 + col_i * 260
    for i in range(5):
        y = 130 + i * 72
        d.rounded_rectangle([x, y, x + 190, y + 48], radius=8,
                            outline=RED if i >= 2 else col, width=3, fill=PANEL2)
        if i < 4:
            arrow(d, x + 95, y + 48, x + 95, y + 70, col=GREY, w=3, size=7)
# converge
d.line([(205, 488), (205, 512)], fill=RED, width=4)
d.line([(465, 488), (465, 512)], fill=RED, width=4)
d.line([(205, 512), (660, 512)], fill=RED, width=4)
arrow(d, 620, 512, 660, 512, col=RED, w=4, size=10)
# dead terminal
d.rounded_rectangle([670, 400, 880, 540], radius=10, outline=RED, width=6, fill=(34, 20, 24))
dish(d, 700, 420, 150, 82, RED, False, 4)
d.line([(700, 420), (850, 502)], fill=RED, width=6)
d.line([(850, 420), (700, 502)], fill=RED, width=6)
# timeline with a hard cut
d.line([(960, 150), (960, 540)], fill=GREY, width=4)
for i in range(4):
    d.ellipse([948, 180 + i * 90, 972, 204 + i * 90], fill=[CYAN, BLUE, RED, AMBER][i])
d.line([(930, 315), (1000, 315)], fill=RED, width=6)
d.polygon([(990, 295), (1040, 315), (990, 335)], fill=RED)
save(img, "part9.jpg")

# 10 — ladder, verified check, and two parallel paths to a site
img, d = new()
panel(d, 60, 80, 1080, 520)
for i in range(6):
    y = 520 - i * 62; x = 110 + i * 14
    d.rounded_rectangle([x, y, x + 250, y + 30], radius=8, fill=PANEL2,
                        outline=GREEN if i == 5 else GREY, width=3)
# verified seal
d.polygon([(600, 140), (700, 175), (700, 270), (600, 340), (500, 270), (500, 175)], fill=PANEL2, outline=GREEN, width=6)
d.line([(555, 230), (588, 268), (650, 190)], fill=GREEN, width=10)
# two parallel paths to one site
for i, (col, y) in enumerate([(CYAN, 420), (AMBER, 500)]):
    d.rounded_rectangle([760, y - 34, 860, y + 34], radius=8, outline=col, width=4, fill=PANEL2)
    d.line([(860, y), (980, y)], fill=col, width=5)
    arrow(d, 960, y, 1000, y, col=col, w=5, size=10)
d.rounded_rectangle([1000, 380, 1090, 540], radius=10, outline=GREEN, width=5, fill=PANEL2)
d.line([(1015, 420), (1075, 420)], fill=GREEN, width=4)
d.line([(1015, 450), (1075, 450)], fill=GREEN, width=4)
d.line([(1015, 480), (1055, 480)], fill=GREEN, width=4)
save(img, "part10.jpg")
print("wrote", len([f for f in os.listdir(OUT) if f.endswith('.jpg')]), "companions")
