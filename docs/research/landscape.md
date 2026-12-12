# Landscape: competitors, funding, partners and policy

*Research snapshot as of 2026-12-12, for the Build Day team. Scope: Orange County (OC), California, student e-bike safety on school routes.*

**How to read this.** Every claim links to the page it came from. Pages were opened (Tavily extract) or read in full search snippets unless marked otherwise.

- **(secondary)**: the claim comes from a news or vendor summary, not the primary record.
- **(unverified)**: we could not open a page that confirms it.
- **(inference)**: our own reading, not a sourced fact.

No names of minors or private individuals appear here, even where press releases print them.

---

## TL;DR

1. **Nobody measures how students actually ride on school routes.** Permit platforms track who was trained and who has a sticker. City data tools track shared fleets or modeled volumes. Sensors watch single intersections and can't tell a 13-year-old on a Class 2 e-bike from an adult. Our crossing-guard tallies, staff reports and route marks fill that hole.
2. **The closest competitor on "closing the loop with parents" is [RidePermit](https://ridepermit.com).** It is based in Rancho Santa Margarita (OC) and already offers incident reports that notify parents. Its loop is person-first: scanning a decal identifies the student, per [NBC LA](https://www.nbclosangeles.com/news/local/orange-county-father-creates-e-bike-registry/3932685). Ours is place-first and privacy-first. A second entrant, [Safe Ride School](https://saferideschool.org/insights/digital-e-bike-permits-for-high-school-districts-complete-guide), plans a California pilot launch in January 2027.
3. **The nearest money is the California Office of Traffic Safety (OTS).** Applications for federal fiscal year (FFY) 2028 are due **Jan 31, 2027**, and [school districts are eligible to apply directly](https://www.youtube.com/watch?v=pGWiE-Pe1g8). OTS grants need [no local match, and data collection devices are an allowable cost](https://caatpresources.org/wp-content/uploads/Finding-the-Money-Master-Slide-Deck_rev.pdf).
4. **OCTA's own plan asks for what we're building.** The Orange County Transportation Authority (OCTA) E-Bike Safety Action Plan calls for [a map-based near-miss reporting system and better ridership counts](https://octa.net/pdf/E-BikeSafetyActionPlan.pdf?n=1). OCTA also convenes a [Data strategy team](https://octa.net/EBikes). We should partner, not compete.
5. **New state law (Jan 1, 2027) helps our data story.** [SB 1167 requires police crash reports to record the e-bike's label information](https://calmatters.digitaldemocracy.org/bills/b-32019), or to note that no label was present. Crash coding of "e-bike vs. e-moto" should improve.

---

## 1. Competitors and adjacent products

### 1a. Student e-bike permit and training platforms

| Product | What it does | Who buys | Pricing (public) | What it does NOT do vs. our idea |
|---|---|---|---|---|
| **RidePermit** (Rancho Santa Margarita, CA; founder and CEO Tony Bright) | [Device registration, a legality checker, training with certification, permits, parent attestation, a scannable pass, and incident reporting that notifies parents](https://ridepermit.com/reports/permit-patchwork-2026.pdf). A ["Smart Safety Decal" shows live permit status, logged incidents and one-tap parent contact](https://ridepermit.com). Districts get a [compliance dashboard with per-school drilldown and a discipline workflow](https://www.linkedin.com/company/ridepermit). | K–12 districts; families register. | The site says families pay [nothing and the district covers it](https://ridepermit.com). NBC LA reported in Aug 2026 that riders [take a course, pass a quiz and pay $25](https://www.nbclosangeles.com/news/local/orange-county-father-creates-e-bike-registry/3932685) to get the decal. District pricing is not public. | Measures compliance (who is permitted), not riding behavior at places and times. Its loop is person-identifying: [a scan shows the student's name and school](https://www.nbclosangeles.com/news/local/orange-county-father-creates-e-bike-registry/3932685). It has no counts, near-miss map, crossing-guard layer or before/after evaluation. Its Fall 2026 report scored [34 districts in 8 states](https://ridepermit.com/reports/permit-patchwork-2026.pdf) on policy, not on outcomes. |
| **Safe Ride School** | [Registration, short lessons with knowledge checks, parent acknowledgements, scannable digital permits and an admin dashboard](https://saferideschool.org/insights/digital-e-bike-permits-for-high-school-districts-complete-guide). It is being tested in [Riverside County middle and high schools](https://www.thecooldown.com/green-tech/riverside-county-schools-e-bike-safety-training) (secondary). | High school districts. | A free 90-day pilot. The [California pilot launch is planned for January 2027](https://saferideschool.org/insights/digital-e-bike-permits-for-high-school-districts-complete-guide). | The same compliance focus as RidePermit. It has no field data on how or where students ride. |
| **PedalAce** (Hermosa Beach) | A teen-focused online course: [90 minutes of instruction in 8 chapters and 55 lessons, with must-pass quizzes and a certificate](https://www.pedalace.com/products/ebike-safety-course). OC users include [Westminster SD](https://www.wsdk8.us/about-departmentsabout-departmentsabout-departments/business-services/safety/e-bike-safety) and [Newport-Mesa USD](http://cdm.nmusd.us/resources1/e-vehicle-registration). [Walnut Valley USD pays for every student](https://www.wvusd.org/apps/pages/index.jsp?uREC_ID=4478606&type=d). | Parents, or districts in bulk. | [$119 list price](https://www.pedalace.com/products/ebike-safety-course) (search snippet). [Tiered and bulk pricing for schools](https://www.pedalace.com). Westminster SD families got a [50% discount code](https://www.wsdk8.us/about-departmentsabout-departmentsabout-departments/business-services/safety/e-bike-safety). | Training only. Once the certificate is issued there is no follow-up on behavior and no data back to the district. |
| **E-Bike Sense** (South Bay; founder Megan Lamb) | In-person, hands-on 2-hour classes, plus a 75-minute "sticker program." It has [trained 3,000+ riders](http://www.prnewswire.com/news-releases/e-bikes-are-going-mainstream-upway-and-e-bike-sense-launch-free-safe-start-course-to-help-riders-nationwide-know-the-rules-302935718.html), offers a free online "Safe Start" course with Upway, and serves OC. | Parents, schools, police. | [$250 one-on-one; group classes from $180 per student](https://ebikesense.com/tests). | Training only, with no data layer. |
| **CHP Electric Bicycle Safety and Training** (required by AB 1946) | A free online course [launched Aug 31, 2023](https://www.chp.ca.gov/PressReleases/Pages/CHP-ROLLS-OUT-STATEWIDE-SAFETY-TRAINING-PROGRAM--FOR-ELECTRIC-BICYCLES.aspx). [Newport-Mesa's high schools pair it with a district-run quiz](https://cdm.nmusd.us/school-news/cdm-news-details/~board/nmusd-news/post/bike-ebike-student-safety-2026-2027). | Free to all. | Free. | It cannot prove individual completion: per the Assembly analysis, [every user receives an identical, blank certificate](https://calmatters.digitaldemocracy.org/bills/b-29233). CalBike called it [mostly text, with a broken certificate link at launch](https://www.calbike.org/new-e-bike-training-resources-come-online). |
| **Project 529 Garage** | Bike registry with [tamper-resistant QR "Shields," theft alerts and registration analytics](https://project529.com/schools). Newport-Mesa students [pick up a 529 shield after the course](http://cdm.nmusd.us/resources1/e-vehicle-registration). | Campuses, police. | Not public for K–12. | Theft recovery tool. A scan [shows the owner's name](https://project529.com/schools), and it has no safety-behavior data. |

**Others seen (not profiled):**

- E-Bike Smart (League of American Bicyclists / PeopleForBikes), [summarized here](https://caatpresources.org/wp-content/uploads/Rolling-Out-Ebikes-Webinar-Resource-List.pdf).
- RideReadySD, a free course from [Rady Children's](https://health.choc.org/guide/e-bike-safety).
- VoltVerified, a nonprofit that has [trained 150+ officers through POST on the Huntington Beach model](https://www.cbsnews.com/losangeles/news/huntington-beach-ebike-safety-program-injuries-deaths).

### 1b. Micromobility data platforms for cities

| Product | What it does | Who buys | Pricing (public) | What it does NOT do |
|---|---|---|---|---|
| **Ride Report** (owned by INRIX) | Aggregates data on [bikes, e-bikes, e-scooters, carshare and freight from shared-mobility operators](https://inrix.com/press-releases/inrix-acquires-ride-report). INRIX signed to acquire it in Nov 2023. Ride Report then served [75 public agencies](https://sp-edge.com/updates/24150). In Oct 2026, [Allstate's Arity agreed to buy substantially all of INRIX](https://inrix.com/press-releases/arity-to-acquire-inrix-advancing-a-connected-vision-for-the-future-of-transportation), with closing expected in 2026. | City transportation agencies. | It launched with [a free tier and paid upgrades](https://www.govtech.com/biz/Ride-Report-Raises-34M-to-Grow-Micromobility-Data-Platform.html) (c. 2019). Current pricing is not public. | It sees operator fleets, not privately owned student e-bikes (inference from its data sources). Owner is now tied to an insurer, which is a trust question for school data (inference). |
| **Populus** | Mobility Manager and Curb Manager. It ingests operator data [in over 100 cities](https://www.populus.ai). | City DOTs. | Dallas renewed Mobility Manager for [up to $52,093 for Apr 2026–Apr 2027](https://cityofdallas.legistar.com/LegislationDetail.aspx?ID=7984411&GUID=4E2780F6-9435-4827-BB15-5852C5CEDD5B&FullText=1). San Diego's Curb Manager costs [$40,000 a year](https://www.sandiego.gov/sites/default/files/2025-10/20000130-26-c.pdf). | Same as Ride Report: shared fleets only, and no school or parent workflow. |
| **Street Story** (UC Berkeley SafeTREC) | Free, [anonymous public reports of crashes, near misses, hazards and safe places](https://safetrec.berkeley.edu/tools/street-story-platform-community-engagement), in English and Spanish, open to [California residents 13 and older](https://catsip.berkeley.edu/news/data-tool-feature-street-story). It is [funded by OTS](https://streetstory.berkeley.edu). | Agencies and community groups; free. | Free. | Data is [anecdotal and qualitative](https://streetstory.berkeley.edu) and public by design. It has no repeated same-spot counts, no district-only layer and no parent notice. It is a good **complement**: grant applicants already cite it as an [ATP data source](https://caatpresources.org/resource-library/funding/active-transportation-program-atp). |
| **StreetLight Data** | Modeled [segment-level bike and pedestrian volumes on every road and trail](https://learn.streetlightdata.com/bike-pedestrian-data-webinar), built from location data. | DOTs, MPOs, cities. | One county paid [$9,600 a year for the Essentials tier (up to 50 zones)](https://walton.civicweb.net/document/51629). Ames, Iowa approved [up to $105,667 a year with multimodal](https://vault.amesnews.net/gov/city/CouncilPackets/2021/081021CouncilAgenda/20.pdf) (2021). | It can't separate e-bikes from bikes or tell students from adults (inference), and it doesn't capture behaviors such as sidewalk riding or wheelies. |
| **Strava Metro** | [Aggregated, de-identified bike and pedestrian counts per road segment](https://metro.strava.com/case-studies/mapping-bicycling-ridership-across-sydney-metropolitan-strava-data) from Strava uploads. | Planners and agencies. | [Free to approved partners](https://metro.strava.com). | Only covers people who log rides on Strava; teen school commutes are likely thin (inference). |

### 1c. Privacy-preserving counting and near-miss sensors

| Product | What it does | Who buys | Pricing (public) | What it does NOT do |
|---|---|---|---|---|
| **Numina** | The sensor [pre-processes and then erases imagery on the device](https://community.numina.co). It outputs [15-minute counts by mode, "behavior zones" and heat maps](https://rosap.ntl.bts.gov/view/dot/79647/dot_79647_DS1.pdf). Boston used it to [measure streets without collecting images](https://www.boston.gov/departments/new-urban-mechanics/numina-street-sensors). | City DOTs. | The founder cited [$1,600 per sensor as a one-time setup fee](https://www.youtube.com/watch?v=1bJmgWqqeP8) in an older talk (date unknown; likely stale). | It [can't track the same person across sensors](https://rosap.ntl.bts.gov/view/dot/79647/dot_79647_DS1.pdf). Each sensor covers one view, with no rider age or e-bike class. |
| **VivaCity / Viva** | Edge AI counts and [near-miss detection, deleting video on the device](https://vivacitylabs.com/north-america). [NYC DOT is expanding to 100 locations](https://www.itsinternational.com/news/viva-takes-views-new-york-city) (June 2026). | Transport authorities. | Not public in the US. | Same single-intersection limit. It's a city capital purchase, not a district one. |
| **Miovision** | [Continuous Safety Monitoring](https://miovision.com/press-release/from-near-miss-to-vision-zero-miovision-empowers-cities-to-act-before-crashes-happen) (2025) adds near-miss analytics to existing cameras. A Canadian study found [1 in 500 cyclists in a high- or critical-risk near miss](https://www.caa.ca/app/uploads/2025/06/FINAL-REPORT_CAA-Intersection-Safety-Study_English.pdf). | City traffic departments. | Pima County, AZ: [$11,400 per intersection plus $998 a year](https://content.civicplus.com/api/assets/e362d996-745a-4881-8a3e-ed51a554d9cc) (c. 2019). | Intersection-bound and engineer-facing. Nothing for parents or schools. |
| **Derq** | [Near-miss heatmaps, severity scores and video evidence](https://en.derq.com/safety-and-traffic-insights) from existing traffic cameras. It deployed on [37 intersections in Fremont, CA](https://www.itsinternational.com/its4/its7/its8/news/derq-embarks-smart-corridor-project). A USDOT Intersection Safety Systems contract is [reported](https://kunkafa.com/news/derq-uae-intersection-traffic-safety-near-misses) (secondary). | City and state DOTs. | Not public. | It keeps video clips of events, which is a weaker privacy posture than count-only tools. Same intersection-only scope. |

**Pattern (inference).** Every sensor vendor sells to the city, covers one intersection per device, and can't see age or e-bike class. Crossing guards already stand at the exact corners that matter, at the exact times, every school day: they are free "human sensors." [Miovision's CAA study](https://www.caa.ca/app/uploads/2025/06/FINAL-REPORT_CAA-Intersection-Safety-Study_English.pdf) is useful as a benchmark for how common near misses are.

---

## 2. Funding sources a district or city could use

| Source | Who applies | Timing | Award size | Fit for us |
|---|---|---|---|---|
| **California Office of Traffic Safety (OTS)** | Public entities. [School, water and transit districts are explicitly eligible](https://www.youtube.com/watch?v=pGWiE-Pe1g8). Nonprofits need a public host. | FFY2028 applications [opened Dec 1, 2026 and are due Jan 31, 2027](https://www.ots.ca.gov/grants/gems). Jan 31 is a Sunday, so OTS asks for [submission by Jan 29](https://www.youtube.com/watch?v=pGWiE-Pe1g8). Tentative awards come in June. [Grants start Oct 1, 2027](https://pi-lit.com/grants) and run for 12 months. | [No formal minimum or maximum, no local match, reimbursement basis](https://caatpresources.org/wp-content/uploads/Finding-the-Money-Master-Slide-Deck_rev.pdf). | **Best near-term fit.** The ped/bike program area funds education, and [data collection devices are an allowable cost](https://caatpresources.org/wp-content/uploads/Finding-the-Money-Master-Slide-Deck_rev.pdf). Applications must be [driven by local data](https://www.youtube.com/watch?v=pGWiE-Pe1g8): our map is the problem statement. |
| **Caltrans Active Transportation Program (ATP), incl. Safe Routes to School** | Cities, counties, transportation agencies. | **Cycle 8 (the 2027 ATP)**: applications closed [June 22, 2026](https://dot.ca.gov/programs/local-assistance/fed-and-state-programs/active-transportation-program/cycle8). The statewide component went to the CTC for adoption Dec 3–4, 2026. Recommendations for the regional (MPO) component, which covers OC through SCAG, post in **June 2027**. The next cycle call is not announced (gap). | Cycle 8 is [about $574M](https://dot.ca.gov/programs/local-assistance/fed-and-state-programs/active-transportation-program/cycle8). The statewide component recommended [22 projects for $309.7M, 13 of them Safe Routes to School](https://catc.ca.gov/-/media/ctc-media/documents/programs/atp/cycle8/2027-atp-staff-recommendations-rev11-20-2026-a11y.pdf). | Non-infrastructure projects must be [new programs and show how they continue after ATP funds end](https://catc.ca.gov/-/media/ctc-media/documents/programs/atp/cycle8/2027-atp-guidelines-a11y.pdf). Safe Routes to School non-infrastructure grantees must collect [classroom student travel tallies at each school](https://catc.ca.gov/-/media/ctc-media/documents/programs/atp/cycle8/draft-count-methodology-guidance-for-active-transportation-program-2025-2025-12-04-a11y.pdf): our tallies could supply that evaluation. Sidewalk-riding evidence supports infrastructure asks. |
| **Federal Safe Streets and Roads for All (SS4A)** | Cities, counties, MPOs. | The FY2026 notice of funding opportunity (NOFO) [closed May 26, 2026](https://www.transportation.gov/grants/ss4a/how-to-apply). [$1.013B went to 297 awards on Oct 30, 2026](https://www.transportation.gov/grants/SS4A). The Infrastructure Investment and Jobs Act (IIJA) funded SS4A for [five years](https://www.naco.org/news/us-department-transportation-announces-final-safe-streets-and-roads-all-grant-awards), and NACo calls FY2026 the "final" awards. **Any future round depends on reauthorization** (inference). | Planning and demonstration grants run [$100K–$5M](https://www.hdrinc.com/insights/grant-summary-usdot-safe-streets-and-roads-all-ss4a-fy-2026-notice-funding-opportunity). A [20% non-federal match](https://www.linkedin.com/posts/grantworks-inc._grant-opportunity-alert-us-dot-safe-streets-activity-7446955632802557952-gbVH) applies (secondary). | **OC precedent:** Anaheim won [$980,000 in FY2023 for a Safe Routes to School Action Plan](https://dot.ca.gov/-/media/dot-media/programs/local-assistance/documents/ss4a/fy-2023-planning-and-demonstration-grant-awards.pdf), which strengthens the case for an Anaheim pilot. Santa Ana won $651,200 (Safe Routes to Parks). The County of Orange won [$808,000 for its Local Road Safety Plan](https://cal.streetsblog.org/2023/02/02/usdot-announces-first-grants-from-its-safe-streets-and-roads-for-all-program). |
| **OCTA** | The 34 cities and the County. Other groups [must apply through them](https://octa.net/programs-projects/programs/funding-programs/call-for-projects). | The Bicycle Corridor Improvement Program (BCIP) and complete streets calls come [every 2–3 years](https://octa.legistar.com/gateway.aspx?M=F&ID=f91f71ed-66a6-4455-a722-e1fdf1fcb735.pdf). | The 2016 BCIP call offered [up to $20M, capped at $3M per project](https://www.masstransitmag.com/alt-mobility/press-release/12183448/orange-county-transportation-authority-octa-20-million-headed-to-boosting-bikeways-throughout-orange-county) (federal CMAQ funds). | Infrastructure, not programs. The OCTA plan's funding chapter points to [OTS, ATP and the Solutions for Congested Corridors Program](https://octa.net/pdf/E-BikeSafetyActionPlan.pdf?n=1). Its survey found [only 5 of 55 respondents had used regional or state money for e-bike safety](https://octa.net/pdf/E-BikeSafetyActionPlan.pdf?n=1). |
| **County and supervisor discretionary funds** | Board offices. | Ad hoc. | Supervisor Katrina Foley gave [$5,000 in discretionary funds](https://ocdistrictattorney.gov/press/media-advisory-orange-county-district-attorney-todd-spitzer-to-hold-buy-back-safety-press-conference-with-the-orange-county-e-bike-injury-prevention-collaborative-california-office) to the DA's buyback. The DA paid gift cards with [federal asset forfeiture money](https://ocdistrictattorney.gov/press/media-advisory-orange-county-district-attorney-todd-spitzer-to-hold-buy-back-safety-press-conference-with-the-orange-county-e-bike-injury-prevention-collaborative-california-office). | Small seed money, and politically visible. The buyback [ran out of money](https://voiceofoc.org/2026/09/education-buybacks-infrastructure-can-oc-curb-e-bike-deaths-and-injuries). The county reportedly helped restore Orange's crossing guards in 2024 (unverified; the source page now returns 404). |
| **Angels Baseball Foundation (ABF)** | 501(c)(3) nonprofits only, with [priority for Orange County programs](https://www.mlb.com/angels/community/baseball-foundation/grants). | The grant program is ["not accepting applications at this time"](https://www.mlb.com/angels/community/baseball-foundation/grants). | Typical awards are [$5K–$90K](https://www.instrumentl.com/990-report/angels-baseball-foundation-inc) (secondary, based on IRS 990 filings). | ABF's president and Angels chairman Dennis Kuhl [was listed as a speaker at the DA's e-bike buyback](https://ocdistrictattorney.gov/press/media-advisory-orange-county-district-attorney-todd-spitzer-to-hold-buy-back-safety-press-conference-with-the-orange-county-e-bike-injury-prevention-collaborative-california-office), and [the Angels donated game tickets](https://ocdistrictattorney.gov/press/media-advisory-orange-county-district-attorney-todd-spitzer-to-hold-buy-back-safety-press-conference-with-the-orange-county-e-bike-injury-prevention-collaborative-california-office). We found no ABF e-bike grant to date (gap). A district would need a nonprofit partner, such as a PTA or education foundation (inference). |
| **Federal pipeline: Safe SPEEDS Act (H.R. 7839)** | Local governments, police, EMS. | [Introduced Mar 5, 2026](https://www.congress.gov/bill/119th-congress/house-bill/7839/text). [Still at "Introduced"](https://upway.co/blogs/news/safe-speeds-act-update-2026) as of Sept 2026. | It would authorize [$2.5M a year for FY2027–2031](https://www.congress.gov/bill/119th-congress/house-bill/7839/text) in grants. | The grants would help locals [standardize incident reporting and data collection](https://huffman.house.gov/media-center/press-releases/reps-huffman-min-lawler-and-fitzpatrick-introduce-bipartisan-bill-to-improve-e-bike-safety). Co-lead Rep. Dave Min [represents CA-47](https://huffman.house.gov/media-center/press-releases/reps-huffman-min-lawler-and-fitzpatrick-introduce-bipartisan-bill-to-improve-e-bike-safety), a coastal OC district (the OC location is our knowledge; unverified). |

### Recent OTS awards in OC (FFY2027 grants, running through Sept 2027)

| Recipient | Amount | E-bike or youth bike content |
|---|---|---|
| Huntington Beach PD, Bicyclist and Pedestrian Safety Program | [$50,000](https://patch.com/california/huntingtonbeach-ca/huntington-beach-police-receive-50-000-bicycle-pedestrian-safety) | [Youth and teen bike training, helmets, school presentations, Safe Routes to Schools](https://www.huntingtonbeachca.gov/news_detail_T4_R699.php) |
| City of Orange PD, Selective Traffic Enforcement Program (STEP) | [$306,450](https://cityoforange.legistar.com/LegislationDetail.aspx?ID=8185520&GUID=109F57D8-D1D2-4491-BAEC-BA4618374C35&Options=&Search=&FullText=1) | Includes ped/bike enforcement and safety education presentations |
| OC Sheriff's Department | [$561,700](https://ocsheriff.gov/news/orange-county-sheriffs-department-awarded-561700-grant-speeding-and-reckless-driving-program) | Enforcement focused on behaviors that endanger people biking and walking |
| Irvine PD (all OTS grants) | [$534,545](https://irvinepd.gov/2026/11/24/irvine-police-department-awarded-traffic-safety-grants-2), including $485,545 STEP | Irvine's FFY2026 OTS grant funded [e-bike education classes for adults and juveniles](https://irvinepd.gov/2025/12/06/irvine-police-department-awarded-traffic-safety-grants) |

**No e-bike-specific OTS grant stream found (gap).** E-bike work rides inside the Pedestrian and Bicycle Safety or STEP grants. Elsewhere, Long Beach's Walk and Roll program [added e-bike programming to an OTS application](https://www.longbeach.gov/globalassets/city-manager/media-library/documents/memos-to-the-mayor-tabbed-file-list-folders/2026/april-7--2026---status-update---e-bike-safety-initiative), which is a template to copy.

---

## 3. Partners and stakeholders in OC

**OC E-Bike Injury Prevention Collaborative**
- [Launched in 2024, jointly hosted by OCDE and the OC Health Care Agency](https://newsroom.ocde.us/what-parents-should-know-about-e-bikes-and-youth-safety-in-orange-county). It brings together hospitals, law enforcement, schools and community partners.
- **Chair:** Dr. Almaas Shaikh, [OC Health Care Agency Deputy Health Officer, Interim EMS Medical Director and trauma surgeon](https://ocdistrictattorney.gov/press/media-advisory-orange-county-district-attorney-todd-spitzer-to-hold-buy-back-safety-press-conference-with-the-orange-county-e-bike-injury-prevention-collaborative-california-office).
- A full membership list is not published (gap). The OCDE program page [failed to load](https://www.ocde.us/divisions/educational-and-student-services/student-initiatives-partnerships-and-events/health-safety-and-prevention/e-bike-injury-prevention-safety).
- **Ask:** a seat or demo at a collaborative meeting, and help from Health Care Agency injury data.

**Orange County Department of Education (OCDE)**
- OCDE says its goal is [neither to promote nor to discourage e-bike ownership](https://newsroom.ocde.us/what-parents-should-know-about-e-bikes-and-youth-safety-in-orange-county), but to give families accurate information. Superintendent Dr. Stefan Bean spoke at the DA's buyback event.
- This fits our no-shaming framing.

**Rady Children's Health Orange County (formerly CHOC) and Safe Kids OC**
- [Safe Kids Orange County is led by CHOC](https://www.safekids.org/coalition/safe-kids-orange-county-ca).
- Rady's emergency department saw [201 e-bike trauma patients in 2025, up from 125 in 2024](https://care.choc.org/new-rady-childrens-led-e-bike-study-addresses-speed-related-trauma-risk-for-kids-and-teens). E-bikes became its [No. 1 cause of trauma visits](https://care.choc.org/new-rady-childrens-led-e-bike-study-addresses-speed-related-trauma-risk-for-kids-and-teens).
- By Sept 2026, Rady had [treated 142 e-bike crash patients that year](https://voiceofoc.org/2026/09/education-buybacks-infrastructure-can-oc-curb-e-bike-deaths-and-injuries), at a peak age of 14, and only half wore helmets.
- Hospitals record where patients live, not where crashes happen (per BRIEF). Our place data is their missing half.

**OCTA**
- [Since fall 2025, OCTA convenes three Strategy Area Teams (Education/Enforcement, **Data**, Policy/Legislation) plus a Steering Committee](https://octa.net/EBikes).
- The plan's actions include a [map-based near-miss reporting system (Action 5.1), micromobility safety metrics (6.1), and expanded cyclic counts and ridership sources (7–8)](https://octa.net/pdf/E-BikeSafetyActionPlan.pdf?n=1).
- **This is our most direct institutional fit.**

**OC District Attorney: RIDE SAFELY unit**
- [Created May 2026](https://ocdistrictattorney.gov/press/six-more-orange-county-parents-charged-with-child-endangerment-charges-in-connection-with-allowing-their-children-to-illegally-ride-e-motos) to review criminal charges against juveniles and adults, including parents.
- It has [charged 12 parents since January](https://ocdistrictattorney.gov/wp-content/uploads/2026/10/Six-More-Orange-County-Parents-Charged-with-Child-Endangerment-Charges-Final.pdf), mostly in e-moto cases.
- The DA hosted the first [e-bike/e-moto buyback at Angel Stadium on Sept 13, 2026](https://ocdistrictattorney.gov/press/media-advisory-orange-county-district-attorney-todd-spitzer-to-hold-buy-back-safety-press-conference-with-the-orange-county-e-bike-injury-prevention-collaborative-california-office).
- Our role: the private early-warning step before prosecution ("hear it from the school first").

**All City Management Services (ACMS), the crossing guard contractor**
- ACMS has served Cypress [since 1996](https://public.destinyhosted.com/agenda_publish.cfm?id=29773&mt=ALL&get_month=5&get_year=2026&dsp=agm&seq=2968&rev=0&ag=374&ln=20810&nseq=2986&nrev=0&pseq=2995&prev=0). It serves **13 other OC cities**, including Garden Grove, Buena Park, Huntington Beach, Costa Mesa and Anaheim. It is one of only **two known contract crossing guard providers in OC**.
- Other contracts:
  - Orange approved an [ACMS agreement for FY2026–27 and FY2027–28](https://cityoforange.granicusideas.com/meetings/1619-orange-city-council/agenda_items/6a22105e7d7965681c004362-3-dot-4-agreement-with-all-city-management-services).
  - The Sheriff [contracts ACMS for unincorporated areas](https://ocagendaext.oc.gov/Web_Publisher_sam/Agenda09_27_2022_FILES/images/a22-000368.htm).
- **Watch-out:** cities, not districts, pay for guards. Tustin Unified [declined to share the cost](https://citizenportal.ai/articles/10120528/california/orange-county/tustin-city/council-approves-amendment-to-crossing-guard-contract-with-all-city-management-services), so a guard-data deal needs the city at the table.

**PTA councils**
- Fourth District PTA covers [398 PTAs, 80,000+ members and 500,000+ students](https://fourthdistrictpta.org), organized in [18 councils](https://fourthdistrictpta.org/about). It runs a yearly ["Sacramento Safari" advocacy trip](https://www.fourthdistrictpta.org).
- We found no e-bike position (gap). PTAs are a natural 501(c)(3) partner for foundation money and parent outreach.

**Bike coalitions**
- The OC Bicycle Coalition (founded 1991, 501(c)(3)) [writes endorsement letters for grant-funded bike projects](https://ocbike.org).
- At the state level, CalBike and Streets for All [co-sponsored SB 1167](https://calmatters.digitaldemocracy.org/bills/b-32019) and [opposed AB 2346's original speed limits](https://atrn.assembly.ca.gov/system/files/2026-04/ab-2346-wilson.pdf). Expect pushback on anything that reads as anti-e-bike.

**Police partners**
- Huntington Beach PD runs a diversion class: [kids attend with parents to offset an e-bike ticket](https://www.cbsnews.com/losangeles/news/huntington-beach-ebike-safety-program-injuries-deaths).

**Similar collaboratives elsewhere**
- **Long Beach:** an April 7, 2026 staff memo [recommends forming a Long Beach E-Bike Safety Collaborative](https://www.longbeach.gov/globalassets/city-manager/media-library/documents/memos-to-the-mayor-tabbed-file-list-folders/2026/april-7--2026---status-update---e-bike-safety-initiative). We could not confirm it has been formed (unverified).
- **Marin County:** gathered EMS data from Oct 2023, built a [bike safety data dashboard](https://www.marincounty.gov/news-releases/e-bike-safety-rules-sparked-marins-work-introduced-congress), and runs an [e-bike task force](https://marinbike.org/news/marin-2026-bike-champion-gwen-froh).
- **South Bay:** Beach Cities Health District / allcove runs [youth e-bike diversion with E-Bike Sense](http://www.prnewswire.com/news-releases/e-bikes-are-going-mainstream-upway-and-e-bike-sense-launch-free-safe-start-course-to-help-riders-nationwide-know-the-rules-302935718.html).

---

## 4. Policy pipeline

### Laws signed in 2026 (most take effect Jan 1, 2027)

| Bill | What it does | Why it matters to us |
|---|---|---|
| **SB 1167** (Blakespear), [Ch. 846](https://legiscan.com/CA/legislation?chamber=senate&type=bill), signed Sept 30, 2026 | Devices faster than [20 mph on throttle or 28 mph on pedal assist can't be sold or advertised as e-bikes](https://www.kqed.org/news/12102184/california-cracks-down-on-e-motos-youth-e-bike-riders-with-new-laws). They become mopeds or motor-driven cycles. Takes effect Jan 1, 2027. | **Crash data improves:** police incident reports for e-bike, moped or motor-driven cycle crashes [must include the device's label information or note that it had no label](https://calmatters.digitaldemocracy.org/bills/b-32019). The bill text also lets [district governing boards give time and facilities to law enforcement and others for e-bike and moped safety instruction](https://calmatters.digitaldemocracy.org/bills/b-32019) (the code section is unverified). |
| **AB 2346** (Wilson, Berman), [Ch. 842](https://calmatters.digitaldemocracy.org/bills/b-30097), signed Sept 30, 2026 | [10 mph sidewalk speed limit](https://www.kqed.org/news/12102184/california-cracks-down-on-e-motos-youth-e-bike-riders-with-new-laws). Local [10–20 mph limits on paths and trails](https://www.californiacriminaldefenselawyerblog.com/california-e-bike-crimes-whats-new-in-2026-2027) (secondary). Seller disclosures including the CHP course link and a [*recommendation* that riders under 16 stay at or below 15 mph](https://www.yahoo.com/news/politics/articles/california-e-bike-bill-could-214318347.html). [Speedometers on new Class 2 bikes and lights on all new e-bikes from Jan 1, 2029](https://leginfo.legislature.ca.gov/faces/billVersionsCompareClient.xhtml?bill_id=202520260AB2346). | An earlier draft [made 15 mph a hard limit for riders under 16](https://atrn.assembly.ca.gov/system/files/2026-04/ab-2346-wilson.pdf). The final law makes it a recommendation, so "how fast are kids going" remains a measurement gap we can address. |
| **AB 2595** (Papan), [San Mateo Electric Bicycle Safety Pilot Program](https://leginfo.legislature.ca.gov/faces/billVersionsCompareClient.xhtml?bill_id=202520260AB2595), signed Sept 30, 2026 | Lets San Mateo County jurisdictions ban riders under 12 from Class 1 and 2 e-bikes [until Jan 1, 2031](https://www.kqed.org/news/12102184/california-cracks-down-on-e-motos-youth-e-bike-riders-with-new-laws). Violations get a warning for 60 days, then a $25 fine. A [report to the Legislature is due by Jan 1, 2030](https://calmatters.digitaldemocracy.org/bills/b-30373). | Pilots carry data-reporting duties. Imperial Beach [declined San Diego's pilot partly because of its reporting requirement](https://calmatters.digitaldemocracy.org/bills/b-30373). A tool that produces those numbers lowers the barrier. |
| **AB 1569** (Davies, Chen), [Ch. 128](https://calmatters.digitaldemocracy.org/bills/b-29233), signed Aug 27, 2026 | The California Department of Education (CDE) and CHP must build a [standard grades 7–12 e-bike safety program by Mar 1, 2028](https://www.leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB1569): online videos plus a knowledge test. It encourages districts and parent groups to run demonstrations with police. | The earlier version [would have required training before campus parking](https://cal.streetsblog.org/2026/04/22/group-of-e-bike-regulation-bills-advance-in-assembly), but that mandate was amended out. Districts keep setting their own permit rules. The law lets CDE and CHP [draw on local programs' proven best practices](https://atrn.assembly.ca.gov/system/files/2026-04/1569.pdf), an opening for a district pilot with outcome data. |
| **AB 2761** (Petrie-Norris), Ch. 964 | Requires CHP standards for electronic crash reports by Jan 1, 2030, and a free electronic copy for requesters (unverified; [secondary summary](https://www.sideguysolutions.com/new-california-e-bike-laws-2027.html) only). | Could make police crash reports easier to obtain over time. |

### Pilot programs

- **San Diego County (AB 2234, Vehicle Code 21214.7):**
  - [Under-12 ban option for Class 1 and 2 e-bikes until Jan 1, 2029](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202320240AB2234). A report to the Legislature is [due Jan 1, 2028](https://devotedinjurylawyers.com/glossary/local-e-bike-rules) (secondary).
  - Adopters include [Carlsbad, Poway, San Marcos, Chula Vista, Coronado and Santee](https://inewsource.org/2026/03/24/ebike-crashes-injury-data-san-diego-county). By Aug 2026, the City of San Diego [had also adopted or approved one](https://www.hulburtlaw.com/resources/san-diego-e-bike-laws-and-regulations) (secondary).
  - San Diego Unified is now [weighing district-issued permits](https://timesofsandiego.com/education/2026/11/16/san-diego-unified-proposes-district-issued-permits-for-e-bikes).
- **San Mateo County (AB 2595):** see the table above.
- **Marin County:** a pilot [bans riders under 16 from Class 2 e-bikes](https://www.kqed.org/news/12102184/california-cracks-down-on-e-motos-youth-e-bike-riders-with-new-laws). Marin reports fewer youth crashes since.

### Bills that stalled in 2026 (candidates to return in 2027)

- **SB 956** (Choi): an [Orange County pilot for special e-bike license plates until 2032](https://calmatters.digitaldemocracy.org/bills/b-33231). Its [first hearing was canceled at the author's request](https://legiscan.com/CA/comments/SB956/2025).
- **AB 1942** (Bauer-Kahan): registration and plates for Class 2 and 3 e-bikes. It was [held in Appropriations May 14, 2026](https://electricbikeexplorer.com/california-2026-ebike-laws-speed-power-safety) (secondary).
- **AB 2284** (Dixon): an Attorney General list of non-compliant devices. Its status [stayed at "Introduced"](https://legiscan.com/CA/comments/AB2284/2025).

### New school-district authority

No 2026 bill gave districts power over riding off campus; we found none (inference from our search). Districts already run campus permit-and-sticker programs, for example [Saddleback Valley USD](https://www.svusd.org/departments/student-support-services/student-services/e-bikes) and [Westminster SD](https://stacey.wsdk8.us/resources/ebike-course). AB 1569 adds a state curriculum, not a mandate. The SB 1167 school-instruction language above is the only new district-facing provision we found.

### Expected in the 2027 session (inference unless linked)

- We found **no filed 2027 e-bike bills yet** (gap). SF Bicycle Coalition [expects more e-device bills next year](https://sfbike.org/news/hayes-promenade-approved-and-2027-legislative-priorities).
- Likely themes:
  - Return of licensing and plates (AB 1942, SB 956).
  - Carlsbad's interest in [raising the minimum age to 16](https://inewsource.org/2026/03/24/ebike-crashes-injury-data-san-diego-county).
  - An extension of the San Diego pilot before its Jan 1, 2029 sunset.
  - Oversight of AB 1569's curriculum build.
- **Federal:** the Safe SPEEDS Act (H.R. 7839) is still pending.

---

## Where we fit

Everyone in this market answers one of two questions.

- **Is this student allowed to ride?** That is RidePermit, Safe Ride School, PedalAce, the CHP course and 529.
- **How busy or dangerous is this intersection?** That is Numina, Viva, Miovision, Derq, StreetLight, Strava Metro and Street Story.

No one tells a district **how its students actually ride on the way to school, at which corners and times, and whether that changes after a permit program, a refresher course or a new bike lane.** No one does it while keeping kids anonymous and routing any consequence privately through parents.

Our layers fill exactly that gap: crossing-guard tallies (same corner, same time, daily), staff reports, student route marks, and a district-only sticker pass-through. Our outputs fit the existing money:

- OTS ped/bike applications need local problem data.
- ATP Safe Routes to School grants need school-based tallies.
- OCTA's plan already calls for near-miss maps and counts.
- New crash-report labeling under SB 1167 will make the state crash layer more trustworthy.

The main threats: RidePermit adding place-based reporting to its decal network, and OCTA building its own near-miss map. Both are better treated as integration partners (inference).

### 2×2: what each tool measures vs. who it serves

| | **Serves the district and parents** (private loop, school workflow) | **Serves city engineers or the public** (no school or parent loop) |
|---|---|---|
| **Measures real riding behavior at places and times** | **Us**: guard tallies, staff reports and route marks. Counts, not kids; private parent notices. | Numina, Viva, Miovision, Derq (one intersection each, city-bought). StreetLight and Strava Metro (modeled or self-selected volumes). Street Story (public, anecdotal near misses). |
| **Measures compliance or outcomes only** (permits issued, courses passed, injuries) | RidePermit, Safe Ride School, PedalAce, the CHP course and 529 Garage. | State crash data (CCRS) and hospital data: months late, and hospitals record where patients live. Ride Report and Populus (shared fleets only). |

### Closest alternatives, head to head

| | **Us** | **RidePermit** | **Street Story** | **Viva / Numina sensors** | **OCTA near-miss map (planned)** |
|---|---|---|---|---|---|
| Who buys | District, with the city | District | Free (OTS-funded) | City DOT | OCTA (regional) |
| Measures riding behavior on school routes | **Yes**: daily guard counts plus reports | No (it logs incidents per student) | Partly (ad hoc public reports) | Yes, but only at sensor sites; no age or e-bike class | Planned ([Action 5.1](https://octa.net/pdf/E-BikeSafetyActionPlan.pdf?n=1)) |
| Repeatable same-spot time series for before/after | **Yes** | No | No | Yes | Unknown |
| Identifies individual students | No: sticker numbers pass through only to the district | Yes: a decal scan shows the student | No | No | Unknown |
| Private parent loop | **Yes**: notice and monthly digest | Yes: incident notices | No | No | No |
| Cost to district | Low; guards are already on the corner | Free to families; district price not public | Free | Capital plus subscription | n/a |
| Evidence for OTS and ATP applications | **Yes** | Weak | Yes, as qualitative input | Yes | Yes |

**Clearest gap for the team.** No OC district publishes whether its permit program changed how students ride; we found none. And no tool measures that at the school-route level. Our pitch is "measure the behavior, not just the permit."

The practical blocker is data access. Crossing guards are paid by cities through ACMS, not by districts, so the pilot needs a city partner (Anaheim or Orange) on board.

---

## Sources

**Competitors and adjacent products**
- RidePermit: [site](https://ridepermit.com) · [Permit Patchwork report (Fall 2026)](https://ridepermit.com/reports/permit-patchwork-2026.pdf) · [LinkedIn](https://www.linkedin.com/company/ridepermit) · [NBC LA, Aug 2026](https://www.nbclosangeles.com/news/local/orange-county-father-creates-e-bike-registry/3932685)
- Safe Ride School: [guide](https://saferideschool.org/insights/digital-e-bike-permits-for-high-school-districts-complete-guide) · [The Cool Down / KESQ](https://www.thecooldown.com/green-tech/riverside-county-schools-e-bike-safety-training)
- PedalAce: [course](https://www.pedalace.com/products/ebike-safety-course) · [home](https://www.pedalace.com)
- District use of PedalAce: [Westminster SD](https://www.wsdk8.us/about-departmentsabout-departmentsabout-departments/business-services/safety/e-bike-safety) · [Walnut Valley USD](https://www.wvusd.org/apps/pages/index.jsp?uREC_ID=4478606&type=d) · [NMUSD/CdM registration](http://cdm.nmusd.us/resources1/e-vehicle-registration)
- NMUSD/CdM 2026–27 protocols: [page](https://cdm.nmusd.us/school-news/cdm-news-details/~board/nmusd-news/post/bike-ebike-student-safety-2026-2027)
- E-Bike Sense: [pricing](https://ebikesense.com/tests) · [PR Newswire](http://www.prnewswire.com/news-releases/e-bikes-are-going-mainstream-upway-and-e-bike-sense-launch-free-safe-start-course-to-help-riders-nationwide-know-the-rules-302935718.html)
- CHP course: [CHP press release, 2023](https://www.chp.ca.gov/PressReleases/Pages/CHP-ROLLS-OUT-STATEWIDE-SAFETY-TRAINING-PROGRAM--FOR-ELECTRIC-BICYCLES.aspx) · [CalBike review](https://www.calbike.org/new-e-bike-training-resources-come-online)
- Project 529 Garage: [for schools](https://project529.com/schools)
- Other courses: [ATRC course list](https://caatpresources.org/wp-content/uploads/Rolling-Out-Ebikes-Webinar-Resource-List.pdf) · [Rady/CHOC e-bike guide](https://health.choc.org/guide/e-bike-safety)
- Huntington Beach program and VoltVerified: [CBS LA](https://www.cbsnews.com/losangeles/news/huntington-beach-ebike-safety-program-injuries-deaths)
- Ride Report and INRIX: [INRIX acquires Ride Report](https://inrix.com/press-releases/inrix-acquires-ride-report) · [SPEEDA summary](https://sp-edge.com/updates/24150) · [Arity to acquire INRIX](https://inrix.com/press-releases/arity-to-acquire-inrix-advancing-a-connected-vision-for-the-future-of-transportation) · [GovTech](https://www.govtech.com/biz/Ride-Report-Raises-34M-to-Grow-Micromobility-Data-Platform.html)
- Populus: [site](https://www.populus.ai) · [Dallas contract](https://cityofdallas.legistar.com/LegislationDetail.aspx?ID=7984411&GUID=4E2780F6-9435-4827-BB15-5852C5CEDD5B&FullText=1) · [San Diego agreement](https://www.sandiego.gov/sites/default/files/2025-10/20000130-26-c.pdf)
- Street Story: [platform](https://streetstory.berkeley.edu) · [SafeTREC](https://safetrec.berkeley.edu/tools/street-story-platform-community-engagement) · [CATSIP](https://catsip.berkeley.edu/news/data-tool-feature-street-story)
- StreetLight: [webinar](https://learn.streetlightdata.com/bike-pedestrian-data-webinar) · [Walton County quote](https://walton.civicweb.net/document/51629) · [Ames agenda](https://vault.amesnews.net/gov/city/CouncilPackets/2021/081021CouncilAgenda/20.pdf)
- Strava Metro: [home](https://metro.strava.com) · [Sydney case study](https://metro.strava.com/case-studies/mapping-bicycling-ridership-across-sydney-metropolitan-strava-data)
- Numina: [site](https://community.numina.co) · [Boston](https://www.boston.gov/departments/new-urban-mechanics/numina-street-sensors) · [BTS/ROSA P study](https://rosap.ntl.bts.gov/view/dot/79647/dot_79647_DS1.pdf) · [founder talk](https://www.youtube.com/watch?v=1bJmgWqqeP8)
- Viva: [North America](https://vivacitylabs.com/north-america) · [ITS International, NYC](https://www.itsinternational.com/news/viva-takes-views-new-york-city)
- Miovision: [Continuous Safety Monitoring](https://miovision.com/press-release/from-near-miss-to-vision-zero-miovision-empowers-cities-to-act-before-crashes-happen) · [CAA study](https://www.caa.ca/app/uploads/2025/06/FINAL-REPORT_CAA-Intersection-Safety-Study_English.pdf) · [Pima County memo](https://content.civicplus.com/api/assets/e362d996-745a-4881-8a3e-ed51a554d9cc)
- Derq: [INSIGHT](https://en.derq.com/safety-and-traffic-insights) · [Fremont](https://www.itsinternational.com/its4/its7/its8/news/derq-embarks-smart-corridor-project) · [Kunkafa](https://kunkafa.com/news/derq-uae-intersection-traffic-safety-near-misses)

**Funding**
- OTS: [GEMS application page](https://www.ots.ca.gov/grants/gems) · [FFY2028 outreach video](https://www.youtube.com/watch?v=pGWiE-Pe1g8) · [ATRC "Finding the Money" deck](https://caatpresources.org/wp-content/uploads/Finding-the-Money-Master-Slide-Deck_rev.pdf) · [pi-lit summary](https://pi-lit.com/grants)
- OTS awards in OC: [Huntington Beach](https://www.huntingtonbeachca.gov/news_detail_T4_R699.php) · [Patch, Huntington Beach](https://patch.com/california/huntingtonbeach-ca/huntington-beach-police-receive-50-000-bicycle-pedestrian-safety) · [Orange (Legistar)](https://cityoforange.legistar.com/LegislationDetail.aspx?ID=8185520&GUID=109F57D8-D1D2-4491-BAEC-BA4618374C35&Options=&Search=&FullText=1) · [OCSD](https://ocsheriff.gov/news/orange-county-sheriffs-department-awarded-561700-grant-speeding-and-reckless-driving-program) · [Irvine 2026](https://irvinepd.gov/2026/11/24/irvine-police-department-awarded-traffic-safety-grants-2) · [Irvine 2025](https://irvinepd.gov/2025/12/06/irvine-police-department-awarded-traffic-safety-grants)
- ATP: [Caltrans Cycle 8](https://dot.ca.gov/programs/local-assistance/fed-and-state-programs/active-transportation-program/cycle8) · [CTC staff recommendations, Nov 20, 2026](https://catc.ca.gov/-/media/ctc-media/documents/programs/atp/cycle8/2027-atp-staff-recommendations-rev11-20-2026-a11y.pdf) · [2027 ATP Guidelines](https://catc.ca.gov/-/media/ctc-media/documents/programs/atp/cycle8/2027-atp-guidelines-a11y.pdf) · [ATP count methodology](https://catc.ca.gov/-/media/ctc-media/documents/programs/atp/cycle8/draft-count-methodology-guidance-for-active-transportation-program-2025-2025-12-04-a11y.pdf) · [ATRC ATP page](https://caatpresources.org/resource-library/funding/active-transportation-program-atp)
- SS4A: [USDOT program page](https://www.transportation.gov/grants/SS4A) · [How to apply](https://www.transportation.gov/grants/ss4a/how-to-apply) · [HDR summary](https://www.hdrinc.com/insights/grant-summary-usdot-safe-streets-and-roads-all-ss4a-fy-2026-notice-funding-opportunity) · [NACo](https://www.naco.org/news/us-department-transportation-announces-final-safe-streets-and-roads-all-grant-awards) · [GrantWorks](https://www.linkedin.com/posts/grantworks-inc._grant-opportunity-alert-us-dot-safe-streets-activity-7446955632802557952-gbVH) · [FY2023 CA awards (Caltrans PDF)](https://dot.ca.gov/-/media/dot-media/programs/local-assistance/documents/ss4a/fy-2023-planning-and-demonstration-grant-awards.pdf) · [Streetsblog, first SS4A grants](https://cal.streetsblog.org/2023/02/02/usdot-announces-first-grants-from-its-safe-streets-and-roads-for-all-program)
- OCTA: [E-Bikes page](https://octa.net/EBikes) · [E-Bike Safety Action Plan](https://octa.net/pdf/E-BikeSafetyActionPlan.pdf?n=1) · [Call for Projects](https://octa.net/programs-projects/programs/funding-programs/call-for-projects) · [competitive grant programs staff report](https://octa.legistar.com/gateway.aspx?M=F&ID=f91f71ed-66a6-4455-a722-e1fdf1fcb735.pdf) · [Mass Transit, BCIP 2016](https://www.masstransitmag.com/alt-mobility/press-release/12183448/orange-county-transportation-authority-octa-20-million-headed-to-boosting-bikeways-throughout-orange-county)
- Angels Baseball Foundation: [grants page](https://www.mlb.com/angels/community/baseball-foundation/grants) · [Instrumentl 990 report](https://www.instrumentl.com/990-report/angels-baseball-foundation-inc)
- Safe SPEEDS Act: [congress.gov text](https://www.congress.gov/bill/119th-congress/house-bill/7839/text) · [Huffman press release](https://huffman.house.gov/media-center/press-releases/reps-huffman-min-lawler-and-fitzpatrick-introduce-bipartisan-bill-to-improve-e-bike-safety) · [Upway status update](https://upway.co/blogs/news/safe-speeds-act-update-2026) · [Marin County release](https://www.marincounty.gov/news-releases/e-bike-safety-rules-sparked-marins-work-introduced-congress)

**Partners and stakeholders**
- OCDE: [newsroom](https://newsroom.ocde.us/what-parents-should-know-about-e-bikes-and-youth-safety-in-orange-county) · [program page (did not load)](https://www.ocde.us/divisions/educational-and-student-services/student-initiatives-partnerships-and-events/health-safety-and-prevention/e-bike-injury-prevention-safety)
- OC District Attorney: [buyback media advisory](https://ocdistrictattorney.gov/press/media-advisory-orange-county-district-attorney-todd-spitzer-to-hold-buy-back-safety-press-conference-with-the-orange-county-e-bike-injury-prevention-collaborative-california-office) · [Oct 21, 2026 release](https://ocdistrictattorney.gov/press/six-more-orange-county-parents-charged-with-child-endangerment-charges-in-connection-with-allowing-their-children-to-illegally-ride-e-motos) · [Oct 21, 2026 release (PDF)](https://ocdistrictattorney.gov/wp-content/uploads/2026/10/Six-More-Orange-County-Parents-Charged-with-Child-Endangerment-Charges-Final.pdf)
- Voice of OC: [Sept 2026, education, buybacks, infrastructure](https://voiceofoc.org/2026/09/education-buybacks-infrastructure-can-oc-curb-e-bike-deaths-and-injuries)
- Rady Children's and Safe Kids: [Rady study](https://care.choc.org/new-rady-childrens-led-e-bike-study-addresses-speed-related-trauma-risk-for-kids-and-teens) · [Safe Kids OC](https://www.safekids.org/coalition/safe-kids-orange-county-ca)
- ACMS: [Cypress staff report](https://public.destinyhosted.com/agenda_publish.cfm?id=29773&mt=ALL&get_month=5&get_year=2026&dsp=agm&seq=2968&rev=0&ag=374&ln=20810&nseq=2986&nrev=0&pseq=2995&prev=0) · [Orange agenda item](https://cityoforange.granicusideas.com/meetings/1619-orange-city-council/agenda_items/6a22105e7d7965681c004362-3-dot-4-agreement-with-all-city-management-services) · [OC Sheriff contract](https://ocagendaext.oc.gov/Web_Publisher_sam/Agenda09_27_2022_FILES/images/a22-000368.htm) · [Tustin](https://citizenportal.ai/articles/10120528/california/orange-county/tustin-city/council-approves-amendment-to-crossing-guard-contract-with-all-city-management-services)
- Fourth District PTA: [home](https://fourthdistrictpta.org) · [about](https://fourthdistrictpta.org/about) · [www home](https://www.fourthdistrictpta.org)
- OC Bicycle Coalition: [site](https://ocbike.org)
- Similar collaboratives: [Long Beach memo, Apr 7, 2026](https://www.longbeach.gov/globalassets/city-manager/media-library/documents/memos-to-the-mayor-tabbed-file-list-folders/2026/april-7--2026---status-update---e-bike-safety-initiative) · [Marin Bicycle Coalition](https://marinbike.org/news/marin-2026-bike-champion-gwen-froh)

**Policy**
- SB 1167: [KQED](https://www.kqed.org/news/12102184/california-cracks-down-on-e-motos-youth-e-bike-riders-with-new-laws) · [Digital Democracy](https://calmatters.digitaldemocracy.org/bills/b-32019) · [LegiScan Senate bill list](https://legiscan.com/CA/legislation?chamber=senate&type=bill)
- AB 2346: [Digital Democracy](https://calmatters.digitaldemocracy.org/bills/b-30097) · [leginfo version compare](https://leginfo.legislature.ca.gov/faces/billVersionsCompareClient.xhtml?bill_id=202520260AB2346) · [Assembly analysis](https://atrn.assembly.ca.gov/system/files/2026-04/ab-2346-wilson.pdf) · [Yahoo / Sacramento Bee](https://www.yahoo.com/news/politics/articles/california-e-bike-bill-could-214318347.html) · [Defense lawyer blog](https://www.californiacriminaldefenselawyerblog.com/california-e-bike-crimes-whats-new-in-2026-2027)
- AB 2595: [Digital Democracy](https://calmatters.digitaldemocracy.org/bills/b-30373) · [leginfo version compare](https://leginfo.legislature.ca.gov/faces/billVersionsCompareClient.xhtml?bill_id=202520260AB2595)
- AB 1569: [leginfo chaptered text](https://www.leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB1569) · [Digital Democracy](https://calmatters.digitaldemocracy.org/bills/b-29233) · [Assembly analysis](https://atrn.assembly.ca.gov/system/files/2026-04/1569.pdf) · [Streetsblog CA](https://cal.streetsblog.org/2026/04/22/group-of-e-bike-regulation-bills-advance-in-assembly)
- AB 2234 (San Diego pilot): [leginfo](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202320240AB2234) · [inewsource](https://inewsource.org/2026/03/24/ebike-crashes-injury-data-san-diego-county) · [Hulburt Law](https://www.hulburtlaw.com/resources/san-diego-e-bike-laws-and-regulations) · [Devoted Injury Lawyers glossary](https://devotedinjurylawyers.com/glossary/local-e-bike-rules)
- San Diego Unified permits: [Times of San Diego](https://timesofsandiego.com/education/2026/11/16/san-diego-unified-proposes-district-issued-permits-for-e-bikes)
- SB 956: [Digital Democracy](https://calmatters.digitaldemocracy.org/bills/b-33231) · [LegiScan](https://legiscan.com/CA/comments/SB956/2025)
- AB 2284: [LegiScan](https://legiscan.com/CA/comments/AB2284/2025)
- AB 1942: [Electric Bike Explorer](https://electricbikeexplorer.com/california-2026-ebike-laws-speed-power-safety)
- AB 2761 (secondary): [SideGuy Solutions](https://www.sideguysolutions.com/new-california-e-bike-laws-2027.html)
- District permit examples: [SVUSD](https://www.svusd.org/departments/student-support-services/student-services/e-bikes) · [Stacey MS (Westminster SD)](https://stacey.wsdk8.us/resources/ebike-course)
- 2027 outlook: [SF Bicycle Coalition](https://sfbike.org/news/hayes-promenade-approved-and-2027-legislative-priorities)
