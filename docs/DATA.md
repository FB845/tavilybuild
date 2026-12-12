# Shared data formats

Everyone writes and reads these shapes, so the pipelines and the map can be built in parallel. Files live in `data/` as JSON arrays (one file per layer). Big raw downloads go in `data/raw/`, which git ignores.

**Rules for every record**
- No names, faces, photos, plates or home addresses of anyone, students especially. Drop names even when a news story prints them.
- `simulated: true` on anything we made up for the demo. The map must show that label.
- `sources` on anything that came from the web: at least one `{url, title}`.
- Dates use ISO format (`2026-12-12`, `2026-12-12T15:05:00-08:00`).

## Shared vocabulary

**severity** (lowest to highest): `nuisance` · `near_miss` · `contact` · `injury` · `fatal` (use `n/a` for policy or enforcement events)

**vehicle:** `ebike` · `emoto` · `scooter` · `unknown`

**behavior** (tally keys and report options):
`sidewalk_riding` · `wrong_way` · `no_helmet` · `double_riding` · `ran_signal_or_stop` · `unsafe_speed` · `weaving_pedestrians` · `group_riding` · `blocking_parking` · `emoto_seen` · `near_miss_vehicle` · `near_miss_pedestrian` · `near_miss_guard`

**commute window:** school days, 7:00–8:45 and 14:00–16:30 local time (adjust per school bell schedule)

## Layers

### `data/policies.json`: district policy tracker
```json
{
  "district": "Newport-Mesa Unified School District",
  "district_type": "unified",
  "cities": ["Newport Beach", "Costa Mesa"],
  "k8_ebike_ban": true,
  "ebikes_allowed_grades": "9-12",
  "permit_required": true,
  "course_required": true,
  "course_provider": "CHP online course + district quiz",
  "parent_attendance_required": false,
  "numbered_sticker": null,
  "consequences": "permit can be revoked",
  "policy_ref": "BP 5142.04",
  "adopted": "2026-04-21",
  "notes": "",
  "confidence": "high",
  "sources": [{"url": "https://...", "title": "..."}],
  "last_checked": "2026-12-12"
}
```
`null` means "we couldn't find it", not "no". `confidence`: `high` (district's own page), `medium` (news), `low` (indirect).

### `data/schools.json`: pilot schools
```json
{"school_id": "cdm-hs", "name": "Corona del Mar High School", "district": "Newport-Mesa Unified School District", "level": "high", "lat": 33.0, "lon": -117.0, "sources": [{"url": "https://...", "title": "..."}]}
```

### `data/incidents.json`: public records via Tavily
```json
{
  "id": "inc-0001",
  "kind": "crash",
  "date": "2026-05-06",
  "place_text": "Example St and Sample Ave, Some City",
  "lat": 33.0, "lon": -117.0,
  "geocode_precision": "intersection",
  "city": "Some City",
  "vehicle": "emoto",
  "severity": "injury",
  "minor_involved": true,
  "near_school": true,
  "summary": "One line, no names.",
  "sources": [{"url": "https://...", "title": "...", "published": "2026-05-07"}],
  "confidence": "high"
}
```
`kind`: `crash` · `enforcement` · `complaint` · `policy_event`. `geocode_precision`: `exact` · `intersection` · `street` · `landmark` · `city`; the map should not draw `city`-level points as hotspots. `lat`/`lon` stay `null` until geocoded (never guessed). `near_school`: `true` when the source ties it to a school or school commute, else `null`.

### `data/crashes.json`: state crash data (CCRS), processed
Built by `pipelines/crashes.py`. `datetime` is local time with no offset, as CCRS publishes it. Exact party ages are not kept, only `minor_party`. `lat`/`lon` are `null` for about a quarter of crashes; `place_text` (roads + city) is there for geocoding.
```json
{
  "collision_id": "1234567",
  "datetime": "2025-10-14T15:12:00",
  "city": "Huntington Beach",
  "place_text": "WARNER AVE & ST GEORGE LN, Huntington Beach",
  "lat": 33.0, "lon": -117.0,
  "vehicles": ["ebike"],
  "severity": "injury",
  "number_injured": 1, "number_killed": 0,
  "minor_party": true,
  "in_commute_window": true,
  "nearest_school_id": "...", "distance_to_school_m": 420,
  "sources": [{"url": "https://data.ca.gov/@california-highway-patrol/ccrs/r/...", "title": "CHP California Crash Reporting System, Crashes_2025"}]
}
```
Built from the CCRS Crashes + Parties tables: e-bike is party `Vehicle1TypeId` 91 and scooter/motorboard is 94, confirmed in the live data (`docs/research/datasets.md`). `severity` is `contact` when nobody was injured. Coding varies a lot by agency, so treat the counts as a floor.

### `data/posts.json`: crossing guard locations
```json
{"post_id": "post-01", "name": "Irvine Ave & 16th St", "school_id": "...", "lat": 33.0, "lon": -117.0, "operator": "ACMS", "simulated": true}
```

### `data/guard_tallies.json`: end-of-shift tallies
```json
{
  "id": "tally-0001",
  "post_id": "post-01",
  "date": "2026-12-08",
  "shift": "pm",
  "ebikes_seen_approx": 35,
  "counts": {"sidewalk_riding": 4, "wrong_way": 1, "no_helmet": 3, "near_miss_vehicle": 1},
  "notes": "Group of riders cut through the crosswalk against the signal.",
  "input": "voice",
  "transcript": "About 35 e-bikes, four on the sidewalk...",
  "simulated": true
}
```
Behaviors not in `counts` mean zero seen. Rates = count / `ebikes_seen_approx`.

### `data/staff_reports.json`: campus staff on duty
```json
{"id": "sr-0001", "school_id": "...", "spot": "north gate", "datetime": "2026-12-08T15:05:00-08:00", "behaviors": ["weaving_pedestrians"], "severity": "near_miss", "has_sticker_followup": true, "reporter_role": "campus_supervisor", "simulated": true}
```
**Sticker numbers never go in this file.** A report tied to a sticker number is likely a FERPA education record and a California pupil record (see `docs/research/guards-reporting-privacy.md`; counsel to confirm). When staff enter a sticker number, it goes to a separate district-only store keyed by the report `id`: `district_only/sticker_followups.json`, which git ignores. The shared file only says `has_sticker_followup: true`. For the demo, use simulated numbers only.

### `data/community_reports.json`: parents, neighbors, students
```json
{"id": "cr-0001", "lat": 33.0, "lon": -117.0, "snapped_to": "intersection", "time_bucket": "2026-12-08 pm", "behaviors": ["sidewalk_riding"], "severity": "nuisance", "reporter_type": "parent", "simulated": true}
```
Public display rule: an area shows only with ≥5 reports from ≥3 different reporters, and only after a 48-hour delay.
