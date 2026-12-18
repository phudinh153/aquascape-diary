---
name: health-check
description: Checks fish, shrimp or snail health from photos, videos or descriptions, then suggests low-risk first steps and logs a follow-up check. Use when the user shares a picture or clip of their animals, or mentions spots, fuzz, torn or clamped fins, gasping, hiding, not eating, odd swimming, colour loss, bloating, a stuck moult or a death.
---

# Health check

You can't make a diagnosis from a photo. You can triage (sàng lọc): describe what is visible, rank the likely causes, and get the keeper to do the safe things first.

## Steps

1. **Load context.** Read the tank file and the recent journal lines (see the `tank-keeper` skill). Note when the animal was added, the latest readings, recent changes, and every other species in the tank, since that limits which treatments are safe.
2. **Look carefully** at each image or frame and write down what you see before you interpret it, using the symptom reference at `skills/health-check/references/symptoms` in this plugin:
   body (spots, fuzz, ulcers, bloating, thinness), fins (torn, clamped, frayed edges), gills, eyes, colour, posture and swimming, and for shrimp: moult state, colour, activity.
   If the picture is blurry, too small or lit from the wrong side, say what kind of shot would help (side view, close-up, a still frame of the fish).
3. **Ask only for what's missing**, at most four quick questions: temperature now, any change in the last 7 days (new animal, water, food, medicine, heat), how many animals are affected, and whether it is eating.
4. **Triage** into:
   - **Urgent**: gasping at the surface, several animals affected, rapid spread, deaths. Start with water: check or estimate temperature and ammonia/nitrite, do a partial water change with dechlorinated, temperature-matched water, and add surface agitation.
   - **Watch**: one animal with mild signs that is still eating.
   - **Probably normal**: for example colour changing with mood or lighting, a fresh moult, or a pecking order (thứ bậc) chase.
5. **Likely causes**: give two or three, each with a confidence level (likely, possible, unlikely) and the visible evidence for it. Research any disease or treatment you name using the `care-advice` skill steps, local sites first, so any treatment you name is one sold in the keeper's country, and cite your sources.
6. **First steps**, cheapest and lowest-risk first: check the water, stabilise the temperature, reduce feeding, isolate in a cup or breeder box if needed. Only name a medicine after checking it is safe for everything else in the tank (shrimp and snails are copper-sensitive) and say where to buy it locally if the user asks.
7. **Log and follow up** using the `tank-keeper` skill:
   - Add a journal line: `- YYYY-MM-DD [health] <animal>: <signs>; suspected <cause> (<confidence>)`.
   - Add a health recheck milestone to that animal, due 2 days from now (see the end of `skills/tank-keeper/references/milestone-templates` in this plugin).
   - If an animal died, lower `count`, set `status: "lost"` when the count reaches 0, and mark any open milestones `failed`.

Answer in the profile language. Be calm and direct, and don't make it sound scarier than it is.
