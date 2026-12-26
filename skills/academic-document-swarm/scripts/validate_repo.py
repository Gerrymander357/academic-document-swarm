#!/usr/bin/env python3
"""Validate the plugin/skill repository structure and metadata (portable skill script)."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


REQUIRED = [
    "plugin.json",
    "README.md",
    "LICENSE",
    "skills/academic-document-swarm/SKILL.md",
    "skills/academic-document-swarm/references/roles.md",
    "skills/academic-document-swarm/references/team-protocol.md",
    "skills/academic-document-swarm/references/evidence-protocol.md",
    "skills/academic-document-swarm/references/editing-protocol.md",
    "skills/academic-document-swarm/references/qa-checklist.md",
    "skills/academic-document-swarm/scripts/init_workspace.py",
    "skills/academic-document-swarm/scripts/check_citations.py",
    "skills/academic-document-swarm/scripts/read_docx_comments.py",
]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".", help="Repository root")
    args = parser.parse_args()
    root = Path(args.root).resolve()

    errors: list[str] = []
    for rel in REQUIRED:
        if not (root / rel).exists():
            errors.append(f"missing: {rel}")

    manifest_path = root / "plugin.json"
    if manifest_path.exists():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            for key in ("name", "version", "description", "skills"):
                if not manifest.get(key):
                    errors.append(f"plugin.json missing key: {key}")
        except Exception as exc:
            errors.append(f"plugin.json invalid JSON: {exc}")

    skill_path = root / "skills/academic-document-swarm/SKILL.md"
    if skill_path.exists():
        text = skill_path.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append("SKILL.md missing YAML frontmatter")
        if "name: academic-document-swarm" not in text:
            errors.append("SKILL.md missing name frontmatter")
        if not re.search(r"^description:\s+\S", text, re.M):
            errors.append("SKILL.md missing description frontmatter")

    references = [
        "references/roles.md",
        "references/evidence-protocol.md",
        "references/team-protocol.md",
    ]
    if skill_path.exists():
        text = skill_path.read_text(encoding="utf-8")
        for ref in references:
            if ref not in text:
                errors.append(f"SKILL.md does not reference {ref}")

    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
