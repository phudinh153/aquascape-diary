# Milestone templates

The day numbers are keeper heuristics, not science. Most losses from transport and acclimation show up in the first one to two weeks, so the early checkpoints are close together. Adjust them per species after research.

To create milestones, add each row's **Day** to the date the item was added, which gives the `due` date. For example, added 2026-12-08 + day 7 = due 2026-12-15. Write one milestone object per row:

Each milestone has these fields: key and label from the row, criteria from the row, due set to the added date plus the day, status set to pending, and done_on left empty (null).

## fish_new_arrival

| Key | Day | Label | Criteria |
|---|---|---|---|
| first_night | 1 | Survived the first night | All fish alive and swimming next morning |
| eating | 3 | Eating normally | Every fish takes food within ~2 minutes |
| week_one | 7 | Clean first week | No losses, no white spots, no clamped fins, no hiding all day |
| two_weeks | 14 | Past the risky window | No losses or disease signs for 14 days |
| settled | 30 | Settled in | Stable colour, normal schooling or territory behaviour for a month |

## shrimp_test_batch

| Key | Day | Label | Criteria |
|---|---|---|---|
| day_one | 1 | Test shrimp alive after 24h | All test shrimp alive, grazing, not darting or swimming frantically |
| first_moult | 7 | Alive and moulting | All alive after a week, and at least one clean moult (a cast-off skin) seen with no stuck moults |
| add_group | 10 | Gate: add the main group | Add the full group only if both checkpoints above passed |

## shrimp_colony

| Key | Day | Label | Criteria |
|---|---|---|---|
| berried | 30 | First berried female | A female carrying eggs under her tail |
| shrimplets | 60 | Shrimplets seen | Baby shrimp visible on moss or glass |

## snail_new

| Key | Day | Label | Criteria |
|---|---|---|---|
| active | 3 | Active and grazing | Moving and attached to surfaces, not lying open on the substrate |
| settled | 30 | Settled in | Alive and active after a month |

## plant_new

| Key | Day | Label | Criteria |
|---|---|---|---|
| no_melt | 14 | No melt | No leaves dissolving. Some melt is normal for plants grown out of water at the farm |
| new_growth | 30 | New growth | New leaves, runners or roots visible |

## tank_cycle (tank-wide, counted from setup_date)

| Key | Day | Label | Criteria |
|---|---|---|---|
| cycled | 28 | Tank cycled | Ammonia 0 and nitrite (NO2) 0 on 3 tests in a row, or a shrimp test batch passes |

## tank_stability (tank-wide)

| Key | Day | Label | Criteria |
|---|---|---|---|
| stable_30 | 30 | 30 days, no losses | No livestock deaths for 30 days |
| stable_90 | 90 | 90 days, no losses | No livestock deaths for 90 days |

## health recheck (created by health-check)

`{"key": "recheck-<date>", "label": "Health recheck", "criteria": "<what improvement looks like>", "due": "<date + 2 days>", "status": "pending", "done_on": null}`
