# Aquascape Diary

A Claude plugin for nano aquarium keepers. It remembers everything in your tank, tracks milestones for every fish, shrimp, snail and plant, gives researched low-cost care advice localised to your country (local-language sources, climate and shops first), and triages fish health from photos.

Built for small (5–30 L) planted tanks kept by busy people in hot climates, on a low budget and with little time to spare.

## What it does

| Skill | Use it when | Command |
|---|---|---|
| `tank-keeper` | You add, lose, buy or notice anything, or log a reading. It updates the tank file and the journal, and creates milestones for new arrivals. | `/aquascape-diary:tank-keeper` (also triggers automatically) |
| `tank-status` | "How's my tank?", "What should I do today?", or after a trip away. Shows overdue checks, routine tasks and milestones passed. | `/aquascape-diary:tank-status` |
| `care-advice` | Any care question: stocking, compatibility, heat, algae, feeding. Researches the web, checks sources from your country and language first, cites links, and fits the answer to your tank, climate and local shops. | `/aquascape-diary:care-advice` |
| `health-check` | You share a photo or video, or report symptoms. Describes what's visible, ranks likely causes with a confidence level, suggests safe first steps, and schedules a recheck. | `/aquascape-diary:health-check` |

Milestones turn tank keeping into small wins, for example:

- **New fish**: survived the first night → eating → clean first week → past 2 weeks → settled at 30 days
- **Shrimp test batch**: alive after 24 h → alive and moulting at day 7 → gate before adding the main group
- **Tank**: cycled → 30 and 90 days with no losses

## Your data

Plain files, so you own them and an app or IoT device can read them later:

```
aquarium/
├── profile               # language (en | vi | en+vi), location, budget, preferences
└── <tank-id>/
    ├── tank              # current state: livestock, plants, equipment, milestones, readings, purchases
    ├── journal           # append-only log, one line per event
    └── photos/
```

See `skills/tank-keeper/references/schema` and a full example in `examples/aquarium/`.

Milestone templates are in `skills/tank-keeper/references/milestone-templates`.

## What it does on your computer

- **Keeps** your tank notes as plain files in an `aquarium` folder, in the folder you work in or your home folder. In Claude chat it uses Claude's own memory instead. The plugin uploads nothing.
- **Contains** only Markdown instructions, JSON examples and an icon. There are no programs in it.
- **Looks things up** only through Claude's own web search, so that answers come with sources. Searches hold species and problem keywords, never your personal details.

## Get it

Add Aquascape Diary from the plugin directory in Claude, or add this GitHub repository as a plugin marketplace in Claude Code. Then open Claude in a folder where you want to keep your `aquarium` notes and say something like *"I just set up a 10 L tank with 3 neon tetras"*.

**Your location**: set `country` (ISO code such as `VN`, `TH`, `US`) and `location` in the profile file `aquarium/profile` (JSON). Advice then uses local climate, local shops and products, and sources in your language first. Bundled locale notes live in `skills/care-advice/references/locales/` (Vietnam so far). For other countries the plugin researches and saves its own locale notes in the `aquarium` folder the first time. New locale files are welcome.

**Bilingual mode**: set `"language": "en+vi"` (or `en+th`, `en+id`...) to get English replies with a translation after uncommon words, such as "moult (lột xác)".

## Roadmap

- [x] v0.1: memory, milestones, researched advice, photo triage
- [x] v0.2: advice localised by country (locale files, local-language sources first)
- [ ] Dogfood for 30 days on a real 10 L tank and fix what's annoying
- [ ] Share with Vietnamese aquascaping communities first and collect feedback
- [ ] More bundled locales (TH, ID, PH, US...)
- [ ] Sensor input: ESP32 temperature and TDS readings written to `parameters` with `source: "sensor"`
- [ ] App, only if there is demand: badges and levels from milestones, reminders, a multi-tank dashboard

## License

MIT
