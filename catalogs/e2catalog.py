#!/usr/bin/env python3
"""e2catalog - build a skin-author catalog from an enigma2 source tree.

Given the root of an enigma2 repository (openATV, OpenPLi, OpenViX, OpenBH, ...)
and optionally extra plugin repositories, it extracts everything a skin designer
needs to know about that image:

  * skin engine: attributes accepted by skin.py (AttributeParser) and the XML
    sections/tags skin.py reads
  * components: Renderer, Converter and Sources modules (with converter
    arguments when they can be read from the code)
  * screens: every class that inherits (directly or not) from Screen, with the
    skin names it looks up (class name + self.skinName) and the widgets it
    creates (self["name"] = Component(...)), inherited widgets included
  * default skins: screens defined in the XML files shipped in data/

Output: one JSON file (machine readable, for the editor) and an optional
Markdown summary (for humans).

Usage:
  e2catalog.py <enigma2_root> --name openatv [--plugins DIR ...] [-o out.json] [--md out.md]
"""

import argparse
import warnings
warnings.filterwarnings("ignore", category=SyntaxWarning)
import ast
import datetime
import json
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict

ACTIONMAP_RE = re.compile(r"ActionMap$")
SCREEN_TAG_RE = re.compile(r"<screen\b[^>]*?\bname\s*=\s*[\"']([^\"']+)[\"']", re.S)


# ---------------------------------------------------------------- skin.py
def parse_skin_py(path):
    """Return (attributes, xml_tags) supported by a skin.py."""
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return [], []
    attributes = set()
    try:
        tree = ast.parse(text)
        for node in tree.body:
            # Older skin engines (e.g. HD Satelit) have no AttributeParser class: the attributes
            # are the names compared with `attrib` in applySingleAttribute.
            if isinstance(node, ast.FunctionDef) and node.name == "applySingleAttribute":
                attributes.update(attrib_names(node))
            if isinstance(node, ast.ClassDef) and node.name == "AttributeParser":
                for item in node.body:
                    if isinstance(item, ast.FunctionDef) and not item.name.startswith("_") \
                            and item.name not in ("applyAll", "applyOne", "applySingleAttribute",
                                                  "applyHorizontalScale", "applyVerticalScale",
                                                  "attribDeprecationWarning", "applyAllAttributes"):
                        attributes.add(item.name)
    except SyntaxError:
        # fallback for syntax newer than the running Python
        block = re.search(r"^class AttributeParser.*?(?=^class |\Z)", text, re.S | re.M)
        if block:
            attributes.update(re.findall(r"^\tdef ([a-zA-Z]\w*)\(self, value\)", block.group(0), re.M))
    tags = set(re.findall(r"""findall\(["']([A-Za-z-]+)["']\)""", text))
    tags.update(re.findall(r"""tag == ["']([A-Za-z-]+)["']""", text))
    return sorted(attributes, key=str.lower), sorted(tags)


VALUE_RE = re.compile(r"^[A-Za-z_][\w.;-]{0,39}$")


def attrib_names(func):
    """Names compared with the `attrib` variable: attrib == "x" or attrib in ("x", "y")."""
    names = set()
    for sub in ast.walk(func):
        if isinstance(sub, ast.Compare) and isinstance(sub.left, ast.Name) and sub.left.id == "attrib":
            for op, comp in zip(sub.ops, sub.comparators):
                if isinstance(op, ast.Eq) and isinstance(comp, ast.Constant) and isinstance(comp.value, str):
                    names.add(comp.value)
                elif isinstance(op, ast.In) and isinstance(comp, (ast.Tuple, ast.List, ast.Set)):
                    names.update(e.value for e in comp.elts if isinstance(e, ast.Constant) and isinstance(e.value, str))
    return {n for n in names if re.match(r"^[A-Za-z][A-Za-z0-9_]*$", n)}


