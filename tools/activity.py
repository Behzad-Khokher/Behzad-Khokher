#!/usr/bin/env python3
"""Regenerate assets/activity.svg from GitHub contribution data (needs `gh` logged in)."""
import json, subprocess, datetime, os

USER = "Behzad-Khokher"
YEAR = datetime.date.today().year
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "activity.svg")

def gql(q):
    return json.loads(subprocess.check_output(["gh", "api", "graphql", "-f", f"query={q}"]))["data"]

cal = gql(f'{{ user(login:"{USER}"){{ contributionsCollection(from:"{YEAR}-01-01T00:00:00Z", to:"{YEAR}-12-31T23:59:59Z"){{ contributionCalendar{{ totalContributions weeks{{ contributionDays{{ date contributionCount weekday }} }} }} }} }} }}')["user"]["contributionsCollection"]["contributionCalendar"]
years = {}
for y in range(YEAR - 3, YEAR + 1):
    years[y] = gql(f'{{ user(login:"{USER}"){{ contributionsCollection(from:"{y}-01-01T00:00:00Z", to:"{y}-12-31T23:59:59Z"){{ contributionCalendar{{ totalContributions }} }} }} }}')["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]

days = [d for w in cal["weeks"] for d in w["contributionDays"]]
active = sum(1 for d in days if d["contributionCount"] > 0)
total = cal["totalContributions"]
mx = max(d["contributionCount"] for d in days) or 1

W, H = 1200, 285
cell, gap = 13, 3
x0, y0 = 40, 120
shades = ["#16213a", "#0b4f63", "#08799a", "#00a3cc", "#5ee0ff"]
def shade(c):
    if c == 0: return shades[0]
    r = c / mx
    return shades[1] if r < .15 else shades[2] if r < .35 else shades[3] if r < .65 else shades[4]

cells = []
for wi, w in enumerate(cal["weeks"]):
    for d in w["contributionDays"]:
        x = x0 + wi * (cell + gap); y = y0 + d["weekday"] * (cell + gap)
        cells.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{shade(d["contributionCount"])}"><title>{d["date"]}: {d["contributionCount"]}</title></rect>')

months = []
seen = set()
for wi, w in enumerate(cal["weeks"]):
    m = w["contributionDays"][0]["date"][:7]
    if m not in seen and w["contributionDays"][0]["date"][8:] <= "07":
        seen.add(m)
        name = datetime.date(int(m[:4]), int(m[5:]), 1).strftime("%b")
        months.append(f'<text x="{x0 + wi*(cell+gap)}" y="{y0-10}" class="m">{name}</text>')

bx, by, bw, bh = 930, 140, 220, 120
ymax = max(years.values()) or 1
bars = []
for i, (y, v) in enumerate(years.items()):
    h = max(4, v / ymax * bh); x = bx + i * 56
    cur = y == YEAR
    bars.append(f'<rect x="{x}" y="{by+bh-h:.1f}" width="34" height="{h:.1f}" rx="5" fill="{"url(#g)" if cur else "#1d3b5c"}"/>'
                f'<text x="{x+17}" y="{by+bh-h-8:.1f}" class="v" text-anchor="middle">{v:,}</text>'
                f'<text x="{x+17}" y="{by+bh+18}" class="m" text-anchor="middle">{y}</text>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{total:,} GitHub contributions in {YEAR}">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a1020"/><stop offset="1" stop-color="#0f1a33"/></linearGradient>
<linearGradient id="g" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#00add8"/><stop offset="1" stop-color="#7c6cff"/></linearGradient>
<linearGradient id="top" x1="0" x2="1"><stop offset="0" stop-color="#00add8"/><stop offset="1" stop-color="#7c6cff"/></linearGradient>
<style>text{{font-family:-apple-system,"Segoe UI",Inter,Helvetica,Arial,sans-serif;fill:#e6edf7}}.t{{font-size:22px;font-weight:700}}.s{{font-size:13px;fill:#8ea3c0}}.m{{font-size:11px;fill:#6f84a3}}.v{{font-size:12px;font-weight:600;fill:#cfe7ff}}.big{{font-size:34px;font-weight:800}}.k{{font-size:12px;fill:#8ea3c0}}</style></defs>
<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/><rect x="0" y="0" width="{W}" height="3" rx="1.5" fill="url(#top)"/>
<text x="40" y="52" class="t">Shipping, every week <tspan fill="#00add8">· {YEAR}</tspan></text>
<text x="40" y="76" class="s">Most of this is production work in private company repos (Alfred, Careem), so it shows here only as counts.</text>
{''.join(months)}
{''.join(cells)}
<text x="40" y="{y0+7*(cell+gap)+26}" class="k">Less</text>
{''.join(f'<rect x="{78+i*17}" y="{y0+7*(cell+gap)+15}" width="13" height="13" rx="3" fill="{c}"/>' for i,c in enumerate(shades))}
<text x="{78+5*17+6}" y="{y0+7*(cell+gap)+26}" class="k">More</text>
<text x="{x0+30*(cell+gap)}" y="{y0+7*(cell+gap)+27}" class="k"><tspan class="v" fill="#5ee0ff">{total:,}</tspan> contributions · <tspan class="v" fill="#5ee0ff">{active}</tspan> active days</text>
<text x="{bx}" y="105" class="s">Contributions per year</text>
{''.join(bars)}
</svg>'''
open(OUT, "w").write(svg)
print("wrote", OUT, total, active, years)
