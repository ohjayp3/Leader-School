---
name: release
description: Prepare a new release of the Institute of National Leadership (version, release notes, handover, checks, pull request) and hand over to Oli to publish it. Use only when Oli asks to release.
argument-hint: "[version, e.g. 5.0]"
---

# Release the Institute of National Leadership

Claude prepares the release in a pull request. Oli publishes it on github.com: Claude can't
create tags or releases from its sessions. Publishing makes
`.github/workflows/release.yml` build the mod zip and attach it.

## 1. See what is going out

```bash
git fetch --depth=50 origin main
grep '^version=' descriptor.mod
git log origin/main -15 --oneline
```

Read the newest handover (highest version, not newest date; skip `TEMPLATE.md`). Check for open
pull requests Oli may want included, and list them rather than guessing.

## 2. Pick the version

Use `$ARGUMENTS` if given (drop a leading `v`). If `descriptor.mod` already has a version that
hasn't been published, carry on with that one. Otherwise propose the next minor version
(`4.9` to `4.10`) and ask Oli.

## 3. Write the paperwork

On a new branch, never on `main`:

1. `descriptor.mod`: `version="X.Y"`, without a `v`. Change `supported_version` only if the
   game version changed.
2. `RELEASE_NOTES.md`: put the new version in the first line, add `## What's new in vX.Y` at the
   top in plain words for players, and rename the previous section to `## From vX.Y`.
3. `docs/handover/YYYY-MM-DD-vX.Y.md`: copy `TEMPLATE.md`. About 15 lines, with who found each bug.
4. `PLAN.md`: remove finished work and add `## To check (vX.Y)` for what Oli should test in game.
5. `README.md`: update it if schools, prices or features changed.
6. GitHub issues: draft one for each open bug or unfinished job, ask Oli before creating them,
   and link them from the handover.

## 4. Check it

```bash
python3 tools/build_menus.py
python3 tools/check_mod.py
git diff --stat origin/main
git status --short --ignored
```

- `build_menus.py` rewrites the generated tooltips and menus: commit whatever it changes, or CI
  fails. If bonuses changed, also update `localisation/inl_about_l_*.yml` by hand.
- `check_mod.py` must pass.
- Player texts say Bureau, never School, and show levels as 1 to 5.
- No file that should ship may show as ignored (`!!`) in the last command.
- If any school value changed, run the `balance-auditor` agent. If any script changed, run
  `code-reviewer`. Skip both for text-only releases.

## 5. Open the pull request

Show Oli the version and release notes, then ask before opening the pull request, and again
before merging. `check_mod` must be green. CWTools is a warning only: mention new warnings on
changed lines.

## 6. Hand over to Oli

After the merge, give Oli these steps with the version filled in:

1. Open https://github.com/ohjayp3/Leader-School/releases/new
2. Choose a tag: type `vX.Y`, with a lowercase v, and pick **Create new tag on publish**. The
   target is `main`. It must match `descriptor.mod` or the build fails.
3. Title: `Institute of National Leadership vX.Y`. Paste in the new section of the release notes.
4. Press **Publish release**, then wait for the **Release** run in the Actions tab.
5. Check that `Institute-of-National-Leadership.zip` is attached to the release.

Then suggest `/sync-install` to update the installed copy, and the "To check" list in `PLAN.md`.
Don't say the release is published until the zip is there.
