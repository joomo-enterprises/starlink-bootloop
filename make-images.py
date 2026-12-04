#!/usr/bin/env python3
"""Labeled heroes for the 10-part Starlink Gen 3 firmware bootloop disclosure."""
import os
import math
from PIL import Image, ImageDraw, ImageFont

DIR = "/mnt/d/k/internetworking/owlman/Starlink/images"
os.makedirs(DIR, exist_ok=True)
W, H = 1200, 675
BG = (13, 15, 20); PANEL = (24, 28, 40); PANEL2 = (32, 37, 54); GRID = (28, 33, 47)
BLUE = (96, 165, 250); CYAN = (80, 200, 230); RED = (240, 72, 62)
AMBER = (245, 184, 61); GREEN = (74, 222, 128); VIOLET = (139, 124, 246)
WHITE = (240, 242, 248); GREY = (150, 158, 178); DARKGREY = (100, 108, 130)
FDIR = "/usr/share/fonts/truetype/dejavu/"

VIOL = []


def F(s, b=True):
    p = FDIR + ("DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf")
    if not os.path.exists(p):
        p = FDIR + "DejaVuSans.ttf"
    return ImageFont.truetype(p, s)


class Checked:
    """Proxy that flags any text drawn past the canvas edge."""
    def __init__(self, d):
        self._d = d

    def text(self, xy, t, font=None, fill=None, **kw):
        try:
            w = self._d.textlength(t, font=font)
        except ValueError:
            VIOL.append(("MULTILINE", t, xy, 0)); w = 0
        size = getattr(font, "size", 0)
        if xy[0] + w > 1188 or xy[1] + size > 668 or xy[0] < 0:
            VIOL.append((t, xy, round(w)))
        return self._d.text(xy, t, font=font, fill=fill, **kw)

    def __getattr__(self, n):
        return getattr(self._d, n)


def new():
    img = Image.new("RGB", (W, H), BG); d = Checked(ImageDraw.Draw(img))
    for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=GRID, width=1)
    d.rectangle([0, 0, W, 10], fill=(20, 22, 30)); d.rectangle([0, H - 10, W, H], fill=(20, 22, 30))
    return img, d


def wrap(d, t, f, mw):
    out, cur = [], ""
    for w in t.split():
        x = (cur + " " + w).strip()
        if d.textlength(x, font=f) <= mw: cur = x
        else: out.append(cur); cur = w
    if cur: out.append(cur)
    return out


def fit(d, t, mw, size, b=True, minsize=10):
    s = size
    while s > minsize and d.textlength(t, font=F(s, b)) > mw:
        s -= 1
    return F(s, b)


def header(d, t, s, c=CYAN):
    y = 24; f = F(32)
    for ln in wrap(d, t, f, 1080):
        d.text((60, y), ln, font=f, fill=c); y += 38
    d.text((60, y + 2), s, font=F(15, False), fill=GREY)
    return y + 28


def panel(d, x, y, w, h, fill=PANEL, outline=(52, 60, 84), width=2, radius=14):
    d.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=fill, outline=outline, width=width)


def center(d, cx, y, t, s, c, b=True):
    f = F(s, b); d.text((cx - d.textlength(t, font=f) / 2, y), t, font=f, fill=c)


def arrow(d, x1, y1, x2, y2, col=BLUE, w=3, size=10):
    d.line([(x1, y1), (x2, y2)], fill=col, width=w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a - math.pi / 6), y2 - size * math.sin(a - math.pi / 6))
    p2 = (x2 - size * math.cos(a + math.pi / 6), y2 - size * math.sin(a + math.pi / 6))
    d.polygon([p1, (x2, y2), p2], fill=col)


def box(d, x, y, w, h, t, s=None, c=CYAN, ts=18, ss=13):
    panel(d, x, y, w, h, outline=c, width=2)
    d.text((x + 14, y + 10), t, font=fit(d, t, w - 28, ts), fill=c)
    if s:
        yy = y + 10 + ts + 6
        for ln in wrap(d, s, F(ss, False), w - 28):
            d.text((x + 14, yy), ln, font=F(ss, False), fill=GREY); yy += ss + 5


