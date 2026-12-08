#!/usr/bin/env python3
"""Generate the SVG cards used in the profile README from live GitHub data.

Only public data is read. Standard library only.

Usage:  GITHUB_TOKEN=... python3 scripts/build_cards.py [login] [--activity]
"""
import json
import os
import sys
import urllib.request
from datetime import date
from html import escape
from pathlib import Path

ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
LOGIN = ARGS[0] if ARGS else os.environ.get("GITHUB_REPOSITORY_OWNER", "unknown707404")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
OUT = Path(__file__).resolve().parent.parent / "assets"

BG, BORDER, TEXT, MUTED, ACCENT = "#0d1117", "#30363d", "#e6edf3", "#8b949e", "#58a6ff"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"
LANG_COLORS = {
    "JavaScript": "#f1e05a", "TypeScript": "#3178c6", "CSS": "#663399", "HTML": "#e34c26",
    "Shell": "#89e051", "Python": "#3572A5", "Dart": "#00B4AB", "Kotlin": "#A97BFF",
    "PowerShell": "#012456", "PLpgSQL": "#336790",
}
HEAT = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]


def api(path, body=None):
    req = urllib.request.Request(
        "https://api.github.com" + path,
        data=json.dumps(body).encode() if body else None,
        headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-cards"},
    )
    if TOKEN:
        req.add_header("Authorization", "Bearer " + TOKEN)
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)


def frame(width, height, title, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">'
        f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="10" fill="{BG}" stroke="{BORDER}"/>'
        f'<text x="24" y="36" fill="{MUTED}" font-family="{MONO}" font-size="12" letter-spacing="1.5">'
        f"{escape(title.upper())}</text>{body}</svg>\n"
    )


def languages_card(totals):
    total = sum(totals.values()) or 1
    items = sorted(totals.items(), key=lambda kv: -kv[1])[:6]
    x, bar = 24.0, ""
    for name, size in items:
        w = 372 * size / total
        bar += f'<rect x="{x:.1f}" y="54" width="{max(w, 1):.1f}" height="8" fill="{LANG_COLORS.get(name, MUTED)}"/>'
        x += w
    body = f'<clipPath id="r"><rect x="24" y="54" width="372" height="8" rx="4"/></clipPath><g clip-path="url(#r)">{bar}</g>'
    for i, (name, size) in enumerate(items):
        cx, cy = 24 + (i % 2) * 190, 92 + (i // 2) * 28
        body += (
            f'<circle cx="{cx + 5}" cy="{cy - 5}" r="5" fill="{LANG_COLORS.get(name, MUTED)}"/>'
            f'<text x="{cx + 18}" y="{cy}" fill="{TEXT}" font-family="{FONT}" font-size="13">{escape(name)}'
            f'<tspan fill="{MUTED}" font-family="{MONO}" font-size="12">  {100 * size / total:.1f}%</tspan></text>'
        )
    rows = (len(items) + 1) // 2
    return frame(420, 82 + rows * 28, "Languages, public repositories", body)


def activity_card(calendar):
    weeks = calendar["weeks"]
    peak = max((d["contributionCount"] for w in weeks for d in w["contributionDays"]), default=0)
    cell, gap, left, top = 11, 3, 24, 56
    body = ""
    for wi, week in enumerate(weeks):
        for day in week["contributionDays"]:
            n = day["contributionCount"]
            level = 0 if n == 0 else min(4, 1 + (4 * (n - 1)) // max(peak, 1))
            di = date.fromisoformat(day["date"]).isoweekday() % 7
            body += (
                f'<rect x="{left + wi * (cell + gap)}" y="{top + di * (cell + gap)}" width="{cell}" '
                f'height="{cell}" rx="2" fill="{HEAT[level]}"><title>{day["date"]}: {n}</title></rect>'
            )
    width = left * 2 + len(weeks) * (cell + gap) - gap
    body += (
        f'<text x="{width - 24}" y="36" fill="{MUTED}" font-family="{MONO}" font-size="12" text-anchor="end">'
        f'{calendar["totalContributions"]} in the last 12 months</text>'
    )
    return frame(width, top + 7 * (cell + gap) + 16, "Contribution activity", body)


def main():
    repos = [r for r in api(f"/users/{LOGIN}/repos?per_page=100&type=owner") if not r["fork"] and r["name"] != LOGIN]
    totals = {}
    for repo in repos:
        for name, size in api(f"/repos/{LOGIN}/{repo['name']}/languages").items():
            totals[name] = totals.get(name, 0) + size
    OUT.mkdir(exist_ok=True)
    (OUT / "languages.svg").write_text(languages_card(totals))
    print(f"languages card written for {LOGIN}: {len(repos)} public repositories")

    # The activity card is opt-in. Refreshing it on a schedule would create a
    # commit every time the count changed, and each commit would change the count.
    if "--activity" in sys.argv:
        query = (
            "query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{"
            "totalContributions weeks{contributionDays{date contributionCount}}}}}}"
        )
        calendar = api("/graphql", {"query": query, "variables": {"login": LOGIN}})["data"]["user"][
            "contributionsCollection"]["contributionCalendar"]
        (OUT / "activity.svg").write_text(activity_card(calendar))
        print(f"activity card written: {calendar['totalContributions']} contributions")


if __name__ == "__main__":
    main()
