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

```json
{
  "id": "neon",
  "name": "Neon tetra",
  "name_vi": "cá neon",
  "species": "Paracheirodon innesi",
  "count": 3,
  "added": "2026-12-08",
  "status": "active",
  "source": "local shop",
  "position": "midwater",
  "notes": ["Schooling fish, prefers 22-26°C"],
  "milestones": []
}
```

`status` for livestock: `planned` (decided, not added yet), `active`, `lost` (all died), `rehomed`. Plants and equipment use `active`/`removed`.

### Milestone

```json
{"key": "week_one", "label": "Clean first week", "criteria": "No losses, spots or clamped fins",
 "due": "2026-12-15", "status": "pending", "done_on": null}
```

`status`: `pending`, `done`, `failed`, `skipped`. Create them from `milestone-templates`.

### Routine

```json
{"task": "Top up evaporated water", "every_days": 3, "last_done": "2026-12-08"}
```

### Reading

```json
{"date": "2026-12-10", "temp_c": 29.5, "ph": 7.0, "tds_ppm": 180, "nh3": 0, "no2": 0, "no3": 10, "kh": 4, "gh": 6,
 "source": "manual", "note": "afternoon"}
```

Include only the values that were measured. `source` is `manual` or `sensor`.

### Purchase

```json
{"date": "2026-11-29", "item": "Aqua soil 1kg", "price": 75000, "currency": "VND", "shop": "optional"}
```

## Journal: aquarium/<tank-id>/journal (plain text)

Append-only. One event per line: `- YYYY-MM-DD [tag] text`. Tags: setup, livestock, plant, equipment, reading, health, maintenance, milestone, purchase, plan.
