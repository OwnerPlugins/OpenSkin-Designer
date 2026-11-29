#!/usr/bin/env python3
"""e2compare - compare the catalogs produced by e2catalog.py.

Usage: e2compare.py out/openatv.json out/openpli.json ... [--md compare.md] [--json compare.json]

Answers the question "if I start a skin on image X, what breaks on image Y?":
attributes, renderers, converters and screen names that exist in one image and
not in another, plus what is common to all of them (the safe subset).
"""

import argparse
import json


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def sets(cat):
    screens = set()
    for s in cat["screens"]:
        if not s["plugin"]:
            screens.update(s["skinNames"])
    return {
        "attributes": set(cat["skinEngine"]["attributes"]),
        "xmlTags": set(cat["skinEngine"]["xmlTags"]),
        "renderers": set(cat["components"]["renderers"]),
        "converters": set(cat["components"]["converters"]),
        "sources": set(cat["components"]["sources"]),
        "screenNames": screens,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("catalogs", nargs="+")
    ap.add_argument("--md")
    ap.add_argument("--json")
    a = ap.parse_args()

    cats = [load(p) for p in a.catalogs]
    names = [c["image"] for c in cats]
    data = {c["image"]: sets(c) for c in cats}
    keys = ["attributes", "xmlTags", "renderers", "converters", "sources", "screenNames"]

    result = {"images": names, "common": {}, "onlyIn": {}, "matrix": {}}
    for k in keys:
        common = set.intersection(*(data[n][k] for n in names))
        result["common"][k] = sorted(common, key=str.lower)
        result["onlyIn"][k] = {}
        for n in names:
            others = set.union(*(data[m][k] for m in names if m != n)) if len(names) > 1 else set()
            result["onlyIn"][k][n] = sorted(data[n][k] - others, key=str.lower)
        # union matrix: item -> list of images that have it
        union = set.union(*(data[n][k] for n in names))
        result["matrix"][k] = {i: [n for n in names if i in data[n][k]] for i in sorted(union, key=str.lower)}

    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=1, ensure_ascii=False)

    labels = {"attributes": "skin.py attributes", "xmlTags": "XML tags", "renderers": "Renderer",
              "converters": "Converter", "sources": "Sources", "screenNames": "Screen names (core)"}
    lines = ["# Image comparison", "",
             "| Item | " + " | ".join(names) + " | Common to all |",
             "|---|" + "---|" * (len(names) + 1)]
    for k in keys:
        lines.append(f"| {labels[k]} | " + " | ".join(str(len(data[n][k])) for n in names)
                     + f" | {len(result['common'][k])} |")
    lines.append("")
    for k in ("attributes", "xmlTags", "renderers", "converters"):
        lines.append(f"## {labels[k]}: only in one image")
        lines.append("")
        for n in names:
            only = result["onlyIn"][k][n]
            lines.append(f"- **{n}** ({len(only)}): " + (", ".join(f"`{x}`" for x in only) if only else "-"))
        lines.append("")
        lines.append(f"Common to all ({len(result['common'][k])}): " + ", ".join(f"`{x}`" for x in result["common"][k]))
        lines.append("")
    # deeper differences: same name, different accepted values
    def per_image(getter):
        table = {}
        for c in cats:
            for key, vals in getter(c).items():
                table.setdefault(key, {})[c["image"]] = set(vals)
        return {k: v for k, v in table.items() if len(v) > 1 and len({frozenset(x) for x in v.values()}) > 1}

    sections = (
        ("Attributes with different values between images", lambda c: c["skinEngine"].get("attributeValues", {})),
        ("Converters with different arguments between images",
         lambda c: {k: v.get("arguments", []) for k, v in c["components"]["converters"].items() if v.get("arguments")}),
        ("Renderers with different own attributes between images",
         lambda c: {k: v.get("skinAttributes", []) for k, v in c["components"]["renderers"].items() if v.get("skinAttributes")}),
    )
    result["differentValues"] = {}
    for title, getter in sections:
        diff = per_image(getter)
        result["differentValues"][title] = {k: {n: sorted(v, key=str.lower) for n, v in imgs.items()} for k, imgs in diff.items()}
        lines.append(f"## {title} ({len(diff)})")
        lines.append("")
        for key, imgs in sorted(diff.items(), key=lambda i: i[0].lower()):
            common = set.intersection(*imgs.values())
            extra = "; ".join(f"{n}: +" + ", ".join(sorted(v - common, key=str.lower))
                              for n, v in imgs.items() if v - common)
            lines.append(f"- `{key}` (in common: {len(common)}) {extra}")
        lines.append("")

    params = {c["image"]: set(c.get("skinExpectedByCode", {}).get("parameters", {})) for c in cats}
    if all(params.values()):
        common = set.intersection(*params.values())
        lines.append(f"## Skin parameters read by the code")
        lines.append("")
        lines.append("| Image | Parameters | Only in this one |")
        lines.append("|---|---|---|")
        for n in names:
            others = set.union(*(params[m] for m in names if m != n)) if len(names) > 1 else set()
            only = sorted(params[n] - others, key=str.lower)
            lines.append(f"| {n} | {len(params[n])} | {', '.join(only) if only else '-'} |")
        lines.append("")
        lines.append(f"Common to all ({len(common)}): " + ", ".join(f"`{x}`" for x in sorted(common, key=str.lower)))
        lines.append("")
        result["parameters"] = {"common": sorted(common), "perImage": {n: sorted(v) for n, v in params.items()}}

    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=1, ensure_ascii=False)

    text = "\n".join(lines) + "\n"
    if a.md:
        with open(a.md, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        print(text)


if __name__ == "__main__":
    main()
