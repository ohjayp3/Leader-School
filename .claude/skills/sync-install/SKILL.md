---
name: sync-install
description: Compare Oli's installed copy of the mod with the repo, copy over missing or changed files, and read the game's error.log for problems from the mod. Use when Oli reports an in-game bug, or asks to install or update the mod on their PC.
---

# Sync the installed mod and check error.log

Oli's installed mod has gone stale before: updating by overwriting files missed four files
that were new in v4.5, so a school looked broken in game when the script was fine. Run this
after every release, and first thing when Oli reports an in-game bug.

## Where things are on Oli's PC (Windows)

- Installed mod: `Documents\Paradox Interactive\Hearts of Iron IV\mod\institute_of_national_leadership`
- Game log: `Documents\Paradox Interactive\Hearts of Iron IV\logs\error.log`
  (written fresh each time the game starts; check its date)

Reach them through the folder tools for Oli's computer (folder access is already approved for
the Paradox folder; use the listed path exactly). If you have no access, ask Oli to connect the
computer, don't guess.

## Steps

1. **Compare.** The files that ship are `common/`, `events/`, `gfx/`, `interface/`,
   `localisation/`, `descriptor.mod` and `thumbnail.png` (same list as the Release workflow).
   Run `python3 tools/compare_install.py <repo> <installed folder>` where both folders can be
   read (on Oli's computer, or after staging the installed files here). It prints missing,
   changed and extra files.
2. **Report before copying.** Tell Oli what differs in one short list. Make sure the repo
   checkout is the released version (`main`, or the tag Oli is playing) and not a branch
   with unreleased work.
3. **Copy.** Copy missing and changed files from the repo into the installed folder. Extra
   files that the repo no longer has (old file names) can make the game load stale script:
   list them and ask before removing; deleting needs Oli's permission.
4. **Re-compare** until it prints `match`.
5. **error.log.** Search it for `inl` (case-insensitive) and for the file names in this mod.
   Quote the relevant lines with their line numbers, say which file and line of the mod they
   point to, and whether they're from this mod or another mod/the base game. Lines without
   `inl` are usually other mods: mention only how many there are.
