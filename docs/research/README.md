# Research (December 12, 2026)

Seven research passes with Tavily, then spot-checked: the key numbers below were re-run or re-read on their sources. Every claim in the files links to its source; anything marked **unverified** wasn't confirmed on the page itself. Nothing here is legal advice.

| File | What's in it |
|---|---|
| [`datasets.md`](datasets.md) | Every existing data source we found, with access, freshness and caveats. CCRS field names, codes, resource IDs and working SQL queries. Build Day steps. |
| [`interventions.md`](interventions.md) | What actually reduces harm, graded by evidence strength: courses, permits, enforcement, Safe Routes to School, behavioral science for teens, parents, graduated licensing analogs. |
| [`guards-reporting-privacy.md`](guards-reporting-privacy.md) | Who runs OC crossing guards, near-miss reporting tools, FERPA and pupil-record questions, public records requests, equity risks, design recommendations. |
| [`landscape.md`](landscape.md) | Competitors and adjacent tools, funding sources and deadlines, OC partners, 2027 laws. |
| [`../../data/policies.json`](../../data/policies.json) | E-bike policies of all 28 OC school districts, with sources and confidence. |
| [`../../data/incidents.json`](../../data/incidents.json) | 43 OC public-record incidents, 2025–2026: crashes, enforcement, complaints, council and board votes. No names. Not yet geocoded. |

## Top findings

1. **The injury data exists and is live.**
   - The CHP's crash database (CCRS, data.ca.gov) has an e-bike code (91) and a scooter code (94), rider age and coordinates, and it answers SQL queries.
   - **Orange County, 2025: 390 crashes with an e-bike, 120 with a rider aged 10–17** (we re-ran this query to check). 52–64% of youth e-bike crashes happen 7–9 am or 2–5 pm.
   - `pipelines/crashes.py` pulls it (run on a laptop).
2. **But it undercounts unevenly.** Santa Ana coded 10 e-bike crashes against 205 bicycle crashes in 2025, and Laguna Beach coded none. About a quarter of e-bike crashes have no coordinates. The near-miss layer doesn't exist in any public dataset.
3. **Districts are moving fast without measuring anything.**
   - Policies differ across all 28 districts: 2 have K–8 bans (Newport-Mesa, Orange Unified in phases), 14 require permits, 15 require a course, 5 require a parent to attend, 11 have nothing district-wide.
   - No program we found has a before-and-after evaluation with a comparison group.
4. **Courses alone don't have injury evidence.** Bike education raises knowledge, but reviews find no injury drop. What has crash evidence: street changes (Safe Routes to School; −44% child pedestrian injuries in New York City tracts) and graduated licensing for teen drivers (crashes down in every jurisdiction studied). → Pitch a **graduated e-bike permit** and **measure outcomes**.
5. **Shaming is the wrong tool; peers and private consequences are better.** Negative-norm messaging can backfire. Peer-leader campaigns cut school conflict about 25% in a 56-school randomized trial. Parent–teen agreements get parents to set more limits, but haven't shown crash drops.
6. **Crossing guards are a real but partial channel.**
   - ACMS runs guards for the Sheriff (65 posts) and for Anaheim (~68 guards), Orange, Tustin, Costa Mesa, Buena Park, La Palma and San Clemente. Irvine and Fullerton employ their own; Mission Viejo uses another vendor.
   - Cities pay for guards, not districts.
   - Posts are placed for young walkers, so add campus staff for teen routes.
7. **Privacy and equity have to be in the design.**
   - Sticker-linked reports are likely FERPA education records, so keep them district-only.
   - LA County sheriff bike stops were 7 in 10 Latino riders, and crowdsourced reports skew wealthy. Weight hotspots by consistent observers' rates, not complaint volume.
8. **There's money and a deadline.** The state traffic safety office's (OTS) grant round is due **January 31, 2027**. School districts can apply directly, no match is needed, and data collection devices are fundable. Anaheim already won $980K in federal SS4A money for a Safe Routes to School plan.
9. **The closest competitor is person-first; we're place-first.** RidePermit (Rancho Santa Margarita) handles registration and parent incident notices, and scanning its decal identifies the student. Nobody measures how students actually ride on school routes. OCTA's plan already calls for a near-miss map, so treat OCTA as a partner.
10. **2027 helps.** SB 1167 makes police crash reports record the e-bike's label from January 1, 2027, so crash data will start separating e-bikes from e-motos.

## Corrections this research made to the first brief

- "One crossing-guard partnership covers OC" became "one partnership covers much of OC" (Irvine, Fullerton and Mission Viejo differ).
- Sticker numbers moved out of shared data into a git-ignored district-only store.
- Newport-Mesa's vote was 6–1 among voting trustees; the student board member also voted no, which is why one outlet reports two no votes.

## Biggest unknowns

- **Ridership counts.** No public source counts student e-bike trips, which is why guard tallies matter.
- **Ban effects.** Whether K–8 bans reduce riding or just move riding and parking off campus. Newport Beach neighbors are already complaining about e-bikes parked on their streets.
- **Crackdown effects.** What parent prosecutions, impounds and the e-bike buyback have actually changed.
- **Guard data.** Whether ACMS would share post locations, and who pays for guards' tally time.
