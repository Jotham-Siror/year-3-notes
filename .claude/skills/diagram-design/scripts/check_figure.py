#!/usr/bin/env python3
"""Check a standalone SVG figure against this workspace's house rules.

Reads files; writes nothing; standard library only.

Checks, per file:
  * well-formed XML with an <svg> root and a viewBox
  * accessible-figure contract: role="img", aria-labelledby naming a <title>
    and a <desc>, <title> first, prefixed IDs (never bare "title"/"desc")
  * self-contained: no scripts, no external images or links, no web fonts
  * every font-family ends in a generic family (system fonts only)
  * rendered text size: font-size x width / viewBox width is at least
    --min-text px (default 8.5)
  * text anchors and rectangles sit inside the viewBox
  * no notation that should have been typeset: V_OH, x^2, a*b

Geometry (overlaps, connector routing) is verify_geometry.py's job.

Usage:
  python3 check_figure.py figure.svg [more.svg ...] [--min-text 8.5]
Exit status is 1 when any file has a finding.
"""

from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SVG = "{http://www.w3.org/2000/svg}"
XLINK = "{http://www.w3.org/1999/xlink}"
GENERIC = {"serif", "sans-serif", "monospace", "system-ui", "ui-monospace", "ui-sans-serif", "ui-serif"}
NUMBER = re.compile(r"-?\d+(?:\.\d+)?")
ASCII_MATH = re.compile(r"[A-Za-z]_[A-Za-z0-9{]|[A-Za-z0-9)]\^[A-Za-z0-9({-]|[A-Za-z0-9)]\s?\*\s?[A-Za-z0-9(]")


def local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def number(value: str | None) -> float | None:
    if value is None:
        return None
    match = NUMBER.match(value.strip())
    return float(match.group()) if match and not value.strip().endswith("%") else None


def check(path: Path, min_text: float) -> list[str]:
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as error:
        return [f"not well-formed XML: {error}"]
    if root.tag != f"{SVG}svg":
        return ["root element is not <svg> in the SVG namespace"]

    findings: list[str] = []
    view = [float(n) for n in NUMBER.findall(root.get("viewBox", ""))]
    if len(view) != 4:
        return ["<svg> has no usable viewBox"]
    vx, vy, vw, vh = view
    width = number(root.get("width"))
    scale = (width / vw) if width else 1.0
    if width is None:
        findings.append("no numeric width attribute; set width to viewBox width x 1.25 so text renders at a readable size")

    # accessible-figure contract
    children = list(root)
    title = root.find(f"{SVG}title")
    desc = root.find(f"{SVG}desc")
    if root.get("role") != "img":
        findings.append('missing role="img" on <svg>')
    if title is None or not (title.text or "").strip():
        findings.append("missing or empty <title>")
    elif children[0] is not title:
        findings.append("<title> must be the first child of <svg>")
    if desc is None or not (desc.text or "").strip():
        findings.append("missing or empty <desc>")
    labelled = (root.get("aria-labelledby") or "").split()
    for element, name in ((title, "title"), (desc, "desc")):
        if element is None:
            continue
        ident = element.get("id")
        if not ident or ident == name:
            findings.append(f'<{name}> needs a prefixed id such as "<slug>-{name}", not {ident!r}')
        elif ident not in labelled:
            findings.append(f"aria-labelledby does not name the <{name}> id {ident!r}")
    if title is not None and len((title.text or "").strip()) > 60:
        findings.append("<title> is longer than 60 characters")

    smallest: tuple[float, str] | None = None
    for element in root.iter():
        tag = local(element.tag)
        if tag in ("script", "foreignObject", "iframe"):
            findings.append(f"<{tag}> is not allowed in a figure")
        for attribute in ("href", f"{XLINK}href"):
            target = element.get(attribute)
            if target and not target.startswith("#"):
                findings.append(f"<{tag}> points outside the file: {target[:60]}")
        style_text = (element.get("style") or "") + (element.text or "" if tag == "style" else "")
        if "@import" in style_text or "url(http" in style_text.replace(" ", ""):
            findings.append(f"<{tag}> loads an external resource (web font or image)")
        family = element.get("font-family")
        if family:
            last = family.split(",")[-1].strip().strip("'\"").lower()
            if last not in GENERIC:
                findings.append(f'font-family must end in a generic family: "{family[:50]}"')
        if tag in ("text", "tspan"):
            size = number(element.get("font-size"))
            label = "".join(element.itertext()).strip()
            if size is not None and label:
                if smallest is None or size < smallest[0]:
                    smallest = (size, label[:30])
            if tag == "text":
                x, y = number(element.get("x")), number(element.get("y"))
                if x is not None and y is not None and not (vx <= x <= vx + vw and vy <= y <= vy + vh):
                    findings.append(f'text "{label[:30]}" is anchored outside the viewBox at ({x:g}, {y:g})')
                if ASCII_MATH.search(label):
                    findings.append(f'"{label[:30]}" uses typed notation (_, ^ or *); set it with tspans and real characters')
        if tag == "rect":
            x, y = number(element.get("x")) or 0.0, number(element.get("y")) or 0.0
            w, h = number(element.get("width")), number(element.get("height"))
            if w is not None and h is not None:
                if x < vx - 0.5 or y < vy - 0.5 or x + w > vx + vw + 0.5 or y + h > vy + vh + 0.5:
                    findings.append(f"rect at ({x:g}, {y:g}) size {w:g}x{h:g} runs outside the viewBox")

    if smallest is not None and smallest[0] * scale < min_text - 1e-9:
        findings.append(
            f'smallest text "{smallest[1]}" is {smallest[0]:g}px and renders at {smallest[0] * scale:.1f}px '
            f"(width {width or vw:g} / viewBox {vw:g}); the floor is {min_text:g}px - narrow the viewBox or enlarge the type"
        )
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Check standalone SVG figures against the house rules.")
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--min-text", type=float, default=8.5, help="smallest allowed rendered text size in px (default 8.5)")
    args = parser.parse_args()
    failed = 0
    for path in args.files:
        findings = check(path, args.min_text)
        if findings:
            failed += 1
            print(f"{path}: {len(findings)} finding(s)")
            for finding in findings:
                print(f"  - {finding}")
        else:
            print(f"{path}: OK")
    print(f"Summary: {len(args.files)} file(s) checked, {failed} with findings.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
