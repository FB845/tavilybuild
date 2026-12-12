# Project brief

**Working title:** TBD · **Event:** Claude x Tavily Build Day · **Track:** City Hall Decoded or Open lane (team to confirm)

## One line

Give Orange County school districts a privacy-safe picture of **where and when student e-bike trouble happens on the way to school**, before it turns into injuries, plus ways to change behavior that don't rely on shaming kids.

## Why school districts (not cities)

- Policing is fragmented. Some areas have city police, some have the Sheriff, and some cities contract their policing to the Sheriff. Officers are spread thin.
- A district is a clean unit: fixed boundaries, a known group of kids, a direct line to every parent, and its own lever (the campus e-bike permit).
- Habits form early. Fixing riding at 12–15 is a longer-term win than ticketing at 25.

## The problem: injuries are the tip of the pyramid

nuisance → near miss → contact → injury → death

- **Official crash data** (CHP's CCRS, on data.ca.gov) has e-bike and scooter vehicle codes (91 and 94) and coordinates, and it can be queried live. In 2025 it shows **390 OC crashes with an e-bike, 120 of them with a rider aged 10–17**. Half to two-thirds of those youth crashes fall in the 7–9 am and 2–5 pm hours, which are school commute times. But coding varies wildly by agency (Santa Ana coded 10 e-bike crashes against 205 bicycle crashes), about a quarter of records lack coordinates, and some "e-bikes" are really e-motos. Details: [`research/datasets.md`](research/datasets.md).
- **CHOC (Rady Children's) trauma counts:** e-bike trauma patients went from 1 in 2021 to 201 in 2025.
- **Hospitals** see more injuries, but record where the patient lives, not where the crash happened. Providence Mission alone treated 136 e-bike injuries from January to September 2026, against 94 in the same months of 2025.
- **The bottom of the pyramid barely exists as data.** Huntington Beach police logged 1,300+ e-bike and scooter nuisance calls (near misses included) since May 2023, in dispatch logs, not on a map.

## What districts already do, and the gap

- Newport-Mesa USD (Board Policy 5142.04, April 21, 2026, 6–1) bans e-bikes for K–8 students on campus and around its edges. High schoolers need a safety program (CHP course plus quiz) to get a permit sticker.
- Brea Olinda, Westminster SD, Manhattan Beach USD and San Marcos USD all run course-plus-sticker permits in some form. Manhattan Beach numbers each sticker per student; San Marcos requires a parent at the workshop.
- Huntington Beach police run a student course that parents must attend.
- Vendors (RidePermit, PedalAce, E-Bike Sense) handle registration, training and stickers.
- **Our policy tracker covers all 28 OC districts** ([`data/policies.json`](../data/policies.json)):
  - Full K–8 bans: Newport-Mesa, and Orange Unified in phases (preschool–6 now, 7–8 from fall 2027).
  - Partial bans by grade: Huntington Beach City (TK–5), Ocean View (K–3), Irvine (elementary), Fountain Valley (e-bikes for 6–8 only).
  - 14 districts require a permit, 15 a course, and 5 require a parent to attend (Brea Olinda, Irvine middle schools, Laguna Beach, Savanna, Tustin).
  - 11 districts have nothing district-wide (some schools have their own rules).
- **What the evidence says** ([`research/interventions.md`](research/interventions.md)):
  - Classroom bike courses raise knowledge but have **not been shown to reduce injuries**.
  - The things with crash-reduction evidence are street changes (Safe Routes to School, speed measures, protected lanes) and graduated licensing for teen drivers.
  - Marin County's age rules came with a small early dip in youth e-bike injuries, which the county itself warns not to over-read.
- **Gap:** all of this measures whether a permit was issued, not how kids actually ride. No program we found has a before-and-after evaluation with a comparison group. Our pitch: districts are rolling out permit programs with no way to tell whether they work.

## Data layers

1. **State crash data (injuries, months behind).** CCRS crashes and parties, filtered to OC, e-bike and scooter, near schools, at commute times.
2. **Public records via Tavily (day one).** News crash reports, police releases, school board and council minutes, district e-bike policies. Claude turns each one into a structured incident with a source link.
3. **Crossing guard tallies (the centerpiece).** Same person, same corner, same times every school day, so we can measure change at a spot over time.
   - **Who employs them:** the main OC contractor, All City Management Services (ACMS), works for the Sheriff (65 posts, 28 schools in unincorporated areas) and for Anaheim (~68 guards), Orange, Tustin, Costa Mesa, Buena Park, La Palma and San Clemente. Irvine and Fullerton employ their own guards, and Mission Viejo uses another vendor. One partnership covers much of OC, not all of it, and **cities pay for guards, not districts**, so a pilot needs a city partner.
   - **Phones already in hand:** ACMS logs guard check-ins by phone location. We found no OC contract that asks guards to report near misses; some contracts in Connecticut and New York do.
   - **Coverage caveat:** posts are placed where young children walk, so teen e-bike routes may pass few guards. Pair guard posts with campus staff at middle and high schools.
   - Guards' hands are full during the shift, so they log a 30-second tally at the end of it, by voice. Claude turns the voice note into structured counts.
   - Counts, not kids.
4. **Staff reports.** Campus supervisors, school police officers and admins on duty. A 10-second form, with an optional sticker number that only the district can link to a student.
5. **Student route marks.** One step added to the permit course: "mark the scary spots on your route." It gives us near-miss and hazard data, plus how many riders use each street. No home addresses; street segments only; combined counts only.
6. **Parent and neighbor reports.** Places only: no photos, no stickers.

## Privacy rules (non-negotiable)

- **Map places, not people.** No photos, faces, names or plates, ever.
- **Counts, not kids.** Guards and community report behaviors and counts.
- **Sticker numbers are for the district only.** A staff report tied to a sticker number is likely a FERPA education record and a California pupil record (counsel to confirm). So sticker numbers live in a district-only store, never in shared or public files. Only the district's own system links them to a student.
- **Guard against uneven enforcement.** In LA County, 7 in 10 sheriff bike stops involved Latino riders, and crowdsourced reports skew toward wealthier areas. Weight hotspots by rates from consistent observers (guards, staff), not raw complaint counts. Always pair enforcement suggestions with infrastructure and education options. Check where the map sends police.
- **Public views:** pins snapped to a block or intersection; an area appears only after enough reports from enough different people; publishing is delayed.
- **No home addresses or exact routes** for students.
- **Simulated data is labeled** `simulated: true` everywhere it appears, including in the UI.

## How behavior changes (no name-shaming)

- **Shaming backfires.** In Cialdini's Petrified Forest study (as reported secondhand), a sign saying many visitors stole wood roughly doubled theft compared with no sign. Public shaming can push behavior underground, and for teens who film their own stunts it's free clout.
- **A graduated e-bike permit, modeled on teen driver licensing** (the intervention with the strongest crash evidence): privileges grow with a clean record. Consequences escalate privately: parent notice → refresher course → permit suspended → permit revoked. Police get involved only for e-motos or dangerous incidents.
- **Peer leaders:** in a 56-school randomized trial, small groups of well-connected students publicly opposing conflict cut disciplinary reports about 25%. Student riders can be messengers, not just targets.
- **Positive norms from real data:** "most of our riders walked their bikes on campus this week."
- **School-vs-school challenges:** group pressure, no individual call-outs.
- **Fix the environment:** sidewalk riding next to a scary road is evidence for the city and for Safe Routes to School funding.

## Parents

- Attend the course (Huntington Beach and San Marcos already require it).
- Co-sign the permit with a short family agreement.
- Get a private notice when their kid's sticker is reported.
- Get a monthly map digest for their kid's school.
- Optional: a pre-purchase check ("is this actually a legal e-bike?").
- Framing: "Hear it from the school before you hear it from the DA." The OC DA has charged at least 12 parents.

## Stakeholders and what they get

- **Principals and district safety staff:** a weekly brief with hotspots, times, where to station supervisors at pickup, what to send parents, and what to ask the city for.
- **City police:** where and when to run enforcement operations.
- **City public works:** evidence for infrastructure changes and Safe Routes to School applications.
- **Crossing guard contractor:** guard safety data.
- **Countywide:** the OC E-Bike Injury Prevention Collaborative, chaired by the county's interim EMS medical director, as a partner for scaling.

## Build Day plan

1. **District policy tracker** (Tavily): every OC district's e-bike rules, with sources.
2. **Pilot map for one district:** state crashes plus mined incidents near schools, with crossing guard and staff layers (simulated, labeled).
3. **Guard voice tally:** voice note or text → Claude → structured tally.
4. **Staff report form and private parent notice** as clickable mockups.
5. **Principal's weekly brief,** written by Claude from the layers.

**Pilot district options:**
- **Newport-Mesa (Costa Mesa + Newport Beach).** It has the boldest policy, and Costa Mesa uses ACMS. There's also a live problem to measure: after the K–8 ban, neighbors complain that students park e-bikes on their streets instead of on campus.
- **Anaheim.** It has about 68 ACMS guards and already won $980K in federal funding (SS4A) for a Safe Routes to School plan, but no district-wide e-bike rules.

**Funding hook:** the state traffic safety office's (OTS) next grant round is due **January 31, 2027** (submit by January 29). School districts can apply directly, no local match is needed, and data collection devices are fundable.

**Data hook:** from January 1, 2027, SB 1167 requires police crash reports to record the e-bike's label, so crash data will start separating e-bikes from e-motos. See [`research/landscape.md`](research/landscape.md).

**Open decisions:** the name, the pilot district and the track.

## Research

Full research notes, with sources on every claim, are in [`docs/research/`](research/README.md).

## Sources

- [CCRS crash data (data.ca.gov)](https://data.ca.gov/@california-highway-patrol/ccrs/r/b8ce0ca4-b4e9-490d-b4d1-1f4ec48cbefb) · [CCRS coding caveats](https://devotedinjurylawyers.com/research/north-county-e-bike-crashes/methods.pdf)
- [KTLA: OC hospital e-bike injuries up about 45%](https://ktla.com/news/orange-county/e-bike-injuries-jump-45-at-orange-county-hospital-as-officials-warn-parents) · [KTLA: Huntington Beach crackdown](https://ktla.com/news/orange-county/huntington-beach-e-bike-crackdown) · [FOX 11: OC parents charged](https://www.foxla.com/news/orange-county-parents-charged-ebike-crackdown)
- [Huntington Beach nuisance calls and student course](https://www.ebikeaccess.org/huntington-beach-data) · [Voice of OC: 34 cities, 34 rulebooks](https://voiceofoc.org/2026/06/deaths-crashes-arrests-orange-county-grapples-with-e-bikes)
- [CBS LA: Newport-Mesa K–8 ban](https://www.cbsnews.com/losangeles/news/newport-mesa-unified-school-district-bans-e-bikes-young-students) · [Corona del Mar permit steps](https://cdm.nmusd.us/school-news/cdm-news-details/~board/nmusd-news/post/bike-ebike-student-safety-2026-2027) · [Brea Olinda](https://www.bousd.us/apps/news/article/2083894) · [Westminster SD](https://stacey.wsdk8.us/resources/ebike-course) · [Manhattan Beach USD](https://www.mbusd.org/E-BikeSafety) · [San Marcos USD](https://www.smusd.org/e-bike-safety-program) · [RidePermit](https://ridepermit.com)
- [OC Sheriff crossing guard contract](https://ocagendaext.oc.gov/Web_Publisher_sam/Agenda09_27_2022_FILES/images/a22-000368.htm) · [Anaheim 2024 contract](https://local.anaheim.net/docs_agend/questys_pub/42747/42777/42778/42904/42905/Staff%20Report42905.pdf) · [Orange 2024 contract](https://www.orangecountycoast.com/orange-elementary-school-crossing-guards-will-resume-with-funding-help-from-county-supervisors) · [Hermosa Beach: check-in tracking](https://cp.soar.com/articles/6609488/Hermosa-Beach-City/Los-Angeles-County/California/Council-awards-crossing-guard-contract-to-All-City-Management-Services-for-up-to-five-years)
- [BikeMaps.org research on near-miss data](https://www.tandfonline.com/doi/full/10.1080/01441647.2020.1806943) · [Petrified Forest norms study](https://www.theresearchagency.com/insights/when-social-norms-backfire) · [Public shaming can backfire](https://www.cambridge.org/core/journals/american-political-science-review/article/social-media-social-control-and-the-politics-of-public-shaming/2BC3349DF48F25D83ADD3271FF2FCEB6)
- [OC DA: E-Bike Injury Prevention Collaborative](https://ocdistrictattorney.gov/press/media-advisory-orange-county-district-attorney-todd-spitzer-to-hold-buy-back-safety-press-conference-with-the-orange-county-e-bike-injury-prevention-collaborative-california-office)
