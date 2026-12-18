"""Keeps the version tags on the mod cards at each mod's latest GitHub release.
Reads releases/latest for every card in tags.CARDS, stores the versions in art/versions.json and redraws only the tag
row of each card picture in assets/. Standard library only (run by .github/workflows/versions.yml).
Run:  GITHUB_TOKEN=... python art/versions.py     (the token is optional; it only raises GitHub's rate limit)
"""
import json
import os
import re
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tags  # noqa: E402

ASSETS = os.path.join(os.path.dirname(tags.HERE), "assets")
VERSION = re.compile(r"^v?(\d+(?:\.\d+){1,3})$")
PILL = r'<g transform="translate\([\d.]+ %d\) skewX\(-13\)"><rect[^>]*/><text[^>]*>[^<]*</text></g>'


def latest(repo):
    req = urllib.request.Request("https://api.github.com/repos/%s/releases/latest" % repo,
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-card-versions"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as resp:
        tag = json.load(resp).get("tag_name", "")
    m = VERSION.match(tag.strip())
    if not m:
        raise ValueError("unexpected tag %r" % tag)
    return m.group(1)


def tag_row(svg, c):
    """(start, end) of the card's tag row: between the markers, or the bare pills of a card drawn before them."""
    a = svg.find(tags.START)
    if a >= 0:
        b = svg.index(tags.END, a) + len(tags.END)
        return a, b
    first = '<g transform="translate\\(%s %d\\) skewX' % (re.escape(tags.f(c["x"])), c["y"])
    m = re.search("(?=%s)(?:%s)+" % (first, PILL % c["y"]), svg)
    if not m:
        raise ValueError("no tag row found")
    return m.start(), m.end()


def main():
    versions = tags.load_versions()
    for name, c in tags.CARDS.items():
        try:
            v = latest(c["repo"])
        except Exception as e:  # keep the old version; the next run tries again
            print("::warning::%s: %s (kept %s)" % (name, e, versions[name]))
            continue
        path = os.path.join(ASSETS, c["svg"])
        with open(path, encoding="utf-8") as fh:
            svg = fh.read()
        a, b = tag_row(svg, c)
        new = svg[:a] + tags.card_tags(name, v) + svg[b:]
        if new != svg:
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(new)
        if v != versions[name]:
            print("%s: %s -> %s" % (name, versions[name], v))
        versions[name] = v
    with open(tags.VERSIONS, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(versions, fh, indent=2)
        fh.write("\n")


if __name__ == "__main__":
    main()
