# Institute of National Leadership (HOI4 mod)

## Start of every session

1. Read the newest file in `docs/handover/` (highest date in the filename). It says
   what changed in the last release, what bugs are open and what to do next.
2. Read `PLAN.md` for what is still to do.
3. Check open GitHub issues for bugs and planned work.

## End of every release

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
- `docs/handover/`: one short file per release, for the next session only.
- GitHub issues: open bugs and planned work.
