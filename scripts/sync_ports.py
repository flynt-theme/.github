"""Derive the website catalog and profile table from public Flynt repositories."""

import json
import re
import sys
from pathlib import Path

START = "<!-- ports:start -->"
END = "<!-- ports:end -->"
LABELS = {
    "Editor": "Editors", "Terminal": "Terminals", "CLI": "CLI",
    "Notes": "Notes", "Web": "Web", "Other": "Other",
}


def discover(repositories, details):
    ports = []
    for repository in repositories:
        repo = repository["name"]
        topics = set(repository["topics"] or [])
        if repository["archived"] or repository["fork"] or "flynt-ignore" in topics:
            continue
        if repo.endswith(".github.io") or not re.fullmatch(r"flynt[-.][a-zA-Z0-9_.-]+", repo):
            continue

        category = next((key for key in LABELS if f"flynt-{key.lower()}" in topics), None)
        if not category:
            category = "Terminal" if "terminal-theme" in topics else "Other"
        port = {
            "name": repo[6:].replace("-", " ").title(),
            "category": category,
            "description": repository["description"] or "Flynt theme",
            **details.get(repo, {}),
            "repo": repo,
        }
        ports.append(port)

    # Keep the curated order within each category. New ports follow in repository order.
    rank = {repo: i for i, repo in enumerate(details)}
    return sorted(ports, key=lambda p: (
        list(LABELS).index(p["category"]), rank.get(p["repo"], len(rank)), p["repo"]
    ))


def render_table(ports, public_repos):
    if not isinstance(ports, list) or not ports:
        raise ValueError("Expected a nonempty list of ports")

    groups = {}
    names = set()
    repos = set()
    for port in ports:
        for field in ("name", "category", "description", "repo"):
            if not isinstance(port.get(field), str) or not port[field].strip():
                raise ValueError(f"Missing or invalid {field} in {port}")
        name = port["name"]
        repo = port["repo"]
        category = port["category"]
        if name != name.strip() or re.search(r"[\r\n|<>\[\]\\]", name):
            raise ValueError(f"Invalid display name {name!r}")
        if category not in LABELS or not isinstance(port.get("keywords", ""), str):
            raise ValueError(f"Invalid category or keywords for {name}")
        if repo not in public_repos:
            raise ValueError(f"Missing public repository flynt-theme/{repo}")
        if name.casefold() in names or repo in repos:
            raise ValueError(f"Duplicate port name or repository for {name} ({repo})")
        names.add(name.casefold())
        repos.add(repo)
        groups.setdefault(category, []).append(f"[{name}](https://github.com/flynt-theme/{repo})")

    rows = ["| Category | Ports |", "| :--- | :--- |"]
    for category, links in groups.items():
        rows.append(f"| **{LABELS[category]}** | {' · '.join(links)} |")
    return "\n".join(rows)


def sync_profile(profile, ports, public_repos):
    original = profile.read_text(encoding="utf-8")
    if original.count(START) != 1 or original.count(END) != 1 or original.index(START) > original.index(END):
        raise ValueError("Expected one ordered pair of port markers")
    table = render_table(ports, public_repos)
    before = original.split(START)[0]
    after = original.split(END)[1]
    updated = f"{before}{START}\n\n{table}\n\n{END}{after}"
    if updated != original:
        profile.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    repositories = [json.loads(line) for line in Path(sys.argv[1]).read_text().splitlines()]
    details = json.loads(Path("scripts/port-details.json").read_text(encoding="utf-8"))
    catalog = discover(repositories, details)
    sync_profile(Path("profile/README.md"), catalog, {repo["name"] for repo in repositories})
    Path("profile/ports.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
