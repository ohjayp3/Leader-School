**Institute of National Leadership** v4.14 for Hearts of Iron IV 1.20.

## What's new in v4.14

- **The game rule has its own section.** *Institute difficulty* now sits under its own
  *Institute of National Leadership* heading on the game rules screen, instead of at the end of
  the country rules.
- The five difficulties and the default (Cheats) are the same, and saves carry on.

## From v4.13

- **Author's picks takes three more bureaus**, all to level 5: *Industrial Expansion*, *Nuclear
  Research* and *Agency Expansion*. That makes 17 bureaus.
- The caps are the same: at most 2,000 political power and 730 days, free and instant in the
  Cheats modes.
- While you study Author's picks, Nuclear Research and Agency Expansion add their usual study
  penalties. Industrial Expansion has none.
- If you had already finished Author's picks in a running save, the button comes back for the
  three new bureaus within a day of loading.

## From v4.12

A new name, no change in play. Prices, timers and bonuses are the same, and saves carry on.

- **Schools are now bureaus.** *School of Industry* is *Bureau of Industry*, *Show schools* is
  *Show bureaus*, and so on in every button, tooltip, message and difficulty text.
- It's *Bureau* in French, *Amt* in German, *Biuro* in Polish and *Oficina* in Spanish. Russian
  still shows English.
- You still study at a bureau and can still unlearn it, so those buttons work as before.

## From v4.11

- **New school: Industrial Expansion** (Industry section). Each level gives 10 civilian factories,
  10 military factories and 10 dockyards, up to 50 of each at level 5, spread at random over the
  core states you own and control. Each one brings its own building slot, so your free slots stay
  free.
- The game allows 25 building slots per state, so a very small country gets as many as fit.
  Dockyards need a coast. Press **Refresh school bonuses** later to get the rest once you have
  more room.
- Unlearning the school removes those factories and their slots again, except in states you have
  lost.
- It has no study penalty: factories are never taken away while you study.

## From v4.10

Clearer tooltips and menus. Prices, timers and school bonuses are unchanged.

- **Your current bonus next to the next one.** Each school now shows lines like *Construction
  Speed: +20% -> +30%* instead of only the next level. In Cheats max it compares with level 5.
- **Levels are numbers again.** Schools show (3/5) instead of (III/V), and every other text uses
  level 1 to 5 too, in all six languages.
- **What each bonus does, in plain words.** Every school has a short *What it does* list, in
  English, French, German, Polish and Spanish (Russian still shows English).
- **Progress for each section.** The Show and Hide buttons count the levels you have taken, for
  example *Show schools: Industry (12/60)*. Hover for every school in the section and its level.
- **Economy, Army, Air and Navy picks.** Four smaller versions of Author's picks. Each takes six
  schools to level 5 in one go, with the same 2,000 political power and 730 day caps, and free
  and instant in the Cheats modes.

## From v4.9

- **School of Resource Extraction V now also gives +1 oil and +1 rubber**, a small flat bonus
  like the synthetic refinery techs. Levels I to IV are unchanged.

## From v4.8

A bug fix, no change in play.

- **Cheats max graduation messages name the right school.** With messages turned on, taking a
  school straight to level V in Cheats max showed the generic text or the name of an older
  school. It now names the school that just finished.

## From v4.7

Text only, no change in play.

- The tab's intro no longer says "Send your leader to school". It now says you study schools to
  build up the Institute, and explains the level shown after each school, for example (III/V).
- Other texts that talked about "your leader" studying now just talk about studying, in all six
  languages.
- The README now matches the mod, with a full list of schools by section. The credit line to
  the original mod is gone: only the idea of studying schools carries over.

## From v4.6

Changes to make the tab easier for new players, and a new study penalty. Prices, timers and school bonuses are unchanged.

- **Schools sit under their own section.** Opening a section lists its schools right under its
  button, which turns into a red **Hide schools: <section>** button in the same place.
