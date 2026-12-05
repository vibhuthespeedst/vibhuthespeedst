"""Builds the profile cover and README count line from live GitHub pull request counts."""
import base64
import json
import os
import re
import subprocess
import urllib.parse
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "scripts" / "fonts"
ASSETS = ROOT / "assets"
CACHE = ROOT / "scripts" / "counts.json"
USER = "vibhuthespeedst"
EXCLUDE = "-user:rajeshrajeshrajesh -user:vibhuthespeedst"

GREEN, PAPER, YELLOW, MIST = "#0E4B3B", "#F2F5F1", "#F2D649", "#C3D8CF"

PAPERS = {
    "wso2/fhir-server": [("No duplicate from an If-None-Exist it can't evaluate", 101),
                         ("LIKE wildcards escaped in text searches", 123)],
    "apache/iceberg-python": [("Row count kept when a scan selects no columns", 4161)],
    "uutils/coreutils": [("base58 input decoded in one piece", 15852)],
    "gophercloud/gophercloud": [("Tags escaped in the request URL", 4067)],
    "openeverest/openeverest": [("Read access checked on cross-instance restores", 3494)],
}
LABELS = {"gophercloud/gophercloud": "gophercloud", "openeverest/openeverest": "openeverest"}

class Face:
    def __init__(self, name, family):
        self.path = FONTS / f"{name}.ttf"
        self.family = family
        font = TTFont(self.path)
        self.upm = font["head"].unitsPerEm
        self.cmap = font.getBestCmap()
        self.hmtx = font["hmtx"].metrics
        self.space = self.hmtx[self.cmap[32]][0]

    def width(self, text, size, tracking=0):
        units = sum(self.hmtx[self.cmap[ord(c)]][0] if ord(c) in self.cmap else self.space for c in text)
        return units * size / self.upm + tracking * max(len(text) - 1, 0)

    def css(self):
        data = base64.b64encode(self.path.read_bytes()).decode()
        return f"@font-face{{font-family:'{self.family}';src:url(data:font/ttf;base64,{data}) format('truetype');}}"


DISPLAY = Face("archivo-display", "AD")
SEMI = Face("archivo-semibold", "AS")
REG = Face("archivo-regular", "AR")


def text(x, y, s, face, size, fill, anchor="start", tracking=0, opacity=None):
    attrs = f'x="{x:.1f}" y="{y:.1f}" font-family="{face.family}" font-size="{size}" fill="{fill}"'
    if anchor != "start":
        attrs += f' text-anchor="{anchor}"'
    if tracking:
        attrs += f' letter-spacing="{tracking}"'
    if opacity is not None:
        attrs += f' fill-opacity="{opacity}"'
    return f"<text {attrs}>{escape(s)}</text>"


