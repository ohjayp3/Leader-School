# Plan

Only work that is still to do. Finished work is in `RELEASE_NOTES.md`, `docs/handover/` and git history.

## Tested in game

Everything up to v4.0 has been tested in game, including My usual schools, which applies as soon
as the decision is pressed. Check `error.log` after each new release.

## To check

- Carrier Operations gives -60% `carrier_capacity_penalty_reduction`. Check in game whether the
  line shows green (helps) or red (hurts). If red, flip it to +60% at every level.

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
- Percentage bonuses reach 50% at level V in 10% steps (Economist stays at -30%; Staff Planning org, Factory max efficiency, Logistics supply use,
  Air Combat and Naval Gunnery stop at 25%). Flat amounts, and
  non-core manpower (adds to the base rate, +10% at V), are set by hand.
- Similar bonuses within a school share one level V value.
- A new school needs the alphabetical `priority` ranks redone.
