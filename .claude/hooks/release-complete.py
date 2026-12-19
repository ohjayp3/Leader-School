#!/usr/bin/env python3
"""Stop hook: before Claude finishes, check the release paperwork matches descriptor.mod.

CLAUDE.md asks every release for a handover file and a RELEASE_NOTES.md entry. If the
version in descriptor.mod has neither, Claude is told what is missing and keeps going.
Runs once per stop: if Claude was already sent back by this hook, it lets it stop.
"""
import glob
import json
import os
import re
import sys

data = json.load(sys.stdin)
if data.get("stop_hook_active"):
    sys.exit(0)

root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
try:
    with open(os.path.join(root, "descriptor.mod"), encoding="utf-8-sig") as f:
        m = re.search(r'^version="([^"]+)"', f.read(), re.M)
except OSError:
    sys.exit(0)
if not m:
    sys.exit(0)
version = m.group(1)

missing = []
if not glob.glob(os.path.join(root, "docs", "handover", f"*-v{version}.md")):
    missing.append(f"docs/handover/YYYY-MM-DD-v{version}.md (copy docs/handover/TEMPLATE.md)")
try:
    with open(os.path.join(root, "RELEASE_NOTES.md"), encoding="utf-8") as f:
        if f"v{version}" not in f.read():
            missing.append(f"a v{version} section in RELEASE_NOTES.md")
except OSError:
    missing.append("RELEASE_NOTES.md")

if missing:
    print(f"descriptor.mod says version {version}, but the release paperwork is missing: "
          + "; ".join(missing) + ". Add it (see CLAUDE.md, End of every release) or put "
          "descriptor.mod back to the released version.", file=sys.stderr)
    sys.exit(2)
