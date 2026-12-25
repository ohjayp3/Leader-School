# Plan

Only work that is still to do. Finished work is in `RELEASE_NOTES.md`, `docs/handover/` and git history.

## Tested in game

Everything up to v4.0 has been tested in game, including My usual schools, which applies as soon
as the decision is pressed. Check `error.log` after each new release.

## To check

- Carrier Operations: check the direction of its capacity penalty bonus in game (#21).

- Content left over from the original mod: Army Training also gives air and navy experience;
  Recycling includes a lack-of-resources production penalty.

## To check (next release)

- Industrial Expansion: convert all of a state's civilian factories to military, then unlearn. The
  state's factory total and slots go back to what they were before the bureau (#34).

## To check (v4.14)

- The game rules screen shows an "Institute of National Leadership" heading with only Institute
  difficulty under it, and the chosen difficulty still applies in a new game.

## To check (v4.13)

- Author's picks lists 17 bureaus and the whole tooltip fits on screen.
- In Cheats it gives Industrial Expansion, Nuclear Research and Agency Expansion 5 at once.
- An old save with the first 14 finished shows the button again within a day of loading.

## To check (v4.12)

- The tab, spirit, pop-ups and game rule say Bureau, never School, and long names fit their buttons.
- An old save keeps its levels.

## To check (v4.11)

- Industrial Expansion with a major: each level adds 10 to the civilian, military and dockyard
  totals, spread over several core states, and no state goes over 25 slots. Cheats max adds 50.
- Unlearn brings all three totals and the states' slots back to what they were.
- Refresh school bonuses doesn't add more than the level gives.
- A small country (Luxembourg): gets what fits, with no dockyards and no errors.
- The school shows in the Industry section, the spirit's list and the Unlearn section.
- `error.log` has nothing about `inl_ind_`, `inl_give_industry_` or `inl_factory_builder`.

## To check (v4.10)

- Hover a school at level 0, 2 and 4: each bonus shows now -> next, with no raw key names, and
  the *What it does* list fits on screen (Amphibious Landing is the longest).
- Section buttons show (levels/total) and go up after a school, a pick, Unlearn and Unlearn everything.
- No Roman numeral is left in a school name, tooltip, the spirit or a message.
- Section tooltips list each school with its level. Without a DLC, its school is not listed or counted.
- Economy, Army, Air and Navy picks: right cost and days on Normal, free and instant in Cheats,
  and gone once all six schools are at 5.
- An old save shows the right counts within a day of loading.
- `error.log` has nothing about `inl_step_`, `inl_top_`, `inl_prog_` or `inl_picks_`.

## To check (v4.9)

- Resource Extraction V: the resource panel shows +1 oil and +1 rubber, the tooltip lists both
  lines, and Unlearn takes them away. `error.log` has nothing about `country_resource_`.

## To check (v4.8)

- Cheats max with graduation messages on: take any school; the message names that school.
- The tab icon (`decision_category_usa_congress.dds`, from the base game) shows in 1.20.

## To check (v4.6 new-player UI)

- Open each section: its schools appear right under its button, which shows Hide in the same
  place. The studying school still shows when its section is closed.
- Greyed-out buttons show the new plain-English reasons, not flag names.
- Author's picks: new name, list one per line, in every language.
- Graduation message names the school (and the generic text after Author's picks).
- Unlearn everything: the pop-up appears; No gives back 100 political power, Yes resets all.
- Study penalty: start Science I on Normal; the spirit list shows *Studying at the Institute* with
  -5% research speed, and it disappears when the course ends. Try one school at level IV too.
- `error.log` has nothing about `inl.20`, `inl_last_school`, `inl_study_penalty` or `custom_trigger_tooltip`.

## To check (v4.5 code clean-up)

- On Easy, Normal and Realistic: a school button shows the right price and timer (75/35,
  150/70, 225/140) and goes up one level when it finishes, with the graduation pop-up if on.
- Cheats goes up one level, Cheats max straight to V, both instantly.
- Unlearn costs 50 (Unlearn everything 100), and 0 in Cheats.
- An old save made mid-study on Easy or Realistic: after loading, a new school can be started.
- My usual schools shows the right cost after a school is learned or unlearned, and after loading.
- `error.log` has no "Unknown effect" or "Unknown trigger" lines for the new `inl_` effects.

## Ideas


- A custom window with a grid of schools, if the tab still looks plain.

- New bureaus and bonuses, including turned-down ones: `docs/bureau-ideas.md`.

## Decisions to keep

- Players see "Bureau", never "School" (Oli, 2026-12-24): Amt, Biuro, Oficina, Bureau (French).
  Keys, flags, effects and code comments keep `school`, so old saves work. Studying and Unlearn keep their names.
- Players see levels as 1 to 5, never Roman numerals (Oli, 2026-12-24). Flags, effects and text keys
  keep their `_I` to `_V` names, so old saves work.
- Merging schools is fine only if the bonuses belong together and the result isn't too strong for one
  decision (Oli, 2026-12-25). Oli likes fine control over which bonuses to take, so when in doubt keep
  them separate. Propose each merge first; Oli picks.
- No extra buffs or awards, no AI access, no school limit, no specialisations.
- One price for every school, no higher tier. Easy, Normal and Realistic share one button per
  school.
- Study penalty (Oli, 2026-12-19): while level N is studied, that level's bonuses apply at half
  strength the other way round (`inl_study_penalty`). Slots are never taken away. Author's picks
  adds up the penalties of the schools it still has to take (`inl_bundle_study_start`). Regenerate `inl_study_penalty_effects.txt` if bonuses change.
- Every school has 5 levels.
- Percentage bonuses reach 50% at level V in 10% steps (Economist stays at -30%; Staff Planning org, Factory max efficiency, Logistics supply use,
  Air Combat and Naval Gunnery stop at 25%; Blitzkrieg and Defensive Warfare at 20%). Flat amounts, and
  non-core manpower (adds to the base rate, +10% at V), are set by hand.
- Similar bonuses within a school share one level V value.
- A new school needs the alphabetical `priority` ranks redone, inside its department's band of
  100 (see the comment at the top of `inl_department_decisions.txt`).
