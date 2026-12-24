#!/usr/bin/env python3
"""Quick checks for the Institute of National Leadership mod.

Catches the mistakes that have bitten this mod before, without the game installed:

- script files (.txt, .gfx) that are not valid UTF-8 or have unbalanced braces
- localisation files that are not UTF-8 with BOM, have the wrong l_<lang>: header,
  or have key lines not indented under it
- localisation keys missing from (or duplicated in) any of the six languages
- names without the inl_ prefix: mod files, and the top-level and decision names
  in script files

Usage: python3 tools/check_mod.py [repo_root]
Exit code 0 when clean, 1 when anything is wrong (each problem printed on its own line).

This is not a full validator: it does not know which effects or modifiers exist.
CWTools (the CWTools CI workflow) covers that on every pull request.
"""
import re
import sys
from pathlib import Path

LANGUAGES = ["english", "french", "german", "polish", "russian", "spanish"]
SCRIPT_DIRS = ["common", "events", "interface"]
MOD_DIRS = ["common", "events", "interface", "localisation", "gfx"]
# Top-level blocks that are game syntax, not names the mod defines.
ALLOWED_TOP_LEVEL = {"country_event", "news_event", "state_event", "unit_leader_event",
                     "operative_leader_event", "defined_text", "on_actions", "spriteTypes",
                     "add_namespace"}
# Base game files the mod replaces on purpose: they keep the game's file and block names.
BASE_GAME_OVERRIDES = {"common/buildings/00_buildings.txt"}
KEY_LINE = re.compile(r'^(\s*)([A-Za-z0-9_.\-]+):\d*\s*"')


def strip_comments_and_strings(line):
    """Remove quoted strings and # comments so braces inside them don't count."""
    out, in_str = [], False
    for ch in line:
        if ch == '"':
            in_str = not in_str
            continue
        if in_str:
            continue
        if ch == "#":
            break
        out.append(ch)
    return "".join(out)


def check_script(path, rel, problems):
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as e:
        problems.append(f"{rel}: not valid UTF-8 (byte {e.start})")
        return
    depth = 0
    first_bad = None
    top_level = []  # (line number, name) for depth 0 and, in decisions, depth 1
    for n, line in enumerate(text.splitlines(), 1):
        clean = strip_comments_and_strings(line)
        m = re.match(r"\s*([A-Za-z0-9_.@\-]+)\s*=", clean)
        if m and (depth == 0 or (depth == 1 and "common/decisions/" in rel
                                 and "categories" not in rel)):
            top_level.append((n, m.group(1)))
        for ch in clean:
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth < 0 and first_bad is None:
                    first_bad = n
    if first_bad is not None:
        problems.append(f"{rel}:{first_bad}: closing brace with no opening brace")
    elif depth != 0:
        problems.append(f"{rel}: {depth} unclosed brace(s) at end of file")
    if rel in BASE_GAME_OVERRIDES:
        return
    for n, name in top_level:
        if name in ALLOWED_TOP_LEVEL or name.startswith("@"):
            continue
        if not name.lower().startswith("inl"):
            problems.append(f"{rel}:{n}: '{name}' does not use the inl_ prefix")


def check_localisation(path, rel, problems, keys_by_base):
    m = re.match(r"(.+)_l_([a-z_]+)\.yml$", path.name)
    if not m:
        problems.append(f"{rel}: file name should end in _l_<language>.yml")
        return
    base, lang = m.groups()
    if lang not in LANGUAGES:
        problems.append(f"{rel}: unknown language '{lang}'")
        return
    raw = path.read_bytes()
    if not raw.startswith(b"\xef\xbb\xbf"):
        problems.append(f"{rel}: missing UTF-8 BOM (the game ignores the file without it)")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as e:
        problems.append(f"{rel}: not valid UTF-8 (byte {e.start})")
        return
    lines = text.splitlines()
    header_seen = False
    keys = {}
    for n, line in enumerate(lines, 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if not header_seen:
            if stripped != f"l_{lang}:":
                problems.append(f"{rel}:{n}: first line should be 'l_{lang}:', found '{stripped}'")
            header_seen = True
            continue
        km = KEY_LINE.match(line)
        if not km:
            problems.append(f"{rel}:{n}: not a 'key:0 \"text\"' line")
            continue
        indent, key = km.groups()
        if not indent:
            problems.append(f"{rel}:{n}: key '{key}' is not indented under l_{lang}:")
        if key in keys:
            problems.append(f"{rel}:{n}: key '{key}' already defined on line {keys[key]}")
        keys[key] = n
        if not key.lower().startswith("inl"):
            problems.append(f"{rel}:{n}: key '{key}' does not use the inl_ prefix")
    keys_by_base.setdefault(base, {})[lang] = set(keys)


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
    problems = []

    for d in MOD_DIRS:
        for p in sorted((root / d).rglob("*")):
            if str(p.relative_to(root)) in BASE_GAME_OVERRIDES:
                continue
            if p.is_file() and not p.name.lower().startswith("inl"):
                problems.append(f"{p.relative_to(root)}: file name does not use the inl_ prefix")

    for d in SCRIPT_DIRS:
        for p in sorted((root / d).rglob("*")):
            if p.is_file() and p.suffix in (".txt", ".gfx"):
                check_script(p, str(p.relative_to(root)), problems)

    keys_by_base = {}
    for p in sorted((root / "localisation").rglob("*.yml")):
        check_localisation(p, str(p.relative_to(root)), problems, keys_by_base)

    for base, by_lang in sorted(keys_by_base.items()):
        for lang in LANGUAGES:
            if lang not in by_lang:
                problems.append(f"localisation/{base}_l_{lang}.yml: file missing")
        all_keys = set().union(*by_lang.values())
        for lang, keys in sorted(by_lang.items()):
            missing = sorted(all_keys - keys)
            if missing:
                shown = ", ".join(missing[:5]) + (f" and {len(missing) - 5} more" if len(missing) > 5 else "")
                problems.append(f"localisation/{base}_l_{lang}.yml: missing {shown}")

    for line in problems:
        print(line)
    if problems:
        print(f"\n{len(problems)} problem(s) found.")
        return 1
    print("check_mod: no problems found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