def token():
    for key in ("GITHUB_TOKEN", "GH_TOKEN"):
        if os.environ.get(key):
            return os.environ[key]
    try:
        return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def search(query):
    url = "https://api.github.com/search/issues?" + urllib.parse.urlencode({"q": query, "per_page": 100})
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": USER})
    tok = token()
    if tok:
        req.add_header("Authorization", f"Bearer {tok}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def counts():
    try:
        merged = search(f"author:{USER} is:pr is:merged {EXCLUDE}")
        review = search(f"author:{USER} is:pr is:open {EXCLUDE}")
        venues = {}
        for item in merged["items"]:
            repo = item["repository_url"].split("/repos/")[1]
            venues[repo] = venues.get(repo, 0) + 1
        data = {"accepted": merged["total_count"], "review": review["total_count"], "venues": venues}
        CACHE.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return data
    except Exception as err:
        print(f"GitHub search failed ({err}); using {CACHE.name}")
        return json.loads(CACHE.read_text(encoding="utf-8"))


def ordered_venues(venues):
    rank = {repo: i for i, repo in enumerate(PAPERS)}
    return sorted(venues.items(), key=lambda kv: (-kv[1], rank.get(kv[0], 99), kv[0]))


def contents(x1, x2, y, data, sizes, max_y):
    head, venue_size, paper_size, row, paper_row = sizes
    parts = [text(x1, y, "CONTENTS", SEMI, head, PAPER, tracking=3),
             f'<rect x="{x1}" y="{y + 14}" width="{x2 - x1}" height="1" fill="{PAPER}" fill-opacity="0.6"/>']
    y += 14 + row
    top = max(data["venues"].values())
    items = ordered_venues(data["venues"])
    for i, (repo, n) in enumerate(items):
        papers = PAPERS.get(repo, [])
        weight = 1 + 6 * n / top
        need = row + weight + (len(papers) + 0.7) * paper_row
        rest = len(items) - i
        if y + need > max_y and rest > 1:
            parts.append(text(x1, y, f"and {rest} more projects", REG, paper_size, MIST))
            break
        parts.append(text(x1, y, LABELS.get(repo, repo), SEMI, venue_size, PAPER))
        parts.append(text(x2, y, str(n), SEMI, venue_size, PAPER, anchor="end"))
        parts.append(f'<rect x="{x1}" y="{y + 10:.1f}" width="{x2 - x1}" height="{weight:.1f}" fill="{PAPER}"/>')
        y += 10 + weight + paper_row * 0.25
        for title, num in papers:
            y += paper_row
            label = f"#{num}"
            tx = x1 + 18
            room = x2 - REG.width(label, paper_size) - 40 - tx
            fit = min(paper_size, paper_size * room / REG.width(title, paper_size))
            parts.append(text(tx, y, title, REG, round(fit, 1), MIST))
            parts.append(text(x2, y, label, REG, paper_size, MIST, anchor="end"))
            lead_a = tx + REG.width(title, fit) + 10
            lead_b = x2 - REG.width(label, paper_size) - 10
            if lead_b - lead_a > 12:
                parts.append(f'<line x1="{lead_a:.1f}" y1="{y - 5:.1f}" x2="{lead_b:.1f}" y2="{y - 5:.1f}" '
                             f'stroke="{MIST}" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="0 7"/>')
        y += row + paper_row * 0.45
    return parts, y - paper_row * 0.45


def masthead(x0, width, y_first, data, s):
    size = min(s["mast_max"], width / (DISPLAY.width("Mishra", 1) + 0.01))
    lead = size * 0.9
    y2 = y_first + lead
    parts = [text(x0 - size * 0.03, y_first, "Vibhu", DISPLAY, round(size, 1), PAPER),
             text(x0 - size * 0.03, y2, "Mishra", DISPLAY, round(size, 1), PAPER)]
    y = y2 + s["gap"]
    parts.append(f'<rect x="{x0}" y="{y:.1f}" width="{width}" height="3" fill="{PAPER}"/>')
    y += s["issue"] + 16
    parts.append(text(x0, y, "COLLECTED FIXES", SEMI, s["issue"], PAPER, tracking=2.5))
    parts.append(text(x0 + width, y, "VOL. 1 · 2026", SEMI, s["issue"], PAPER, anchor="end", tracking=2.5))
    parts.append(f'<rect x="{x0}" y="{y + 12:.1f}" width="{width}" height="1" fill="{PAPER}"/>')
    y += 12 + s["roles"] + 26
    parts.append(text(x0, y, "Backend developer, data engineer, AI agent developer", REG, s["roles"], MIST))
    y += s["count"] + 26
    first = f"{data['accepted']} merged"
    parts.append(text(x0, y, first, SEMI, s["count"], PAPER))
    gap = s["count"] * 0.45
    dot_x = x0 + SEMI.width(first, s["count"]) + gap
    parts.append(text(dot_x, y, "·", REG, s["count"], MIST))
    parts.append(text(dot_x + REG.width("·", s["count"]) + gap, y, f"{data['review']} under review", REG, s["count"], MIST))
    y += s["corr"] + 34
    label = "Correspondence"
    parts.append(text(x0, y, label, REG, s["corr_label"], MIST))
    parts.append(text(x0 + REG.width(label, s["corr_label"]) + s["corr_label"] * 0.6, y, "vibhucr07@gmail.com", SEMI, s["corr"], YELLOW))
    return parts, y


def readme(data):
    names = [LABELS.get(repo, repo) for repo, _ in ordered_venues(data["venues"])]
    where = ", ".join(names[:-1]) + f" and {names[-1]}" if len(names) > 1 else names[0]
    line = (f"<!-- counts -->{data['accepted']} of my pull requests are merged so far, in {where}, "
            f"and {data['review']} more are under review.<!-- /counts -->")
    path = ROOT / "README.md"
    page = path.read_text(encoding="utf-8")
    path.write_text(re.sub(r"<!-- counts -->.*?<!-- /counts -->", lambda _: line, page), encoding="utf-8")


def svg(w, h, title, body, faces):
    style = "".join(f.css() for f in faces)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h:.0f}" width="{w}" height="{h:.0f}" '
            f'role="img" aria-labelledby="t"><title id="t">{escape(title)}</title><style>{style}</style>'
            + "".join(body) + "</svg>\n")


def cover(data):
    title = (f"Vibhu Mishra, collected fixes, volume 1, 2026: {data['accepted']} pull requests merged "
             f"and {data['review']} under review. Correspondence: vibhucr07@gmail.com")
    w, h = 1280, 640
    left, _ = masthead(64, 576, 176, data, {"mast_max": 168, "gap": 30, "issue": 15, "roles": 21,
                                             "count": 33, "corr": 24, "corr_label": 19})
    right, _ = contents(720, 1216, 84, data, (15, 23, 17, 34, 29), h - 48)
    body = [f'<rect width="{w}" height="{h}" fill="{GREEN}"/>'] + left + right
    (ASSETS / "cover.svg").write_text(svg(w, h, title, body, (DISPLAY, SEMI, REG)), encoding="utf-8")


if __name__ == "__main__":
    data = counts()
    cover(data)
    readme(data)
    print(f"accepted {data['accepted']}, under review {data['review']}, venues {len(data['venues'])}")
