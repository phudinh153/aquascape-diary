---
name: tank-status
description: Shows a short dashboard for the user's aquarium, covering checks that are due or overdue, routine tasks, milestones passed and the latest readings. Use when the user asks how the tank is doing, what to do today or this week, or for a check-in. Also use when they come back after being away.
---

# Tank status

1. Find the data folder and tank as described in the `tank-keeper` skill (`./aquarium/`, then `~/aquarium/`). If no tank is named, use `profile.default_tank`.
2. Run:
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/tankctl.py" status aquarium/<tank-id>/tank.json`
   Add `--json` if you need to reason over the data.
3. Read the last ~10 lines of `journal.md` for context.
4. Reply in the profile language, in this order and kept short:
   - **Today**: up to three concrete actions, most important first. Turn overdue milestones into questions ("Have you seen a moult yet?") so the user can close them.
   - **Watch**: anything risky, such as a reading outside the comfort range of something in the tank, a long gap since the last top-up, or a recent loss.
   - **Progress**: milestones passed (celebrate briefly) and the next one coming up.
5. When the user answers a question, update the files using the `tank-keeper` skill.

Keep it under ~150 words unless the user asks for detail. Don't give advice that hasn't been researched. If a risk needs explaining, hand over to the `care-advice` skill.
