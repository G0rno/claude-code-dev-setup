#!/usr/bin/env python3
"""Merge config/settings.example.json into ~/.claude/settings.json without losing existing settings.

- Arrays (permission rules) are merged: existing entries stay, new ones are added.
- Objects (enabledPlugins, permissions) are merged key by key.
- An existing scalar value (for example your own outputStyle) is kept, unless you pass --overwrite.
- A copy of the old file is saved as settings.json.before-merge.

Usage: python3 scripts/merge-settings.py [--dry-run] [--overwrite] [--target PATH]
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "config" / "settings.example.json"


def merge(base, extra, overwrite, path=""):
    """Return base with extra merged in. Never removes anything from base."""
    if isinstance(base, dict) and isinstance(extra, dict):
        result = dict(base)
        for key, value in extra.items():
            if key in result:
                result[key] = merge(result[key], value, overwrite, f"{path}.{key}")
            else:
                result[key] = value
        return result
    if isinstance(base, list) and isinstance(extra, list):
        return base + [item for item in extra if item not in base]
    if base != extra and not overwrite:
        print(f"kept existing value at {path.lstrip('.')}: {base!r} (new value would be {extra!r})")
        return base
    return extra


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true", help="print the result, write nothing")
    parser.add_argument("--overwrite", action="store_true", help="replace existing scalar values")
    parser.add_argument("--target", type=Path, default=Path.home() / ".claude" / "settings.json")
    args = parser.parse_args()

    extra = json.loads(SOURCE.read_text())
    base = json.loads(args.target.read_text()) if args.target.exists() else {}
    result = merge(base, extra, args.overwrite)
    text = json.dumps(result, indent=2, ensure_ascii=False) + "\n"

    if args.dry_run:
        sys.stdout.write(text)
        return
    if args.target.exists():
        shutil.copy2(args.target, args.target.with_name(args.target.name + ".before-merge"))
    args.target.parent.mkdir(parents=True, exist_ok=True)
    args.target.write_text(text)
    print(f"merged into {args.target}")


if __name__ == "__main__":
    main()