def save(img, n): img.save(os.path.join(DIR, n), quality=92)


def dish(d, x, y, w, h, col=CYAN, stand=True, elems=6):
    """Flat Gen 3 panel: rounded rect with an element grid, optional stand."""
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=PANEL2, outline=col, width=3)
    cols, rows = elems, 3
    pw, ph = (w - 28) / cols, (h - 28) / rows
    for r in range(rows):
        for c_ in range(cols):
            ex = x + 14 + c_ * pw; ey = y + 14 + r * ph
            d.rectangle([ex + 2, ey + 2, ex + pw - 4, ey + ph - 4],
                        outline=(70, 78, 104), width=1, fill=(26, 30, 44))
    if stand:
        d.line([(x + w / 2, y + h), (x + w / 2, y + h + 26)], fill=GREY, width=5)
        d.line([(x + w / 2 - 34, y + h + 26), (x + w / 2 + 34, y + h + 26)], fill=GREY, width=5)


def sat(d, cx, cy, s=1.0, col=GREY):
    """Small satellite: body + two solar panels."""
    bw, bh = 18 * s, 14 * s
    d.rounded_rectangle([cx - bw, cy - bh, cx + bw, cy + bh], radius=4, fill=PANEL2, outline=col, width=2)
    for side in (-1, 1):
        x1 = cx + side * (bw + 4 * s); x2 = cx + side * (bw + 40 * s)
        d.rectangle([min(x1, x2), cy - 7 * s, max(x1, x2), cy + 7 * s], outline=col, width=2, fill=(26, 30, 44))
        d.line([(cx + side * bw, cy), (x1, cy)], fill=col, width=2)
    d.ellipse([cx - 4 * s, cy - 4 * s, cx + 4 * s, cy + 4 * s], fill=col)


def beam(d, x1, y1, x2, y2, col=(70, 110, 150), w=1, spread=26):
    d.polygon([(x1 - spread, y1), (x1 + spread, y1), (x2 + 6, y2), (x2 - 6, y2)], outline=col, width=w)


# ---------------------------------------------------------------- cover
img, d = new()
d.text((66, 92), "STARLINK GEN 3", font=F(56), fill=CYAN)
d.text((66, 160), "A dish that cannot be repaired", font=F(36), fill=WHITE)
d.text((66, 214), "firmware 2026.01.02.cr71031  ·  bootloop  ·  17 November", font=F(19), fill=AMBER)
d.text((66, 252), "Ten parts: the terminal, the only-link sites, the closed firmware",
       font=F(16, False), fill=GREY)
d.text((66, 276), "chain, the forced-update cliff, and what is left after the deadline.",
       font=F(16, False), fill=GREY)
for i in range(10):
    x = 66 + i * 50
    d.rounded_rectangle([x, 330, x + 36, 338], radius=4, fill=RED if i == 6 else CYAN)
d.text((66, 360), "Impact 5.76 · rank 17 of 26 · C=0 · uncovered 5.76 · AVAIL", font=F(15, False), fill=AMBER)
dish(d, 720, 150, 380, 220, CYAN, True, 7)
for i, (sx, sy) in enumerate([(900, 96), (1010, 120), (1080, 92)]):
    sat(d, sx, sy, 0.9, GREY)
beam(d, 900, 150, 905, 108, (60, 100, 140), 1, 40)
d.text((66, 420), "No console port. No local image. No out-of-band recovery.",
       font=F(18), fill=WHITE)
d.text((66, 452), "Closed firmware: operational controls, not a code patch.", font=F(14, False), fill=GREY)
d.rounded_rectangle([66, 500, 1134, 570], radius=10, outline=RED, width=2, fill=(34, 20, 24))
d.text((84, 516), "The update channel runs over the service the update is required to keep working.",
       font=F(16), fill=RED)
