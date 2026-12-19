# Plan

Only work that is still to do. Finished work is in `RELEASE_NOTES.md`, `docs/handover/` and git history.

## Tested in game

Everything up to v4.0 has been tested in game, including My usual schools, which applies as soon
as the decision is pressed. Check `error.log` after each new release.

## To check

- Carrier Operations: check the direction of its capacity penalty bonus in game (#21).

- Content left over from the original mod: Army Training also gives air and navy experience;
  Recycling includes a lack-of-resources production penalty.

## To check (v4.5 code clean-up)

- On Easy, Normal and Realistic: a school button shows the right price and timer (75/35,
  150/70, 225/140) and goes up one level when it finishes, with the graduation pop-up if on.
- Cheats goes up one level, Cheats max straight to V, both instantly.
- Unlearn costs 50 (Unlearn everything 100), and 0 in Cheats.
- An old save made mid-study on Easy or Realistic: after loading, a new school can be started.
- My usual schools shows the right cost after a school is learned or unlearned, and after loading.
- `error.log` has no "Unknown effect" or "Unknown trigger" lines for the new `inl_` effects.

## Ideas


- Split My usual schools into a few smaller buttons, so each can charge the true price.
- A custom window with a grid of schools, if the tab still looks plain.

- More schools (#2): Faction Leadership, World Trade, Statecraft, Field Command.
- Test alongside the big overhaul mods (#5). None are installed so far.

## Decisions to keep

- Schools stay separate. No merging.
- No extra buffs or awards, no AI access, no school limit, no specialisations.
- One price for every school, no higher tier. Easy, Normal and Realistic share one button per
  school and one study penalty (the Normal one).
- Every school has 5 levels.
- Percentage bonuses reach 50% at level V in 10% steps (Economist stays at -30%; Staff Planning org, Factory max efficiency, Logistics supply use,
  Air Combat and Naval Gunnery stop at 25%; Blitzkrieg and Defensive Warfare at 20%). Flat amounts, and
  non-core manpower (adds to the base rate, +10% at V), are set by hand.
- Similar bonuses within a school share one level V value.
- A new school needs the alphabetical `priority` ranks redone.
