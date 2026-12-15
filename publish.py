#!/usr/bin/env python3
"""Copy a digest into digests/, removing private sections first.

Usage: python3 publish.py <source.md> <Area> <Kind>
The repo is public, so sections listed in PRIVATE never get committed.
"""
import pathlib, re, sys

PRIVATE = ("Jobs",)

def strip(text):
    out, skip = [], False
    for line in text.splitlines(keepends=True):
        m = re.match(r"^(#{1,2})\s+(.*)", line)
        if m and len(m.group(1)) == 2:
            skip = m.group(2).strip() in PRIVATE
        elif m:
            skip = False
        if not skip:
            out.append(line)
    return "".join(out)

if __name__ == "__main__":
    src, area, kind = sys.argv[1], sys.argv[2], sys.argv[3]
    src = pathlib.Path(src)
    dst = pathlib.Path(__file__).parent / "digests" / area / kind / src.name
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(strip(src.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"Published {dst.relative_to(pathlib.Path(__file__).parent)}")
