---
name: away-mode
description: Prepares the user's aquarium for a trip and brings it back safely afterwards, with a checklist sized to how long they will be away, feeding, top-up, light and heat plans, a note for a helper, and a return check. Use when the user says they are travelling, going away, on holiday, on a business trip, or asks who should feed the fish while they are gone, or when they come back.
---

# Away mode

Many keepers want a tank that survives their trips. A healthy, lightly stocked tank is safer left alone than overfed by a helper.

## Before the trip

1. **Load context** through the `tank-keeper` skill, and ask for the leave and return dates if the user hasn't given them.
   - **Calendar (optional, opt-in).** If the keeper has a calendar connected to Claude and the profile's `calendar` preference is not "no", you may read their calendar to find the trip dates, but ask first the first time and save the answer as the profile's `calendar` preference ("yes" or "no") through `tank-keeper`. Read only event dates, titles and places needed to spot travel. Never copy event details into the tank files beyond the leave and return dates.
2. **Check that the tank is ready.** Look for any milestone that is overdue or failed, any recent loss, any animal added in the last two weeks, and the last readings. If the tank is still cycling or something is sick, say so first. Those are the real risks.
3. **Build the plan by length of trip:**
   - Up to about 4 days: most healthy adult fish need no food. Feed normally the day before, not extra. Shrimp and snails graze.
   - About 5 to 10 days: a helper feeds small pre-portioned amounts every 2 to 3 days, or use an automatic feeder tested at home first. Avoid slow-release food blocks unless researched for this tank, since they can foul small tanks.
   - Longer: a helper visits twice a week to top up and check, or arrange a sitter.
4. **Water level**: top up fully the day before you go. Work out evaporation from the journal if top-ups are logged, and say how many days of margin the tank has before the filter or heater runs dry.
5. **Light**: use a timer with a shorter photoperiod (the hours the light is on) so algae doesn't take over. If there is no timer, recommend the cheapest local plug timer.
6. **Heat and cold**: compare the local weather forecast for those dates with the comfort range of the animals in the tank. For hot places, think about shade, a small fan, or lowering the light hours. If the keeper has a sensor, mention alerts.
7. **Helper note**: write a short note in the keeper's language: exact food portions (pre-portioned), what normal looks like, what to do if a fish dies (remove it, and don't add anything), and when to message the keeper. Tell helpers not to clean or rearrange anything.
8. **Reminders**: if the keeper uses a connected calendar and agrees, offer to add two short reminders: a "prepare the tank" reminder the day before leaving and a "check the tank" reminder on the return date. Show the reminders before adding them.
9. **Log it**: add a `plan` line to the journal with the dates, and a milestone "Back home check" due on the return date, through `tank-keeper`.

## After the trip

1. Count the animals, look for spots, clamped fins and dead animals, and check the water level and the filter flow.
2. Top up, remove any dead animal or rotting plant, and feed lightly for the first day.
3. Take a reading if the keeper has test kits.
4. Mark the "Back home check" milestone done, and log anything that happened in the journal. If an animal looks unwell, hand over to the `health-check` skill.
