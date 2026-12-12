# Locale files

One file per country, named by ISO 3166 code in lower case (`vn.md`, `th.md`, `us.md`). Care advice loads the keeper's own `aquarium/locale.md` first, then the bundled file for `profile.country`.

## When no file exists for the keeper's country

Research these points (in the local language first), cite where each came from, and save the result as `aquarium/locale.md`. Tell the keeper in one line that you did. Refresh it if it is more than a year old or the keeper moves.

## Template

```markdown
# <Country> (<city if city-specific>), researched <YYYY-MM-DD>

## Climate and water
- Typical room temperature by season; hot or cold months; whether small tanks need cooling or heating
- Tap water: chlorine or chloramine, hardness/TDS if known, what locals use for top-ups
- Power cuts or other local risks

## Local search terms
| English | Local language |
|---|---|
| aquarium, planted tank | ... |
| (species, problems and gear the keeper is likely to ask about) | ... |

## Where to buy and ask
- Typical shop types and online marketplaces; well-known hobby communities

## Rules
- Banned or invasive species, import rules, if any

## Sources
- links used
```
