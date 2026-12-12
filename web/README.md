# Demo app

One self-contained `index.html` (no build step) that reads the files in `data/` and shows the pilot district. Load libraries from cdnjs or jsDelivr (e.g. Leaflet for the map).

**Map**
- Layer toggles: state crashes · public-record incidents · guard tallies (by post) · staff reports · community reports
- Color by severity (`nuisance` → `fatal`); size guard posts by rate (behavior count ÷ e-bikes seen)
- School markers with a 1-mile ring; a "commute hours only" filter
- Anything with `simulated: true` gets a visible "Simulated" tag

**Panels**
- District policy card (from `policies.json`), with source links
- Principal's weekly brief (from `data/briefs/`)
- Guard tally: a text box or mic button → `guard_tally` → the new tally appears on its post
- Staff report form: location buttons, behavior buttons, severity, optional sticker number (stored district-only, never in `data/`). No camera.
- Private parent notice mockup, triggered by a staff report with a sticker number

**Privacy on screen:** no names, photos or sticker numbers on the public view. Community reports appear only above the threshold in `docs/DATA.md`.
