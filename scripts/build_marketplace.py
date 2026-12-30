#!/usr/bin/env python3
import hashlib, json, os, sys, zipfile

REPO = os.environ.get("GITHUB_REPOSITORY", "Ikmjun/agyapp-marketplace")
TAG = sys.argv[1] if len(sys.argv) > 1 else "v1.0.0"
os.makedirs("dist", exist_ok=True)
entries = []
for name in sorted(os.listdir("plugins")):
    pdir = os.path.join("plugins", name)
    pj = os.path.join(pdir, "plugin.json")
    if not os.path.isfile(pj):
        continue
    meta = json.load(open(pj, encoding="utf-8"))
    zpath = os.path.join("dist", f"{name}.zip")
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, _, files in os.walk(pdir):
            for fn in sorted(files):
                full = os.path.join(root, fn)
                zf.write(full, os.path.relpath(full, pdir))
    sha = hashlib.sha256(open(zpath, "rb").read()).hexdigest()
    author = meta.get("author", {})
    author_name = author.get("name", "") if isinstance(author, dict) else str(author)
    entries.append({
        "name": meta["name"],
        "displayName": meta.get("displayName", meta["name"]),
        "version": meta.get("version", "1.0.0"),
        "description": meta.get("description", ""),
        "author": author_name,
        "logo": meta.get("logo", ""),
        "category": meta.get("category", "实用工具"),
        "keywords": meta.get("keywords", []),
        "license": meta.get("license", ""),
        "repository": meta.get("repository", f"https://github.com/{REPO}"),
        "homepage": meta.get("homepage", f"https://github.com/{REPO}"),
        "suggestedPrompts": meta.get("suggestedPrompts", []),
        "source": {
            "url": f"https://github.com/{REPO}/releases/download/{TAG}/{name}.zip",
            "sha256": sha,
        },
    })
with open("marketplace.json", "w", encoding="utf-8") as f:
    json.dump({"name": "Antigravity Android 精选中文市场", "version": TAG, "plugins": entries}, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(f"Built {len(entries)} plugins for {TAG}")
