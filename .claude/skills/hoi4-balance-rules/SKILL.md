---
name: hoi4-balance-rules
description: Oli's standing balance rules for the Institute's schools (caps, steps, exceptions, signs, rejected bonus ideas). Use before adding a school, changing any school value, or proposing new bonuses.
user-invocable: false
---

# Balance rules for the Institute of National Leadership

Players see a school as a **Bureau** and levels as 1 to 5; script names and this file keep `school`
and `I` to `V`.

These are decisions Oli has made. Follow them unless Oli says otherwise in the current
conversation, and say so when a change would break one. See every current value with
`python3 tools/school_values.py`. Internal school names differ from display names
(`scientist` = School of Science, `fertility` = Population, `endurance` = National
Resilience, `floating_airport` = Carrier Operations, `aggressiveness` = Blitzkrieg,
`defensiveness` = Defensive Warfare); the localisation files have the rest.

## Value rules

- **Percentage bonuses reach 50% at level V, in even 10% steps** (10/20/30/40/50). 50% is the cap.
- **Exceptions at 25% at V** (5% steps): Staff Planning organisation, Factory Manager max
  efficiency, Logistics Discipline supply use, every bonus of Air Combat and of Naval Gunnery.
- **Economist** (consumer goods): -6% steps to -30% at V. Industrialist stays at 50%.
- **Blitzkrieg and Defensive Warfare**: every bonus +20% at V (4% steps), kept equal so
  neither doctrine wins.
- **Trimmed values**: Diplomacy tensions -25% at V; Army Training +1 army, air and navy XP
  per day at V; Recruiter conscription +5% at V; Population non-core manpower +10% at V.
- **Flat values** (slots, capacities, levels, intel) were left as they were; don't scale them
  to the percentage rule. Agent Recruitment's +5 operative slots is kept on purpose.
- **School of Science** gives research slots: +1 in total at III and IV, +2 at V (Oli plays
  majors; 2 extra slots is the most they want).
- Each level is a total, not an addition: level V sets the final value.
- **Resource Extraction V** also gives +1 oil and +1 rubber (`country_resource_oil`/`_rubber`,
  Oli's pick on 2026-12-20; levels I to IV give none). Like research slots, it has no study penalty.
- **Industrial Expansion** (`factory_builder`): 10 civilian factories, 10 military factories and
  10 dockyards per level in random core states, each with its own building slot (Oli's pick on
  2026-12-24, as its own school). No study penalty. Don't replace base game files to do more.

## Signs to watch

Some modifiers are good when negative (costs, attrition, consumer goods, tension) and some
read the opposite of how they sound. Check the wiki or game documentation for direction.
- `max_surrender_limit_offset` caps the surrender limit (bad); it was removed from National
  Resilience in v4.3. Use `surrender_limit`.
- `carrier_capacity_penalty_reduction` is negative in Carrier Operations (-50% at V); which
  direction is good is still being checked in game (issue #21). Don't change it until then.

## Study penalty (Easy, Normal, Realistic)

While level N of a school is studied, that level's bonuses apply at half strength the other
way round (dynamic modifier `inl_study_penalty`). Research slots are never taken away. A new
school needs its penalty added in `inl_study_penalty_effects.txt`. After changing any value, run
`python3 tools/build_menus.py`.

## Ideas Oli has turned down

Don't propose these again: extra building slots, one-off research boosts,
one-off command power or political power, cheaper generals, party popularity to stability,
research sharing, advisor slots, and merging schools together (schools stay separate).
Also turned down (2026-12-24), as new schools: Armoured Warfare, Artillery, Infantry, Air Defence,
World Trade, Encirclement and survival, Destroyers and anti-submarine, War Economy.
Ideas Oli hasn't ruled on are in `PLAN.md`.