d.text((84, 542), "A terminal that misses it cannot download the fix it missed.", font=F(13, False), fill=GREY)
save(img, "cover-banner.jpg")

# ---------------------------------------------------------------- p1
img, d = new()
header(d, "A dish with no console port",
       "Gen 3 is a phased array, a modem and a managed image in a sealed case")
panel(d, 60, 145, 470, 330)
dish(d, 105, 185, 380, 200, CYAN, True, 7)
d.text((105, 430), "flat panel · electronic steering · no motors", font=F(12, False), fill=GREY)
for i, (t, s, c) in enumerate([
        ("You can read", "version · uptime · obstruction · link state", GREEN),
        ("You cannot", "choose a boot slot, upload an image, open a shell", RED),
        ("No fallback path", "no JTAG, no USB recovery, no reflash tool", AMBER)]):
    box(d, 570, 145 + i * 112, 570, 96, t, s, c, ts=19, ss=13)
d.text((60, 508), "The management plane belongs to the operator of the constellation, not to you.",
       font=F(16), fill=WHITE)
d.text((60, 540), "That is the product. It is also the reason a failed update has nowhere to go.",
       font=F(14, False), fill=GREY)
d.text((60, 604), "Build in scope: 2026.01.02.cr71031, named in community bootloop reports.",
       font=F(13, False), fill=AMBER)
save(img, "part1-hero.jpg")

# ---------------------------------------------------------------- p2
img, d = new()
header(d, "13.6 million terminals",
       "174 markets, 11,156 satellites, and an unmeasured tail that generates no telemetry")
for i, (n, l, c) in enumerate([("13.6M", "subscribers", CYAN), ("174", "markets", BLUE), ("11,156", "satellites in orbit", VIOLET)]):
    x = 60 + i * 366
    panel(d, x, 140, 348, 110, outline=c, width=2)
    d.text((x + 18, 152), n, font=F(38), fill=c)
    d.text((x + 18, 204), l, font=F(14, False), fill=GREY)
pops = [
    ("Consumer broadband", "always on, updated", GREEN),
    ("Rural primary", "carries traffic daily", GREEN),
    ("Maritime / aviation", "managed, continuous power", CYAN),
    ("Field / disaster", "stored between events", AMBER),
    ("Backup and failover", "idle for months, no telemetry", RED),
]
for i, (t, s, c) in enumerate(pops):
    y = 278 + i * 62
    panel(d, 60, y, 760, 50, outline=c, width=2)
    d.text((76, y + 7), t, font=F(16), fill=c)
    d.text((330, y + 10), s, font=F(13, False), fill=GREY)
    if c == RED:
        d.line([(778, y + 12), (806, y + 40)], fill=RED, width=4)
        d.line([(778, y + 40), (806, y + 12)], fill=RED, width=4)
panel(d, 850, 278, 290, 300, outline=RED, width=2)
d.text((866, 292), "The blind spot", font=F(17), fill=RED)
for i, ln in enumerate(["no traffic", "no telemetry", "no alert", "until it is needed"]):
    d.text((866, 330 + i * 30), ln, font=F(14, False), fill=WHITE if i < 3 else AMBER)
d.text((866, 462), "Starlink cannot see", font=F(12, False), fill=GREY)
d.text((866, 482), "a dish that is off.", font=F(12, False), fill=GREY)
d.text((60, 604), "The deadline targeted exactly the population that was not watching.", font=F(15), fill=WHITE)
save(img, "part2-userbase.jpg")

# ---------------------------------------------------------------- p3
img, d = new()
header(d, "The only link that exists",
       "Seven deployments where there is no second path — or the second path is what failed")
