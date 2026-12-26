#!/usr/bin/env python3
"""Initialize the collaboration workspace for an academic document project (portable skill script)."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


SKILL_DIR = Path(__file__).resolve().parents[1]
ASSETS = SKILL_DIR / "assets"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Project directory")
    parser.add_argument("--force", action="store_true", help="Overwrite existing template files")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    team = root / "_team"
    reading = root / "_reading_reports"
    team.mkdir(parents=True, exist_ok=True)
    (team / "MESSAGES").mkdir(parents=True, exist_ok=True)
    reading.mkdir(parents=True, exist_ok=True)

    for src in (ASSETS / "team").glob("*.md"):
        dst = team / src.name
        if args.force or not dst.exists():
            shutil.copy2(src, dst)
    msg_template = ASSETS / "team" / "MESSAGES" / "README.md"
    msg_dst = team / "MESSAGES" / "README.md"
    if args.force or not msg_dst.exists():
        shutil.copy2(msg_template, msg_dst)

    handoff = root / "项目上下文交接.md"
    if args.force or not handoff.exists():
        shutil.copy2(ASSETS / "project-handoff.template.md", handoff)

    index = reading / "index.md"
    if args.force or not index.exists():
        index.write_text(
            "# Reading Report Index\n\n"
            "| Citation | Topic | Reader | Depth | Report |\n"
            "|---|---|---|---|---|\n",
            encoding="utf-8",
        )

    print(f"Initialized collaboration workspace at {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