def enum_strings(node):
    """String values a piece of code accepts: keys of all-string dicts, members of
    `x in ("a", "b")` tuples, `x == "a"` comparisons and `case "a":` patterns."""
    found = set()
    for sub in ast.walk(node):
        if isinstance(sub, ast.Dict) and sub.keys:
            keys = [k.value for k in sub.keys if isinstance(k, ast.Constant) and isinstance(k.value, str)]
            if len(keys) == len(sub.keys):
                found.update(keys)
        elif isinstance(sub, ast.Compare):
            for op, comp in zip(sub.ops, sub.comparators):
                if isinstance(op, (ast.In, ast.NotIn)) and isinstance(comp, (ast.Tuple, ast.List, ast.Set)):
                    found.update(e.value for e in comp.elts if isinstance(e, ast.Constant) and isinstance(e.value, str))
                elif isinstance(op, (ast.Eq, ast.NotEq)) and isinstance(comp, ast.Constant) and isinstance(comp.value, str):
                    found.add(comp.value)
        elif isinstance(sub, ast.MatchValue) and isinstance(sub.value, ast.Constant) \
                and isinstance(sub.value.value, str):
            found.add(sub.value.value)
    return {v for v in found if VALUE_RE.match(v)}


def parse_skin_py_deep(path):
    """Accepted values per attribute, coordinate tokens and parser functions of a skin.py."""
    out = {"attributeValues": {}, "aliases": {}, "coordinateTokens": [], "parsers": []}
    try:
        tree = ast.parse(open(path, encoding="utf-8", errors="replace").read())
    except (OSError, SyntaxError):
        return out
    funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    out["parsers"] = sorted(n for n in funcs if n.startswith("parse"))
    coord = funcs.get("parseCoordinate")
    if coord is not None:
        src = ast.unparse(coord)
        tokens = []
        for token, probe in (("e", r"""['"]e['"]|\be\b"""), ("center", r"center"), ("c", r"""['"]c['"]"""),
                             ("w", r"""['"]w['"]"""), ("h", r"""['"]h['"]"""), ("%", r"%"),
                             ("f", r"""['"]f['"]"""), ("*", r"""['"]\*['"]""")):
            if re.search(probe, src):
                tokens.append(token)
        out["coordinateTokens"] = tokens
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and node.name == "AttributeParser":
            for item in node.body:
                if not isinstance(item, ast.FunctionDef) or item.name.startswith("_"):
                    continue
                values = enum_strings(item)
                for call in ast.walk(item):
                    if isinstance(call, ast.Call) and isinstance(call.func, ast.Name) \
                            and call.func.id in funcs and call.func.id.startswith("parse") \
                            and call.func.id not in ("parseColor", "parseCoordinate", "parsePosition", "parseSize",
                                                     "parseValuePair", "parseFont", "parseInteger"):
                        values |= enum_strings(funcs[call.func.id])
                values.discard(item.name)
                if values:
                    out["attributeValues"][item.name] = sorted(values, key=str.lower)
                # legacy alias: a method whose only job is self.otherName(value)
                calls = [c for c in ast.walk(item) if isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute)
                         and isinstance(c.func.value, ast.Name) and c.func.value.id == "self"]
                if len(item.body) <= 2 and len(calls) == 1 and calls[0].func.attr != item.name \
                        and not calls[0].func.attr.startswith("apply") and not item.name.startswith("apply"):
                    out.setdefault("aliases", {})[item.name] = calls[0].func.attr
            for alias, target in out.get("aliases", {}).items():
                if target in out["attributeValues"] and alias not in out["attributeValues"]:
                    out["attributeValues"][alias] = out["attributeValues"][target]
            out["attributeValues"] = dict(sorted(out["attributeValues"].items(), key=lambda i: i[0].lower()))
    return out