- **Plain reasons on greyed-out buttons:** "Your leader is not studying another school (one at a
  time)", "This school is below level V" and, for Author's picks, "At least one of these schools
  is below its level in the list", instead of flag and variable names.
- **My usual schools is now Author's picks**, and its description lists the 14 schools one per line.
- **Graduation messages:** the button says what it does, for example *Graduation messages: OFF
  (click to turn on)*, and the message names the school that just finished.
- **Levels in Roman numerals everywhere:** button names show (III/V) instead of 3/5, and the
  next-level text says its numbers are totals at that level.
- **Unlearn everything asks first.** A pop-up asks you to confirm. Saying no changes nothing and
  gives the political power back.
- **New study penalty (Easy, Normal and Realistic).** While your leader studies a school, half of
  the level being studied works the other way round until the course ends. For example, studying
  Science III gives -15% research speed, and studying Consumer Economy raises consumer goods.
  The penalty grows with the level. Research and operative slots are never taken away.
  The old flat penalties (mostly -20% political power gain) are gone. Author's picks adds up the
  penalties of every school it still has to take.
- **Difficulty rule text** now says that you study one school at a time and explains the penalty.

## From v4.5

A code clean-up, about 13,700 fewer lines of script. Prices, timers and bonuses are unchanged,
apart from the study penalties below.

- **One button per school for Easy, Normal and Realistic.** It reads its price and timer from
  your difficulty: 75, 150 or 225 political power and 35, 70 or 140 days, as before.
- **Same study penalty on every difficulty.** Thirteen older schools used to have a milder
  penalty while studying on Easy and a harsher one on Realistic. They now all use the Normal
  penalty, like every other school: Supply, Amphibious Landing, Aircraft Design, Flight Safety,
  Aviation Fuel, Strategic Bombing, Carrier Operations, Fleet Command, Naval Engineering, Fleet
  Discipline, Ship Speed and Repair, Convoy Management and Mine Warfare.
- **One Unlearn button per school.** It costs 50 political power (Unlearn everything 100), or
  nothing in the Cheats modes, as before.
- **Saved games:** if you were studying a school on Easy or Realistic when you saved, that study
  is cancelled when you load (its old button no longer exists) and you can start a new one.
  Studies on Normal, and My usual schools, carry on as normal.
- **Less work every day:** the My usual schools cost is no longer worked out again every day,
  only when a school level changes and when a game is loaded.
- **Cheats max** school buttons go straight to level V (same result, simpler script).

## From v4.4

- **Hide buttons for each section:** the single *Hide schools* button at the top of the tab is
  gone. When you open a section with *Show schools*, a red **Hide schools: <section>** button
  appears at the bottom of that section's list. It is free and closes only that section, the
  moment you press it.

## From v4.3

A balance pass over every school. In a saved game, press **Refresh school bonuses** once to get
the new values.

- **Most percentage bonuses now reach 50% at level V,** in even steps of 10% per level. Schools
  that went higher come down (for example Mine Warfare and Spoils of War from +100%, Population
  from +160%), and schools that stopped lower go up (for example Logistics Discipline fuel use,
  Visionary, Naval Scouting). Economist stays at -30% consumer goods.
- **Some bonuses stop lower, because 50% would be too strong:**
  - 25%: Staff Planning organisation, Factory Management max efficiency, Logistics Discipline
    supply use, and all of Air Combat and Naval Gunnery.
  - 20%: all of Blitzkrieg (attack, breakthrough, speed) and Defensive Warfare (defence, dig-in
    speed, max dig-in).
- **Flat amounts at level V:** Diplomacy tension limits -25 (was -50), Army Training +1 army, air
  and navy experience a day each (was +1.75, +0.75 and +0.5), Mobilization +5% recruitable
  population (was +7.5%). Other flat amounts, such as Agent Recruitment's +5 operative slots,
  are unchanged.
