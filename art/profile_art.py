"""Art for the GitHub profile README (github.com/keiranross): the header banner, the project cards and a divider.
All lettering is drawn as paths with the heavy italic letters of the viDuty logo (13 degree lean), so the SVGs need
no font; the small print on the cards is <text> in Bahnschrift with plain fallbacks.
Run:  py -I art/profile_art.py   -> SVGs in assets/.  Needs the viDuty and Lightbar branding scripts on this PC.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
OUT = os.path.dirname(HERE) + "/assets"
sys.path.insert(0, "E:/Projects/police-mod/branding/source")
sys.path.insert(0, "E:/Projects/lightbar/branding")
import viduty_logo as vl  # noqa: E402
from viduty_logo import C, W, H, R, r, G, SKEW, SLANT, EDGE, BEVEL, FINISH, f, poly, down, face_grad  # noqa: E402
import lightbar_logo as lb  # noqa: E402
sys.path.insert(0, HERE)
from tags import pills, card_tags  # noqa: E402  (versions come from art/versions.json)

PINK = "#FF4FB0"
INK = "#0C0C0D"
FONT = "Bahnschrift, 'DIN Alternate', 'Barlow Semi Condensed', 'Segoe UI', Arial, sans-serif"

# ---------------------------------------------------------------- heavy letters (cap height 100, baseline 0)


def h_E(x, w=82.0):
    a, b = -(50 + H / 2), -(50 - H / 2)
    return poly([(x, -C, R), (x + w, -C, 0), (x + w, -(C - H), 0), (x + W, -(C - H), r), (x + W, a, 0),
                 (x + w - 10, a, 0), (x + w - 10, b, 0), (x + W, b, 0), (x + W, -H, r), (x + w, -H, 0), (x + w, 0, 0),
                 (x, 0, R)])


def h_F(x, w=80.0):
    a, b = -(50 + H / 2), -(50 - H / 2)
    return poly([(x, 0, 0), (x, -C, R), (x + w, -C, 0), (x + w, -(C - H), 0), (x + W, -(C - H), r), (x + W, a, 0),
                 (x + w - 10, a, 0), (x + w - 10, b, 0), (x + W, b, 0), (x + W, 0, 0)])


def h_N(x, w=92.0, j=10.0):
    q = C - 22
    return poly([(x, 0, 0), (x, -C, 0), (x + W + j, -C, 0), (x + w - W, -C + q, 0), (x + w - W, -C, 0), (x + w, -C, 0),
                 (x + w, 0, 0), (x + w - W - j, 0, 0), (x + W, -q, 0), (x + W, 0, 0)])


def h_O(x, w=92.0):
    return (poly([(x, -C, R), (x + w, -C, R), (x + w, 0, R), (x, 0, R)]) + " " +
            poly([(x + W, -(C - H), r), (x + w - W, -(C - H), r), (x + w - W, -H, r), (x + W, -H, r)]))


def h_S(x, w=88.0):
    m1, m2 = 50 + H / 2, 50 - H / 2
    return poly([(x + w, -C, 0), (x, -C, R), (x, -m2, R * 0.75), (x + w - W, -m2, r), (x + w - W, -H, r), (x, -H, 0),
                 (x, 0, 0), (x + w, 0, R), (x + w, -m1, R * 0.75), (x + W, -m1, r), (x + W, -(C - H), r),
                 (x + w, -(C - H), 0)])


def h_K(x, w=92.0):
    return poly([(x, 0, 0), (x, -C, 0), (x + W, -C, 0), (x + W, -60, 0), (x + w - 34, -C, 0), (x + w, -C, 0),
                 (x + W + 30, -51, 0), (x + w, 0, 0), (x + w - 33, 0, 0), (x + W + 8, -38, 0), (x + W, -31, 0),
                 (x + W, 0, 0)])


def h_v(x):
    st = vl.STYLES["caps"]
    return vl.letter_v(x, st["h"], st["w"], st["wd"], st["bw"], st["rb"], st["rc"])


def h_i(x):
    return vl.letter_i(x, vl.STYLES["caps"]["h"], vl.STYLES["caps"]["dot"])


def h_dot(x):
    return poly([(x, -H - 3, 0), (x + W, -H - 3, 0), (x + W, 0, 0), (x, 0, 0)])


HEAVY = {  # letter: (draw(x), advance)
    "K": (h_K, 92), "E": (h_E, 82), "I": (lb.letter_I, W), "R": (lb.letter_R, 92), "A": (lb.letter_A, 92),
    "N": (h_N, 92), "O": (h_O, 92), "S": (h_S, 88), "F": (h_F, 80), "L": (lb.letter_L, 78), "G": (lb.letter_G, 92),
    "H": (lb.letter_H, 92), "T": (vl.letter_T, 86), "B": (lb.letter_B, 92), "D": (vl.letter_D, 92),
    "U": (vl.letter_U, 90), "Y": (vl.letter_Y, 90), "v": (h_v, 92), "i": (h_i, W), ".": (h_dot, W),
}
SPACE = 44.0


def heavy(text):
    """(path, width) of a line in the heavy letters."""
    x, parts = 0.0, []
    for ch in text:
        if ch == " ":
            x += SPACE - G
            continue
        fn, adv = HEAVY[ch]
        parts.append(fn(x))
        x += adv + G
    return " ".join(parts), x - G


# ---------------------------------------------------------------- the lighter cut, for short lines

SUB = vl.SUB


def l_glyph(ch, x):
    sw, bh, ro, ri = SUB["sw"], SUB["bh"], SUB["ro"], SUB["ri"]
    if ch == "T":
        w = 72.0
        c = x + w / 2
        return poly([(x, -C, 0), (x + w, -C, 0), (x + w, -(C - bh), 0), (c + sw / 2, -(C - bh), 0), (c + sw / 2, 0, 0),
                     (c - sw / 2, 0, 0), (c - sw / 2, -(C - bh), 0), (x, -(C - bh), 0)]), w
    if ch == "A":
        w = 78.0
        return (poly([(x, 0, 0), (x, -C, ro), (x + w, -C, ro), (x + w, 0, 0), (x + w - sw, 0, 0), (x + w - sw, -38, 0),
                      (x + sw, -38, 0), (x + sw, 0, 0)]) + " " +
                poly([(x + sw, -(C - bh), ri), (x + w - sw, -(C - bh), ri), (x + w - sw, -38 - bh, 0),
                      (x + sw, -38 - bh, 0)])), w
    if ch == "V":
        w = 80.0
        return vl.letter_v(x, C, w, 22, 24, 0, 0), w
    if ch == "D":
        w = 78.0
        return (poly([(x, 0, 0), (x, -C, 0), (x + w, -C, ro), (x + w, 0, ro)]) + " " +
                poly([(x + sw, -(C - bh), 0), (x + w - sw, -(C - bh), ri), (x + w - sw, -bh, ri), (x + sw, -bh, 0)])), w
    if ch == "E":
        w = 68.0
        a, b = -(50 + bh / 2), -(50 - bh / 2)
        return poly([(x, -C, ro), (x + w, -C, 0), (x + w, -(C - bh), 0), (x + sw, -(C - bh), ri), (x + sw, a, 0),
                     (x + w - 8, a, 0), (x + w - 8, b, 0), (x + sw, b, 0), (x + sw, -bh, ri), (x + w, -bh, 0),
                     (x + w, 0, 0), (x, 0, ro)]), w
    return vl.sub_glyph(ch, x)


def light(text):
    x, parts = 0.0, []
    for ch in text:
        if ch == " ":
            x += SUB["space"] + 14 - SUB["gap"]
            continue
        if ch == "/":
            # a leaning slash as a separator: a thin bar, leaned further than the letters
            parts.append(poly([(x + 18, 0, 0), (x + 18 + SUB["sw"] * 0.8, 0, 0), (x + 46 + SUB["sw"] * 0.8, -C, 0),
                               (x + 46, -C, 0)]))
            x += 64 + SUB["gap"]
            continue
        d, w = l_glyph(ch, x)
        parts.append(d)
        x += w + SUB["gap"]
    return " ".join(parts), x - SUB["gap"]


# ---------------------------------------------------------------- shared pieces


def finished(d, clip_id, finish):
    """A word with the logo finish: 3D edge, top highlight, metallic face (as viduty_logo.word, own clip id)."""
    fi = FINISH[finish]
    return ('<clipPath id="%s"><path fill-rule="evenodd" clip-rule="evenodd" d="%s"/></clipPath>' % (clip_id, d),
            '<path fill="%s" fill-rule="evenodd" transform="%s" d="%s"/>' % (fi["edge"], down(EDGE), d) +
            '<g clip-path="url(#%s)"><path fill="%s" opacity="%s" fill-rule="evenodd" d="%s"/>'
            '<path fill="url(#g-%s)" fill-rule="evenodd" transform="%s" d="%s"/></g>'
            % (clip_id, fi["hi"][0], f(fi["hi"][1]), d, finish, down(BEVEL), d))


def placed(tx, ty, s, inner, shadow=True):
    tr = "translate(%s %s) scale(%s) skewX(-%s)" % (f(tx), f(ty), f(s), f(SKEW))
    g = '<g transform="%s">%s</g>' % (tr, inner)
    return '<g filter="url(#f-shadow)">%s</g>' % g if shadow else g


def base_defs():
    return "".join([face_grad(k) for k in FINISH] + [
        '<filter id="f-shadow" x="-10%" y="-40%" width="120%" height="190%">'
        '<feDropShadow dx="0" dy="5" stdDeviation="5" flood-color="#000" flood-opacity="0.65"/></filter>',
        '<filter id="f-grain" x="0" y="0" width="100%" height="100%">'
        '<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" stitchTiles="stitch"/>'
        '<feColorMatrix type="saturate" values="0"/>'
        '<feComponentTransfer><feFuncA type="table" tableValues="0 0.06"/></feComponentTransfer></filter>',
        '<filter id="f-soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>',
    ])


def glow(id_, colour, peak):
    return ('<radialGradient id="%s"><stop offset="0" stop-color="%s" stop-opacity="%s"/>'
            '<stop offset="0.5" stop-color="%s" stop-opacity="%s"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
            '</radialGradient>' % (id_, colour, f(peak), colour, f(peak * 0.38), colour))


def stripes(x0, y0, y1, n, width, gap, colour, fade=True, id_=None):
    """n parallel bars leaning like the letters, bottom-left corner of the first at (x0, y1)."""
    out = []
    lean = SLANT * (y1 - y0)
    for k in range(n):
        a = x0 + k * (width + gap)
        op = (1.0 - k / (n + 0.5)) if fade else 1.0
        out.append('<path fill="%s" opacity="%s" d="M%s,%s L%s,%s L%s,%s L%s,%s Z"/>'
                   % (colour, f(op), f(a), f(y1), f(a + width), f(y1), f(a + width + lean), f(y0), f(a + lean), f(y0)))
    return "".join(out)


def svg(w, h, defs, body, title):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img">'
            '<title>%s</title>\n<defs>%s</defs>\n%s\n</svg>\n' % (w, h, w, h, title, defs, body))


# ---------------------------------------------------------------- banner


def banner(w=1600, h=460):
    d1, w1 = heavy("KEIRAN")
    d2, w2 = heavy("ROSS")
    s = 1.02
    x2 = w1 + SPACE
    left, base = 112.0, 296.0
    c1, b1 = finished(d1, "c-first", "pink")
    c2, b2 = finished(d2, "c-last", "silver")
    # ROSS sits after KEIRAN: shift its path by x2 with a group.
    word = b1 + '<g transform="translate(%s 0)">%s</g>' % (f(x2), b2)
    clips = c1 + c2   # each clip is in its word's own units (ROSS is shifted by a group around it)
    name = placed(left, base, s, word)
    name_r = left + s * (x2 + w2 + SLANT * C)

    # Sheen: a soft band of light that sweeps across the name every 7 s (a still viewer shows no band).
    sheen_defs = ('<linearGradient id="g-sheen" gradientUnits="userSpaceOnUse" x1="-300" y1="0" x2="0" y2="0">'
                  '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" '
                  'stop-opacity="0.55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
                  '<animateTransform attributeName="gradientTransform" type="translate" values="0 0;%s 0;%s 0" '
                  'keyTimes="0;0.35;1" dur="7s" repeatCount="indefinite"/></linearGradient>'
                  % (f(x2 + w2 + 700), f(x2 + w2 + 700)))
    # On ROSS the sheen's gradient is shifted back by x2 so one band runs across both words.
    sheen = ('<g clip-path="url(#c-first)"><path fill="url(#g-sheen)" fill-rule="evenodd" d="%s"/></g>'
             '<g transform="translate(%s 0)"><g clip-path="url(#c-last)"><g transform="translate(%s 0)">'
             '<path fill="url(#g-sheen)" fill-rule="evenodd" transform="translate(%s 0)" d="%s"/></g></g></g>'
             % (d1, f(x2), f(-x2), f(x2), d2))
    name_sheen = placed(left, base, s, sheen, shadow=False)

    defs = base_defs() + clips + sheen_defs + (
        '<linearGradient id="g-base" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#111113"/>'
        '<stop offset="0.55" stop-color="%s"/><stop offset="1" stop-color="#160912"/></linearGradient>' % INK +
        glow("glow-pink", PINK, 0.34) + glow("glow-hot", PINK, 0.55) +
        '<radialGradient id="g-vig" cx="0.5" cy="0.5" r="0.78"><stop offset="0.62" stop-color="#000" stop-opacity="0"/>'
        '<stop offset="1" stop-color="#000" stop-opacity="0.7"/></radialGradient>'
        '<linearGradient id="g-stripe" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s" stop-opacity="0"/>'
        '<stop offset="0.35" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>' % (PINK, PINK, PINK) +
        '<clipPath id="c-frame"><rect width="%d" height="%d" rx="22"/></clipPath>' % (w, h))

    # Right side: a livery of leaning bars in pink, the lead one silver, with a hot glow at their foot.
    sx = max(name_r + 90, w - 400)
    # They pulse like a light bar: pink bright while silver dims, then the other way round, one swap every 1.2 s
    # (well under the 3-a-second flash limit). A viewer that doesn't animate shows both lit.
    def pulse(vals, begin="0s"):
        return ('<animate attributeName="opacity" values="%s" dur="2.4s" begin="%s" repeatCount="indefinite" '
                'calcMode="spline" keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>' % (vals, begin))
    pink_bars = stripes(sx + 26 + 22, -10, h + 10, 5, 46, 20, "url(#g-stripe)")
    bars = ('<g>%s%s</g>' % (pulse("0.4;1;0.4"), stripes(sx, -10, h + 10, 1, 26, 0, "url(#g-silver)", fade=False)) +
            '<g>%s%s</g>' % (pulse("1;0.45;1"), pink_bars) +
            # a soft bloom over the pink bars that swells with them
            '<g filter="url(#f-soft)" opacity="0.6">%s%s</g>' % (pulse("0.9;0.15;0.9"), pink_bars))
    tag = ('<g transform="translate(%s %s) skewX(-%s)"><rect width="196" height="34" rx="6" fill="%s"/>'
           '<text x="98" y="23.5" text-anchor="middle" fill="%s" font-family="%s" font-size="17" font-weight="700" '
           'letter-spacing="2.5">@KEIRANROSS</text></g>' % (f(left + 32), f(base - s * C - 66), f(SKEW), PINK, INK, FONT))

    body = ['<g clip-path="url(#c-frame)">',
            '<rect width="%d" height="%d" fill="url(#g-base)"/>' % (w, h),
            '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#glow-pink)"/>' % (f(w * 0.86), f(h * 1.05), f(w * 0.42), f(h * 0.9)),
            '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#glow-pink)" opacity="0.55"/>' % (f(left + 200), f(-h * 0.25), f(w * 0.35), f(h * 0.6)),
            bars,
            '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#glow-hot)">%s</ellipse>'
            % (f(sx + 220), f(h + 30), f(300), f(110), pulse("1;0.35;1")),
            '<rect width="%d" height="%d" fill="url(#g-vig)"/>' % (w, h),
            '<rect width="%d" height="%d" filter="url(#f-grain)"/>' % (w, h),
            tag, name, name_sheen,
            '</g>',
            '<rect x="1" y="1" width="%d" height="%d" rx="21" fill="none" stroke="#FFFFFF" stroke-opacity="0.07" stroke-width="2"/>'
            % (w - 2, h - 2)]
    return svg(w, h, defs, "\n".join(body), "Keiran Ross: GTA VI mods on VISE")


# ---------------------------------------------------------------- project cards

CARD_W, CARD_H = 800, 400


# Sorry Officer!: the C and "!" it needs, and a traffic-amber finish for OFFICER!.
def h_C(x, w=86.0):
    return poly([(x, -C, R), (x + w, -C, 0), (x + w, -(C - H), 0), (x + W, -(C - H), r), (x + W, -H, r),
                 (x + w, -H, 0), (x + w, 0, 0), (x, 0, R)])


def h_bang(x):
    return (poly([(x, -C, 0), (x + W, -C, 0), (x + W, -(H + 17), 0), (x, -(H + 17), 0)]) + " " +
            poly([(x, -H, 0), (x + W, -H, 0), (x + W, 0, 0), (x, 0, 0)]))


HEAVY["C"] = (h_C, 86)
HEAVY["!"] = (h_bang, W)
AMBER = "#FFB81C"
FINISH["amber"] = {"face": (("0", "#FFE9A8"), ("0.3", "#FFCB45"), ("0.62", "#F5A80F"), ("0.88", "#D88A00"),
                            ("1", "#E99B0A")), "hi": ("#FFF3CC", 0.9), "edge": "#7A4A00"}


def h_P(x, w=90.0):
    y = 40.0  # bottom of the bowl
    return (poly([(x, 0, 0), (x, -C, 0), (x + w, -C, R), (x + w, -y, R), (x + W, -y, 0), (x + W, 0, 0)]) + " " +
            poly([(x + W, -(C - H), 0), (x + w - W, -(C - H), r), (x + w - W, -(y + H), r), (x + W, -(y + H), 0)]))


def h_M(x, w=118.0):
    m, j = x + w / 2, 6.0
    return poly([(x, 0, 0), (x, -C, 0), (x + W + j, -C, 0), (m, -58, 0), (x + w - W - j, -C, 0), (x + w, -C, 0),
                 (x + w, 0, 0), (x + w - W, 0, 0), (x + w - W, -62, 0), (m, -10, 0), (x + W, -62, 0), (x + W, 0, 0)])


HEAVY["P"] = (h_P, 90)
HEAVY["M"] = (h_M, 118)
RED, BLUE = "#FF2B2B", "#2B6BFF"
LEATHER = "#C8772E"
FINISH["leather"] = {"face": (("0", "#FFD9A6"), ("0.3", "#E9A25A"), ("0.62", "#C8772E"), ("0.88", "#9C5520"),
                              ("1", "#B66A2A")), "hi": ("#FFE8C4", 0.9), "edge": "#4A2408"}
FINISH["red"] = {"face": (("0", "#FFB4AC"), ("0.3", "#FF5A4E"), ("0.62", "#E8261C"), ("0.88", "#C0140C"),
                          ("1", "#D61D14")), "hi": ("#FFE1DC", 0.9), "edge": "#6E0A06"}


def card_frame(w, h, pfx):
    defs = ('<clipPath id="%s-frame"><rect width="%d" height="%d" rx="26"/></clipPath>' % (pfx, w, h) +
            '<linearGradient id="%s-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#151517"/>'
            '<stop offset="1" stop-color="%s"/></linearGradient>' % (pfx, INK))
    under = ('<g clip-path="url(#%s-frame)"><rect width="%d" height="%d" fill="url(#%s-bg)"/>' % (pfx, w, h, pfx))
    over = ('<rect width="%d" height="%d" filter="url(#f-grain)"/></g>'
            '<rect x="1" y="1" width="%d" height="%d" rx="25" fill="none" stroke="#FFFFFF" stroke-opacity="0.09" '
            'stroke-width="2"/>' % (w, h, w - 2, h - 2))
    return defs, under, over


def text_lines(x, y, lines, size=25, colour="#B7BBC4", lh=35):
    out = ['<text x="%s" y="%s" fill="%s" font-family="%s" font-size="%d">' % (f(x), f(y), colour, FONT, size)]
    for k, ln in enumerate(lines):
        out.append('<tspan x="%s" dy="%s">%s</tspan>' % (f(x), "0" if k == 0 else str(lh), ln))
    out.append('</text>')
    return "".join(out)


def title(text, x, base, s, pfx, finish="silver", parts=None):
    """A card title in the heavy letters; parts = [(text, finish)] to mix finishes (e.g. pink vi + silver DUTY)."""
    parts = parts or [(text, finish)]
    clips, inner, cx = "", "", 0.0
    for k, (t, fin) in enumerate(parts):
        d, wd = heavy(t)
        c, b = finished(d, "%s-t%d" % (pfx, k), fin)
        clips += c
        inner += '<g transform="translate(%s 0)">%s</g>' % (f(cx), b)
        cx += wd + G + (12 if fin != parts[-1][1] else 0)
    # Clip paths are in the word's own units; a group shift outside the clip keeps them lined up.
    return clips, placed(x, base, s, inner)


def card_lightbar():
    w, h, pfx = CARD_W, CARD_H, "lb"
    fd, under, over = card_frame(w, h, pfx)
    cd, ttl = title("LIGHTBAR", 50, 118, 0.46, pfx)
    # The light bar from the Lightbar logo, top right, with its red/blue wash.
    bar_w = 330
    s = bar_w / (lb.BAR_X1 - lb.BAR_X0 + SLANT * (lb.BAR_Y1 - lb.BAR_Y0))
    lcy = (lb.BAR_Y0 + lb.BAR_Y1) / 2
    cx, cy = w - 200, 112
    tx = cx - s * ((lb.BAR_X0 + lb.BAR_X1) / 2 + SLANT * (-lcy))
    ty = cy - s * lcy
    ld, lbody = lb.light_bar("cardlb")
    washes = (glow("lb-red", lb.RED["wash"], 0.5) + glow("lb-blue", lb.BLUE["wash"], 0.55))
    wash = ""
    for side, x, vals in (("red", cx - 120, "1;0.4;1"), ("blue", cx + 120, "0.4;1;0.4")):
        wash += ('<ellipse cx="%s" cy="%s" rx="230" ry="170" fill="url(#lb-%s)">%s</ellipse>'
                 % (f(x), f(cy + 10), side, lb.anim("opacity", vals)))
    bar = '<g filter="url(#f-shadow)"><g transform="translate(%s %s) scale(%s) skewX(-%s)">%s</g></g>' % (
        f(tx), f(ty), f(s), f(SKEW), lbody)
    text = text_lines(52, 178, ["Emergency lights and siren in stages.", "Tap for lights, again for the siren,",
                                "again for off. One Luau script."])
    tags = card_tags("lightbar")
    defs = base_defs() + fd + cd + ld + washes
    body = [under, wash, '<rect width="%d" height="%d" fill="%s" opacity="0.35"/>' % (w, h, INK), bar, ttl, text, tags, over]
    return svg(w, h, defs, "\n".join(body), "Lightbar: emergency lights and siren in stages")


def card_nofilter():
    w, h, pfx = CARD_W, CARD_H, "nf"
    fd, under, over = card_frame(w, h, pfx)
    cd, ttl = title("NO FILTER", 50, 118, 0.46, pfx)
    # The real comparison shot: the game's look on the left, No Filter on the right, split by a leaning pink line.
    sx, sy, sw, sh = 452, 170, 320, 180
    lean = 20
    mid = sx + sw / 2
    shots = ('<clipPath id="nf-scr"><rect x="%s" y="%s" width="%s" height="%s" rx="14"/></clipPath>'
             '<clipPath id="nf-left"><path d="M%s,%s L%s,%s L%s,%s L%s,%s Z"/></clipPath>'
             % (sx, sy, sw, sh, sx - 10, sy + sh + 10, mid - lean, sy + sh + 10, mid + lean, sy - 10, sx - 10, sy - 10))
    img = ('<image x="%s" y="%s" width="%s" height="%s" preserveAspectRatio="xMidYMid slice" href="%s"/>')
    scr = ('<g filter="url(#f-shadow)"><g clip-path="url(#nf-scr)">%s<g clip-path="url(#nf-left)">%s</g></g>'
           '<path d="M%s,%s L%s,%s" stroke="%s" stroke-width="6"/>'
           '<rect x="%s" y="%s" width="%s" height="%s" rx="14" fill="none" stroke="#FFFFFF" stroke-opacity="0.18" '
           'stroke-width="2"/></g>'
           % (img % (sx, sy, sw, sh, data_uri(HERE + "/nf-clean.jpg")), img % (sx, sy, sw, sh, data_uri(HERE + "/nf-game.jpg")),
              f(mid - lean), sy + sh + 10, f(mid + lean), sy - 10, PINK, sx, sy, sw, sh))
    lab = ('<g font-family="%s" font-size="14" font-weight="700" letter-spacing="2">'
           '<rect x="%s" y="%s" width="62" height="24" rx="5" fill="%s" fill-opacity="0.8"/>'
           '<text x="%s" y="%s" fill="#D9DCE2" text-anchor="middle">GAME</text>'
           '<rect x="%s" y="%s" width="104" height="24" rx="5" fill="%s"/>'
           '<text x="%s" y="%s" fill="%s" text-anchor="middle">NO FILTER</text></g>'
           % (FONT, sx + 10, sy + sh - 34, INK, sx + 41, sy + sh - 17,
              sx + sw - 114, sy + sh - 34, PINK, sx + sw - 62, sy + sh - 17, INK))
    text = text_lines(52, 178, ["Takes GTA VI's screen filters off:", "the dark vignette and the", "yellow-green tint."])
    tags = card_tags("nofilter")
    defs = base_defs() + fd + cd + shots
    body = [under, ttl, text, scr, lab, tags, over]
    return svg(w, h, defs, "\n".join(body), "No Filter: takes GTA VI's screen filters off")


def card_viduty(w=1640, h=400):
    pfx = "vd"
    fd, under, over = card_frame(w, h, pfx)
    # The viDuty wordmark on the right, big, with the logo's backdrop light.
    s = 0.96
    mark_w = s * (vl.ALL_R - vl.ALL_L)
    cx = w - 70 - mark_w / 2
    cy = h / 2 + 4
    vi_c, vi_b = finished(vl.D_VI, "vd-vi", "pink")
    du_c, du_b = finished(vl.D_DUTY, "vd-du", "silver")
    mark = placed(cx - s * (vl.ALL_L + vl.ALL_R) / 2, cy + s * C / 2, s, vi_b + du_b)
    light_ = (glow("vd-blue", "#2A4CD6", 0.42) + glow("vd-pink", "#C41F80", 0.5) +
              '<radialGradient id="vd-halo"><stop offset="0" stop-color="#02030A" stop-opacity="0.6"/>'
              '<stop offset="1" stop-color="#02030A" stop-opacity="0"/></radialGradient>')
    back = ('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#vd-blue)"/>'
            '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#vd-pink)"/>'
            '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#vd-halo)"/>'
            % (f(cx), f(-h * 0.15), f(mark_w * 0.75), f(h * 0.8), f(cx), f(h * 1.15), f(mark_w * 0.75), f(h * 0.75),
               f(cx), f(cy), f(mark_w * 0.6), f(h * 0.32)))
    bars = stripes(cx - mark_w / 2 - 210, -10, h + 10, 3, 30, 18, PINK)
    head = ('<text x="56" y="92" fill="%s" font-family="%s" font-size="20" font-weight="700" letter-spacing="4">'
            'IN DEVELOPMENT</text>' % (PINK, FONT))
    big = ('<text x="54" y="150" fill="#F2F3F5" font-family="%s" font-size="44" font-weight="700">'
           'A police mod for GTA VI</text>' % FONT)
    text = text_lines(56, 204, ["Traffic stops, pursuits, backup units, K9,",
                                "arrests and a Dispatch that hands you calls.",
                                "Built on VISE, one Luau script at a time."], size=25)
    tags = pills(60, 318, [("SOON", True), ("LUAU", False), ("VISE", False)])
    defs = base_defs() + fd + vi_c + du_c + light_
    body = [under, back, bars, mark, head, big, text, tags, over]
    return svg(w, h, defs, "\n".join(body), "viDuty: a police mod for GTA VI, in development")


def card_sorryofficer(w=1640, h=400):
    pfx = "so"
    fd, under, over = card_frame(w, h, pfx)
    # The title on the right, big, white SORRY and amber OFFICER! with a soft amber glow behind, as on its own page.
    s = 0.62
    d1, w1 = heavy("SORRY")
    d2, w2 = heavy("OFFICER!")
    gap = 52
    total = s * (w1 + gap + w2 + SLANT * C)
    tx = w - 70 - total
    base = h / 2 + s * C / 2 + 4
    c1, sorry = finished(d1, "so-sorry", "silver")
    c2, officer = finished(d2, "so-officer", "amber")
    mark = placed(tx, base, s, sorry) + placed(tx + s * (w1 + gap), base, s, officer)
    back = (glow("so-amber", AMBER, 0.22) +
            '<radialGradient id="so-halo"><stop offset="0" stop-color="#000" stop-opacity="0.5"/>'
            '<stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>')
    light_ = ('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#so-amber)"/>'
              '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#so-halo)"/>'
              % (f(tx + total * 0.62), f(h / 2), f(total * 0.75), f(h * 0.75),
                 f(tx + total / 2), f(h / 2), f(total * 0.6), f(h * 0.3)))
    head = ('<text x="56" y="92" fill="%s" font-family="%s" font-size="20" font-weight="700" letter-spacing="4">'
            'OUT NOW</text>' % (AMBER, FONT))
    big = ('<text x="54" y="150" fill="#F2F3F5" font-family="%s" font-size="44" font-weight="700">'
           'Get pulled over</text>' % FONT)
    text = text_lines(56, 204, ["Police stop you for speeding and red lights:",
                                "pull over for a ticket, or drive off and",
                                "be wanted. Plus more police on the road."], size=25)
    tags = card_tags("sorryofficer")
    defs = base_defs() + fd + c1 + c2 + back
    body = [under, light_, mark, head, big, text, tags, over]
    return svg(w, h, defs, chr(10).join(body), "Sorry Officer!: police pull you over for speeding and red lights")


def heartbeat(x0, x1, y, amp, colour, op, width):
    """A flat line with one heartbeat in it, centred between x0 and x1 (as on Help Me!'s own page)."""
    c = (x0 + x1) / 2
    pts = [(x0, y), (c - 150, y), (c - 120, y - amp * 0.18), (c - 95, y), (c - 60, y), (c - 42, y + amp * 0.22),
           (c - 18, y - amp), (c + 8, y + amp * 0.55), (c + 26, y), (c + 70, y), (c + 110, y - amp * 0.28),
           (c + 150, y), (x1, y)]
    d = "M" + " L".join("%s,%s" % (f(px), f(py)) for px, py in pts)
    return ('<path d="%s" fill="none" stroke="%s" stroke-opacity="%s" stroke-width="%s" stroke-linejoin="round" '
            'stroke-linecap="round"/>' % (d, colour, f(op), f(width)))


def card_helpme(w=1640, h=400):
    pfx = "hm"
    fd, under, over = card_frame(w, h, pfx)
    # HELP white, ME! emergency red on the right, lit red on one side and blue on the other, a heartbeat behind.
    s = 0.62
    d1, w1 = heavy("HELP")
    d2, w2 = heavy("ME!")
    gap = 52
    total = s * (w1 + gap + w2 + SLANT * C)
    tx = w - 90 - total
    base = h / 2 + s * C / 2 + 4
    c1, help_ = finished(d1, "hm-help", "silver")
    c2, me = finished(d2, "hm-me", "red")
    mark = placed(tx, base, s, help_) + placed(tx + s * (w1 + gap), base, s, me)
    mid = base - s * C / 2
    back = (glow("hm-red", RED, 0.3) + glow("hm-blue", BLUE, 0.3) +
            '<radialGradient id="hm-halo"><stop offset="0" stop-color="#000" stop-opacity="0.55"/>'
            '<stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>')
    pulse = "1;0.45;1"
    light_ = ('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#hm-red)">%s</ellipse>'
              '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#hm-blue)">%s</ellipse>'
              % (f(tx + total * 0.15), f(mid), f(total * 0.6), f(h * 0.8), lb.anim("opacity", pulse),
                 f(tx + total * 0.95), f(mid), f(total * 0.6), f(h * 0.8), lb.anim("opacity", "0.45;1;0.45")))
    beat = heartbeat(tx - 260, w + 10, mid, 70, RED, 0.35, 5)
    halo = ('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#hm-halo)"/>'
            % (f(tx + total / 2), f(mid), f(total * 0.6), f(h * 0.3)))
    head = ('<text x="56" y="92" fill="%s" font-family="%s" font-size="20" font-weight="700" letter-spacing="4">'
            'OUT NOW</text>' % (RED, FONT))
    big = ('<text x="54" y="150" fill="#F2F3F5" font-family="%s" font-size="44" font-weight="700">'
           'Call 911 from the phone</text>' % FONT)
    text = text_lines(56, 204, ["Police, fire or an ambulance come to you",
                                "and deal with what's going on.",
                                "One Luau script for VISE."], size=25)
    tags = card_tags("helpme")
    defs = base_defs() + fd + c1 + c2 + back
    body = [under, light_, beat, halo, mark, head, big, text, tags, over]
    return svg(w, h, defs, chr(10).join(body), "Help Me!: call 911 from the phone, and police, fire or EMS come")


def card_sorryofficer_small():
    w, h, pfx = CARD_W, CARD_H, "so"
    fd, under, over = card_frame(w, h, pfx)
    cd, ttl = title("", 50, 118, 0.46, pfx, parts=[("SORRY ", "silver"), ("OFFICER!", "amber")])
    # Amber and blue light washing in from the right, pulsing like a patrol car behind you.
    washes = glow("so-amber", AMBER, 0.42) + glow("so-blue", BLUE, 0.4)
    wash = ""
    for side, x, y, vals in (("amber", w - 230, h * 0.62, "1;0.4;1"), ("blue", w - 40, h * 0.45, "0.4;1;0.4")):
        wash += ('<ellipse cx="%s" cy="%s" rx="260" ry="200" fill="url(#so-%s)">%s</ellipse>'
                 % (f(x), f(y), side, lb.anim("opacity", vals)))
    text = text_lines(52, 178, ["Police stop you for speeding and", "red lights: pull over for a ticket,",
                                "or drive off and be wanted."])
    tags = card_tags("sorryofficer")
    defs = base_defs() + fd + cd + washes
    body = [under, wash,
            '<rect width="%d" height="%d" fill="%s" opacity="0.3"/>' % (w, h, INK), ttl, text, tags, over]
    return svg(w, h, defs, chr(10).join(body), "Sorry Officer!: police pull you over for speeding and red lights")


def card_helpme_small():
    w, h, pfx = CARD_W, CARD_H, "hm"
    fd, under, over = card_frame(w, h, pfx)
    cd, ttl = title("", 50, 118, 0.46, pfx, parts=[("HELP ", "silver"), ("ME!", "red")])
    washes = glow("hm-red", RED, 0.4) + glow("hm-blue", BLUE, 0.4)
    wash = ""
    for side, x, vals in (("red", w - 300, "1;0.45;1"), ("blue", w - 60, "0.45;1;0.45")):
        wash += ('<ellipse cx="%s" cy="%s" rx="250" ry="200" fill="url(#hm-%s)">%s</ellipse>'
                 % (f(x), f(h * 0.62), side, lb.anim("opacity", vals)))
    beat = heartbeat(440, w + 10, 262, 62, "url(#hm-beat)", 0.8, 5)
    washes += ('<linearGradient id="hm-beat" gradientUnits="userSpaceOnUse" x1="440" y1="0" x2="600" y2="0">'
               '<stop offset="0" stop-color="%s" stop-opacity="0"/><stop offset="1" stop-color="%s"/>'
               '</linearGradient>' % (RED, RED))
    text = text_lines(52, 178, ["Call 911 from the phone: police,", "fire or an ambulance come to you",
                                "and deal with what's going on."])
    tags = card_tags("helpme")
    defs = base_defs() + fd + cd + washes
    body = [under, wash, '<rect width="%d" height="%d" fill="%s" opacity="0.3"/>' % (w, h, INK), beat, ttl, text,
            tags, over]
    return svg(w, h, defs, chr(10).join(body), "Help Me!: call 911 from the phone, and police, fire or EMS come")


def horse_mark(x, height, pfx):
    """The horse-head icon (game-icons.net "horse-head" by Delapouite, CC BY 3.0) as one more letter in the leather
    finish, as on Ofhorse's own page. Letter space: baseline 0. Returns (defs, body, width)."""
    import re
    src = open(HERE + "/gi_horse_head.svg", encoding="utf-8").read()
    d = " ".join(m.group(2) for m in re.finditer(r'<path( fill="[^"]*")? d="([^"]+)"', src)
                 if m.group(2) != "M0 0h512v512H0z")
    vw = vh = 512
    k = height / vh
    t = "translate(%s %s) scale(%s)" % (f(x), f(-height), f(k))
    fi = FINISH["leather"]
    stops = "".join('<stop offset="%s" stop-color="%s"/>' % st for st in fi["face"])
    defs = ('<linearGradient id="%s-ig" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="%s">%s'
            '</linearGradient><clipPath id="%s-ic"><path fill-rule="evenodd" transform="%s" d="%s"/></clipPath>'
            % (pfx, f(vh), stops, pfx, t, d))
    body = ('<!-- Horse: horse-head by Delapouite, game-icons.net, CC BY 3.0 -->'
            '<path fill="%s" fill-rule="evenodd" transform="%s %s" d="%s"/>' % (fi["edge"], vl.down(vl.EDGE), t, d) +
            '<g clip-path="url(#%s-ic)"><path fill="%s" opacity="%s" fill-rule="evenodd" transform="%s" d="%s"/>'
            '<path fill="url(#%s-ig)" fill-rule="evenodd" transform="%s %s" d="%s"/></g>'
            % (pfx, fi["hi"][0], f(fi["hi"][1]), t, d, pfx, vl.down(vl.BEVEL), t, d))
    return defs, body, vw * k


def card_ofhorse(w=1640, h=400):
    pfx = "oh"
    fd, under, over = card_frame(w, h, pfx)
    # OF silver + HORSE leather + the horse head, on the right, with a warm leather glow.
    s = 0.78
    d1, w1 = heavy("OF")
    d2, w2 = heavy("HORSE")
    mark_h, mark_gap = C * 1.22, 26
    md, mbody, mw = horse_mark(w2 + mark_gap, mark_h, pfx)
    total = s * (w1 + G + w2 + mark_gap + mw + SLANT * C)
    tx = w - 80 - total
    base = h / 2 + s * C / 2 + 4
    c1, of = finished(d1, "oh-of", "silver")
    c2, hrs = finished(d2, "oh-horse", "leather")
    mark = placed(tx, base, s, of) + placed(tx + s * (w1 + G), base, s, hrs + mbody)
    mid = base - s * C / 2
    back = (glow("oh-glow", LEATHER, 0.3) +
            '<radialGradient id="oh-halo"><stop offset="0" stop-color="#000" stop-opacity="0.5"/>'
            '<stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>')
    light_ = ('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#oh-glow)"/>'
              '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#oh-halo)"/>'
              % (f(tx + total * 0.6), f(mid), f(total * 0.8), f(h * 0.85),
                 f(tx + total / 2), f(mid), f(total * 0.6), f(h * 0.3)))
    head = ('<text x="56" y="92" fill="%s" font-family="%s" font-size="20" font-weight="700" letter-spacing="4">'
            'OUT NOW</text>' % (LEATHER, FONT))
    big = ('<text x="54" y="150" fill="#F2F3F5" font-family="%s" font-size="44" font-weight="700">'
           'Can you ride horses? Ofhorse.</text>' % FONT)
    text = text_lines(56, 204, ["Call a horse, get on, walk, trot and gallop",
                                "on the game's own saddle, with reins.",
                                "Horsepower: 1. Horses harmed: 0."], size=25)
    tags = card_tags("ofhorse")
    defs = base_defs() + fd + c1 + c2 + md + back
    body = [under, light_, mark, head, big, text, tags, over]
    return svg(w, h, defs, chr(10).join(body), "Ofhorse: ride the game's own horses in GTA VI")


def divider(w=1600, h=24):
    # Short leaning bars in the middle, a hairline either side.
    bw, gap, n = 30, 12, 7
    total = n * bw + (n - 1) * gap + SLANT * h
    x0 = (w - total) / 2
    body = ('<rect x="0" y="%s" width="%s" height="2" fill="#FFFFFF" opacity="0.12"/>'
            '<rect x="%s" y="%s" width="%s" height="2" fill="#FFFFFF" opacity="0.12"/>'
            % (f(h / 2 - 1), f(x0 - 30), f(x0 + total + 30), f(h / 2 - 1), f(w - x0 - total - 30)))
    for k in range(n):
        a = x0 + k * (bw + gap)
        op = 1 - abs(k - (n - 1) / 2) / n
        body += ('<path fill="%s" opacity="%s" d="M%s,%s L%s,%s L%s,0 L%s,0 Z"/>'
                 % (PINK, f(op), f(a), f(h), f(a + bw), f(h), f(a + bw + SLANT * h), f(a + SLANT * h)))
    return svg(w, h, "", body, "")


def data_uri(path):
    import base64
    with open(path, "rb") as fh:
        return "data:image/jpeg;base64," + base64.b64encode(fh.read()).decode()


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def main():
    os.makedirs(OUT, exist_ok=True)
    write(OUT + "/banner.svg", banner())
    write(OUT + "/card-lightbar.svg", card_lightbar())
    write(OUT + "/card-nofilter.svg", card_nofilter())
    write(OUT + "/card-viduty.svg", card_viduty())
    write(OUT + "/card-sorryofficer.svg", card_sorryofficer_small())
    write(OUT + "/card-helpme.svg", card_helpme_small())
    write(OUT + "/card-ofhorse.svg", card_ofhorse())
    write(OUT + "/divider.svg", divider())
    print("ok")


if __name__ == "__main__":
    main()