def parse_colors(root, skin_py_path, screens, parameters):
    """How an image handles colours: built-in names, window style slots, overlays, buttons."""
    out = {}
    try:
        text = open(skin_py_path, encoding="utf-8", errors="replace").read()
        tree = ast.parse(text)
    except (OSError, SyntaxError):
        return out
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "colors" for t in node.targets) \
                and isinstance(node.value, ast.Dict):
            out["builtInNames"] = sorted(k.value for k in node.value.keys if isinstance(k, ast.Constant))
    for sub in ast.walk(tree):
        if isinstance(sub, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "colorNameConversions"
                                               for t in sub.targets) and isinstance(sub.value, ast.Dict):
            out["windowStyleRenames"] = {k.value: v.value for k, v in zip(sub.value.keys, sub.value.values)
                                         if isinstance(k, ast.Constant) and isinstance(v, ast.Constant)}
    header = os.path.join(root, "lib", "gui", "ewindowstyleskinned.h")
    if os.path.isfile(header):
        slots = set(re.findall(r"\bcol([A-Z]\w+)", open(header, encoding="utf-8", errors="replace").read()))
        slots.discard("Max")
        out["windowStyleColors"] = sorted(slots)
    out["namedGradients"] = bool(re.search(r"gradients\[name\]\s*=", text))
    out["userSkinOverlay"] = "skin_user_%s.xml" if "USER_SKIN_TEMPLATE" in text else None
    skinconfig = os.path.join(root, "lib", "python", "Plugins", "SystemPlugins", "SkinConfig", "plugin.py")
    if os.path.isfile(skinconfig) and "color_scheme" in open(skinconfig, encoding="utf-8", errors="replace").read():
        out["colorSchemes"] = "SkinConfig: <skin>/Layouts/Colors/*.xml (+ Layouts/Screens/<group>/*.xml with .png preview)"
    out["colorParameters"] = [p for p in parameters if re.search(r"colou?r", p, re.I)]
    buttons = defaultdict(int)
    for sc in screens:
        for key in ("key_red", "key_green", "key_yellow", "key_blue"):
            if key in sc["widgets"]:
                buttons[sc["widgets"][key]] += 1
    out["colorButtonWidgetTypes"] = dict(sorted(buttons.items(), key=lambda i: -i[1]))
    out["screensWithColorButtons"] = sum(1 for sc in screens if any(
        k in sc["widgets"] for k in ("key_red", "key_green", "key_yellow", "key_blue")))
    return out


def code_expectations(roots):
    """Skin parameters and font aliases that Python code reads from the skin."""
    params, fonts = defaultdict(set), defaultdict(set)
    p_re = re.compile(r"""parameters(?:\.get\(|\[)\s*["']([A-Za-z0-9_]+)["']""")
    f_re = re.compile(r"""fonts(?:\.get\(|\[)\s*["']([A-Za-z0-9_]+)["']""")
    for root, label in roots:
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if not d.startswith(".")]
            for fn in filenames:
                if not fn.endswith(".py"):
                    continue
                full = os.path.join(dirpath, fn)
                try:
                    text = open(full, encoding="utf-8", errors="replace").read()
                except OSError:
                    continue
                rel = f"{label}:{os.path.relpath(full, root)}"
                # only the skin's own dictionaries: skin.parameters / skin.fonts, or names imported from skin
                imported = set()
                for m in re.finditer(r"^\s*from\s+skin\s+import\s+\(?([^\n)]*)", text, re.M):
                    imported.update(x.strip().split(" as ")[0] for x in m.group(1).split(","))
                if os.path.basename(full) == "skin.py":
                    imported.update(("parameters", "fonts"))
                for regex, target, name in ((p_re, params, "parameters"), (f_re, fonts, "fonts")):
                    for m in regex.finditer(text):
                        before = text[max(0, m.start() - 5):m.start()]
                        if before.endswith("skin.") or (name in imported and not before.endswith(".")):
                            target[m.group(1)].add(rel)
    return ({k: sorted(v) for k, v in sorted(params.items(), key=lambda i: i[0].lower())},
            {k: sorted(v) for k, v in sorted(fonts.items(), key=lambda i: i[0].lower())})


def apply_skin_attributes(func):
    """Attribute names an applySkin() method compares its (attrib, value) pairs with."""
    attrs = set()
    names = {"attrib"}
    for loop in ast.walk(func):
        if isinstance(loop, ast.For) and isinstance(loop.target, ast.Tuple) and loop.target.elts \
                and isinstance(loop.target.elts[0], ast.Name):
            names.add(loop.target.elts[0].id)
    for sub in ast.walk(func):
        if isinstance(sub, ast.Compare) and isinstance(sub.left, ast.Name) and sub.left.id in names:
            for op, comp in zip(sub.ops, sub.comparators):
                if isinstance(op, ast.Eq) and isinstance(comp, ast.Constant) and isinstance(comp.value, str):
                    attrs.add(comp.value)
                elif isinstance(op, ast.In) and isinstance(comp, (ast.Tuple, ast.List, ast.Set)):
                    attrs.update(e.value for e in comp.elts if isinstance(e, ast.Constant)
                                 and isinstance(e.value, str))
        elif isinstance(sub, ast.Match) and isinstance(sub.subject, ast.Name) and sub.subject.id in names:
            for case in sub.cases:
                attrs |= {p.value.value for p in ast.walk(case.pattern)
                          if isinstance(p, ast.MatchValue) and isinstance(p.value, ast.Constant)
                          and isinstance(p.value.value, str)}
    # Dispatch style: one nested function per attribute, def EntryBackgroundColor(value): ...
    for sub in ast.walk(func):
        if isinstance(sub, ast.FunctionDef) and sub is not func and len(sub.args.args) == 1 \
                and not sub.name.startswith("_"):
            attrs.add(sub.name)
    return {a for a in attrs if VALUE_RE.match(a)}


