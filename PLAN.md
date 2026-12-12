# Plan

## Done

- Leader traits converted to one national spirit, the Institute of National Leadership (players only, never AI).
- Updated for HOI4 1.20 (`supported_version="1.20.*"`) and fixed the review bugs.
- Every school capped at 5 levels.
- The ten 4-level schools raised to 5. Each level V value repeats that bonus's
  last step (V = IV + (IV - III)). Reliability (3), Secureness (3) and Ecologist (2)
  were left as they were. (Economist, formerly Ecologist, went to 5 levels in v2.7.)
- Endurance fixed. The original gave +100% Surrender Limit at every level and a
  Minimum Surrender Limit that shrank each level (15%, 10%, 8%, 5%). Now both grow:
  +20/40/60/80/100% and +5/8/10/15/20%.
- Bonuses that stopped growing early or jumped unevenly now rise in equal steps
  to the same level V value (level n = V × n / 5): puppet cost, avgas air speed,
  max command power, weekly manpower, supply range, the four amphibious invasion
  bonuses, naval minelaying and minesweeping, and Fleets Diligence accident chance.
- Renamed everything in the code from `leaders_school` to the `inl` prefix (files,
  decisions, flags, variables, effects, events, text keys and sprites), so the mod
  no longer clashes with School for leaders Remastered. Old saves are not supported.
- One decision tab instead of six. Six free "Show schools" buttons pick a department
  (flag `inl_dept_<name>`); each school shows only in its department, or while it is
  being studied (`has_decision`).
- "Hide schools" button closes the open department.
- Three schools for newer mechanics, in `common/decisions/inl_modern_decisions.txt`:
  Industrial Partnerships (MIO funds, size-up requirement, research bonus; needs
  Arms Against Tyranny), Grand Projects (special project speed, facility supply use;
  needs Gotterdammerung) and Railways (railway and supply hub construction speed).
  Scientist XP gain was left out because it only works on the scientist, not the country.
- Spirit description lists graduated schools and levels (`[inl_level_<school>]`
  in `common/scripted_localisation/inl_scripted_localisation.txt`).
- Each school decision has a description showing its next level (`[inl_next_<school>]`);
  Cheats max level shows the top level.
- Unlearn department (`inl_show_unlearn`, `common/decisions/inl_unlearn_decisions.txt`):
  50 PP resets a school to level 0 via `inl_reset_<school>`, which also recomputes
  the shared naval accident and convoy retreat totals. In the Cheats modes
  (`inl_cheats` / `inl_cheats_max` flags) a free `inl_unlearn_<school>_free` copy shows instead.
- error.log checked (2026-11-29, v2.4 with 19 other mods): no errors from this mod.
- Compatibility checked against the 30 installed Workshop mods, including The Road to 56:
  no file or name clashes, the vanilla sprites used are unchanged, and the railway and
  supply hub buildings still exist. Big overhauls (Kaiserreich, Millennium Dawn, etc.)
  are not installed, so they are untested.

- v3.1: one price for every school (75/35, 150/70, 225/140 political power and days), My usual
  schools capped at 750 and 730. No higher price tier wanted.
- v3.0: fuel, scientist and invasion planning bonuses; milestone release, untested in game.
  The user does not want schools merged.
- v2.13: renamed all schools to "School of X", regrouped into 8 sections, alphabetical order
  via `priority` (redo the ranks when adding a school), Amphibious Landing invasion caps.
- v2.12: added Air Combat, Naval Gunnery and Submarine Warfare schools (files
  `inl_air_naval_submarine_*`). Later ideas: Fortification, Officer Training, Licensing.
- v2.11: added Staff Planning, Diplomacy and Nuclear Research schools (files
  `inl_staff_diplomacy_nuclear_*`). Possible next: Submarine Warfare.
- v2.10: added Factory Management, Military Doctrine and Energy schools (files
  `inl_industry_doctrine_energy_*`). Possible next: Diplomacy.
- v2.9: Reliability and Secureness raised from 3 to 5 levels with the same maximum (+0.2% per
  level). Old level III saves move to V.
- v2.8.3: Cheats modes: Helper steps one level at a time; Scrapping, Fleets Diligence and
  Promptitude no longer wait for another study to finish.
- v2.8.2: Economist raised to -6/-12/-18/-24/-30%. My usual schools got a separate instant
  Cheats button, a stuck-button cleanup and a 1-day minimum timer.
- Economist (formerly Ecologist) raised from 2 to 5 levels in v2.7: consumer goods
  -4/-8/-12/-16/-20% (was -5/-10%). Renamed `ecologist` to `economist` and
  `ecology_school` to `economy_school` in all files and text keys.
- Department check (2026-12-07): all 51 schools compared with their department. Endurance
  and Anti-Separatism moved to Warfare, Railways to Country. Borderline ones left alone:
  Army Trainer, Land-Air Education, Amphibious, Scrapping, Puppet Master.
- **My usual schools** (v2.8, needs an in-game test, issue #12): one
  decision in the tab, in no department, that takes 14 schools to set levels: Compactness,
  Economist, Engineer, Hoarding Resources, Industrialist, Oil Magnate, Railwayman, Scientist,
  Visionary, Amphibious at V; Persuasiveness and Recruiter at II; Secureness and Reliability at I.
  Skips schools already at the level. Cost and days are the sum of the per-level values for the
  missing levels, capped at 500 PP and 365 days in Easy, Normal and Realistic; free and instant in
  the Cheats modes. A fresh start would add up to 6135 PP / 2475 days (Normal), 3485 / 1270 (Easy),
  8885 / 3135 (Realistic) before the caps. Code: `common/decisions/inl_bundle_decisions.txt`,
  `common/scripted_effects/inl_bundle_effects.txt` (recalc runs daily from `on_daily`).
  Unverified: `cost` and `days_remove` taking a variable. Industrialist and Visionary skip without their DLC.

## Later

Watch: Economist V is now -30% consumer goods (raised from -20%). Earlier notes warned that
a large bonus here could break the game. Check it in play (#9); -20% is the fallback.

Each item below has a GitHub issue: #2 more schools, #3 raise levels, #4 on_actions timing, #5 overhaul compatibility, #6 custom icon.

- **More new schools.** Ideas not built yet: Factory Management, Doctrine, Submarine
  Warfare, Aces, Licensing, Faction Leadership, Statecraft, Nuclear Research, World Trade,
  Diplomacy, Fortification, Field Command. (Raiding dropped: almost no raid modifiers exist.)

- **Raise school levels.** Look at taking schools above 5 again, picked one by one.
  Leave the capped ones alone (Reliability: stability, Secureness: war support), because more levels there break the game.
  Levels VI to X were removed on 2026-11-29. Their old values are in git history
  (commit a55380d, `common/scripted_effects/leaders_school_scripted_effects.txt`,
  now named `inl_scripted_effects.txt`).
- **on_actions timing.** Check whether the startup event should fire at `days = 10` instead of 1 or 0.
- **Overhaul compatibility.** Check the mod alongside the big overhaul mods.
- **Custom icon.** Give the spirit its own icon instead of `GFX_idea_generic_research_bonus`.
