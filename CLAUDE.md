# Institute of National Leadership (HOI4 mod)

## Start of every session

1. Read the newest file in `docs/handover/`: the highest version in the filename
   (`v4.10` comes after `v4.9`; skip `TEMPLATE.md`). It says what changed in the last
   release, what bugs are open and what to do next.
2. Read `PLAN.md` for what is still to do.
3. Check open GitHub issues for bugs and planned work.

## Layout

- Mod files: `common/` (decisions, scripted effects/triggers/localisation, dynamic modifiers,
  on_actions, game rules), `events/`, `localisation/`, `interface/`, `gfx/`. Every name uses
  the `inl` prefix.
- What scripts, keys and these docs call a school is shown to players as a **Bureau** (since v4.12).
  Player texts never say school, and show levels as 1 to 5; script names keep `school` and `_I` to
  `_V` so old saves work.
- Localisation ships in six languages: english, french, german, polish, russian, spanish.
- Targets HOI4 `1.20.*` (`supported_version` in `descriptor.mod`).

## Commands

```bash
python3 tools/check_mod.py                           # quick checks (also after edits and in CI)
python3 tools/school_values.py                       # every school's value per level
python3 tools/build_menus.py                         # rebuild generated tooltips, progress and picks
python3 tools/compare_install.py . <installed_mod>   # repo vs installed copy; exit 1 if different
```

## End of every release

Run `/release`: it walks through the steps below.

Write a new handover file before the release is finished:

- Copy `docs/handover/TEMPLATE.md` to `docs/handover/YYYY-MM-DD-vX.Y.md`.
- Keep it to about 15 lines. Link to issues instead of repeating them.
- Include bugs found by Claude and by the reviewer, and mark the source of each.
- Open a GitHub issue for every bug that is still open or planned work that is
  not done, and link it from the handover.
- Update `PLAN.md`, `RELEASE_NOTES.md` and the version in `descriptor.mod` as usual.
- Publishing: Oli creates a release on github.com with a new tag (such as `v4.7`) matching
  `descriptor.mod`; `.github/workflows/release.yml` builds and attaches the zip. Claude can't
  create releases or tags from its sessions.

## What goes where

- `CLAUDE.md`: rules that stay true across releases.
- `PLAN.md`: only work still to do. Remove an item once it is done.
- `docs/bureau-ideas.md`: every bureau and bonus idea, open or turned down. Update it when Oli decides.
- `docs/handover/`: one short file per release, for the next session only.
- GitHub issues: open bugs and planned work.

## Automations in this repo

- `tools/check_mod.py`: quick checks (braces, UTF-8, localisation keys in all six languages,
  BOM and `l_<lang>:` header, `inl` names used in texts, `inl` prefix). Hooks in
  `.claude/settings.json` run it after every Edit or Write to a `.txt`, `.yml` or `.gfx` file and
  again before a session finishes (which catches shell edits); CI runs it on every PR.
- `.github/workflows/check.yml`: the check above plus CWTools, which comments on lines that
  use unknown effects, triggers or modifiers (warning only for now). Two codes that misfire on
  valid texts are switched off.
- Stop hook: won't let a session finish while `descriptor.mod`'s version has no handover
  file or `RELEASE_NOTES.md` section.
- `tools/build_menus.py`: writes the "now -> next" lines, section progress and the Economy, Army,
  Air and Navy picks (every file it owns says so on top). Run it after changing a school's bonuses,
  level texts or study penalty, or the `PICKS` list in it. CI fails if its files are out of date.
  Then update the hand-written explanations in `localisation/inl_about_l_*.yml`.
- `tools/school_values.py`: every school's value per level. `tools/compare_install.py`:
  compares the repo with an installed copy.
- Skills: `/release` (release checklist), `/sync-install` (update Oli's installed copy and
  read `error.log`), `hoi4-balance-rules` (Oli's balance decisions, loaded automatically).
- Agents: `code-reviewer`, `balance-auditor` (checks values against the balance rules).