def widget_attributes(roots):
    """Skin attributes read by Python widgets (applySkin in components, addons, plugins),
    on top of the ones skin.py handles. Converters are skipped: they take arguments, not attributes."""
    found = set()
    for root, _label in roots:
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if not d.startswith(".") and d != "Converter"]
            for fn in filenames:
                if not fn.endswith(".py"):
                    continue
                try:
                    tree = ast.parse(open(os.path.join(dirpath, fn), encoding="utf-8", errors="replace").read())
                except (SyntaxError, ValueError):
                    continue
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef) and node.name == "applySkin":
                        found |= apply_skin_attributes(node)
    return sorted(found, key=str.lower)


def renderer_info(path):
    """GUI widget, base class and the extra skin attributes a renderer reads in applySkin."""
    info = {}
    try:
        tree = ast.parse(open(path, encoding="utf-8", errors="replace").read())
    except (OSError, SyntaxError):
        return info
    for cls in tree.body:
        if not isinstance(cls, ast.ClassDef):
            continue
        bases = [b for b in (attr_name(x) for x in cls.bases) if b]
        attrs = set()
        for item in cls.body:
            if isinstance(item, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "GUI_WIDGET" for t in item.targets):
                info["guiWidget"] = attr_name(item.value)
            if isinstance(item, ast.FunctionDef) and item.name == "applySkin":
                attrs |= apply_skin_attributes(item)
        if "guiWidget" in info or attrs or "Renderer" in bases:
            info["class"] = cls.name
            info["bases"] = bases
            if attrs:
                info["skinAttributes"] = sorted(attrs, key=str.lower)
            break
    return info


# ---------------------------------------------------------------- components
def parse_components(components_dir):
    result = {}
    for kind, folder in (("renderers", "Renderer"), ("converters", "Converter"), ("sources", "Sources")):
        items = {}
        base = os.path.join(components_dir, folder)
        if os.path.isdir(base):
            for fn in sorted(os.listdir(base)):
                if not fn.endswith(".py") or fn.startswith("__"):
                    continue
                name = fn[:-3]
                entry = {}
                if kind == "renderers":
                    entry = renderer_info(os.path.join(base, fn))
                if kind == "converters":
                    args = converter_arguments(os.path.join(base, fn))
                    if args:
                        entry["arguments"] = args
                items[name] = entry
        if kind == "converters":
            # a converter that only wraps another one (EventName -> EventInfo) takes its arguments
            for name, entry in items.items():
                if entry.get("arguments"):
                    continue
                try:
                    text = open(os.path.join(base, name + ".py"), encoding="utf-8", errors="replace").read()
                except OSError:
                    continue
                m = re.search(r"^class\s+\w+\(\s*(\w+)", text, re.M)
                parent = m.group(1) if m else None
                if parent and parent != "Converter" and items.get(parent, {}).get("arguments"):
                    entry["arguments"] = items[parent]["arguments"]
                    entry["inheritsFrom"] = parent
        result[kind] = items
    return result


