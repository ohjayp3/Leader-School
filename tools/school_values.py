#!/usr/bin/env python3
"""Print every school's bonus values per level, from the inl_grant_<school>_<level> effects.

Output is tab-separated: school, variable, then the value at levels I..V ('-' where a
level doesn't set it). The variable name is the modifier name with inl_ in front (see
common/dynamic_modifiers/inl_dynamic_modifiers.txt). Used by the balance-auditor agent.

Usage: python3 tools/school_values.py [repo_root]
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

LEVELS = ["I", "II", "III", "IV", "V"]
root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
grant = re.compile(r"^inl_grant_([a-z0-9_]+?)_(I|II|III|IV|V)\s*=\s*\{")
setvar = re.compile(r"set_variable\s*=\s*\{\s*(inl_[a-z0-9_]+)\s*=\s*(-?[0-9.]+)\s*\}")

values = defaultdict(lambda: defaultdict(dict))  # school -> variable -> level -> value
for path in sorted((root / "common" / "scripted_effects").glob("*.txt")):
    current = None
    depth = 0
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        code = line.split("#", 1)[0]
        if depth == 0:
            m = grant.match(code)
            current = m.groups() if m else None
        if current:
            for var, val in setvar.findall(code):
                values[current[0]][var][current[1]] = val
        depth += code.count("{") - code.count("}")
        if depth == 0:
            current = None

print("school\tvariable\t" + "\t".join(LEVELS))
for school in sorted(values):
    for var in sorted(values[school]):
        row = [values[school][var].get(lv, "-") for lv in LEVELS]
        print(f"{school}\t{var}\t" + "\t".join(row))
