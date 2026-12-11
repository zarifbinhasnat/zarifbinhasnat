"""Draw the last year's contributions as an SVG line graph.

Reads the contribution calendar from GitHub's GraphQL API (token in GH_TOKEN)
and writes the SVG to the path given as the first argument. With --sample it
uses made-up numbers instead, to check the drawing without a token.
"""
import datetime as dt
import json
import os
import random
import sys
import urllib.request

USER = os.environ.get("GH_USER", "zarifbinhasnat")
QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""

W, H = 900, 260
LEFT, RIGHT, TOP, BOTTOM = 48, 20, 50, 36
BG, GRID, TEXT, LINE, AREA = "#0D1117", "#21262D", "#8B949E", "#2DD4BF", "#0F766E"


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {os.environ['GH_TOKEN']}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if "errors" in body:
        raise SystemExit(f"GitHub API error: {body['errors']}")
    cal = body["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = [
        (w["contributionDays"][0]["date"], sum(d["contributionCount"] for d in w["contributionDays"]))
        for w in cal["weeks"]
    ]
    return cal["totalContributions"], weeks


def sample():
    start = dt.date.today() - dt.timedelta(weeks=52)
    weeks = [((start + dt.timedelta(weeks=i)).isoformat(), random.randint(0, 60)) for i in range(53)]
    return sum(c for _, c in weeks), weeks


def draw(total, weeks):
    top = max(max(c for _, c in weeks), 1)
    pw, ph = W - LEFT - RIGHT, H - TOP - BOTTOM
    n = len(weeks)

    def x(i):
        return LEFT + pw * i / max(n - 1, 1)

    def y(c):
        return TOP + ph * (1 - c / top)

    pts = [(x(i), y(c)) for i, (_, c) in enumerate(weeks)]
    line = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    area = f"{LEFT},{TOP + ph} {line} {LEFT + pw},{TOP + ph}"

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'font-family="Segoe UI, Helvetica, Arial, sans-serif">',
        f'<rect width="{W}" height="{H}" rx="10" fill="{BG}"/>',
        f'<text x="{LEFT}" y="30" fill="{LINE}" font-size="16" font-weight="600">Contributions in the last year</text>',
        f'<text x="{W - RIGHT}" y="30" fill="#FFFFFF" font-size="16" font-weight="600" text-anchor="end">{total:,}</text>',
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{AREA}" stop-opacity="0.8"/>'
        f'<stop offset="1" stop-color="{AREA}" stop-opacity="0.05"/></linearGradient></defs>',
    ]
    for k in range(5):
        gy = TOP + ph * k / 4
        val = round(top * (1 - k / 4))
        out.append(f'<line x1="{LEFT}" y1="{gy:.1f}" x2="{LEFT + pw}" y2="{gy:.1f}" stroke="{GRID}"/>')
        out.append(f'<text x="{LEFT - 8}" y="{gy + 4:.1f}" fill="{TEXT}" font-size="11" text-anchor="end">{val}</text>')
    seen = None
    for i, (date, _) in enumerate(weeks):
        month = date[:7]
        if month != seen:
            seen = month
            if i > 0:
                label = dt.date.fromisoformat(date).strftime("%b")
                out.append(f'<text x="{x(i):.1f}" y="{H - 12}" fill="{TEXT}" font-size="11" text-anchor="middle">{label}</text>')
    out.append(f'<polygon points="{area}" fill="url(#g)"/>')
    out.append(f'<polyline points="{line}" fill="none" stroke="{LINE}" stroke-width="2.2" stroke-linejoin="round"/>')
    for px, py in pts:
        out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.4" fill="#FFFFFF"/>')
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    path = sys.argv[1]
    total, weeks = sample() if "--sample" in sys.argv else fetch()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w") as f:
        f.write(draw(total, weeks))
    print(f"wrote {path}: {total} contributions over {len(weeks)} weeks")
