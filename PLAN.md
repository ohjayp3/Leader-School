# Plan

Only work that is still to do. Finished work is in `RELEASE_NOTES.md`, `docs/handover/` and git history.

## Test in game (nothing since v2.8.2 has been run)

- Realistic game: a school costs 225 political power and takes 140 days. My usual schools shows
  a sensible cost and time, capped at 2000 and 730 (#12). It is not yet confirmed that `cost` and
  `days_remove` accept a variable.
- Cheats max game: eight sections in alphabetical order, long names fit on the buttons, the nine
  newest schools, and the newer bonuses (invasion limits, fuel, scientists).
- Faction influence (Diplomacy) is assumed to be better when higher. Confirm the tooltip.
- Economist V is -30% consumer goods. Check it does not hit the floor (#9). -20% is the fallback.
- The v3.3 tab: levels show as numbers in the names, long names fit (German especially), the
  header picture appears and is not too tall.
- The v3.4 flavour text: line sits above the numbers, tooltips are not too wide.
- v3.6: recruit a new general after Officer Training and check the starting skills; the
  Fortification tooltip reads properly; Refresh leaves the spirit unchanged; Unlearn everything
  empties it; the new spirit icon shows.
- v3.7 balance: in a saved game, Refresh school bonuses changes the spirit to the new values;
  Equipment Design and Secrecy show their new lines.
- v3.8 setup: the game rule appears and shows Cheats (default since v3.9); schools are free; no
  pop-ups; the tab is there before unpausing; the messages button switches both ways.
- v4.0: Naval Scouting appears in the Naval section; the three tension lines on Diplomacy and
  the training time line on Army Training read properly.
- Afterwards, check `error.log`.

## Open bugs

- A single school in Cheats mode showed a cost and a wait (reported on v2.8.1). No cost found
  in the files.

## Ideas

- Split My usual schools into a few smaller buttons, so each can charge the true price.
- A custom window with a grid of schools, if the tab still looks plain.

- More schools (#2): Faction Leadership, World Trade, Statecraft, Field Command.
- Test alongside the big overhaul mods (#5). None are installed so far.

## Decisions to keep

- Schools stay separate. No merging.
- No extra buffs or awards, no AI access, no school limit, no specialisations.
- One price for every school, no higher tier.
- Every school has 5 levels.
- Similar bonuses within a school share one level V value.
- A new school needs the alphabetical `priority` ranks redone.
