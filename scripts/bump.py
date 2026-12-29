#!/usr/bin/env python3
"""Show or apply newer upstream versions of the pinned plugins.

    python3 scripts/bump.py            # list what changed upstream, change nothing
    python3 scripts/bump.py --write    # move every pin to the newest commit or version
    python3 scripts/bump.py --write humanizer impeccable   # only these plugins

Read the linked diff before you push a new pin: a plugin runs with your permissions.
"""
import json
import subprocess
import sys
from pathlib import Path

MARKETPLACE = Path(__file__).resolve().parent.parent / ".claude-plugin" / "marketplace.json"


def latest(source):
    kind = source["source"]
    if kind in ("github", "git-subdir"):
        repo = source.get("repo") or source["url"]
        url = repo if repo.startswith(("https://", "git@")) else f"https://github.com/{repo}"
        ref = source.get("ref", "HEAD")
        out = subprocess.run(["git", "ls-remote", url, ref], capture_output=True, text=True, check=True).stdout
        return out.split()[0], url
    if kind == "npm":
        out = subprocess.run(["npm", "view", source["package"], "version"], capture_output=True, text=True, check=True)
        return out.stdout.strip(), f"https://www.npmjs.com/package/{source['package']}"
    return None, None


def main():
    write = "--write" in sys.argv
    only = {a for a in sys.argv[1:] if not a.startswith("--")}
    data = json.loads(MARKETPLACE.read_text())
    changed = 0
    for plugin in data["plugins"]:
        if only and plugin["name"] not in only:
            continue
        source = plugin["source"]
        if not isinstance(source, dict):
            continue
        key = "version" if source["source"] == "npm" else "sha"
        new, url = latest(source)
        old = source.get(key)
        if not new or new == old:
            print(f"  {plugin['name']}: up to date")
            continue
        changed += 1
        diff = f"{url}/compare/{old}...{new}" if key == "sha" and old else url
        print(f"* {plugin['name']}: {old} -> {new}\n    review: {diff}")
        if write:
            source[key] = new
    if write and changed:
        MARKETPLACE.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        print(f"Updated {changed} pin(s). Run: claude plugin validate .")
    elif changed:
        print(f"{changed} plugin(s) have newer versions. Run with --write to update the pins.")


if __name__ == "__main__":
    main()
