"""The small leaning tags on the mod cards (version, LUAU, VISE). Standard library only, so the GitHub Action can redraw
them without the branding scripts: profile_art.py draws the cards with these, versions.py swaps in the latest release.
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
VERSIONS = os.path.join(HERE, "versions.json")

SKEW = 13.0
SLANT = math.tan(math.radians(SKEW))
PINK = "#FF4FB0"
INK = "#0C0C0D"
AMBER = "#FFB81C"
RED = "#FF2B2B"
LEATHER = "#C8772E"
FONT = "Bahnschrift, 'DIN Alternate', 'Barlow Semi Condensed', 'Segoe UI', Arial, sans-serif"

# Each card with a version tag: its picture, the repo whose latest release names the version, where the tags sit,
# the plain tags after the version, and the colour of the filled one.
CARDS = {
    "lightbar": {"svg": "card-lightbar.svg", "repo": "keiranross/lightbar", "x": 56, "y": 318,
                 "after": ["LUAU"], "colour": PINK},
    "nofilter": {"svg": "card-nofilter.svg", "repo": "keiranross/nofilter", "x": 56, "y": 318,
                 "after": ["LUAU"], "colour": PINK},
    "sorryofficer": {"svg": "card-sorryofficer.svg", "repo": "keiranross/SorryOfficer", "x": 56, "y": 318,
                     "after": ["LUAU", "VISE"], "colour": AMBER},
    "helpme": {"svg": "card-helpme.svg", "repo": "keiranross/HelpMe", "x": 56, "y": 318,
               "after": ["LUAU", "VISE"], "colour": RED},
    "ofhorse": {"svg": "card-ofhorse.svg", "repo": "keiranross/Ofhorse", "x": 60, "y": 318,
                "after": ["LUAU", "VISE"], "colour": LEATHER},
}
START, END = "<!--tags-->", "<!--/tags-->"


def f(v):
    s = ("%.2f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pills(x, y, items, colour=None):
    """Small leaning tags; items = [(label, filled)]."""
    out, cx = [], x
    for label, filled in items:
        wpx = 22 + len(label) * 12.2
        out.append('<g transform="translate(%s %s) skewX(-%s)"><rect width="%s" height="34" rx="6" fill="%s" %s/>'
                   '<text x="%s" y="23.5" text-anchor="middle" fill="%s" font-family="%s" font-size="17" '
                   'font-weight="700" letter-spacing="1.5">%s</text></g>'
                   % (f(cx), f(y), f(SKEW), f(wpx), (colour or PINK) if filled else "none",
                      "" if filled else 'stroke="#FFFFFF" stroke-opacity="0.28" stroke-width="2"',
                      f(wpx / 2), INK if filled else "#D9DCE2", FONT, label))
        cx += wpx + 14
    return "".join(out)


def load_versions():
    with open(VERSIONS, encoding="utf-8") as fh:
        return json.load(fh)


def card_tags(name, version=None):
    """The card's tag row, between markers so versions.py can find and redraw it."""
    c = CARDS[name]
    v = version or load_versions()[name]
    items = [("v" + v, True)] + [(t, False) for t in c["after"]]
    return START + pills(c["x"], c["y"], items, c["colour"]) + END
