# Plan

## Done

- Leader traits converted to one national spirit, the Institute of National Leadership (players only, never AI).
- Updated for HOI4 1.20 (`supported_version="1.20.*"`) and fixed the review bugs.
- Every school capped at 5 levels. Schools that had fewer (2 to 4) were left as they were.

## Later

- **Raise school levels.** Look at taking schools above 5 again, picked one by one.
  Leave the capped ones alone (Reliability: stability, Secureness: war support,
  Ecologist: consumer goods), because more levels there break the game.
  Levels VI to X were removed on 2026-11-29. Their old values are in git history
  (commit a55380d, `common/scripted_effects/leaders_school_scripted_effects.txt`).
- **Old saves above level 5.** A save made before the cap keeps its level VI to X
  bonuses, and those schools stay hidden. Decide whether to reset them to V.
- **on_actions timing.** Check whether the startup event should fire at `days = 10` instead of 1 or 0.
- **Overhaul compatibility.** Check the mod alongside the big overhaul mods.
- **Custom icon.** Give the spirit its own icon instead of `GFX_idea_generic_research_bonus`.
