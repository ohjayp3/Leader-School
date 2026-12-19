#!/usr/bin/env python3
"""PostToolUse hook: run tools/check_mod.py after Claude edits a mod file.

Problems go back to Claude (exit 2) so it fixes them before moving on.
"""
import json
import os
import subprocess
import sys

data = json.load(sys.stdin)
path = (data.get("tool_input") or {}).get("file_path", "")
if not path.endswith((".txt", ".yml", ".gfx")):
    sys.exit(0)

root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
result = subprocess.run([sys.executable, os.path.join(root, "tools", "check_mod.py"), root],
                        capture_output=True, text=True)
if result.returncode != 0:
    print("tools/check_mod.py found problems after this edit:\n" + result.stdout, file=sys.stderr)
    sys.exit(2)
