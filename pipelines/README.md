# Pipelines

Each pipeline is one script that writes one file in `data/` (formats in [`docs/DATA.md`](../docs/DATA.md)). Build them on `core/agent.py`: `ask()` for open-ended web research, `structured()` to turn gathered text into records. Run from the repo root with `uv run python -m pipelines.<name>`.

| Script | Output | Status | How | Owner |
|---|---|---|---|---|
| `policy_tracker.py` | `data/policies.json` | **Data seeded** (28 districts, researched 2026-12-12); script still to write for refreshes | List OC school districts → for each, Tavily search the district site and news for its e-bike policy → extract the page with a query → `structured()` into a policy record with sources. The `tavily-list` skill describes the pattern. | |
| `incidents.py` | `data/incidents.json` | **Data seeded** (43 records, 2025–2026, not yet geocoded); script still to write | Tavily search (news, police releases, board and council minutes) per city → extract → `structured()` into incidents → geocode `place_text` → drop duplicates (same place, date and kind). | |
| `crashes.py` | `data/crashes.json` | **Written, offline-tested; run it on a laptop** | Queries the CCRS SQL API for Orange County crashes with e-bike (91) or scooter (94) parties, tags the commute window and nearest pilot school (if `data/schools.json` exists). The cloud workspace can't reach data.ca.gov. | |
| `guard_tally.py` | appends to `data/guard_tallies.json` | To write | Text or voice transcript of a guard's end-of-shift note → `structured()` into a tally. Also `--simulate N` to generate labeled demo tallies for the pilot posts. | |
| `brief.py` | `data/briefs/<school_id>.md` | To write | Read all layers for one school → Claude writes the principal's weekly brief: hotspots, times, where to put supervisors, the parent message, the ask for the city. Cites every number back to a layer. | |

Rules: no names or photos in any output, `simulated: true` on generated data, a source on everything that came from the web, and sticker numbers only in `district_only/` (git-ignored).
