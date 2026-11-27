#!/usr/bin/env python3
"""Draws assets/github-stats.svg from the GitHub GraphQL API (standard library only).

In GitHub Actions:  GITHUB_TOKEN=... GH_LOGIN=<username> python3 scripts/profile_stats.py
Empty first card:   python3 scripts/profile_stats.py --placeholder
If the API call fails the script exits with an error and keeps the previous card.
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets" / "github-stats.svg"
BLACK, LINE, WHITE, MUTED = "#03050A", "#1B2A47", "#F2F7FF", "#8FA3C4"
BLUE, ICE = "#2F81F7", "#9CCBFF"
LANG_COLORS = ["#2F81F7", "#9CCBFF", "#1553B7", "#D6EBFF", "#44597F"]
HIDDEN_LANGUAGES = {"Jupyter Notebook"}  # notebook output inflates byte counts
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

QUERY = """
query ($login: String!) {
  user(login: $login) {
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      nodes {
        name
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } }
      }
    }
  }
}
"""


def fetch(login, token):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors") or not (payload.get("data") or {}).get("user"):
        sys.exit(f"GitHub API error: {payload.get('errors') or 'user not found'}")
    return payload["data"]["user"]


def streaks(counts):
    """Returns (current, longest). A day that is still empty today does not break a streak."""
    longest = run = 0
    for count in counts:
        run = run + 1 if count else 0
        longest = max(longest, run)
    tail = counts[:-1] if counts and not counts[-1] else counts
    current = 0
    for count in reversed(tail):
        if not count:
            break
        current += 1
    return current, longest


def text(x, y, value, size=22, fill=WHITE, weight=500, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(str(value))}</text>')


def render(user):
    """user is None for the placeholder card shown before the first sync."""
    labels = ("commits", "pull requests", "issues", "stars", "followers")
    if user:
        activity = user["contributionsCollection"]
        calendar = activity["contributionCalendar"]
        weeks = [week["contributionDays"] for week in calendar["weeks"]][-53:]
        current, longest = streaks([day["contributionCount"] for week in weeks for day in week])
        weekly = [sum(day["contributionCount"] for day in week) for week in weeks]
        repos = user["repositories"]
        headline = [
            (calendar["totalContributions"], "contributions"),
            (current, "current streak (days)"),
            (longest, "longest streak (days)"),
            (repos["totalCount"], "original public repos"),
        ]
        values = (activity["totalCommitContributions"], activity["totalPullRequestContributions"],
                  activity["totalIssueContributions"], sum(r["stargazerCount"] for r in repos["nodes"]),
                  user["followers"]["totalCount"])
        detail = list(zip(values, labels))
        sizes = {}
        for repo in repos["nodes"]:
            for edge in repo["languages"]["edges"]:
                name = edge["node"]["name"]
                if name not in HIDDEN_LANGUAGES:
                    sizes[name] = sizes.get(name, 0) + edge["size"]
        starred = sorted((r for r in repos["nodes"] if r["stargazerCount"]),
                         key=lambda r: (-r["stargazerCount"], r["name"].lower()))[:4]
    else:
        weekly = [0] * 53
        headline = [("–", "contributions"), ("–", "current streak (days)"),
                    ("–", "longest streak (days)"), ("–", "original public repos")]
        detail = [("–", label) for label in labels]
        sizes, starred = {}, []

    out = [f'<rect x="1" y="1" width="1198" height="718" rx="20" fill="{BLACK}" stroke="{LINE}" stroke-width="2"/>'
           '<defs><clipPath id="bar"><rect x="40" y="520" width="1120" height="16" rx="8"/></clipPath></defs>',
           text(40, 58, "GitHub activity, past 12 months", 30, WHITE, 800)]
    if user:
        out.append(text(1160, 58, f"Updated {dt.date.today():%d %b %Y}", 20, MUTED, 500, "end"))
    else:
        out.append(text(1160, 58, "Run the “Update profile stats” action to load", 20, ICE, 700, "end"))

    for i, (value, label) in enumerate(headline):
        x = 40 + i * 285
        out.append(text(x, 136, value, 60, BLUE, 800))
        out.append(text(x, 170, label, 20, MUTED, 600))

    # Weekly contributions drawn as an audio waveform: taller bar, busier week.
    peak = max(weekly) or 1
    for i, count in enumerate(weekly):
        half = 3 + 67 * (count / peak) ** 0.5
        out.append(f'<rect class="w" style="animation-delay:{i * 0.02:.2f}s" x="{44 + i * 21}" y="{275 - half:.1f}" '
                   f'width="11" height="{2 * half:.1f}" rx="5.5" fill="{BLUE if count else LINE}">'
                   f'<title>{count} contributions</title></rect>')
    out.append(text(40, 375, "One bar per week, oldest on the left", 17, MUTED))

    for i, (value, label) in enumerate(detail):
        x = 40 + i * 228
        out.append(f'<text x="{x}" y="432" font-size="21" fill="{MUTED}"><tspan font-size="30" font-weight="800" '
                   f'fill="{WHITE}">{escape(str(value))}</tspan><tspan dx="9">{label}</tspan></text>')

    out.append(f'<path d="M40 460H1160" stroke="{LINE}" stroke-width="2"/>')
    out.append(text(40, 501, "Languages, notebooks excluded", 22, WHITE, 700))
    out.append(f'<rect x="40" y="520" width="1120" height="16" rx="8" fill="{LINE}"/>')
    total = sum(sizes.values())
    if total:
        ranked = sorted(sizes.items(), key=lambda item: -item[1])
        top = ranked[:4]
        if len(ranked) > 4:
            top.append(("Other", sum(size for _, size in ranked[4:])))
        x, lx = 40.0, 40
        for i, (name, size) in enumerate(top):
            width = 1120 * size / total
            out.append(f'<rect clip-path="url(#bar)" x="{x:.1f}" y="520" width="{width:.1f}" height="16" fill="{LANG_COLORS[i]}"/>')
            x += width
            label = f"{name[:16]} {100 * size / total:.1f}%"
            out.append(f'<circle cx="{lx + 7}" cy="567" r="7" fill="{LANG_COLORS[i]}"/>')
            out.append(text(lx + 22, 574, label, 19, MUTED, 600))
            lx += 60 + len(label) * 11  # legend spacing follows the label length
    else:
        out.append(text(40, 574, "No language data yet", 19, MUTED))

    out.append(text(40, 625, "Most starred repositories", 22, WHITE, 700))
    for i, repo in enumerate(starred):
        x, y = 40 + (i % 2) * 570, 645 + (i // 2) * 33
        out.append(text(x, y + 14, repo["name"][:34], 20, ICE, 600))
        out.append(text(x + 520, y + 14, f'{repo["stargazerCount"]} ★', 20, MUTED, 600, "end"))
    if not starred:
        out.append(text(40, 659, "No starred repositories to show yet", 19, MUTED))

    summary = ", ".join(f"{value} {label}" for value, label in headline + detail)
    style = ("<style>.w{transform-box:fill-box;transform-origin:center;animation:grow .5s ease-out both}"
             "@keyframes grow{from{transform:scaleY(.15)}to{transform:scaleY(1)}}"
             "@media (prefers-reduced-motion: reduce){.w{animation:none}}</style>")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="720" viewBox="0 0 1200 720" '
            f'role="img" font-family="{FONT}"><title>{escape("GitHub activity: " + summary)}</title>'
            f'{style}{"".join(out)}</svg>\n')


def main():
    if "--placeholder" in sys.argv:
        user = None
    else:
        user = fetch(os.environ["GH_LOGIN"], os.environ["GITHUB_TOKEN"])
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(render(user), encoding="utf-8")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
