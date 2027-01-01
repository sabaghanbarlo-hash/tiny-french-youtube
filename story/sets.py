'''Rich layered sets for the French story engine (vector, drawn in code, free).

A set has a back layer (the place) and a FRONT layer (things characters stand BEHIND, like a shop counter), plus animated
set pieces (shop door, a car driving past, oven glow) triggered by directions: "> the door opens", "> a car arrives".

Sets: boulangerie (bakery interior with a glass-fronted counter), paris_street (Haussmann street, bakery shopfront, road with traffic).
'''
import io, math, random
from PIL import Image, ImageDraw
try:
    import resvg_py
except Exception:                      # pragma: no cover
    resvg_py = None

L = None
W, H = 1920, 1080


def bind(mod):
    global L
    L = mod


SCENES = {
    "boulangerie": dict(top=(247, 234, 208), bot=(236, 217, 178), floor=(239, 233, 220), table=(120, 80, 52), edge=(90, 60, 40)),
    "paris_street": dict(top=(188, 211, 238), bot=(246, 239, 230), floor=(207, 198, 184), table=(190, 180, 166), edge=(150, 140, 128)),
}
KEYWORDS = {
    "boulangerie": ["boulangerie", "dans la boulangerie", "inside the bakery", "bakery shop", "pâtisserie", "patisserie"],
    "paris_street": ["rue de paris", "paris street", "haussmann", "devant la boulangerie", "outside the bakery"],
}
ALIASES = {
    "boulangerie": "boulangerie", "bakery shop": "boulangerie", "inside the bakery": "boulangerie", "bakery interior": "boulangerie",
    "patisserie": "boulangerie", "pâtisserie": "boulangerie",
    "paris street": "paris_street", "rue de paris": "paris_street", "paris_street": "paris_street", "outside the bakery": "paris_street",
    "haussmann street": "paris_street", "bakery street": "paris_street",
}
# named spots (fraction of screen width). Standing inside INDOOR_FRONT hides you below the counter top ("behind the counter").
LANDMARKS = {
    "boulangerie": {"entrance": 0.09, "door": 0.09, "window": 0.25, "counter left": 0.39, "counter": 0.47, "counter right": 0.56, "oven": 0.8, "back door": 0.93},
    "paris_street": {"bakery": 0.5, "shop": 0.5, "lamp": 0.16, "tree": 0.9, "curb": 0.62},
}
OUTDOOR_NEW = {"paris_street"}
INDOOR_FRONT = {"boulangerie": (700, 1300)}


# ------------------------------------------------------------------ svg helpers
def _png(inner, w=W, h=H):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'
    if resvg_py is None:
        return Image.new("RGBA", (w, h), (0, 0, 0, 0))
    return Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=s, width=w, height=h)))).convert("RGBA")


def _lin(i, c0, c1, vertical=True):
    d = 'x1="0" y1="0" x2="0" y2="1"' if vertical else 'x1="0" y1="0" x2="1" y2="0"'
    return f'<linearGradient id="{i}" {d}><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient>'


def _rad(i, c, o0=0.95):
    return f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{o0}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'


