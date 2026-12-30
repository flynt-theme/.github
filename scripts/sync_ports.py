"""Validate the public Flynt catalog before replacing the marked profile table."""

import json
import re
import sys
from pathlib import Path

START = "<!-- ports:start -->"
END = "<!-- ports:end -->"
LABELS = {"Editor": "Editors", "Terminal": "Terminals", "CLI": "CLI", "Notes": "Notes", "Web": "Web"}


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
    catalog = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    repositories = set(Path(sys.argv[2]).read_text(encoding="utf-8").splitlines())
    sync_profile(Path("profile/README.md"), catalog, repositories)