uses = [
    ("Remote branch", "mine, farm, substation", CYAN),
    ("Pop-up site", "construction, clinics, events", BLUE),
    ("Maritime", "no terrestrial alternative", VIOLET),
    ("Aviation", "radome or integrated", CYAN),
    ("Disaster response", "terrestrial is gone", AMBER),
    ("Cellular backhaul", "middle mile to a small cell", BLUE),
    ("Primary / backup WAN", "the failover nobody tests", RED),
]
for i, (t, s, c) in enumerate(uses):
    x = 60 + (i % 4) * 272; y = 140 + (i // 4) * 108
    box(d, x, y, 252, 92, t, s, c, ts=16, ss=12)
panel(d, 60, 380, 1080, 170, outline=(52, 60, 84))
d.text((78, 394), "The backup-link failure", font=F(16), fill=AMBER)
steps = ["primary fails", "routing switches", "backup is stale or bricked", "both paths down"]
for i, t in enumerate(steps):
    x = 78 + i * 262
    d.rounded_rectangle([x, 436, x + 236, 496], radius=8, outline=RED if i == 3 else GREY, width=2, fill=PANEL2)
    for j, ln in enumerate(wrap(d, t, F(13, False), 208)):
        d.text((x + 12, 452 + j * 18), ln, font=F(13, False), fill=RED if i == 3 else WHITE)
    if i < 3: arrow(d, x + 240, 466, x + 256, 466, col=GREY, w=2, size=6)
d.text((78, 514), "The monitoring that would have caught it was watching the primary.", font=F(12, False), fill=GREY)
d.text((60, 588), "Resilience you have not tested is a second device, not a second path.", font=F(16), fill=WHITE)
save(img, "part3-uses.jpg")

# ---------------------------------------------------------------- p4
img, d = new()
header(d, "Faster than GEO, cheaper than fibre",
       "What each alternative wins, and why the dish still ends up alone")
rows = [
    ("Fibre", "capacity, latency, decades of life", "trenching cost and time", GREEN),
    ("LTE / 5G", "cost per gigabyte, low latency", "coverage; shares terrestrial backhaul", CYAN),
    ("GEO VSAT", "maturity, SLA, enterprise support", "35,786 km: a quarter-second each way", VIOLET),
    ("Other LEO", "a second constellation exists", "coverage, terminals, approvals vary", BLUE),
    ("Starlink", "install in an afternoon, anywhere", "closed terminal, vendor-only recovery", AMBER),
]
for i, (p, w, l, c) in enumerate(rows):
    y = 142 + i * 84
    panel(d, 60, y, 1080, 74, outline=c if i == 4 else (52, 60, 84), width=2)
    d.text((76, y + 26), p, font=fit(d, p, 190, 18), fill=c)
    d.text((280, y + 8), "wins: " + w, font=fit(d, "wins: " + w, 480, 13, False), fill=WHITE)
    d.text((280, y + 38), "pays: " + l, font=fit(d, "pays: " + l, 480, 12, False), fill=GREY)
    if i == 4:
        d.text((800, y + 26), "only path → no fallback", font=F(13), fill=RED)
d.text((60, 580), "Starlink is an excellent first path and a poor only path.", font=F(16), fill=WHITE)
save(img, "part4-alternatives.jpg")

# ---------------------------------------------------------------- p5
img, d = new()
header(d, "Inside the dish",
       "Radio, modem, power and a layered firmware stack with no recovery port")
panel(d, 60, 140, 470, 400)
dish(d, 95, 170, 400, 190, CYAN, False, 8)
d.text((95, 380), "phased array · GPS · thermal control", font=F(12, False), fill=GREY)
d.text((95, 406), "one cable: power over Ethernet + data", font=F(12, False), fill=GREY)
d.text((95, 432), "sealed case, no service header", font=F(12, False), fill=RED)
layers = [
    ("Application", "speaks to the constellation, serves status", CYAN),
    ("Platform image", "drivers, modem firmware, thermal rules", BLUE),
    ("Bootloader", "validates, selects a slot, retries", AMBER),
    ("Flash", "active slot + fallback slot, if it engages", VIOLET),
]
for i, (t, s, c) in enumerate(layers):
    y = 140 + i * 102
    panel(d, 570, y, 570, 86, outline=c, width=2)
    d.text((586, y + 10), t, font=F(17), fill=c)
    d.text((586, y + 38), s, font=fit(d, s, 520, 12, False), fill=GREY)
    if i < 3: arrow(d, 855, y + 86, 855, y + 100, col=GREY, w=2, size=6)
d.text((60, 560), "The bootloader is supposed to recover. The field reports say it does not always.",
       font=F(15), fill=WHITE)
d.text((60, 592), "No serial console, no JTAG, no USB mode, no published reflash tool.",
       font=F(13, False), fill=RED)
save(img, "part5-internals.jpg")

# ---------------------------------------------------------------- p6
img, d = new()
header(d, "The smaller failures first",
       "Most outages are ordinary. The bootloop hides among them until the usual fixes fail")
panel(d, 60, 140, 520, 350, outline=GREEN, width=2)
d.text((78, 154), "ordinary fault → field fix", font=F(16), fill=GREEN)
for i, t in enumerate(["obstruction / snow", "thermal shutdown", "cable or connector", "PoE injector", "router fault", "account state"]):
    y = 192 + i * 46
    d.ellipse([86, y + 8, 98, y + 20], fill=GREEN)
    d.text((112, y), t, font=F(14, False), fill=WHITE)
panel(d, 620, 140, 520, 350, outline=RED, width=2)
d.text((638, 154), "firmware fault → no field fix", font=F(16), fill=RED)
for i, t in enumerate(["update stalled mid-write", "image fails validation", "bootloop: init never completes", "credentials rejected"]):
    y = 192 + i * 52
    d.ellipse([646, y + 8, 658, y + 20], fill=RED)
    d.text((672, y), t, font=F(14, False), fill=WHITE)
d.text((638, 408), "The last two cannot download", font=F(12, False), fill=GREY)
d.text((638, 428), "the fix for their own failure.", font=F(12, False), fill=AMBER)
panel(d, 60, 508, 1080, 74, outline=AMBER, width=2)
d.text((78, 520), "Discriminator", font=F(15), fill=AMBER)
d.text((78, 546), "repeatable power cycle every 30 s – 3 min = firmware candidate · nothing at all = power path",
       font=F(13, False), fill=WHITE)
save(img, "part6-failures.jpg")

# ---------------------------------------------------------------- p7
img, d = new()
header(d, "The first and most fundamental flaw",
       "Repair requires connectivity, and connectivity requires repair")
# circular dependency
d.rounded_rectangle([60, 160, 450, 250], radius=10, outline=CYAN, width=3, fill=PANEL2)
d.text((78, 176), "repair needs connectivity", font=F(17), fill=CYAN)
d.text((78, 206), "a fix must be downloaded over the link", font=F(12, False), fill=GREY)
d.rounded_rectangle([60, 350, 450, 440], radius=10, outline=AMBER, width=3, fill=PANEL2)
d.text((78, 366), "connectivity needs repair", font=F(17), fill=AMBER)
d.text((78, 396), "the link is gated by the terminal's credentials", font=F(12, False), fill=GREY)
arrow(d, 150, 254, 150, 342, col=RED, w=4, size=10)
arrow(d, 360, 346, 360, 258, col=RED, w=4, size=10)
d.rounded_rectangle([196, 278, 314, 316], radius=16, outline=RED, width=3, fill=(34, 20, 24))
center(d, 255, 288, "no way out", 14, RED)
for i, (t, s, c) in enumerate([
        ("Bootloop", "image never reaches a working state", RED),
        ("Deadline", "credentials no longer accepted", AMBER)]):
    box(d, 540, 160 + i * 122, 600, 106, t, s, c, ts=18, ss=12)
d.text((540, 410), "Both remove the same thing: the path a fix would arrive on.", font=F(13, False), fill=GREY)
d.text((540, 440), "The two events may be one firmware or two; the record does not say.", font=F(12, False), fill=DARKGREY)
d.text((60, 500), "On a server this would be unacceptable: console, recovery image, BMC, USB.",
       font=F(15), fill=WHITE)
d.text((60, 530), "On a consumer terminal the only input is the sky — gated by the device's own credentials.",
       font=F(15), fill=WHITE)
d.text((60, 596), "C=0: no product addresses it. There is nothing to buy, only a checklist.", font=F(14), fill=AMBER)
save(img, "part7-fundamental.jpg")

# ---------------------------------------------------------------- p8
img, d = new()
header(d, "Version sprawl under a closed sky",
       "One build string in an app, if the dish is online — and no way to audit the rest")
# distribution of builds
d.text((60, 132), "the fleet is a distribution, not a version", font=F(14, False), fill=GREY)
heights = [70, 110, 150, 120, 84, 40]
cols = [(45, 52, 72), (58, 70, 96), BLUE, CYAN, (70, 110, 150), RED]
for i, (h, c) in enumerate(zip(heights, cols)):
    x = 70 + i * 62
    d.rectangle([x, 360 - h, x + 44, 360], fill=(46, 24, 26) if i == 5 else c, outline=c, width=2)
d.line([(60, 360), (470, 360)], fill=GREY, width=2)
d.text((70, 372), "builds observed in the field", font=F(11, False), fill=DARKGREY)
d.text((452, 286), "2026.01.02", font=F(10), fill=AMBER)
d.text((452, 302), ".cr71031", font=F(10), fill=RED)
d.text((452, 326), "bootloop", font=F(10), fill=RED)
panel(d, 600, 132, 540, 228, outline=RED, width=2)
d.text((616, 146), "Three controls you do not have", font=F(16), fill=RED)
for i, (t, s) in enumerate([("Pin", "no supported way to hold a build"),
                            ("Roll back", "no user-accessible fallback image"),
                            ("Stage", "every dish is in the production ring")]):
    y = 186 + i * 56
    d.line([(620, y + 14), (646, y + 14)], fill=RED, width=4)
    d.line([(620, y + 26), (646, y + 26)], fill=RED, width=4)
    d.text((660, y), t, font=F(15), fill=WHITE)
    d.text((660, y + 22), s, font=F(12, False), fill=GREY)
panel(d, 60, 410, 1080, 130, outline=CYAN, width=2)
d.text((78, 424), "What an inventory can still hold", font=F(15), fill=CYAN)
for i, t in enumerate(["serial + site", "last observed version", "last contact date", "hardware revision", "passing traffic?"]):
    d.text((78 + i * 210, 458), t, font=F(12, False), fill=WHITE)
    d.line([(78 + i * 210, 480), (78 + i * 210 + 150, 480)], fill=(52, 60, 84), width=2)
d.text((60, 572), "The operator cannot fix the sprawl. The operator can only measure it.", font=F(15), fill=WHITE)
save(img, "part8-versions.jpg")

# ---------------------------------------------------------------- p9
img, d = new()
header(d, "The deadline chain",
       "Two chains, one destination: a terminal that cannot reach the constellation")
# chain one
d.text((60, 132), "chain one — bootloop", font=F(15), fill=CYAN)
c1 = ["build pushed", "reboot", "init fails", "retry loop", "unreachable"]
for i, t in enumerate(c1):
    y = 164 + i * 62
    panel(d, 60, y, 250, 50, outline=RED if i >= 2 else CYAN, width=2)
    d.text((74, y + 14), t, font=F(14), fill=WHITE)
    if i < 4: arrow(d, 185, y + 50, 185, y + 60, col=GREY, w=2, size=5)
# chain two
d.text((340, 132), "chain two — deadline", font=F(15), fill=AMBER)
c2 = ["dish offline", "17 Nov passes", "no update", "credentials rejected", "cannot join"]
for i, t in enumerate(c2):
    y = 164 + i * 62
    panel(d, 340, y, 260, 50, outline=RED if i >= 2 else AMBER, width=2)
    d.text((354, y + 14), t, font=F(14), fill=WHITE)
    if i < 4: arrow(d, 470, y + 50, 470, y + 60, col=GREY, w=2, size=5)
# converge
d.line([(185, 462), (185, 486)], fill=RED, width=3)
d.line([(470, 462), (470, 486)], fill=RED, width=3)
d.line([(185, 486), (658, 486)], fill=RED, width=3)
arrow(d, 620, 486, 658, 486, col=RED, w=3, size=8)
panel(d, 665, 390, 240, 132, outline=RED, width=4)
d.text((684, 406), "BRICK", font=F(28), fill=RED)
d.text((684, 450), "hardware replacement", font=F(13, False), fill=GREY)
d.text((684, 472), "multi-week RMA", font=F(13, False), fill=AMBER)
panel(d, 930, 140, 210, 372, outline=(52, 60, 84))
d.text((946, 154), "timeline", font=F(14), fill=GREY)
d.line([(1035, 200), (1035, 470)], fill=GREY, width=3)
for i, (t, c) in enumerate([("before", CYAN), ("update", BLUE), ("17 Nov", RED), ("after", AMBER)]):
    y = 214 + i * 68
    d.ellipse([1027, y, 1043, y + 16], fill=c)
    d.text((1054, y - 2), t, font=F(11, False), fill=c)
d.text((60, 556), "The preventive window closed on 17 November. What remains is triage.",
       font=F(16), fill=WHITE)
d.text((60, 588), "For an idle backup, the loss is discovered during the incident it was bought for.",
       font=F(13, False), fill=AMBER)
save(img, "part9-chain.jpg")

# ---------------------------------------------------------------- p10
img, d = new()
header(d, "The way out, after the deadline",
       "No patch to apply: inventory, power, verify, triage, replace, diversify")
rungs = [
    ("1", "Inventory", "serial, site, owner, version, last contact", CYAN),
    ("2", "Power on", "clear sky, known-good supply and cable", BLUE),
    ("3", "Verify", "capture the version with a timestamp", VIOLET),
    ("4", "Triage", "associate? update? replace?", AMBER),
    ("5", "RMA early", "critical sites first; cycles are long", RED),
    ("6", "Spare + second path", "pre-updated dish; LTE, fibre or microwave", GREEN),
]
for i, (n, t, s, c) in enumerate(rungs):
    y = 138 + i * 68
    panel(d, 60, y, 620, 58, outline=c, width=2)
    d.text((74, y + 16), n, font=F(19), fill=c)
    d.text((104, y + 10), t, font=F(16), fill=WHITE)
    d.text((104, y + 33), s, font=fit(d, s, 550, 11, False), fill=GREY)
# right: two paths, one spare
panel(d, 710, 138, 430, 400, outline=GREEN, width=2)
d.text((726, 152), "what a second path buys", font=F(15), fill=GREEN)
dish(d, 750, 190, 150, 90, CYAN, True, 4)
sat(d, 1010, 190, 0.9, GREY)
beam(d, 860, 192, 1000, 196, (60, 100, 140), 1, 26)
d.text((726, 300), "primary", font=F(12, False), fill=GREY)
d.line([(726, 330), (1120, 330)], fill=(52, 60, 84), width=2)
d.rounded_rectangle([750, 356, 900, 420], radius=8, outline=AMBER, width=2, fill=PANEL2)
d.text((766, 372), "LTE / fibre", font=F(13), fill=AMBER)
d.text((766, 394), "second path", font=F(11, False), fill=GREY)
arrow(d, 910, 388, 1000, 388, col=GREEN, w=3, size=8)
d.text((1010, 378), "site stays up", font=F(12), fill=GREEN)
d.text((726, 452), "Where a second path is impossible,", font=F(12, False), fill=GREY)
d.text((726, 472), "write down the recovery time.", font=F(12, False), fill=GREY)
d.text((60, 580), "Power them on. Write down what they say. Then stop trusting a single path.",
       font=F(16), fill=WHITE)
save(img, "part10-fix.jpg")

print("wrote", len([f for f in os.listdir(DIR) if f.endswith('.jpg')]), "heroes")
if VIOL:
    print("WIDTH VIOLATIONS:", len(VIOL))
    for v in VIOL[:30]:
        print("  ", v)
else:
    print("no width violations")