def converter_arguments(path):
    """Best effort: string literals compared with the converter's type/argument."""
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return []
    found = set()
    # class-level option tables:  TIME_OPTIONS = {"Date": ..., "Time": ...}
    # and match/case on the argument inside __init__
    try:
        tree = ast.parse(text)
        for sub in ast.walk(tree):
            # "Invert" in args
            if isinstance(sub, ast.Compare) and isinstance(sub.left, ast.Constant) and isinstance(sub.left.value, str) \
                    and any(isinstance(op, ast.In) for op in sub.ops):
                found.add(sub.left.value)
            # option tables built inside __init__
            if isinstance(sub, ast.FunctionDef) and sub.name == "__init__":
                for d in ast.walk(sub):
                    if isinstance(d, ast.Dict) and len(d.keys) >= 2 and all(
                            isinstance(k, ast.Constant) and isinstance(k.value, str) for k in d.keys):
                        found.update(k.value for k in d.keys)
            if isinstance(sub, ast.Match):
                found.update(p.value.value for p in ast.walk(sub)
                             if isinstance(p, ast.MatchValue) and isinstance(p.value, ast.Constant)
                             and isinstance(p.value.value, str) and 0 < len(p.value.value) <= 40)
        for cls in tree.body:
            if isinstance(cls, ast.ClassDef):
                for item in cls.body:
                    if isinstance(item, ast.Assign) and isinstance(item.value, ast.Dict):
                        keys = [k.value for k in item.value.keys
                                if isinstance(k, ast.Constant) and isinstance(k.value, str)]
                        if len(keys) >= 2 and len(keys) == len(item.value.keys):
                            found.update(k for k in keys if k and len(k) <= 40)
    except SyntaxError:
        pass
    # dict style:  { "Name": self.NAME, ... }
    for m in re.finditer(r"""(?:if|elif)\s+(?:type|args?|arg|self\.type|token|x)\s*==\s*["']([^"']{1,40})["']""", text):
        found.add(m.group(1))
    for m in re.finditer(r"""(?:type|arg|args)\s+in\s+\(([^)]*)\)""", text):
        found.update(re.findall(r"""["']([^"']{1,40})["']""", m.group(1)))
    for m in re.finditer(r"""^\s*["']([A-Za-z][\w ]{0,39})["']\s*:\s*\(?\s*self\.""", text, re.M):
        found.add(m.group(1))
    # drop noise: 1-2 character codes and pure numbers (rating tables, indexes)
    found = {f for f in found if len(f) >= 3 and not f.isdigit() and VALUE_RE.match(f.replace(" ", "_"))}
    return sorted(found, key=str.lower)


