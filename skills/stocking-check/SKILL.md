---
name: stocking-check
description: Checks whether a fish, shrimp, snail or plant fits the user's tank before they buy it, comparing tank size, temperature, water, temperament, group size and current animals, then gives a clear yes, maybe or no with reasons and safer alternatives. Use when the user asks can I add, should I buy, will this fit, how many can I keep, is this compatible, or shares a shop photo or list.
---

# Stocking check

Answer "can I add this?" before money is spent. A clear no now is cheaper than a loss later.

## Steps

1. **Load context** through the `tank-keeper` skill: volume, dimensions, current livestock with counts, plants, latest temperature and readings, the profile's location and climate, and goals such as low effort or shrimp breeding.
2. **Research the candidate** through the `care-advice` skill and its local-first search passes, with at least two sources (local shops also tell you whether it is actually sold nearby and at what price): adult size, temperature range, pH and hardness range, minimum group size, temperament (peaceful, fin nipper, predator of shrimp or snails), swimming level, and whether it is banned or invasive in the keeper's country.
3. **Run these checks** and mark each one pass, caution or fail:
   - **Room to swim**: adult length compared with tank length. Active schooling fish need a tank several times their adult length.
   - **Temperature overlap**: the candidate's range against the tank's real readings and the local climate, and against every animal already in the tank. Use the hottest time of year for the keeper's location.
   - **Water**: pH and hardness against the latest readings. If there are no readings, say so.
   - **Group size**: can the tank hold the minimum group the species needs? A schooling fish kept alone or in a pair fails.
   - **Who eats whom**: fish that eat shrimplets or adult shrimp, snail eaters, fin nippers with long-finned fish, and plant eaters in a planted tank.
   - **Bioload**: total adult animal size against the volume and filtration. Treat a rule such as one centimetre of adult fish per litre only as a rough ceiling for small, slim fish, and say it is a heuristic.
   - **Tank stage**: is the tank cycled, and did the last addition pass its first-week milestone? If not, the answer is "not yet", even if everything else passes.
   - **Keeper fit**: effort, budget, being away often, top-ups only.
4. **Verdict** in one line: **Yes**, **Maybe** (name the condition), or **No**.
5. **Give the check table**, then for a Maybe or a No, two or three alternatives that pass the same checks and are sold in the keeper's country.
6. **If the answer is yes**, give the number to buy, what to look for in the shop (active, clear eyes, full belly, no spots), and the acclimation method. Offer to log it as a `planned` item through `tank-keeper`, so milestones start on the day it arrives.

## Rules

- Never pass a species on memory alone. Cite the sources you used.
- Count every animal already in the tank, including snails and shrimp.
- Say plainly when the honest answer is a bigger tank or swapping out the current group, rather than squeezing in more.
