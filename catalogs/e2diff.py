#!/usr/bin/env python3
"""e2diff - what changed in the skin engines since the last published catalogs.

Usage: e2diff.py --old prev/ --new out/ [--md out/CHANGES.md] [--json out/changes.json]
                 [--history out/CHANGES-HISTORY.md]

Compares every image of the new catalogs (out/index.json) with the same image in the
previously published ones (the "catalogs" branch) and lists what was added or removed:
skin.py attributes and their values, XML tags, legacy aliases, renderers, converters,
sources, widget attributes and screen names. A new attribute or value (for example
ringWidth and orientation="orCircular" in openATV, December 2026) is something the
OpenSkin Designer preview may have to learn: CHANGES.md is the list to look at.

The history file keeps every non-empty report, newest first.
"""

import argparse
import json
import os
from datetime import datetime, timezone


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def flat(cat):
    """Named sets of one catalog; attribute values as "attribute=value"."""
    engine = cat.get("skinEngine", {})
    comp = cat.get("components", {})
    screens = set()
    for s in cat.get("screens", []):
        if not s.get("plugin"):
            screens.update(s.get("skinNames", []))
    values = set()
    for attr, vals in engine.get("attributeValues", {}).items():
        values.update(f"{attr}={v}" for v in vals)
    aliases = {f"{k} -> {v}" for k, v in engine.get("legacyAliases", {}).items()}
    widget_attrs = comp.get("widgetAttributes", [])
    return {
        "skin.py attributes": set(engine.get("attributes", [])),
        "attribute values": values,
        "legacy aliases": aliases,
        "XML tags": set(engine.get("xmlTags", [])),
        "renderers": set(comp.get("renderers", [])),
        "converters": set(comp.get("converters", [])),
        "sources": set(comp.get("sources", [])),
        "widget attributes": set(widget_attrs if isinstance(widget_attrs, list) else widget_attrs.keys()),
        "screen names": screens,
    }


def compare(old, new):
    a, b = flat(old), flat(new)
    out = {}
    for key in b:
        added = sorted(b[key] - a.get(key, set()), key=str.lower)
        removed = sorted(a.get(key, set()) - b[key], key=str.lower)
        if added or removed:
            out[key] = {"added": added, "removed": removed}
    return out


def source_line(cat):
    src = cat.get("source") or {}
    if isinstance(src, dict):
        commit = src.get("commit", "")[:10]
        return f"{src.get('branch', '')} {commit} {src.get('date', '')}".strip()
    return str(src)


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--old", required=True, help="folder with the previously published catalogs")
    p.add_argument("--new", required=True, help="folder with the new catalogs (with index.json)")
    p.add_argument("--md", help="Markdown report")
    p.add_argument("--json", help="JSON report")
    p.add_argument("--history", help="Markdown history: the old one is read from --old and the new report put on top")
    a = p.parse_args()

    index = load(os.path.join(a.new, "index.json")) or {"images": []}
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    report = {"generated": stamp, "images": {}}
    for image in index["images"]:
        new = load(os.path.join(a.new, image["file"]))
        old = load(os.path.join(a.old, image["file"]))
        if new is None:
            continue
        entry = {"name": image.get("name", image["id"]), "source": source_line(new)}
        if old is None:
            entry["note"] = "new image (no previous catalog)"
        else:
            entry["previousSource"] = source_line(old)
            entry["changes"] = compare(old, new)
        report["images"][image["id"]] = entry

    lines = [f"## Skin engine changes – {stamp}", ""]
    any_change = False
    for image_id, entry in report["images"].items():
        changes = entry.get("changes")
        if entry.get("note"):
            lines += [f"### {entry['name']}", "", entry["note"], ""]
            any_change = True
            continue
        if not changes:
            continue
        any_change = True
        lines += [f"### {entry['name']}", "", f"Source: {entry['previousSource']} → {entry['source']}", ""]
        for key, diff in changes.items():
            if diff["added"]:
                lines.append(f"- **{key} added**: " + ", ".join(f"`{x}`" for x in diff["added"]))
            if diff["removed"]:
                lines.append(f"- **{key} removed**: " + ", ".join(f"`{x}`" for x in diff["removed"]))
        lines.append("")
    if not any_change:
        lines += ["No changes since the previous catalogs.", ""]
    text = "\n".join(lines)

    if a.md:
        with open(a.md, "w", encoding="utf-8", newline="\n") as f:
            f.write("# Changes since the previous catalogs\n\n" + text)
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=1, ensure_ascii=False)
    if a.history:
        title = "# Skin engine changes, newest first\n\n"
        previous = ""
        old_history = os.path.join(a.old, os.path.basename(a.history))
        if os.path.exists(old_history):
            with open(old_history, encoding="utf-8") as f:
                previous = f.read()
            if previous.startswith(title):
                previous = previous[len(title):]
        with open(a.history, "w", encoding="utf-8", newline="\n") as f:
            f.write(title + (text + "\n" if any_change else "") + previous)
    if not (a.md or a.json):
        print(text)


if __name__ == "__main__":
    main()
