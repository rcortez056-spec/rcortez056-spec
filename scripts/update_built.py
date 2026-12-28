"""Rewrite the 'Built this month' list in README.md from the owner's public repos."""
import json, os, re, sys, urllib.request

OWNER = "rcortez056-spec"
SKIP = {"rcortez056-spec"}          # the profile repo itself
SINCE = "2026-12-11"                # daily-repo series starts here
LIMIT = 8                           # newest N shown, so the list stays short
START, END = "<!-- BUILT:START -->", "<!-- BUILT:END -->"


def fetch():
    if os.environ.get("REPOS_JSON"):
        return json.load(open(os.environ["REPOS_JSON"]))
    out, page = [], 1
    while True:
        req = urllib.request.Request(
            f"https://api.github.com/users/{OWNER}/repos?per_page=100&page={page}&type=owner",
            headers={"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
                     "Accept": "application/vnd.github+json"})
        with urllib.request.urlopen(req) as r:
            batch = json.load(r)
        out += batch
        if len(batch) < 100:
            return out
        page += 1


def clean(text):
    return re.sub(r"\s+", " ", text or "").strip()


def short(desc):
    """First sentence, cut at a colon, then at a comma if still long."""
    if not desc:
        return ""
    t = re.split(r"(?<=[.!?])\s", desc)[0].split(":")[0].rstrip(".")
    if len(t) > 100:
        cut = t.rfind(",", 25, 100)
        t = t[:cut] if cut != -1 else t[:100].rsplit(" ", 1)[0] + "…"
    return t.strip()


def build(repos):
    keep = [r for r in repos
            if not r.get("fork") and not r.get("archived") and not r.get("private")
            and r["name"] not in SKIP and r["created_at"][:10] >= SINCE]
    keep.sort(key=lambda r: r["created_at"], reverse=True)
    lines = []
    for r in keep[:LIMIT]:
        desc = clean(r.get("description"))
        first = short(desc)
        tail = f": {first}" if first else ""
        lines.append(f"- [{r['name']}]({r['html_url']}){tail}")
    return "\n".join(lines)


def main():
    text = open("README.md", encoding="utf-8").read()
    if START not in text or END not in text:
        sys.exit("markers not found in README.md")
    block = build(fetch())
    if not block:
        sys.exit("no repos found; leaving README unchanged")
    new = re.sub(re.escape(START) + r".*?" + re.escape(END),
                 lambda m: f"{START}\n{block}\n{END}", text, flags=re.S)
    if new != text:
        open("README.md", "w", encoding="utf-8").write(new)
        print("updated")
    else:
        print("no change")


if __name__ == "__main__":
    main()
