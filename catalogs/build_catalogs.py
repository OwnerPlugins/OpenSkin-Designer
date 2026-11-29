#!/usr/bin/env python3
"""build_catalogs.py - build the skin catalogs from images.json.

Usage:  python build_catalogs.py [--images images.json] [--cache cache] [--out out] [--only openatv openpli]

For every enabled image: download (or update) its enigma2 repository and plugin
repositories into the cache folder, then write out/<id>.json and out/<id>.md,
and finally out/compare.* and out/index.json.
Needs only git and Python 3.10 or newer. Writes nothing to GitHub.
"""
import argparse, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import e2catalog  # noqa: E402

SPARSE = ["lib/python", "lib/gui", "data"]


def git(args, cwd=None):
    r = subprocess.run(["git"] + args, cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout.strip()


def fetch(repo, branch, dest, sparse, subdir=""):
    """Shallow clone, or update an existing one. Only the folders the catalog needs.
    subdir: folder of the repository that holds enigma2 (lib/python, data...), when it is not the root."""
    if os.path.isdir(os.path.join(dest, ".git")):
        ref = branch or "HEAD"
        git(["fetch", "--depth", "1", "--filter=blob:none", "origin", ref], cwd=dest)
        git(["checkout", "-q", "--force", "FETCH_HEAD"], cwd=dest)
    else:
        args = ["clone", "-q", "--depth", "1", "--filter=blob:none"]
        if sparse:
            args.append("--sparse")
        if branch:
            args += ["-b", branch]
        git(args + [repo, dest])
    if sparse:
        prefix = subdir.strip("/") + "/" if subdir.strip("/") else ""
        git(["sparse-checkout", "set"] + [prefix + p for p in SPARSE], cwd=dest)
    return git(["log", "-1", "--format=%ad", "--date=short"], cwd=dest)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--images", default=os.path.join(HERE, "images.json"))
    ap.add_argument("--cache", default=os.path.join(HERE, "cache"))
    ap.add_argument("--out", default=os.path.join(HERE, "out"))
    ap.add_argument("--only", nargs="*", help="only these image ids")
    a = ap.parse_args()

    cfg = json.load(open(a.images, encoding="utf-8"))
    os.makedirs(a.cache, exist_ok=True)
    os.makedirs(a.out, exist_ok=True)
    done, failed = [], []
    for img in cfg["images"]:
        if not img.get("enabled", True) or (a.only and img["id"] not in a.only):
            continue
        print(f"== {img['name']} ({img.get('branch') or 'default'})", flush=True)
        try:
            clone = os.path.join(a.cache, img["id"])
            subdir = img.get("path", "")
            print("   image updated on", fetch(img["repo"], img.get("branch"), clone, True, subdir), flush=True)
            root = os.path.join(clone, subdir) if subdir else clone
            plugin_dirs = []
            for p in img.get("plugins", []):
                pdir = os.path.join(a.cache, img["id"] + "__" + p["name"])
                print(f"   plugin {p['name']}:", fetch(p["repo"], p.get("branch"), pdir, False), flush=True)
                plugin_dirs.append(pdir)
            cat = e2catalog.build(root, img["id"], plugin_dirs)
            cat["displayName"] = img["name"]
            with open(os.path.join(a.out, img["id"] + ".json"), "w", encoding="utf-8") as f:
                json.dump(cat, f, indent=1, ensure_ascii=False)
            with open(os.path.join(a.out, img["id"] + ".md"), "w", encoding="utf-8") as f:
                f.write(e2catalog.to_markdown(cat))
            print(f"   {len(cat['screens'])} screens, {len(cat['skinEngine']['attributes'])} attributes, "
                  f"{len(cat['parseErrors'])} unreadable files", flush=True)
            done.append(img["id"])
        except Exception as exc:  # one broken image does not stop the others
            print("   ERROR:", exc, flush=True)
            failed.append(img["id"])

    if len(done) > 1:
        files = [os.path.join(a.out, i + ".json") for i in done]
        subprocess.run([sys.executable, os.path.join(HERE, "e2compare.py")] + files +
                       ["--md", os.path.join(a.out, "compare.md"), "--json", os.path.join(a.out, "compare.json")])
    with open(os.path.join(a.out, "index.json"), "w", encoding="utf-8") as f:
        json.dump({"images": [{"id": i["id"], "name": i["name"], "branch": i.get("branch"), "file": i["id"] + ".json"}
                              for i in cfg["images"] if i["id"] in done]}, f, indent=1)
    print(f"\nDone: {len(done)} ok, {len(failed)} failed {failed if failed else ''}. Output in {a.out}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
