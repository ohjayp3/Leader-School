# Plan

Only work that is still to do. Finished work is in `RELEASE_NOTES.md`, `docs/handover/` and git history.

## Tested in game

Everything up to v4.0 has been tested in game, including My usual schools, which applies as soon
as the decision is pressed. Check `error.log` after each new release.

## Open bugs

- A single school in Cheats mode showed a cost and a wait (reported on v2.8.1). No cost found
  in the files. Possible cause: Cheats decisions use `days_remove = 0`, so the level lands on
  the next daily tick and the decision shows as active until then.

## To check

- Diplomacy level V sets `join_faction_tension`, `guarantee_tension` and `lend_lease_tension` to
  -0.5. These are flat values, so this lowers each limit by 50 points of world tension, which
  removes the limit in most games. Decide whether that is intended.
- Content left over from the original mod: Army Training also gives air and navy experience;
  Recycling includes a lack-of-resources production penalty.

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