- **School of Population** also gives non-core manpower (+2% per level, +10% at V), so you get
  more recruits from states you conquer.
- **National Resilience fix:** the school no longer gives "max surrender limit offset". That
  modifier caps how many victory points you need to lose before you capitulate, so it made you
  surrender sooner. The school now gives only surrender limit (+50% at V). The same modifier is
  also gone from the study-time penalty.

## From v4.2

- **School of Science gives research slots:** +1 research slot at level III and IV, +2 at
  level V, on top of the research speed bonus. Unlearning Science or Unlearn everything takes
  the slots away again. In a saved game that already has Science III or higher, press
  **Refresh school bonuses** to get the slots.

## From v4.1

- **Cheats and Cheats max level:** a school now gives its level the moment you press it. It no
  longer starts a short timer and waits for the next day, so it no longer shows as active with
  a wait. Easy, Normal and Realistic are unchanged.

## From v4.0

One new school (66 in total) and two improved ones. At level V:

| School | Section | Added |
|---|---|---|
| **Naval Scouting** (new) | Naval | +25% naval detection, spotting speed and naval range, +20% screening efficiency |
| Army Training | Army Command | -25% division training time |
| Diplomacy | Government | -50% world tension limit to join a faction, guarantee or send lend-lease |

In a saved game, press **Refresh school bonuses** to get the new Army Training and Diplomacy
bonuses.

## From v3.9

- **Cheats is now the default difficulty:** schools are free and instant, one level at a time.
  For a normal game, set **Institute difficulty** to Easy, Normal or Realistic on the game
  rules screen before you start.
- Saved games keep their difficulty.

## From v3.8

The way you set up the mod has changed.

- **No more pop-ups at the start.** The host picks **Institute difficulty** on the game rules
  screen before starting. Normal was the default in v3.8.
- Graduation messages are now off by default. A button at the bottom of the tab turns them on
  or off, separately for each player.
- Saved games keep the choices made with the old pop-ups.
- Convoy retreat speed now comes only from **Convoy Management**, not also from Fleet
  Discipline. In a saved game, press **Refresh school bonuses**.
- If the decision tab is missing, or your difficulty was not applied, please report it.

## From v3.7

Balance changes. In a saved game, press **Refresh school bonuses**.

Values at level V:

| School | Before | Now |
|---|---|---|
| Political Science | +1 political power a day, +75% | +0.75 a day, +50% |
| Mobilization | +10% recruitable population, +2,500 weekly manpower | +7.5%, +1,750 |
| National Resilience | +100% surrender limit | +60% |
| Army Training | -100% experience loss, +2.5 army experience a day | -75%, +1.75 (air and navy lower too) |
| Morale | +75% | +50% |
| Amphibious Landing | mostly 75%, +30 invasion capacity | mostly 50%, +20 |
| Mine Warfare | +50% mine laying and sweeping | +100% |
| Equipment Design | -40% upgrade experience cost | also +25% army, navy and air experience gain |
| Secrecy | -25 enemy intel on you | also +25% to your own four kinds of intel |

Lower levels are scaled to match.

## From v3.6

**Five new schools** (65 in total), 5 levels each. At level V:

| School | Section | Bonus |
|---|---|---|
| Officer Training | Army Command | New army commanders: +2 level, +1 attack, defence, planning and logistics |
| Logistics Discipline | Army Command | -15% supply use, -20% army fuel use |
| Licensing | Industry | +50% licensed production speed, -50% licence cost |
| Fighter Aces | Air | +50% ace chance, +30% ace effectiveness |
| Fortification | Army Combat | +50% land and coastal fort construction speed |

They are not part of **My usual schools**.

**In the Unlearn section**

- **Unlearn everything:** 100 political power, free in the Cheats modes.
- **Refresh school bonuses:** free. Re-applies your current levels, so a saved game picks up
  changed bonuses.

The national spirit has its own icon.

## From v3.5

