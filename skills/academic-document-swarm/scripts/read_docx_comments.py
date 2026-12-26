#!/usr/bin/env python3
"""Extract Word comments and their anchored paragraphs from a DOCX file (portable skill script)."""

from __future__ import annotations

import argparse
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path


W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W}


def attr(element: ET.Element, name: str) -> str:
    return element.get(f"{{{W}}}{name}", "")


def node_text(element: ET.Element) -> str:
    return "".join(t.text or "" for t in element.findall(".//w:t", NS))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docx", help="DOCX file")
    args = parser.parse_args()

    path = Path(args.docx)
    with zipfile.ZipFile(path) as zf:
        if "word/comments.xml" not in zf.namelist():
            print("No Word comments found.")
            return 0
        comments_root = ET.fromstring(zf.read("word/comments.xml"))
        document_root = ET.fromstring(zf.read("word/document.xml"))

    comments = {}
    for c in comments_root.findall("w:comment", NS):
        cid = attr(c, "id")
        comments[cid] = {
            "author": attr(c, "author"),
            "date": attr(c, "date"),
            "text": node_text(c),
            "anchor": "",
        }

    paragraphs = document_root.findall(".//w:body/w:p", NS)
    for paragraph in paragraphs:
        ptext = node_text(paragraph)
        for start in paragraph.findall(".//w:commentRangeStart", NS):
            cid = attr(start, "id")
            if cid in comments:
                comments[cid]["anchor"] = ptext

    print(f"Comments: {len(comments)}")
    for cid in sorted(comments, key=lambda x: int(x)):
        item = comments[cid]
        print(f"\n[{cid}] {item['author']} {item['date']}")
        print(f"Comment: {item['text']}")
        print(f"Anchor: {item['anchor'][:800]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
