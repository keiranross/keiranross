"""A contribution graph in the viDuty look: the last year as leaning pink cells.
Reads the public contribution calendar from GitHub's GraphQL API (token in GITHUB_TOKEN) and writes
assets/contributions.svg. Standalone (standard library only) so the daily GitHub Action can run it.
Run:  GITHUB_TOKEN=... python art/contrib.py [login]
"""
import datetime as dt
import json
import math
import os
import sys
import urllib.request

LOGIN = sys.argv[1] if len(sys.argv) > 1 else "keiranross"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "contributions.svg")

PINK = "#FF4FB0"
INK = "#0C0C0D"
FONT = "Bahnschrift, 'DIN Alternate', 'Barlow Semi Condensed', 'Segoe UI', Arial, sans-serif"
SKEW = 13.0
SLANT = math.tan(math.radians(SKEW))
# Empty, then four steps up to the logo pink.
LEVELS = ["#232328", "#4A1636", "#8E1F62", "#D23590", PINK]

QUERY = """query($login: String!) { user(login: $login) { contributionsCollection { contributionCalendar {
  totalContributions weeks { contributionDays { date contributionCount contributionLevel } } } } } }"""
LEVEL_INDEX = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}


def fetch(login):
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        sys.exit("GITHUB_TOKEN is not set")
    req = urllib.request.Request("https://api.github.com/graphql",
                                 data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
                                 headers={"Authorization": "bearer " + token, "User-Agent": "profile-contrib-graph"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    if "errors" in data:
        sys.exit("GraphQL error: %s" % data["errors"][0].get("message"))
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def f(v):
    s = ("%.2f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def cell(x, y, s, rad=4.0):
    """A leaning square (skewed like the letters) with its bottom-left at (x, y + s)."""
    lean = SLANT * s
    return ("M%s,%s L%s,%s L%s,%s L%s,%s Z" % (f(x + rad * 0), f(y + s), f(x + s), f(y + s), f(x + s + lean), f(y),
                                               f(x + lean), f(y)))


def render(cal):
    weeks = cal["weeks"]
    days = [(d["date"], d["contributionCount"]) for w in weeks for d in w["contributionDays"]]
    total = cal["totalContributions"]

    S, GAP = 22.0, 6.0
    step = S + GAP
    left, top = 64.0, 132.0
    w = int(left * 2 + len(weeks) * step + SLANT * S)
    h = int(top + 7 * step + 50)

    parts = []
    # Month labels over the first week that starts in a new month.
    last_month = None
    for i, wk in enumerate(weeks):
        d0 = dt.date.fromisoformat(wk["contributionDays"][0]["date"])
        if d0.month != last_month:
            if last_month is not None or d0.day <= 7:
                parts.append('<text x="%s" y="%s" class="m">%s</text>' % (f(left + i * step + SLANT * 7 * step), f(top - 16),
                                                                         d0.strftime("%b").upper()))
            last_month = d0.month
    # Cells: brighter levels get a glow; they fade in week by week the first time the image shows.
    by_level = {k: [] for k in range(5)}
    for i, wk in enumerate(weeks):
        for d in wk["contributionDays"]:
            row = dt.date.fromisoformat(d["date"]).isoweekday() % 7      # Sunday first, as on GitHub
            x = left + i * step + SLANT * (6 - row) * step
            y = top + row * step
            by_level[LEVEL_INDEX.get(d["contributionLevel"], 0)].append(cell(x, y, S))
    for lvl in range(5):
        if not by_level[lvl]:
            continue
        glow = ' filter="url(#glow)"' if lvl >= 3 else ""
        parts.append('<path fill="%s"%s d="%s"/>' % (LEVELS[lvl], glow, " ".join(by_level[lvl])))

    # A light bar sweeping left to right over the grid every 6 s.
    gw = len(weeks) * step + SLANT * 7 * step
    sweep = ('<rect x="%s" y="%s" width="%s" height="%s" fill="url(#sweep)" clip-path="url(#grid)"/>'
             % (f(left - 10), f(top - 6), f(gw + 20), f(7 * step + 6)))

    stamp = dt.datetime.now(dt.timezone.utc).strftime("%d %b %Y").upper()
    head = ('<g transform="translate(%s 70) skewX(-%s)"><text class="h">THE LAST YEAR</text>'
            '<text x="%s" class="u" text-anchor="end">UPDATED %s</text></g>' % (f(left), f(SKEW), f(w - 2 * left), stamp))

    defs = ('<style>text{font-family:%s}.m{fill:#6E727B;font-size:20px;font-weight:700;letter-spacing:2px}'
            '.h{fill:#F2F3F5;font-size:38px;font-weight:700;letter-spacing:3px}'
            '.u{fill:#6E727B;font-size:19px;font-weight:700;letter-spacing:2px}''</style>' % FONT +
            '<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" '
            'result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
            '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#151517"/>'
            '<stop offset="1" stop-color="' + INK + '"/></linearGradient>' +
            '<linearGradient id="sweep" gradientUnits="userSpaceOnUse" x1="-220" y1="0" x2="0" y2="0">'
            '<stop offset="0" stop-color="%s" stop-opacity="0"/><stop offset="0.8" stop-color="%s" stop-opacity="0.22"/>'
            '<stop offset="0.93" stop-color="#FFFFFF" stop-opacity="0.45"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>'
            '<animateTransform attributeName="gradientTransform" type="translate" values="0 0;%s 0;%s 0" '
            'keyTimes="0;0.6;1" dur="6s" repeatCount="indefinite"/></linearGradient>'
            % (PINK, PINK, f(w + 400), f(w + 400)) +
            '<clipPath id="grid"><path d="%s"/></clipPath>' % " ".join(by_level[k][j] for k in range(5)
                                                                      for j in range(len(by_level[k]))) +
            '<clipPath id="frame"><rect width="%d" height="%d" rx="22"/></clipPath>' % (w, h))
    body = ('<g clip-path="url(#frame)"><rect width="%d" height="%d" fill="url(#bg)"/></g>' % (w, h) +
            '<rect x="1" y="1" width="%d" height="%d" rx="21" fill="none" stroke="#FFFFFF" stroke-opacity="0.08" '
            'stroke-width="2"/>' % (w - 2, h - 2) + head + "".join(parts) + sweep)
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img">'
            '<title>%s contributions in the last year</title><defs>%s</defs>%s</svg>\n'
            % (w, h, w, h, "{:,}".format(total), defs, body))


def main():
    svg = render(fetch(LOGIN))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(svg)
    print("ok", OUT)


if __name__ == "__main__":
    main()
