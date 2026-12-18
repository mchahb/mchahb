"""Met à jour la section « En ce moment » du README avec les dépôts publics poussés récemment."""
import json, os, re, urllib.request

USER = os.environ.get("GH_USER", "mchahb")
req = urllib.request.Request(
    f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=20&type=owner",
    headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Accept": "application/vnd.github+json"},
)
repos = [r for r in json.load(urllib.request.urlopen(req)) if not r["fork"] and r["name"] != USER][:5]
lines = [
    f"- [`{r['name']}`]({r['html_url']}) : {r['description'] or ''} <sub>· mis à jour le {r['pushed_at'][:10]}</sub>"
    for r in repos
]
path = "README.md"
s = open(path, encoding="utf-8").read()
s = re.sub(r"(<!-- recent:start -->).*?(<!-- recent:end -->)", lambda m: m.group(1) + "\n" + "\n".join(lines) + "\n" + m.group(2), s, flags=re.S)
open(path, "w", encoding="utf-8").write(s)
