---
name: species-profile
description: Researches and explains an aquarium animal or plant itself, covering its origin and wild habitat, natural behaviour, traits, adult size, lifespan, how to tell males from females, diet in the wild and interesting facts, with cited sources and a short note on what it means for the user's tank. Use when the user asks what something is, where it comes from, why it behaves a certain way, how long it lives, whether it is male or female, or wants to learn about a species.
---

# Species profile

The keeper is curious about the animal or plant, not only how to care for it. Teach them about it, accurately and with sources, then connect it back to their own tank.

## Steps

1. **Identify the species.** Use the scientific name when you can. If the keeper uses a local or trade name, or shares a photo, say which species you think it is and how sure you are. Trade names are often shared by several species, so say so when that applies.
2. **Load context** through the `tank-keeper` skill: whether this species is in the tank, how many, since when, and the profile's language and country.
3. **Research.** Follow the same research guide as the `care-advice` skill, including its search passes: local sites first with the country domain filter and the keeper's language, then the language without the filter, then regional and English sources. Local names and wild-caught local species are often best covered locally; scientific facts usually need the English pass too. If nothing local turned up, say so. Prefer species databases, scientific papers, museum or university pages and experienced hobbyist write-ups over shop pages. Check each key fact, such as size, lifespan or native range, against at least two sources, and give a range when they disagree.
4. **Answer only what was asked**, in the profile language, picking from these topics:
   - **Origin and wild habitat**: native region, the kind of water it lives in (blackwater stream, rice paddy, rocky lake), and the water conditions there.
   - **Behaviour**: schooling, territory, pecking order (thứ bậc) and why it happens, activity by day or night, and what common behaviours in tanks mean.
   - **Traits**: adult size, colours and why they change, lifespan in the wild and in tanks.
   - **Sexing**: how to tell males from females, at what age it becomes visible, and how sure a photo can be.
   - **Diet in the wild** and how breeding works.
   - **Interesting facts**, clearly marked as such.
5. **What this means for your tank**: two or three lines linking the facts to the keeper's tank, for example how wild water temperature compares with their readings, or why their fish chase each other. If this turns into a care question, hand over to the `care-advice` skill. If it turns into a question about adding more, hand over to `stocking-check`.
6. **Sources**: the links you actually used, local-language ones first.
7. **Log useful facts.** If the species is in the tank, offer to add one or two short facts to that item's `notes` through `tank-keeper`, for example an estimated sex or adult size.

## Rules

- Never answer from memory alone. Facts about species are often repeated wrongly between shop pages.
- Say clearly what is uncertain, such as sexing young fish or naming a wild-caught species.
- Keep it short unless the keeper asks for more: an answer of about 150 to 250 words plus sources.