- **My usual schools** now charges the full price of the levels you are missing, up to 2,000
  political power (was capped at 750). 2,000 is the most the game lets you save.
- Its time limit is still 730 days, and it is still free in the Cheats modes.

## From v3.4

Text only; no bonuses or prices change.

- Every school's description now opens with a line of wartime flavour text, above the numbers.
- New text for unlearning, the tab header, the national spirit and the graduation message.
- In all six languages (Russian in English). The translations have not been checked by a
  native speaker, so corrections are welcome.

## From v3.3

This release changes how the decision tab looks.

- Every school has its own base game icon (some are shared), as do the section buttons.
- School and unlearn buttons show your level, from (0/5) to (5/5).
- The tab has a header picture and a short description naming the open section.
- Section buttons are coloured so they stand apart from schools.
- If a name shows as `[inl_rank_...]` or is cut off, please report it.

## From v3.2

Schools with several similar bonuses now give the same value for each at level V, rising in
equal steps. Some went up and some went down.

| School | Level V |
|--------|---------|
| Aircraft Design, Aviation Fuel | 60% |
| Flight Safety, Strategic Bombing, Recycling | 70% |
| Amphibious Landing (speed, defence, preparation, penalty), Defensive Warfare, Morale | 75% |
| Blitzkrieg | 35% |
| Command and Staff, Fleet Command, Mine Warfare | 50% |
| Carrier Operations, Convoy Management, Fleet Discipline, Ship Speed and Repair | 60% |
| Naval Engineering (critical hits, attrition) | 60% |

- **Naval accidents** are now only on Naval Engineering, at -100% at level V. Fleet Discipline
  keeps its three retreat speed bonuses.
- If you learned one of these schools before v3.2, unlearn it and study it again.

## From v3.1

Every school now costs the same per level, and costs more political power and time:

| Mode | Political power | Days |
|------|-----------------|------|
| Easy | 75 | 35 |
| Normal | 150 | 70 |
| Realistic | 225 | 140 |
| Cheats and Cheats max | free | instant |

- **My usual schools** uses the same numbers and is now capped at 750 political power and
  730 days (was 500 and 365).
- Unlearning a school is still 50 political power.

## From v3.0

Please report anything that looks wrong. Everything below is new since v2.9.

**Nine new schools** (60 in total), 5 levels each:

- Industry: Factory Management, Energy
- Research: Military Doctrine, Nuclear Research
- Government: Diplomacy
- Army Command: Staff Planning
- Air: Air Combat
- Naval: Naval Gunnery, Submarine Warfare

**Reorganised**

- Eight sections: Air, Army Combat, Army Command, Government, Industry, Intelligence, Naval
  and Research.
- Every school is now "School of ...", named after what it boosts.
- Sections, schools and Unlearn schools are in alphabetical order (by the English names).

**Updated for newer game mechanics** (values at level V)

- Amphibious Landing: +5 naval invasion plans, +10 divisions per invasion, +50% invasion
  planning speed.
- Fuel Production: +50% fuel per oil, +50% fuel from refineries.
- Special Projects: +25% scientist research bonus, breakthrough bonus and experience gain.
- If you learned one of these three before v3.0, unlearn it and study it again.

Older entries below use the old school names.

## From v2.9

- **Reliability** and **Secureness** now have 5 levels instead of 3, so every school has 5.
  The weekly bonus grows 0.2%, 0.4%, 0.6%, 0.8%, 1% (was 0.1%, 0.5%, 1%). The maximum is
  the same. Cost and time per level are unchanged, so reaching it takes two more studies.
- A save that had the old level III is moved to level V after one day, so it keeps 1%.
  Levels I and II keep their old values until the next study.

## From v2.8.3

- **Go To Pioneers School** in Cheats mode now goes up one level per click. It used to jump
  straight to level V. Cheats max still does.
- The Scrapping, Fleets Diligence and Promptitude schools can now be used in the Cheats
  modes while another school is being studied, like the other schools.

