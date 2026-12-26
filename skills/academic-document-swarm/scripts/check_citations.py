#!/usr/bin/env python3
"""Check Markdown body citations against the reference list (portable skill script)."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


REF_HEADINGS = ("## 参考文献", "## References", "## Bibliography")
TAIL_HEADINGS = ("## 三、", "## 3.", "## Conclusion", "## 结论")


def expand(raw: str) -> list[int]:
    values: list[int] = []
    raw = raw.replace("，", ",").replace("–", "-").replace("—", "-")
    for part in raw.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            values.extend(range(int(a), int(b) + 1))
        else:
            values.append(int(part))
    return values


def citations(text: str) -> list[int]:
    found: list[int] = []
    for match in re.finditer(r"\[([0-9,\-–—，\s]+)\]", text):
        try:
            found.extend(expand(match.group(1)))
        except ValueError:
            continue
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("markdown", help="Markdown file")
    args = parser.parse_args()

    path = Path(args.markdown)
    text = path.read_text(encoding="utf-8")
    ref_pos = next((text.find(h) for h in REF_HEADINGS if text.find(h) >= 0), -1)
    if ref_pos < 0:
        print("ERROR: reference heading not found")
        return 2

    ref_heading = next(h for h in REF_HEADINGS if text.startswith(h, ref_pos))
    refs_part = text[ref_pos + len(ref_heading) :]
    tail_positions = [refs_part.find(h) for h in TAIL_HEADINGS if refs_part.find(h) >= 0]
    if tail_positions:
        cut = min(tail_positions)
        refs_only, tail = refs_part[:cut], refs_part[cut:]
    else:
        refs_only, tail = refs_part, ""

    ref_numbers = [int(x) for x in re.findall(r"^\[(\d+)\]", refs_only, re.M)]
    body = text[:ref_pos] + tail
    body_numbers = citations(body)

    unique_body = list(dict.fromkeys(body_numbers))
    missing = sorted(set(body_numbers) - set(ref_numbers))
    uncited = sorted(set(ref_numbers) - set(body_numbers))
    duplicates = sorted({x for x in ref_numbers if ref_numbers.count(x) > 1})

    print(f"References: {len(ref_numbers)}")
    print(f"Unique citations: {len(set(body_numbers))}")
    print(f"First-appearance order: {unique_body}")
    print(f"Missing references: {missing}")
    print(f"Uncited references: {uncited}")
    print(f"Duplicate reference numbers: {duplicates}")

    ok = not missing and not uncited and not duplicates
    if unique_body != list(range(1, len(ref_numbers) + 1)):
        print("WARNING: first-appearance order is not strictly 1..N")
        ok = False
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
