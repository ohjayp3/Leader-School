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

- One school in each mode goes up a level as before (Normal timer, Cheats one level, Cheats max
  straight to V), and the graduation pop-up still shows when messages are on.
- My usual schools shows the right cost after a school is learned or unlearned, and after loading a save.
- `error.log` has no "Unknown effect" lines for `inl_clear_`, `_next_level` or `inl_notify_graduation`.

## Ideas

- Code: merge each Unlearn button with its free Cheats twin (cost from a variable, like My usual
  schools). Saves about 1,100 lines.
- Code: merge the Easy, Normal and Realistic copies of each school into one button with cost and
  days from variables. Saves about 4,000 more lines, but 13 older schools have different
  study penalties per mode, so it needs a design choice first.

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
  Air Combat and Naval Gunnery stop at 25%; Blitzkrieg and Defensive Warfare at 20%). Flat amounts, and
  non-core manpower (adds to the base rate, +10% at V), are set by hand.
- Similar bonuses within a school share one level V value.
- A new school needs the alphabetical `priority` ranks redone.