# ---------------------------------------------------------------- screens
def attr_name(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    if isinstance(node, ast.Call):
        return attr_name(node.func)
    if isinstance(node, ast.Subscript):
        return attr_name(node.value)
    return None


def literal_strings(node):
    """String(s) held by a constant / list / tuple / simple concatenation."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, (ast.List, ast.Tuple)):
        out = []
        for elt in node.elts:
            out.extend(literal_strings(elt))
        return out
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return literal_strings(node.left) + literal_strings(node.right)
    if isinstance(node, ast.JoinedStr):
        return ["".join(v.value for v in node.values if isinstance(v, ast.Constant))]
    return []


class ClassInfo:
    __slots__ = ("name", "bases", "file", "widgets", "skin_names", "embedded_screens", "plugin")

    def __init__(self, name, bases, file, plugin):
        self.name, self.bases, self.file, self.plugin = name, bases, file, plugin
        self.widgets = {}
        self.skin_names = []
        self.embedded_screens = []


def scan_python_file(path, rel, plugin, classes, errors):
    try:
        source = open(path, encoding="utf-8", errors="replace").read()
        tree = ast.parse(source)
    except (SyntaxError, ValueError) as exc:
        errors.append(f"{rel}: {exc.__class__.__name__}")
        return
    for node in ast.walk(tree):
        if not isinstance(node, ast.ClassDef):
            continue
        info = ClassInfo(node.name, [b for b in (attr_name(x) for x in node.bases) if b], rel, plugin)
        for sub in ast.walk(node):
            if isinstance(sub, ast.Assign):
                for target in sub.targets:
                    # class attribute: skin = """<screen name=...>"""
                    if isinstance(target, ast.Name) and target.id == "skin":
                        for s in literal_strings(sub.value):
                            info.embedded_screens.extend(SCREEN_TAG_RE.findall(s))
                    # self.skin = ...
                    if isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name) \
                            and target.value.id == "self":
                        if target.attr == "skinName":
                            info.skin_names.extend(s for s in literal_strings(sub.value) if s)
                        elif target.attr == "skin":
                            for s in literal_strings(sub.value):
                                info.embedded_screens.extend(SCREEN_TAG_RE.findall(s))
                    # self["name"] = Component(...)
                    if isinstance(target, ast.Subscript) and isinstance(target.value, ast.Name) \
                            and target.value.id == "self":
                        key = target.slice
                        if isinstance(key, ast.Constant) and isinstance(key.value, str):
                            comp = attr_name(sub.value) if isinstance(sub.value, ast.Call) else None
                            if comp and not ACTIONMAP_RE.search(comp):
                                info.widgets.setdefault(key.value, comp)
            # self.skinName.insert(0, "X") / append
            elif isinstance(sub, ast.Call) and isinstance(sub.func, ast.Attribute) \
                    and sub.func.attr in ("insert", "append") \
                    and isinstance(sub.func.value, ast.Attribute) and sub.func.value.attr == "skinName":
                for arg in sub.args:
                    info.skin_names.extend(s for s in literal_strings(arg) if s)
        classes.append(info)


def collect_python(roots):
    classes, errors = [], []
    for root, label in roots:
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if not d.startswith(".") and d not in ("test", "tests")]
            for fn in filenames:
                if fn.endswith(".py"):
                    full = os.path.join(dirpath, fn)
                    rel = os.path.relpath(full, root)
                    plugin = None
                    parts = rel.split(os.sep)
                    if "Plugins" in parts:
                        i = parts.index("Plugins")
                        if len(parts) > i + 2:
                            plugin = "/".join(parts[i + 1:i + 3])
                    if label != "image" and not plugin:
                        plugin = f"{label}/{parts[0]}" if len(parts) > 1 else label
                    scan_python_file(full, f"{label}:{rel}", plugin, classes, errors)
    return classes, errors


def resolve_screens(classes):
    by_name = defaultdict(list)
    for c in classes:
        by_name[c.name].append(c)

    memo = {}

    def is_screen(name, seen=()):
        if name == "Screen":
            return True
        if name in memo:
            return memo[name]
        if name in seen or name not in by_name:
            return False
        result = any(is_screen(b, seen + (name,)) for c in by_name[name] for b in c.bases)
        memo[name] = result
        return result

    def inherited_widgets(c, seen=()):
        widgets = {}
        for b in c.bases:
            if b in seen:
                continue
            for parent in by_name.get(b, []):
                widgets.update(inherited_widgets(parent, seen + (c.name,)))
        widgets.update(c.widgets)
        return widgets

    def inherited_skin_names(c, seen=()):
        """Skin names set by base classes (e.g. Setup appends "Setup"): their __init__
        runs for the subclass too, so enigma2 also looks those names up."""
        names = []
        for b in c.bases:
            if b in seen:
                continue
            for parent in by_name.get(b, []):
                names += parent.skin_names + inherited_skin_names(parent, seen + (c.name,))
        return names

    screens = []
    for c in classes:
        if c.name == "Screen" or not any(is_screen(b) for b in c.bases):
            continue
        names = list(dict.fromkeys(c.skin_names + [c.name] + inherited_skin_names(c)))
        screens.append({
            "class": c.name,
            "file": c.file,
            "plugin": c.plugin,
            "skinNames": names,
            "embeddedSkin": sorted(set(c.embedded_screens)),
            "widgets": dict(sorted(inherited_widgets(c).items())),
        })
    screens.sort(key=lambda s: (s["plugin"] or "", s["class"].lower()))
    return screens


# ---------------------------------------------------------------- default XML skins
def scan_data_xml(data_dir):
    main, display = defaultdict(list), defaultdict(list)
    if not os.path.isdir(data_dir):
        return {}, {}
    for dirpath, _, filenames in os.walk(data_dir):
        for fn in filenames:
            if not fn.endswith(".xml"):
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, data_dir)
            try:
                text = open(full, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            target = display if ("display" in rel.lower() or "vfd" in rel.lower()
                                 or fn.startswith(("skin_text", "skin_display", "skin_lcd"))) else main
            for name in SCREEN_TAG_RE.findall(text):
                target[name].append(rel)
    return ({k: sorted(set(v)) for k, v in sorted(main.items())},
            {k: sorted(set(v)) for k, v in sorted(display.items())})


def default_definitions(data_dir):
    """Colors and fonts of the skins Enigma2 always loads first (emergency and
    subtitle skins): a skin may use these names without defining them."""
    colors, fonts = set(), set()
    for rel in ("skin_default/skin.xml", "skin_default.xml", "skin_subtitles.xml"):
        full = os.path.join(data_dir, rel)
        if not os.path.isfile(full):
            continue
        try:
            root = ET.parse(full).getroot()
        except (ET.ParseError, OSError):
            continue
        for section in root.findall("colors"):
            colors.update(e.get("name") for e in section if e.tag in ("color", "gradient") and e.get("name"))
        for section in root.findall("fonts"):
            fonts.update(e.get("name") for e in section if e.tag in ("font", "alias") and e.get("name"))
    return {"colors": sorted(colors), "fonts": sorted(fonts)}


# ---------------------------------------------------------------- main
def git_info(path):
    try:
        out = subprocess.run(["git", "-C", path, "log", "-1", "--format=%H %ad", "--date=short"],
                             capture_output=True, text=True, timeout=20).stdout.split()
        branch = subprocess.run(["git", "-C", path, "rev-parse", "--abbrev-ref", "HEAD"],
                                capture_output=True, text=True, timeout=20).stdout.strip()
        return {"commit": out[0], "date": out[1], "branch": branch}
    except Exception:
        return {}


def build(root, name, plugin_dirs):
    py = os.path.join(root, "lib", "python")
    skin_py = os.path.join(py, "skin.py")
    if not os.path.isfile(skin_py) and os.path.isfile(os.path.join(root, "skin.py")):
        skin_py = os.path.join(root, "skin.py")  # some images (HD Satelit) keep it next to lib/
    attributes, tags = parse_skin_py(skin_py)
    components = parse_components(os.path.join(py, "Components"))
    roots = [(py, "image")] + [(d, os.path.basename(os.path.normpath(d))) for d in plugin_dirs]
    classes, errors = collect_python(roots)
    screens = resolve_screens(classes)
    main_xml, display_xml = scan_data_xml(os.path.join(root, "data"))
    deep = parse_skin_py_deep(skin_py)
    parameters, fonts = code_expectations(roots)

    covered = set(main_xml)
    for s in screens:
        covered.update(s["embeddedSkin"])
    for s in screens:
        s["hasDefaultSkin"] = any(n in covered for n in s["skinNames"])

    colours = parse_colors(root, skin_py, screens, parameters)
    components["widgetAttributes"] = widget_attributes(roots)

    return {
        "image": name,
        "generated": datetime.date.today().isoformat(),
        "source": git_info(root),
        "extraPluginRepos": [os.path.basename(os.path.normpath(d)) for d in plugin_dirs],
        "skinEngine": {"attributes": attributes, "xmlTags": tags,
                       "attributeValues": deep["attributeValues"],
                       "legacyAliases": deep["aliases"],
                       "coordinateTokens": deep["coordinateTokens"],
                       "parsers": deep["parsers"]},
        "skinExpectedByCode": {"parameters": parameters, "fonts": fonts},
        "colors": colours,
        "components": components,
        "screens": screens,
        "defaultSkin": {"main": main_xml, "display": display_xml},
        "defaultDefinitions": default_definitions(os.path.join(root, "data")),
        "parseErrors": errors,
    }


def to_markdown(cat):
    s = cat["screens"]
    core = [x for x in s if not x["plugin"]]
    plug = [x for x in s if x["plugin"]]
    lines = [
        f"# Skin catalog - {cat['image']}",
        "",
        f"Source: branch `{cat['source'].get('branch', '?')}`, commit of {cat['source'].get('date', '?')}",
        "",
        "| Item | Count |", "|---|---|",
        f"| skin.py attributes | {len(cat['skinEngine']['attributes'])} |",
        f"| XML tags read by skin.py | {len(cat['skinEngine']['xmlTags'])} |",
        f"| Renderer | {len(cat['components']['renderers'])} |",
        f"| Converter | {len(cat['components']['converters'])} |",
        f"| Sources | {len(cat['components']['sources'])} |",
        f"| Screens (core) | {len(core)} |",
        f"| Screens (plugins) | {len(plug)} |",
        f"| Screens with a default skin | {sum(1 for x in s if x['hasDefaultSkin'])} |",
        f"| Screens in data/ XML files (TV) | {len(cat['defaultSkin']['main'])} |",
        f"| Screens in data/ XML files (display/LCD) | {len(cat['defaultSkin']['display'])} |",
        "",
        "## skin.py attributes", "", ", ".join(f"`{a}`" for a in cat["skinEngine"]["attributes"]), "",
        "## Accepted values per attribute", "",
        "| Attribute | Values |", "|---|---|",
        *[f"| `{a}` | {', '.join(v)} |" for a, v in cat["skinEngine"]["attributeValues"].items()],
        "",
        "Legacy aliases (old name -> current name): " + ", ".join(f"`{a}` -> `{b}`" for a, b in cat["skinEngine"]["legacyAliases"].items()), "",
        "Accepted coordinate tokens: " + " ".join(f"`{t}`" for t in cat["skinEngine"]["coordinateTokens"]), "",
        f"## Skin parameters read by the code ({len(cat['skinExpectedByCode']['parameters'])})", "",
        "| Parameter | Used in |", "|---|---|",
        *[f"| `{k}` | {', '.join(v[:3])}{' ...' if len(v) > 3 else ''} |" for k, v in cat["skinExpectedByCode"]["parameters"].items()],
        "",
        f"## Font aliases read by the code ({len(cat['skinExpectedByCode']['fonts'])})", "",
        ", ".join(f"`{k}`" for k in cat["skinExpectedByCode"]["fonts"]), "",
        "## Colors", "",
        f"- Built-in names: {', '.join(cat['colors'].get('builtInNames', []))}",
        f"- Window style colors: {', '.join(cat['colors'].get('windowStyleColors', []))}",
        f"- Converted window style names: {cat['colors'].get('windowStyleRenames', {})}",
        f"- Named gradients in <colors>: {'yes' if cat['colors'].get('namedGradients') else 'no'}",
        f"- User overlay: {cat['colors'].get('userSkinOverlay')}",
        f"- Native color schemes: {cat['colors'].get('colorSchemes', 'no')}",
        f"- Color parameters: {', '.join(cat['colors'].get('colorParameters', []))}",
        f"- Screens with color buttons: {cat['colors'].get('screensWithColorButtons')}, widget types: {cat['colors'].get('colorButtonWidgetTypes')}",
        "",
        f"## Attributes read by Python widgets ({len(cat['components'].get('widgetAttributes', []))})", "",
        ", ".join(f"`{a}`" for a in cat["components"].get("widgetAttributes", [])), "",
        "## Renderer", "",
        "| Renderer | GUI widget | Own attributes |", "|---|---|---|",
        *[f"| {k} | {v.get('guiWidget', '')} | {', '.join(v.get('skinAttributes', []))} |" for k, v in cat["components"]["renderers"].items()],
        "",
        "## Converter", "",
        "| Converter | Recognized arguments |", "|---|---|",
        *[f"| {k} | {', '.join(v.get('arguments', []))} |" for k, v in cat["components"]["converters"].items()],
        "",
        "## Screens", "",
        "| Class | Skin names looked up | Widgets | Plugin |", "|---|---|---|---|",
    ]
    for x in s:
        w = ", ".join(f"{k} ({v})" for k, v in x["widgets"].items())
        lines.append(f"| {x['class']} | {', '.join(x['skinNames'])} | {w} | {x['plugin'] or ''} |")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root", help="root of the enigma2 repository")
    ap.add_argument("--name", required=True, help="image name, e.g. openatv")
    ap.add_argument("--plugins", nargs="*", default=[], help="extra plugin repositories to scan")
    ap.add_argument("-o", "--output", help="JSON output (default: <name>.json)")
    ap.add_argument("--md", help="optional Markdown summary")
    a = ap.parse_args()
    cat = build(a.root, a.name, a.plugins)
    out = a.output or f"{a.name}.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(cat, f, indent=1, ensure_ascii=False)
    if a.md:
        with open(a.md, "w", encoding="utf-8") as f:
            f.write(to_markdown(cat))
    print(f"{a.name}: {len(cat['skinEngine']['attributes'])} attributes, "
          f"{len(cat['components']['renderers'])} renderers, {len(cat['components']['converters'])} converters, "
          f"{len(cat['screens'])} screens, {len(cat['parseErrors'])} parse errors -> {out}", file=sys.stderr)


if __name__ == "__main__":
    main()
