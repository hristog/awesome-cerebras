#!/usr/bin/env python3
"""Report archived, missing or stale GitHub repositories linked from the list.

Usage:
    GITHUB_TOKEN=... python scripts/repo_health.py readme.md --report health/report.md

Writes a Markdown report and, when run inside GitHub Actions, sets the
step output `problems` to the number of repositories that need attention.
Uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

REPO_LINK = re.compile(r"\]\(https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)/?\)")
API = "https://api.github.com/repos/{owner}/{repo}"


@dataclass
class Finding:
    slug: str
    status: str
    detail: str


def repos_in(markdown: str) -> list[str]:
    """Return unique owner/repo slugs in the order they appear."""
    seen: dict[str, None] = {}
    for owner, repo in REPO_LINK.findall(markdown):
        seen.setdefault(f"{owner}/{repo.removesuffix('.git')}", None)
    return list(seen)


def fetch(slug: str, token: str | None) -> tuple[int, dict]:
    owner, repo = slug.split("/", 1)
    req = urllib.request.Request(API.format(owner=owner, repo=repo))
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "awesome-cerebras-repo-health")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, json.load(resp)
    except urllib.error.HTTPError as err:
        return err.code, {}


def check(slug: str, token: str | None, stale_days: int, now: datetime) -> Finding | None:
    status, data = fetch(slug, token)
    if status == 404:
        return Finding(slug, "missing", "Repository not found or made private.")
    if status != 200:
        return Finding(slug, "error", f"GitHub API returned HTTP {status}.")
    if data.get("full_name", slug).lower() != slug.lower():
        return Finding(slug, "moved", f"Now at `{data['full_name']}`; update the link.")
    if data.get("archived"):
        return Finding(slug, "archived", "Repository is archived.")
    pushed = datetime.fromisoformat(data["pushed_at"].replace("Z", "+00:00"))
    age = (now - pushed).days
    if age > stale_days:
        return Finding(slug, "stale", f"No push for {age} days (last {pushed:%Y-%m-%d}).")
    return None


def render(findings: list[Finding], total: int, stale_days: int) -> str:
    lines = [
        "# Repository health report",
        "",
        f"Checked {total} GitHub repositories; {len(findings)} need attention.",
        f"Stale means no push for more than {stale_days} days. Paper artifacts may stay",
        "listed when stale; everything else should be fixed or removed.",
        "",
    ]
    if findings:
        lines += ["| Repository | Status | Detail |", "| --- | --- | --- |"]
        lines += [f"| [{f.slug}](https://github.com/{f.slug}) | {f.status} | {f.detail} |" for f in findings]
    else:
        lines.append("All repositories look healthy.")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("readme", type=Path)
    parser.add_argument("--report", type=Path, default=Path("health/report.md"))
    parser.add_argument("--stale-days", type=int, default=548, help="default: about 18 months")
    parser.add_argument("--list", action="store_true", help="only print the repositories found")
    args = parser.parse_args()

    slugs = repos_in(args.readme.read_text(encoding="utf-8"))
    if args.list:
        print("\n".join(slugs))
        return 0

    token = os.environ.get("GITHUB_TOKEN")
    now = datetime.now(timezone.utc)
    findings = [f for s in slugs if (f := check(s, token, args.stale_days, now))]

    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(render(findings, len(slugs), args.stale_days), encoding="utf-8")
    print(f"{len(findings)} of {len(slugs)} repositories need attention; report: {args.report}")

    if out := os.environ.get("GITHUB_OUTPUT"):
        with open(out, "a", encoding="utf-8") as fh:
            fh.write(f"problems={len(findings)}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
