"""Build language-stack.svg from the owner's public, non-fork repos (bytes of code per language)."""
import json, os, subprocess, urllib.request
from xml.sax.saxutils import escape

OWNER = "rcortez056-spec"
TOP = 6
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "language-stack.svg")
COLORS = {"Python": "#3572A5", "JavaScript": "#f1e05a", "TypeScript": "#3178c6", "HTML": "#e34c26",
          "CSS": "#9b6bff", "Shell": "#89e051", "Jupyter Notebook": "#DA5B0B", "Go": "#00ADD8",
          "Rust": "#dea584", "Dockerfile": "#384d54", "C": "#aaaaaa", "C++": "#f34b7d"}
FALLBACK = "#00e5ff"


def api(path):
    if os.environ.get("GITHUB_TOKEN") and not os.environ.get("USE_GH"):
        req = urllib.request.Request("https://api.github.com" + path, headers={
            "Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "Accept": "application/vnd.github+json"})
        with urllib.request.urlopen(req) as r:
            return json.load(r)
    return json.loads(subprocess.check_output(["gh", "api", path]))


def totals():
    repos, page = [], 1
    if os.environ.get("REPO_NAMES"):  # local testing only
        repos = [{"name": n} for n in os.environ["REPO_NAMES"].split(",")]
        page = None
    while page:
        batch = api(f"/users/{OWNER}/repos?per_page=100&page={page}&type=owner")
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    sums = {}
    for r in repos:
        if r.get("fork") or r.get("private"):
            continue
        try:
            langs = api(f"/repos/{OWNER}/{r['name']}/languages")
        except Exception as e:  # one bad repo must not blank the card
            print("skipped", r["name"], type(e).__name__)
            continue
        for lang, n in langs.items():
            sums[lang] = sums.get(lang, 0) + n
    if not sums:
        raise SystemExit("no language data fetched; leaving the existing card alone")
    return sums


def render(sums):
    ranked = sorted(sums.items(), key=lambda kv: (-kv[1], kv[0]))
    total = sum(sums.values()) or 1
    top = ranked[:TOP]
    rest = sum(n for _, n in ranked[TOP:])
    if rest:
        top.append(("Other", rest))
    w, row, pad = 400, 30, 20
    h = pad * 2 + 24 + row * len(top)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Most used languages">',
           f'<rect width="{w}" height="{h}" rx="8" fill="#141321"/>',
           f'<text x="{pad}" y="{pad + 14}" fill="#fe428e" font-family="Segoe UI,Helvetica,Arial,sans-serif" font-size="16" font-weight="600">Most Used Languages</text>']
    for i, (lang, n) in enumerate(top):
        y = pad + 24 + i * row + 14
        pct = 100 * n / total
        color = COLORS.get(lang, FALLBACK) if lang != "Other" else "#8a8aa0"
        bar = max(2.0, (w - 2 * pad - 150) * pct / 100)
        out += [f'<text x="{pad}" y="{y}" fill="#a9fef7" font-family="Segoe UI,Helvetica,Arial,sans-serif" font-size="13">{escape(lang)}</text>',
                f'<rect x="{pad + 110}" y="{y - 10}" width="{w - 2 * pad - 150}" height="10" rx="5" fill="#2a2940"/>',
                f'<rect x="{pad + 110}" y="{y - 10}" width="{bar:.1f}" height="10" rx="5" fill="{color}"/>',
                f'<text x="{w - pad}" y="{y}" text-anchor="end" fill="#a9fef7" font-family="Segoe UI,Helvetica,Arial,sans-serif" font-size="12">{pct:.1f}%</text>']
    out.append("</svg>\n")
    return "\n".join(out)


if __name__ == "__main__":
    sums = totals()
    open(OUT, "w", encoding="utf-8").write(render(sums))
    print({k: v for k, v in sorted(sums.items(), key=lambda kv: -kv[1])[:8]})
