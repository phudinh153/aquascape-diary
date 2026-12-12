# Aquascape Diary data schema (v1)

All files are UTF-8 JSON or Markdown. Dates are `YYYY-MM-DD`. Unknown values are `null`; omit fields you don't need.

## Profile file: aquarium/profile (JSON)

| Field | Type | Notes |
|---|---|---|
| schema_version | int | `1` |
| language | string | Reply language code (`en`, `vi`, `th`...) or `en+<code>` for English with translations after uncommon words |
| country | string | ISO 3166 code such as `VN`. Picks the locale file and the search language |
| location | string | City (and region). Drives climate and shop advice |
| climate_note | string | for example "hot all year, water 28-31°C" |
| currency | string | for example `VND` |
| preferences | object | Free-form: budget, effort, water_changes, research, away_often... |
| calendar | string | Optional: "yes" if the keeper allows reading their connected calendar for trips and busy days, "no" if not. Ask before first use |
| default_tank | string | Tank id used when the user doesn't name one |

## Locale notes: aquarium/locale (plain text, optional)

Local context the plugin researched for the keeper's country and city: climate by season, tap water, local names, shops, communities and rules. Same layout as `skills/care-advice/references/locales/template`.

## Tank file: aquarium/<tank-id>/tank (JSON)

| Field | Type | Notes |
|---|---|---|
| schema_version | int | `1` |
| id, name | string | `id` is kebab-case and matches the folder name |
| setup_date | date | Day the tank was filled |
| volume_l | number | Net water volume if known |
| dimensions_cm | [L, W, H] | |
| goals | string[] | for example "low maintenance", "shrimp breeding" |
| equipment | Item[] | type: filter, light, heater, fan, co2, sensor, timer, other. Extra fields allowed (watts, schedule) |
| substrate, hardscape | string[] | |
| plants | Item[] | |
| livestock | Item[] | |
| milestones | Milestone[] | Tank-wide milestones (cycle, stability) |
| routine | Routine[] | Recurring tasks |
| parameters | Reading[] | Water readings, oldest first |
| purchases | Purchase[] | |
| plans | string[] | Current intentions and decisions |

### Item (plant, livestock, equipment)

| Field | Type | Notes |
|---|---|---|
| id | string | Unique within the tank, kebab-case, for example neon |
| name, name_vi | string | Common name, and a local-language name if useful |
| species | string | Scientific name, for example Paracheirodon innesi |
| count | int | Whole number |
| added | date | Day it went into the tank |
| status | string | See below |
| source, position | string | Where it came from, where it sits in the tank |
| notes | string[] | Short facts and observations |
| milestones | Milestone[] | Per-item milestones |

`status` for livestock: `planned` (decided, not added yet), `active`, `lost` (all died), `rehomed`. Plants and equipment use `active`/`removed`.

### Milestone

| Field | Type | Notes |
|---|---|---|
| key | string | For example week_one |
| label, criteria | string | Short name, and what counts as passing |
| due | date | Added date plus the template's day |
| status | string | See below |
| done_on | date or null | Day it was passed |

`status`: `pending`, `done`, `failed`, `skipped`. Create them from `milestone-templates`.

### Routine

| Field | Type | Notes |
|---|---|---|
| task | string | For example "Top up evaporated water" |
| every_days | int | How often |
| last_done | date or null | Last time it was done |

### Reading

| Field | Type | Notes |
|---|---|---|
| date | date | |
| temp_c, ph, tds_ppm | number | Temperature in °C, pH, TDS in ppm |
| nh3, no2, no3 | number | Ammonia, nitrite and nitrate in ppm |
| kh, gh | number | Carbonate and general hardness in dKH and dGH |
| source | string | manual or sensor |
| note | string | For example "afternoon" |

Include only the values that were measured. `source` is `manual` or `sensor`.

### Purchase

| Field | Type | Notes |
|---|---|---|
| date | date | |
| item | string | For example "Aqua soil 1kg" |
| price | number | In the currency below |
| currency | string | For example VND |
| shop | string | Optional |

## Journal: aquarium/<tank-id>/journal (plain text)

Append-only. One event per line: `- YYYY-MM-DD [tag] text`. Tags: setup, livestock, plant, equipment, reading, health, maintenance, milestone, purchase, plan.
