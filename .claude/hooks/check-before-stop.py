#!/usr/bin/env python3
"""Stop hook: run tools/check_mod.py once before Claude finishes.

The PostToolUse hook only sees the Edit and Write tools. This catches mod files changed any
other way, such as sed, a script or a merge. Runs once per stop: if Claude was already sent
back by a stop hook, it lets it stop.
"""
import json
import os
import subprocess
import sys

data = json.load(sys.stdin)
if data.get("stop_hook_active"):
    sys.exit(0)

root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
script = os.path.join(root, "tools", "check_mod.py")
if not os.path.isfile(script):
    sys.exit(0)
result = subprocess.run([sys.executable, script, root], capture_output=True, text=True)
if result.returncode != 0:
    print("tools/check_mod.py found problems. Fix them before finishing:\n"
          + result.stdout + result.stderr, file=sys.stderr)
    sys.exit(2)
