# FxRates Refit suite

This kit tests every Refit path on the FxRates run supplied with `--original-run`. Each phase
makes one kind of change, runs `drydock refit`, checks which Blueprints the refit reset, builds
with repair and runs the 35-check suite plus every live check so far. Phases share one workspace
except the isolated ones, which the runner restores when they end.

```bash
drydock uat FxRates_RefitSuite --uat-root "$PWD/uat" \
  --original-run "$PWD/uat/FxRates/runs/<run-id>"
```

| Phase | Path | Change | Reset | Check |
|---|---|---|---|---|
| R01 | Blueprint edit | History default limit 100 | History | newest 100 points |
| R02 | Ticket | `refit add` on Load: read-only `validate`, four criteria | Load | counts, rejections, usage, no writes |
| R03 | Plain text, one owner | `GET /currencies?prefix=` | Currencies | prefix filters; no prefix unchanged |
| R04 | Plain text, two owners | `strict=true` on `/rates/{date}` and `/convert` | Rates, Convert | 404 without an own publication |
| R05 | Plain text, no owner | Slack bot service | none | `drydock refit` exits 1 (isolated) |
| R06 | Supersede | Ticket A: verbose health `fxrates`, build. Ticket B: `fx-rates`, build | Health-Stats | A published SUPERSEDED by B |
| R07 | Unresolvable conflict | Two tickets in one refit: stats color blue and orange | Health-Stats | build exits 1, nothing published (isolated) |
| R08 | Database, storage only | Index on (currency, date) | no API or command Blueprint | 35-check suite |
| R09 | Database, caller-visible | `source` column, `include=source` on rates | Rates | `sources` all `ECB` |
| R10 | Minor batch | Convert edit (lower-case codes) rolls in its active tickets, inbox (history `order`), ticket (stats per currency) | Convert, History, Health-Stats | Convert tickets LOGICAL_DELETE; all three live |
| R11 | Integrate | Fold the validator and ticket B into their Blueprints | — | nothing to build |
| R12 | No change | `drydock refit` | — | nothing to build |

Every response change is opt-in by query parameter, so the 35-check suite stays exact. A reset
check (`scenario.py scheduled`) resolves each pending story to the Blueprint it amends and fails
on a missing or an unrelated one. The source run must contain exactly one Manifest story
providing each route the phases name.
