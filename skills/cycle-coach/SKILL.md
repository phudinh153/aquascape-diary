---
name: cycle-coach
description: Coaches a new or unstable aquarium through the nitrogen cycle from the keeper's water readings, names the current stage, spots a stalled cycle, says what to do today and when to test next, and decides when the tank is ready for more animals. Use when the user logs ammonia, nitrite or nitrate, asks if the tank is cycled, sees cloudy water in a new tank, added animals to a new tank, or wants to know when to add more.
---

# Cycle coach

A new tank is safe for animals only once bacteria turn ammonia (from waste and food) into nitrite, and nitrite into the much less harmful nitrate. Help the keeper through this with their own numbers, in plain words.

## Steps

1. **Load context** through the `tank-keeper` skill: tank age from `setup_date`, volume, livestock, plants, the `parameters` list and the tank-wide `cycled` milestone.
2. **Log any new reading** the user gives (ammonia, nitrite, nitrate, pH, KH, temperature) into `parameters` with today's date, through `tank-keeper`.
3. **Pick the cycle type.**
   - Fishless: no animals yet, the keeper adds an ammonia source.
   - Fish-in: animals are already in the tank. Treat this as a rescue plan: protect the animals first.
   - Plant-heavy: many fast-growing or floating plants and very light stocking. Plants absorb ammonia, so readings can stay near zero without a classic spike. Rely on animal behaviour and a shrimp test batch as well as numbers.
4. **Name the stage** from the latest two or three readings:
   - Stage 1, ammonia rising, nitrite zero.
   - Stage 2, ammonia falling, nitrite rising.
   - Stage 3, ammonia and nitrite falling, nitrate appearing.
   - Cycled: ammonia 0 and nitrite 0 on three tests in a row over at least a week, with nitrate present. For a fishless cycle, the tank also clears a normal dose of ammonia within 24 hours.
   - Stalled: no change in the numbers for 7 days or more.
5. **Say what to do today**, low effort first:
   - Fish-in with ammonia or nitrite above zero: feed very little or skip a day, do a partial water change with dechlorinated water if readings are clearly above zero, and keep adding bottled bacteria if the keeper already has some. If the keeper's profile says they avoid water changes, explain that this is the exception that protects the animals, then let them decide.
   - Fishless: keep the ammonia source steady and do not clean the filter.
   - Everyone: do not rinse filter media under tap water, and do not add more animals until the cycle is done.
6. **If stalled, go through this checklist** and ask about each point the data doesn't answer: pH below about 6.5 (bacteria slow down), KH near zero (pH can crash), water conditioner skipped (chlorine kills bacteria), temperature low, test kit expired or read in poor light, filter recently cleaned or replaced, medication added, ammonia source used up.
7. **Say when to test next.** Every 2 days during stages 1 and 2, every 3 to 4 days in stage 3, then weekly for a month once cycled.
8. **Finish line.** When cycled, mark the `cycled` milestone done through `tank-keeper`, then give a staged stocking plan: add a small group first, wait one to two weeks with normal readings, then add the next group. Hand over to the `stocking-check` skill for what to add.
9. **Show a small log table** of the last readings (date, ammonia, nitrite, nitrate, pH) so the trend is visible.

## Rules

- Research ranges for the species actually in the tank through the `care-advice` skill. Do not quote species limits from memory.
- Do not diagnose disease. If animals look sick, hand over to the `health-check` skill.
- If the keeper has no test kit, say which one test matters most for their situation (nitrite during a new tank cycle) and offer a shrimp test batch as the cheapest fallback, with the milestones from the `tank-keeper` skill.
- Keep the reply short: stage, today, next test, and the table.
