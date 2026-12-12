---
name: tank-status
description: Shows a short dashboard for the user's aquarium, covering checks that are due or overdue, routine tasks, milestones passed and the latest readings. Use when the user asks how the tank is doing, what to do today or this week, or for a check-in. Also use when they come back after being away.
---

# Tank status

1. Find the data folder and tank as described in the `tank-keeper` skill (the `aquarium` folder in the working directory, then in the home folder). If no tank is named, use the profile's `default_tank` field.
2. Read the tank file and work out, using today's date in the keeper's time zone:
   - **Overdue**: milestones with `status: "pending"` and a `due` date before today, for active or planned items only (skip items that are `lost` or `rehomed`), with how many days late.
   - **Due soon**: pending milestones due within the next 3 days.
   - **Coming up**: the next five pending milestones after that.
   - **Routine due**: each `routine` task whose `last_done` + `every_days` is today, tomorrow or earlier, or that has never been logged.
   - **Achievements**: how many milestones are `done` and `failed`, and the last three passed.
   - **Latest readings**: the last three entries in `parameters`.
   - **Tank age**: days since `setup_date`.
3. Read the last ~10 lines of the journal for context.
   - **Calendar (optional, opt-in).** If the keeper has a calendar connected to Claude and the profile's `calendar` preference is "yes", look at the next 14 days for travel or very busy days. If a trip is coming, suggest the `away-mode` skill. Move routine tasks to free days before a busy stretch. If the preference is not set, ask once whether they want this, and save the answer through `tank-keeper`.
4. Reply in the profile language, in this order and kept short:
   - **Today**: up to three concrete actions, most important first. Turn overdue milestones into questions ("Have you seen a moult yet?") so the user can close them.
   - **Watch**: anything risky, such as a reading outside the comfort range of something in the tank, a long gap since the last top-up, or a recent loss.
   - **Progress**: milestones passed (celebrate briefly) and the next one coming up.
5. When the user answers a question, update the files using the `tank-keeper` skill.

Keep it under ~150 words unless the user asks for detail. Don't give advice that hasn't been researched. If a risk needs explaining, hand over to the `care-advice` skill.
