---
name: care-advice
description: Gives aquarium care advice that is researched on the web and cited, checking sources from the user's own country and language first, and fits the user's own tank, local climate, local shops, budget and effort level. Use for any question about fish, shrimp, snails, plants, algae, water, equipment, stocking, compatibility, feeding, or whether to buy or add something.
---

# Researched care advice

The keeper wants advice that is **cheap, low effort, and true**. Never answer a care question from memory alone: facts about species, temperatures, products and prices change and vary by region.

## Steps

1. **Load context.** Read `aquarium/profile.json` and the tank's `tank.json` (see the `tank-keeper` skill). Note the volume, current livestock and plants, latest temperature, goals and preferences such as being away often or doing top-ups only.
2. **Restate the real question** in one line, to yourself. "Can I add X?" really means "is X compatible with this tank's volume, temperature and current animals?"
3. **Research.** Follow `${CLAUDE_PLUGIN_ROOT}/skills/care-advice/references/sources.md`:
   - **Localise first.** Take the country and city from `profile.country` and `profile.location`. Load local context in this order: `aquarium/locale.md` (the keeper's own cached notes), then the bundled file `${CLAUDE_PLUGIN_ROOT}/skills/care-advice/references/locales/<country-code>.md` (for example `vn.md`). If neither exists, build one first with `${CLAUDE_PLUGIN_ROOT}/skills/care-advice/references/locales/README.md` and save it as `aquarium/locale.md`.
   - Search in the country's main language first, using the local names for species, products and problems, then search in English.
   - Check every important fact, such as a temperature range, adult size, pH or toxicity, against at least two independent sources. Prefer species databases and experienced hobbyist write-ups over shop blogs that are selling the product.
   - If sources disagree, say so and give the range.
4. **Fit it to the tank and the place.** Compare what you found with this tank's data and the local climate (season, hemisphere, typical room temperature), and flag conflicts (for example "neon prefers 22-26°C; your last reading was 29.5°C").
5. **Prefer the cheapest fix that works**, in this order: change a habit, use something they already own, a cheap local item, then buying gear. Suggest products that are sold in their country. If price matters, search current local prices in `profile.currency` and give where the price came from, or say it's an estimate. Respect local rules, for example species that are banned or invasive there.
6. **Answer** in the profile language:
   - The answer first, in one or two sentences.
   - Why, briefly, tied to their tank.
   - What to do: numbered steps, with low effort first.
   - What to watch for, and when to worry.
   - **Sources**: a list of the links you actually used, local-language ones first.
7. **Log it.** If the user decides something, update `plans`, `routine` or milestones through the `tank-keeper` skill and say so in one line.

## Rules

- Don't invent sources or numbers. If you couldn't verify something, say "unverified".
- Name a medication or chemical only after checking it is safe for every animal in the tank. Shrimp and snails are sensitive to copper and many fish medications.
- Keep a calm, tutor-like tone. Explain the "why" so the keeper learns.