## From v2.8.2

- **School Of Economy** is stronger: the consumer goods factor now grows -6%, -12%, -18%,
  -24%, -30% (was -4% to -20%). A save that already has a level keeps the old value until
  the next level. At level V, unlearn the school and take it again.
- **My usual schools** in the Cheats modes is now a separate instant button. A button left
  stuck on screen is cleared the next day, and the timer is never 0 days.

## From v2.8.1

- **My usual schools** now applies every school at once in the Cheats and Cheats max modes.
  It no longer waits for a timer.
- Nothing else changed from v2.8.

## From v2.8

- New **My usual schools** button in the decision tab (in no department). One click takes
  14 schools to set levels: Compactness, Economist, Engineer, Hoarding Resources,
  Industrialist, Oil Magnate, Railwayman, Scientist, Visionary and Amphibious to V;
  Persuasiveness and Recruiter to II; Secureness and Reliability to I.
- Schools already at or above their level are skipped and cost nothing. Industrialist and
  Visionary are skipped without their DLC.
- Cost and time add up the per-level values of the missing levels, capped at 500 political
  power and 365 days in Easy, Normal and Realistic. Free and instant in the Cheats modes.
- Includes everything from v2.7 below (v2.7 was never released separately).

## From v2.7

- **School Of Economy** now has 5 levels instead of 2. The consumer goods
  bonus grows in even steps: -4%, -8%, -12%, -16%, -20% (was -5% and -10%).
- Three schools moved to a department that fits them better: **Endurance** (Country to
  Warfare), **Anti-Separatism** (Army to Warfare) and **Railways** (Army to Country).
- The school is called Economist everywhere in the files (it was `ecologist`).
  Saves from v2.6 or earlier are not supported. Their old Economy bonus can stay
  active without a level, can't be unlearned, and a school being studied can get
  stuck. Start a new game.

## From v2.6

- The spirit's description now lists every school you've graduated and its level.
- Each school's description shows what its next level gives before you start it.
- New **Show: Unlearn schools** button. It lists every school you have a level in;
  unlearning one costs 50 political power, resets it to level 0 and removes its
  bonuses. You can study it again from level I. Unlearning is free in the
  Cheats and Cheats max level modes.

## From v2.5

Three new schools, each with 5 levels:

- **School Of Industrial Partnerships** (Country). Military industrial organizations
  gain funds faster (+10% to +50%), need less to grow in size (-5% to -25%) and give
  a bigger research bonus (+5% to +25%). Needs *Arms Against Tyranny*.
- **School Of Grand Projects** (Country). Special projects finish faster (+5% to +25%)
  and their facilities use less supply (-10% to -50%). Needs *Götterdämmerung*.
- **School Of Railways** (Country, was Army before v2.7). Railways and supply hubs are built faster
  (+10% to +50% each).

A school whose DLC you don't own is hidden. Also fixed the Scrapping IV tooltip,
which showed a code name instead of the level name.

## From v2.4 and v2.3

- All schools live in **one** decision tab, "Institute of National Leadership".
- Six free *Show schools* buttons pick a department; **Hide schools** closes it.
- A school you're studying stays listed even if you switch or hide departments.

Saves made with earlier versions or with the original mod are not compatible.
Start a new game.

## What's in the mod

- Schools no longer give your leader traits. Every school adds its bonuses to one
  national spirit, the Institute of National Leadership.
- Only player countries can take the schools and get the spirit.
- Every school has 5 levels, except Reliability and Secureness (3).
- Bonuses grow in even steps from level to level.

## Install

1. Download `Institute-of-National-Leadership.zip` below.
2. Unzip it into `Documents\Paradox Interactive\Hearts of Iron IV\mod`.
   If you had an earlier version, replace the old `institute_of_national_leadership` folder completely.
3. In the HOI4 launcher, add **Institute of National Leadership** to your playset.
4. Start a new game.
