"""Generate data/github-activity.json for the portfolio from PUBLIC GitHub API data only.
Stdlib only; private repositories are filtered out before anything is written."""
import json
import os
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

USER = os.environ.get("PROFILE_USER", "itsjagadee-web")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT = Path(__file__).resolve().parents[2] / "data" / "github-activity.json"


def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "itsjagadee-web-site-activity",
        **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
    })
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    user = api(f"/users/{USER}")
    repos = [r for r in api(f"/users/{USER}/repos?type=owner&per_page=100") if not r["private"]]
    langs = Counter()
    for r in repos:
        try:
            langs.update(api(f"/repos/{USER}/{r['name']}/languages"))
        except Exception:
            pass
    data = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "login": USER,
        "public_repos": user.get("public_repos", len(repos)),
        "followers": user.get("followers", 0),
        "languages": dict(langs.most_common(6)),
        "repositories": [
            {"name": r["name"], "url": r["html_url"], "pushed_at": r["pushed_at"]}
            for r in sorted(repos, key=lambda x: x["pushed_at"], reverse=True)
        ],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(repos)} public repos)")


if __name__ == "__main__":
    main()
