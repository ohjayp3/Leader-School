#!/usr/bin/env python3
"""Compare the repo with an installed copy of the mod by MD5.

Usage: python3 tools/compare_install.py <repo_root> <installed_mod_folder>
Prints MISSING / CHANGED / EXTRA lines for shipped files, or 'match' when identical.
Exit code 0 when they match, 1 otherwise.
"""
import hashlib
import sys
from pathlib import Path

SHIPPED_DIRS = ["common", "events", "gfx", "interface", "localisation"]
SHIPPED_FILES = ["descriptor.mod", "thumbnail.png"]


def files(root):
    root = Path(root)
    out = {}
    for d in SHIPPED_DIRS:
        for p in (root / d).rglob("*"):
            if p.is_file():
                out[p.relative_to(root).as_posix()] = p
    for f in SHIPPED_FILES:
        if (root / f).is_file():
            out[f] = root / f
    return out


def md5(p):
    return hashlib.md5(p.read_bytes()).hexdigest()


repo, inst = files(sys.argv[1]), files(sys.argv[2])
lines = []
for rel in sorted(repo):
    if rel not in inst:
        lines.append(f"MISSING  {rel}")
    elif md5(repo[rel]) != md5(inst[rel]):
        lines.append(f"CHANGED  {rel}")
for rel in sorted(set(inst) - set(repo)):
    lines.append(f"EXTRA    {rel}")
print("\n".join(lines) if lines else f"match ({len(repo)} files)")
sys.exit(1 if lines else 0)
