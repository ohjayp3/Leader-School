# Schools for Leaders Remastered: update plan

Game: Hearts of Iron IV

## Update 1 (the only change for now)

At the moment the mod's decisions give the **country leader** traits. Those traits are lost whenever the leader changes: elections, coups, civil wars and so on.

Change it so the decisions build up **one national spirit** that belongs to the country:

- **Name:** Institute of National Leadership
- **How it works:** use a **dynamic modifier** (`common/dynamic_modifiers/`) added to every country. Each bonus reads a country variable that starts at 0. It shows in the national spirits bar and the tooltip shows the current totals.
- **Decisions:** keep every option, cost, duration, `visible`/`available` requirement, AI weight, category and the overall structure **exactly the same**. The only change is the reward. Instead of `add_country_leader_trait`, each decision adds the same bonuses its trait gives now to the spirit's variables.
- **"Already taken" checks:** replace any `has_trait` checks on the leader with country flags (`set_country_flag` / `has_country_flag`).
- **Leader-only bonuses:** if a trait uses a modifier that doesn't work at country level, **flag it to the user** with the closest country-level equivalent. Don't change it silently.
- **Localisation:** give the spirit a name and description, and update the decision tooltips.
- **Cleanup:** remove the now-unused leader trait definitions once nothing references them.

## Later (to discuss before doing)

- Check the whole mod against the latest HOI4 patch and update `supported_version` in `descriptor.mod`.
- Known community report: `common/on_actions/leaders_school_on_actions.txt` timing (days = 10 vs 1/0).
- Overhaul-mod compatibility.
- Custom icon for the spirit.

## Testing (user, in game)

1. Start a new game and take a couple of the decisions.
2. Check that Institute of National Leadership appears and its values increase.
3. Change the leader, for example with the console, and confirm the spirit stays.
4. If anything breaks, check `Documents\Paradox Interactive\Hearts of Iron IV\logs\error.log`.