def R(x, y, w, h, fill, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'


def P(pts, fill, extra=""):
    return '<polygon points="' + " ".join(f"{x},{y}" for x, y in pts) + f'" fill="{fill}" {extra}/>'


def E(cx, cy, rx, ry, fill, extra=""):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" {extra}/>'


def Ln(x1, y1, x2, y2, c, w=3, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" {extra}/>'


def pine(x, y, s=1.0, dark="#2c5844", light="#3d7058"):
    '''A snow-covered pine whose trunk base sits at y.'''
    o = R(x - 7 * s, y - 34 * s, 14 * s, 34 * s, "#5a3c2a")
    for i in range(5):
        by = y - 24 * s - i * 54 * s
        hw = (78 - i * 13) * s
        ap = by - 92 * s
        o += P([(x - hw, by), (x + hw, by), (x, ap)], dark if i % 2 else light)
        o += P([(x - hw * 0.62, by - 38 * s), (x + hw * 0.62, by - 38 * s), (x, ap)], "#f4f9fd")
        o += f'<path d="M{x - hw * 0.62:.1f} {by - 38 * s:.1f} q{hw * 0.2:.1f} {16 * s:.1f} {hw * 0.4:.1f} 0 q{hw * 0.2:.1f} {16 * s:.1f} {hw * 0.42:.1f} 0 q{hw * 0.2:.1f} {16 * s:.1f} {hw * 0.4:.1f} 0z" fill="#f4f9fd"/>'
    return o


def wood_lines(x, y, w, h, n, c="#00000022", sw=2):
    return "".join(Ln(x + w * (k + 1) / (n + 1), y, x + w * (k + 1) / (n + 1), y + h, c, sw) for k in range(n))


def lantern(cx, cy, s=1.0, glow=True):
    o = ""
    if glow:
        o += E(cx, cy + 6 * s, 120 * s, 120 * s, "url(#lampg)")
    o += Ln(cx, cy - 90 * s, cx, cy - 34 * s, "#3a2a22", 3)
    o += R(cx - 30 * s, cy - 40 * s, 60 * s, 10 * s, "#3a2a22", 3)
    o += R(cx - 36 * s, cy - 32 * s, 72 * s, 78 * s, "#ffe9a8", int(24 * s), 'stroke="#c8873a" stroke-width="3"')
    for k in (-18, 0, 18):
        o += Ln(cx + k * s, cy - 30 * s, cx + k * s * 0.95, cy + 44 * s, "#d9a35a", 2)
    o += R(cx - 30 * s, cy + 44 * s, 60 * s, 9 * s, "#3a2a22", 3)
    return o


COMMON_DEFS = (_rad("lampg", "#ffe7a0", 0.55) + _rad("stoveg", "#ff9a3c", 0.9) +
               _lin("wall", "#f3e2bb", "#e3c791") + _lin("wood", "#9c6b43", "#7a4f2f") + _lin("woodd", "#7a4f2f", "#5a3a22") +
               _lin("floor", "#bd8a55", "#92613a") + _lin("snowsky", "#cfe0f0", "#f4f8fc") + _lin("night", "#1c2a4e", "#46568a") +
               _lin("tatami", "#cdbd7e", "#b3a362") + _lin("snowg", "#f8fbfe", "#dbe7f2") + _lin("dusk", "#aab9d4", "#eef2f8") +
               _lin("corr", "#3a2418", "#6b4528") + _lin("paper", "#fffdf4", "#f1ead6"))


def _floor_planks(y0, base="url(#floor)", line="#6e4626", vp=(960, 300)):
    o = R(0, y0, W, H - y0, base)
    for yy, sw in ((y0 + 30, 2), (y0 + 78, 3), (y0 + 150, 4), (y0 + 250, 5)):
        if yy < H:
            o += Ln(0, yy, W, yy, line, sw, 'opacity="0.35"')
    for x in range(-1400, 3400, 150):
        t = (y0 - vp[1]) / (H - vp[1])
        x0 = vp[0] + (x - vp[0]) * t
        o += Ln(x0, y0, x, H, line, 2, 'opacity="0.28"')
    o += R(0, y0, W, 10, "#00000030")
    return o



# ------------------------------------------------------------------ extra defs and drawing helpers
FR_DEFS = (_lin("green", "#33766a", "#245247") + _lin("cream", "#f8ecd2", "#ecd9b2") + _lin("gold", "#ecc974", "#b8903a") +
           _lin("street", "#cfe0f2", "#f6f1e8") + _lin("zinc", "#7c8aa0", "#5b6980") + _lin("limest", "#f0e4cb", "#e2d1ac") +
           _lin("skyp", "#b9d1ee", "#f7efe6") + _lin("road", "#6d7078", "#55585f") + _lin("pave", "#d4cbbb", "#bfb6a4") +
           _lin("glass", "#eaf6fa", "#c9e1ea") + _lin("choc", "#7b4a2d", "#5a3320"))


def globe(cx, cy, s=1.0):
    return (Ln(cx, cy - 120 * s, cx, cy - 40 * s, "#3a2a22", 3) + R(cx - 18 * s, cy - 48 * s, 36 * s, 14 * s, "#b8903a", 5) +
            E(cx, cy, 120 * s, 120 * s, "url(#lampg)") + E(cx, cy, 36 * s, 36 * s, "#fff4cf", 'stroke="#d9b062" stroke-width="3"'))


def baguette(x, y, ang=0, s=1.0):
    o = f'<g transform="rotate({ang} {x} {y})">' + R(x - 13 * s, y - 96 * s, 26 * s, 192 * s, "#d9a252", int(13 * s))
    for k in range(5):
        o += Ln(x - 9 * s, y - 70 * s + k * 34 * s, x + 9 * s, y - 56 * s + k * 34 * s, "#a9692a", 4 * s)
    return o + R(x - 13 * s, y - 96 * s, 8 * s, 192 * s, "#ffffff22", int(4 * s)) + '</g>'


def loaf(x, y, s=1.0):
    return (E(x, y, 62 * s, 40 * s, "#c98a3e") + E(x, y - 6 * s, 56 * s, 32 * s, "#dcA55a".replace("A", "a")) +
            Ln(x - 30 * s, y - 14 * s, x - 10 * s, y + 10 * s, "#a9692a", 4) + Ln(x, y - 20 * s, x + 20 * s, y + 6 * s, "#a9692a", 4) + Ln(x + 26 * s, y - 14 * s, x + 44 * s, y + 8 * s, "#a9692a", 4))


def croissant(x, y, s=1.0):
    return (f'<path d="M{x - 38 * s} {y + 8 * s} Q{x - 30 * s} {y - 28 * s} {x} {y - 24 * s} Q{x + 30 * s} {y - 28 * s} {x + 38 * s} {y + 8 * s} '
            f'Q{x + 20 * s} {y - 4 * s} {x} {y} Q{x - 20 * s} {y - 4 * s} {x - 38 * s} {y + 8 * s}z" fill="#e0a24c" stroke="#b9772e" stroke-width="3"/>' +
            Ln(x - 14 * s, y - 20 * s, x - 18 * s, y - 2 * s, "#b9772e", 3) + Ln(x + 14 * s, y - 20 * s, x + 18 * s, y - 2 * s, "#b9772e", 3))


def macaron(x, y, c, s=1.0):
    return E(x, y - 8 * s, 20 * s, 10 * s, c) + R(x - 18 * s, y - 4 * s, 36 * s, 6 * s, "#fffaf0", 3) + E(x, y + 4 * s, 20 * s, 10 * s, c)


def tart(x, y, c, s=1.0):
    return (f'<path d="M{x - 24 * s} {y} L{x - 18 * s} {y + 18 * s} L{x + 18 * s} {y + 18 * s} L{x + 24 * s} {y}z" fill="#d9a35a"/>' +
            E(x, y, 24 * s, 14 * s, c) + E(x - 8 * s, y - 4 * s, 4 * s, 4 * s, "#ffffff88") + E(x + 8 * s, y + 1 * s, 4 * s, 4 * s, "#ffffff55"))


def eclair(x, y, s=1.0):
    return R(x - 32 * s, y - 10 * s, 64 * s, 22 * s, "#c68a52", int(10 * s)) + R(x - 30 * s, y - 14 * s, 60 * s, 12 * s, "url(#choc)", int(6 * s))


def _checker(y0, vp=(960, 260)):
    ys = [y0, y0 + 26, y0 + 62, y0 + 110, y0 + 175, y0 + 262, H]
    o = R(0, y0, W, H - y0, "#2b2b30")
    xs = lambda xb, y: vp[0] + (xb - vp[0]) * (y - vp[1]) / (H - vp[1])
    cols = list(range(-1600, 3600, 160))
    for r in range(len(ys) - 1):
        for c in range(len(cols) - 1):
            if (r + c) % 2:
                continue
            ya, yb = ys[r], ys[r + 1]
            o += P([(xs(cols[c], ya), ya), (xs(cols[c + 1], ya), ya), (xs(cols[c + 1], yb), yb), (xs(cols[c], yb), yb)], "#efe9dc")
    return o + R(0, y0, W, 8, "#00000040")


# ------------------------------------------------------------------ BOULANGERIE
def _boul_back():
    o = "<defs>" + COMMON_DEFS + FR_DEFS + "</defs>"
    o += R(0, 0, W, 780, "url(#cream)") + R(0, 0, W, 60, "#f1e0bd") + R(0, 60, W, 10, "url(#gold)")
    for k in range(0, W, 160):
        o += R(k, 70, 2, 480, "#ffffff22")
    o += R(0, 560, W, 224, "url(#green)")
    for k in range(0, W, 240):
        o += R(k + 20, 592, 200, 160, "none", 8, 'stroke="#ecc974" stroke-width="5"') + R(k + 34, 606, 172, 132, "#ffffff10", 6)
    o += R(0, 548, W, 14, "url(#gold)")
    # glass entrance door
    o += R(44, 112, 316, 668, "#244a40") + R(60, 128, 284, 640, "url(#street)")
    o += R(80, 360, 120, 408, "#e9dcc3") + "".join(R(96, 380 + 90 * r, 38, 56, "#8fa6c0") + R(146, 380 + 90 * r, 38, 56, "#8fa6c0") for r in range(4))
    o += P([(220, 420), (300, 420), (300, 768), (220, 768)], "#d8c9a8") + E(262, 380, 70, 70, "#5d8a58") + R(256, 420, 12, 60, "#6b4630")
    o += Ln(202, 128, 202, 768, "#244a40", 8) + "".join(Ln(60, y, 344, y, "#244a4088", 4) for y in (260, 560)) + R(60, 690, 284, 78, "#244a40")
    o += R(150, 520, 100, 44, "#f1e0bd", 20, 'stroke="#b8903a" stroke-width="4"') + Ln(202, 128, 202, 520, "#b8903a", 3)
    o += R(40, 774, 330, 16, "#1b3a31") + R(60, 802, 260, 56, "#7a2e32", 8) + R(70, 810, 240, 40, "#963c40", 6)
    # shop window with striped awning
    o += R(430, 200, 290, 320, "#244a40") + R(446, 216, 258, 288, "url(#street)")
    o += R(520, 330, 90, 174, "#e9dcc3") + "".join(R(534, 346 + 52 * r, 24, 36, "#8fa6c0") + R(570, 346 + 52 * r, 24, 36, "#8fa6c0") for r in range(3))
    o += Ln(575, 216, 575, 504, "#244a40", 7) + Ln(446, 360, 704, 360, "#244a40", 7) + R(420, 516, 310, 18, "#b8903a", 5)
    for k in range(10):
        o += P([(420 + k * 31, 150), (451 + k * 31, 150), (451 + k * 31, 214), (420 + k * 31, 214)], "#c8423f" if k % 2 == 0 else "#f8ecd2")
        o += f'<path d="M{420 + k * 31} 214 q15.5 24 31 0z" fill="{"#c8423f" if k % 2 == 0 else "#f8ecd2"}"/>'
    # back wall shelves with bread (behind the counter)
    o += R(780, 170, 460, 12, "#7a4f2f", 3)
    for y in (260, 380, 500):
        o += R(780, y, 460, 14, "#8a5c3c", 3) + R(780, y + 14, 460, 8, "#00000030")
    o += R(776, 170, 14, 350, "#6b4630", 3) + R(1230, 170, 14, 350, "#6b4630", 3)
    for k in range(6):
        o += baguette(820 + k * 34, 190 + 20, -6 + k * 3, 0.48) if False else ""
    for bx in (830, 960, 1090):
        o += R(bx - 56, 214, 112, 46, "#a9763f", 6) + "".join(baguette(bx - 36 + k * 18, 196, -8 + k * 5, 0.42) for k in range(5))
    for bx in (850, 1000, 1150):
        o += loaf(bx, 346, 0.8) + loaf(bx + 50, 352, 0.62) if bx != 1150 else loaf(bx, 346, 0.8)
    for bx in (840, 960, 1080, 1180):
        o += R(bx - 44, 468, 88, 32, "#a9763f", 6) + croissant(bx - 14, 462, 0.7) + croissant(bx + 22, 464, 0.6)
    # clock, chalkboard, oven
    o += E(1010, 124, 46, 46, "#b8903a") + E(1010, 124, 38, 38, "#fffdf6") + Ln(1010, 124, 1010, 94, "#2e2420", 4) + Ln(1010, 124, 1032, 134, "#2e2420", 4) + E(1010, 124, 4, 4, "#2e2420")
    o += R(1300, 150, 190, 290, "#6b4630", 8) + R(1312, 162, 166, 266, "#26382f", 4)
    for yy, ww in ((196, 110), (234, 90), (272, 120), (310, 80)):
        o += Ln(1332, yy, 1332 + ww, yy, "#f1ece0", 5, 'opacity="0.8"')
    o += baguette(1430, 380, 28, 0.2) + E(1352, 376, 20, 14, "#f1ece0", 'opacity="0.8"')
    o += R(1530, 320, 280, 460, "#8a5340") + "".join(R(1530 + 70 * (k % 4), 330 + 38 * (k // 4), 62, 30, "#a8644c", 2) for k in range(12))
    o += f'<path d="M1580 780 L1580 520 Q1670 400 1760 520 L1760 780z" fill="#2a1710"/><path d="M1600 780 L1600 540 Q1670 440 1740 540 L1740 780z" fill="#e8761f"/>'
    o += E(1670, 700, 80, 70, "url(#stoveg)") + R(1596, 770, 148, 14, "#1d1210", 4)
    o += R(1830, 160, 60, 620, "#244a40") + R(1840, 170, 40, 600, "#33766a") + E(1856, 470, 6, 6, "#ecc974")
    for gx in (640, 1320, 1700):
        o += globe(gx, 190, 0.9)
    o += _checker(778)
    o += E(1000, 800, 520, 22, "#00000030")
    return _png(o)


def _boul_front():
    o = "<defs>" + COMMON_DEFS + FR_DEFS + "</defs>"
    dx0, dx1 = INDOOR_FRONT["boulangerie"]
    top = 640
    o += E((dx0 + dx1) / 2, 912, (dx1 - dx0) / 2 + 40, 26, "#00000040")
    o += R(dx0 - 20, top - 8, dx1 - dx0 + 40, 34, "#f2efe9", 8) + R(dx0 - 20, top + 18, dx1 - dx0 + 40, 8, "url(#gold)")
    o += R(dx0, top + 26, dx1 - dx0, 236, "url(#green)")
    o += R(dx0 + 16, top + 44, dx1 - dx0 - 32, 190, "#244a40", 8) + R(dx0 + 26, top + 54, dx1 - dx0 - 52, 170, "url(#glass)", 6, 'opacity="0.92"')
    o += R(dx0 + 26, top + 54, dx1 - dx0 - 52, 8, "#ffffff55") + R(dx0 + 26, top + 140, dx1 - dx0 - 52, 8, "#b8903a")
    for k in range(6):
        px = dx0 + 70 + k * 92
        o += croissant(px, top + 126, 0.9) if k % 3 == 0 else (tart(px, top + 120, ("#e0526a", "#f2c04a", "#7bb36b")[k % 3], 1.1) if k % 3 == 1 else eclair(px, top + 124))
    for k in range(6):
        px = dx0 + 70 + k * 92
        o += macaron(px, top + 200, ("#f4a6bd", "#b9e0b0", "#f6d36a", "#c9b6e8", "#f4a6bd", "#9fd0e8")[k]) if k % 2 == 0 else tart(px, top + 188, ("#f4a6bd", "#e0526a")[k % 3 > 0], 1.0)
    o += R(dx0, top + 262, dx1 - dx0, 14, "#1b3a31")
    # on the counter: bread basket (tall baguettes), cash register, cake dome, bell, bags
    o += R(730, 590, 130, 46, "#a9763f", 8) + "".join(baguette(752 + k * 22, 520, -10 + k * 6, 0.62) for k in range(5)) + R(730, 590, 130, 46, "#a9763f", 8)
    o += R(1170, 560, 110, 80, "#d8d4cc", 8) + R(1180, 520, 90, 50, "#3a4a5a", 6) + R(1190, 528, 70, 30, "#9fd0e8", 4) + R(1186, 600, 78, 8, "#aaa59a", 3) + R(1196, 612, 24, 16, "#c8423f", 3) + R(1226, 612, 24, 16, "#7bb36b", 3)
    o += R(1000, 622, 100, 12, "#d8d4cc", 4) + f'<path d="M1010 622 Q1050 540 1090 622z" fill="#dff0f5" opacity="0.7" stroke="#b8903a" stroke-width="3"/>' + E(1050, 612, 30, 10, "#e0526a") + E(1050, 600, 24, 12, "#f8ecd2")
    o += E(920, 632, 24, 7, "#6b6b74") + P([(908, 630), (932, 630), (927, 612), (913, 612)], "#d6c15a") + E(920, 610, 6, 4, "#8a7a2a")
    o += R(1120, 596, 38, 44, "#f4e7c8", 4) + R(1124, 604, 30, 6, "#c8423f")
    return _png(o)


# ------------------------------------------------------------------ PARIS STREET
def _facade(x0, x1, y0, y1, tone, shop, n):
    o = R(x0, y0, x1 - x0, y1 - y0, tone) + R(x0, y1 - 8, x1 - x0, 8, "#00000018")
    w = x1 - x0
    for fl in range(4):
        fy = y0 + 70 + fl * 100
        o += R(x0, fy - 14, w, 6, "#00000018")
        for k in range(n):
            wx = x0 + (k + 0.5) * w / n - 30
            o += R(wx - 6, fy, 72, 82, "#d6c7a5", 3) + R(wx, fy + 6, 60, 72, "#7fa0c0") + Ln(wx + 30, fy + 6, wx + 30, fy + 78, "#f6efe0", 4) + Ln(wx, fy + 42, wx + 60, fy + 42, "#f6efe0", 3)
            o += R(wx - 14, fy + 8, 12, 66, shop[1], 2) + R(wx + 62, fy + 8, 12, 66, shop[1], 2)
            if fl in (1, 3):
                o += R(wx - 16, fy + 70, 92, 8, "#2a2d33", 2) + "".join(Ln(wx - 12 + j * 14, fy + 78, wx - 12 + j * 14, fy + 92, "#2a2d33", 3) for j in range(7))
    o += P([(x0 - 10, y0), (x1 + 10, y0), (x1 - 36, y0 - 76), (x0 + 36, y0 - 76)], "url(#zinc)")
    for k in range(n):
        dx = x0 + (k + 0.5) * w / n
        o += P([(dx - 28, y0 - 6), (dx + 28, y0 - 6), (dx + 28, y0 - 50), (dx, y0 - 66), (dx - 28, y0 - 50)], "#e6d9bd") + R(dx - 16, y0 - 46, 32, 36, "#7fa0c0", 2)
    o += R(x0 + w * 0.2, y0 - 120, 22, 52, "#b88c70") + R(x0 + w * 0.7, y0 - 120, 22, 52, "#b88c70")
    return o


def _paris_street():
    o = "<defs>" + COMMON_DEFS + FR_DEFS + "</defs>"
    o += R(0, 0, W, 700, "url(#skyp)")
    ex = 1560
    o += P([(ex - 90, 520), (ex - 40, 330), (ex - 14, 220), (ex, 120), (ex + 14, 220), (ex + 40, 330), (ex + 90, 520), (ex + 50, 520), (ex, 360), (ex - 50, 520)], "#9fb0c8", 'opacity="0.55"')
    o += R(ex - 60, 330, 120, 8, "#9fb0c8", 0, 'opacity="0.55"')
    o += _facade(-20, 650, 190, 650, "url(#limest)", ("#2f6b5e", "#33766a"), 4)
    o += _facade(650, 1290, 160, 650, "#efe2c6", ("#2f6b5e", "#33766a"), 4)
    o += _facade(1290, 1940, 200, 650, "url(#limest)", ("#2f6b5e", "#4a6a8a"), 4)
    # shopfronts at street level
    o += R(-20, 540, 670, 110, "#33557a") + R(10, 560, 250, 90, "#ffe6a8") + R(290, 560, 330, 90, "#ffe6a8") + R(20, 556, 6, 94, "#244a40") + R(270, 556, 14, 94, "#244a40")
    o += R(650, 520, 640, 130, "#245247") + R(1290, 540, 650, 110, "#7a4a4a") + R(1320, 560, 270, 90, "#ffe6a8") + R(1630, 560, 270, 90, "#ffe6a8")
    o += R(700, 556, 330, 94, "#ffe0a0") + R(1090, 556, 150, 94, "#ffe0a0") + R(1040, 556, 40, 94, "#1b3a31")
    for k in range(5):
        o += baguette(730 + k * 40, 600, -8 + k * 4, 0.3) + R(716, 622, 220, 8, "#a9763f")
    o += "".join(croissant(1120 + k * 40, 612, 0.7) for k in range(3))
    o += R(690, 470, 560, 46, "#1b3a31", 3) + R(702, 480, 536, 26, "#d9b062", 2) + "".join(R(720 + k * 36, 490, 22, 8, "#1b3a31") for k in range(14))
    for k in range(18):
        c = "#c8423f" if k % 2 == 0 else "#f8ecd2"
        o += P([(690 + k * 31, 520), (721 + k * 31, 520), (721 + k * 31, 546), (690 + k * 31, 546)], c) + f'<path d="M{690 + k * 31} 546 q15.5 20 31 0z" fill="{c}"/>'
    # sidewalk, road, sidewalk
    o += R(0, 650, W, 54, "url(#pave)") + R(0, 700, W, 8, "#9a927f")
    o += R(0, 708, W, 82, "url(#road)") + "".join(R(60 + k * 260, 744, 130, 8, "#e8e4d8", 2) for k in range(8)) + R(0, 790, W, 12, "#9a927f")
    o += R(0, 802, W, 278, "url(#pave)")
    for yy in (840, 890, 960, 1050):
        o += Ln(0, yy, W, yy, "#8f8776", 2, 'opacity="0.45"')
    for x in range(-1600, 3600, 150):
        o += Ln(960 + (x - 960) * 0.1, 802, x, 1080, "#8f8776", 2, 'opacity="0.35"')
    for k in range(9):                                                  # zebra crossing
        o += P([(240 + k * 40, 708), (270 + k * 40, 708), (262 + k * 46, 790), (226 + k * 46, 790)], "#efeae0")
    # street lamps and plane trees
    for lx in (330, 1660):
        o += R(lx - 7, 470, 14, 330, "#244a40") + R(lx - 16, 780, 32, 22, "#1b3a31", 3) + R(lx - 22, 450, 44, 26, "#244a40", 5) + globe(lx, 440, 0.4)[:0]
        o += E(lx, 436, 20, 26, "#fff0c0", 'stroke="#244a40" stroke-width="5"') + f'<path d="M{lx - 4} 560 q-50 -10 -64 -70" stroke="#244a40" stroke-width="6" fill="none"/>'
    for tx, s in ((90, 1.0), (1830, 1.0), (1000, 0.0)):
        if s:
            o += R(tx - 16, 420, 32, 382, "#7a6a58") + E(tx - 60, 350, 110, 100, "#6a9a58") + E(tx + 50, 330, 120, 110, "#5d8a4c") + E(tx, 270, 120, 100, "#7aa968") + E(tx - 80, 420, 70, 50, "#5d8a4c")
    return _png(o)


def _paris_front():
    return _png("<defs>" + COMMON_DEFS + FR_DEFS + "</defs>" + R(0, 1030, 330, 50, "#6b4630", 10) + "".join(E(20 + k * 38, 1018, 28, 34, "#5d8a4c") for k in range(8)) +
                "".join(E(30 + k * 70, 1000, 12, 12, ("#e0526a", "#f2c04a", "#f4a6bd", "#ffffff")[k % 4]) for k in range(5)))


BUILD = {"boulangerie": lambda: (_boul_back(), _boul_front()), "paris_street": lambda: (_paris_street(), _paris_front())}


def build(scene):
    bg, fg = BUILD[scene]()
    return bg.convert("RGB"), fg


# ------------------------------------------------------------------ events (doors, cars) - written by Stage._one
def parse_event(text):
    '''"the door opens" / "a car arrives" ...  ->  (kind, value, seconds) or None.'''
    import re
    t = text.strip().rstrip(".").lower()
    m = re.match(r"^(?:the\s+)?(?:front\s+|sliding\s+|glass\s+|entrance\s+|shoji\s+)?door\s+(opens|closes|slides open|slides shut)$", t)
    if m:
        return "door", ("open" if "open" in m[1] else "close"), 0.9
    m = re.match(r"^(?:a|the)\s+(?:taxi|car|van)\s+(arrives|pulls up|leaves|drives away|drives off)$", t)
    if m:
        return "car", ("arrive" if m[1] in ("arrives", "pulls up") else "leave"), 4.0
    return None


def state_of(stage, key, tt):
    last = (None, None)
    for t0, k, v in getattr(stage, "sets", []):
        if k == key and t0 <= tt:
            last = (v, t0)
    return last


def door_k(stage, tt):
    v, t0 = state_of(stage, "door", tt)
    if v is None:
        return 0.0
    u = min(1.0, (tt - t0) / 0.8)
    u = u * u * (3 - 2 * u)
    return u if v == "open" else 1.0 - u


# ------------------------------------------------------------------ per-frame set pieces
_CACHE = {}


def _layer(key, fn):
    if key not in _CACHE:
        _CACHE[key] = fn()
    return _CACHE[key]


def _graded(scene, name, img, seg, tt):
    '''Grade a small RGBA layer like the background (time of day / weather) so it blends in.'''
    import atmos as AT
    tod = seg.get("tod")
    kind, k = AT.weather_state(seg, tt)
    kd = kind if (kind and scene in AT.OUTDOOR and k > 0.5) else None
    if tod in (None, "day") and not kd:
        return img
    key = ("g", scene, name, tod, kd)
    if key not in _CACHE:
        rgb = AT.grade(img.convert("RGB"), scene, tod, kd)
        out = rgb.convert("RGBA"); out.putalpha(img.getchannel("A"))
        _CACHE[key] = out
    return _CACHE[key]


def _door_layers(scene):
    rect = (60, 128, 284, 640)
    opening = _png('<defs>' + COMMON_DEFS + FR_DEFS + '</defs>' + R(0, 0, 284, 640, "url(#street)") + R(20, 260, 140, 380, "#e9dcc3") + R(190, 340, 110, 300, "#d8c9a8") + E(230, 300, 70, 70, "#5d8a58") + R(0, 560, 284, 80, "url(#pave)"), 284, 640)
    panel = _png('<defs>' + COMMON_DEFS + FR_DEFS + '</defs>' + R(0, 0, 142, 640, "#dff0f5", 0, 'opacity="0.55"') + R(0, 0, 8, 640, "#244a40") + R(134, 0, 8, 640, "#244a40") +
                 "".join(Ln(0, y, 142, y, "#244a40", 5) for y in (4, 132, 432, 560, 636)) + R(0, 560, 142, 80, "#244a40") + R(104, 300, 10, 70, "#b8903a", 4), 142, 640)
    return rect, opening, panel


def _car(kind="side"):
    '''A little hatchback in side view (like a Citroen 2CV), about 420 px wide.'''
    o = ("<defs>" + _lin("bd", "#ecc45a", "#d49a2c") + "</defs>" +
         f'<path d="M20 120 Q20 92 56 88 L100 40 Q112 24 140 24 L270 24 Q298 24 318 52 L360 90 Q404 96 404 124 L404 146 L20 146z" fill="url(#bd)"/>' +
         f'<path d="M112 46 L134 40 L206 40 L206 88 L88 88z" fill="#a9c4dc"/><path d="M222 40 L270 40 Q290 42 304 66 L316 88 L222 88z" fill="#a9c4dc"/>' +
         R(212, 40, 8, 48, "#d49a2c") + E(380, 112, 14, 11, "#fff4c4") + R(18, 104, 12, 16, "#d94c4c", 3) + R(60, 120, 330, 5, "#b9801f") + R(296, 106, 22, 6, "#b9801f", 3) +
         E(100, 148, 34, 34, "#1b1f2c") + E(100, 148, 16, 16, "#cfd5de") + E(322, 148, 34, 34, "#1b1f2c") + E(322, 148, 16, 16, "#cfd5de"))
    return _png(o, 420, 190)


def car_pose(stage, tt):
    v, t0 = state_of(stage, "car", tt)
    if v is None:
        return False, None, 0
    u = min(1.0, (tt - t0) / 4.0)
    return True, v, (1 - (1 - u) ** 2) if v == "arrive" else u * u


def dynamic(Rr, fr, scene, tt, seg):
    stage = Rr.B["stage"]
    if scene == "boulangerie":
        k = door_k(stage, tt)
        if k > 0.001:
            rect, opening, panel = _layer(("door", scene), lambda: _door_layers(scene))
            x, y, w, h = rect
            og = _graded(scene, "open_" + scene, opening, seg, tt)
            pg = _graded(scene, "panel_" + scene, panel, seg, tt)
            pw = panel.width
            fr.paste(og, (x, y), og)
            fr.paste(pg, (x, y), pg)
            fr.paste(pg, (int(x + pw - k * pw), y), pg)
        a = 0.55 + 0.25 * math.sin(tt * 7.3) + 0.12 * math.sin(tt * 13.1 + 1)
        g = _layer("oven_glow", lambda: _png("<defs>" + _rad("g", "#ff8a2a", 1) + "</defs>" + E(150, 150, 150, 150, "url(#g)"), 300, 300))
        g2 = g.copy(); g2.putalpha(g.getchannel("A").point(lambda v: int(v * max(0, min(1, a)) * 0.5)))
        fr.paste(g2, (1670 - 150, 680 - 150), g2)
    if scene == "paris_street":
        vis, kind, u = car_pose(stage, tt)
        if vis:
            x = -260 + u * 1360 if kind == "arrive" else 1100 + u * 1400
            img = _layer("car_side", lambda: _car("side"))
            g = _graded(scene, "car_side", img, seg, tt)
            sh = Image.new("RGBA", (440, 30), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((0, 4, 440, 26), fill=(30, 30, 40, 90))
            fr.paste(sh, (int(x - 220), 758), sh)
            fr.paste(g, (int(x - 210), 786 - 190 + 10), g)


# ---- more rooms (apartment, coffee_shop): story/sets_more.py
import sets_more as _sets_more
_sets_more.install()

# ---- school room + train car: story/sets_more2.py
import sets_more2 as _sets_more2
_sets_more2.install()

# ---- shop, restaurant, station: story/sets_more3.py
import sets_more3 as _sets_more3
_sets_more3.install()

# ---- japan_street, market, city_park, clinic: story/sets_more4.py
import sets_more4 as _sets_more4
_sets_more4.install()

# ---- shrine, sushi bar, aquarium, zoo, museum, salon: story/sets_more5.py
import sets_more5 as _sets_more5
_sets_more5.install()

# ---- front door + genkan: story/sets_entry.py
import sets_entry as _sets_entry
_sets_entry.install()

# ---- dining tables (coffee shop, restaurant, sushi bar): story/sets_tables.py
import sets_tables as _sets_tables
_sets_tables.install()
