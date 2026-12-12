# Existing datasets on student e-bike trouble in Orange County

*Research for Claude x Tavily Build Day. Checked 2026-12-12. Every claim links to its source. Anything we could not confirm on the page itself is marked **(unverified)**. Numbers marked "our query" are counts we pulled live from the state API on 2026-12-12. They are not published statistics, and they are a floor, not a total.*

## Summary

Some of the data the team hoped for does exist. The best single source is the CHP's **California Crash Reporting System (CCRS)** on data.ca.gov. It covers 2016–2026, refreshes daily and is queryable by SQL, and it has an e-bike vehicle code (91), a scooter/motorboard code (94), rider age, crash time and, for most records, latitude and longitude. Our query found **390 Orange County crashes with an e-bike party in 2025 (120 with a rider aged 10–17)**. About **half to two-thirds of the youth e-bike crashes fall in the 7–9 am and 2–5 pm hours** (no weekday filter applied). Around it sit useful but weaker sources:
- UC Berkeley's TIMS, which geocodes the same records and already maps crashes around schools, though not by e-bike.
- National ER injury estimates with free-text narratives (CPSC NEISS), which have had a dedicated e-bike product code since 2024.
- Trauma-center counts from CHOC/Rady Children's and Providence Mission.
- A few city dispatch feeds. Santa Ana publishes six months of CAD incidents, and Costa Mesa maps calls by block.
- Authoritative school points and district boundaries from the California Department of Education (CDE).

**The honest gaps:**
- Coding of code 91 varies wildly between agencies. In 2025 Santa Ana coded 10 e-bike crashes against 205 bicycle crashes, and Laguna Beach coded none.
- About a quarter of OC e-bike crash records have no coordinates.
- Hospital data records where the patient lives, not where the crash happened, and public hospital data products are aggregated.
- The near-miss, nuisance and behavior layer of the pyramid sits in police dispatch logs that almost no city publishes.
- **Nobody counts how many students ride, where or how.** Without that exposure data, no one can say whether a permit program changed anything.

---

## Inventory

Usefulness rates each source for *OC school districts* that want to know where and when students get into trouble on the way to school.

| Dataset | Owner | What it covers | E-bike specific? | Location & time detail | Access (link / API) | Freshness | Usefulness for OC schools | Caveats |
|---|---|---|---|---|---|---|---|---|
| **CCRS** (Crashes, Parties, InjuredWitnessPassengers) | California Highway Patrol | Police-reported crashes statewide, 2016–2026 ([dataset](https://data.ca.gov/dataset/ccrs)) | **Yes.** Party vehicle code 91 = e-bike, 93 = e-board, 94 = scooter/motorboard ([our query](#q1)) | Lat/lon (often missing), streets, date + minute, city, county code ([data dictionary](https://data.ca.gov/@california-highway-patrol/ccrs/r/b8ce0ca4-b4e9-490d-b4d1-1f4ec48cbefb)) | CSV + CKAN DataStore SQL API (tested, see below) | Portal says daily; files updated Dec 9–10, 2026 ([package_show](https://data.ca.gov/api/3/action/package_show?id=ccrs)) | **High** | Agency coding varies; solo falls under-reported; recent year incomplete; ~25% of OC e-bike crashes lack coordinates ([our query](#q3)) |
| **TIMS** (SWITRS Query & Map, GIS Map, Safe Routes to School Map) | UC Berkeley SafeTREC | Geocoded SWITRS fatal and injury crashes ([TIMS tools](https://tims.berkeley.edu/tools/visualization.php)) | Partly. Raw data carries CHP vehicle type 91/93/94 ([codebook](https://tims.berkeley.edu/help/crashdata/switrs-codebook.php)). The school map filters only by ped/bike mode, severity and years ([SRTS help](https://tims.berkeley.edu/help/tools/analysis/srts-viewer.php)) | SafeTREC's own geocode (POINT_X/Y) plus officer GPS ([geocoding](https://tims.berkeley.edu/help/crashdata/switrs-geocoding.php)); 0.25/0.5-mile school buffers | Free account; CSV export ([TIMS](https://tims.berkeley.edu)) | 2024 final, 2025–26 provisional as of Sep 2026 ([TIMS home](https://tims.berkeley.edu)) | **Medium** | No e-bike filter in the school map; injury crashes only; last 10 years only ([about](https://tims.berkeley.edu/about.php)) |
| **Street Story** | UC Berkeley SafeTREC | Crowdsourced crashes, near misses, hazards and safe places, anywhere in CA ([Street Story](https://safetrec.berkeley.edu/tools/street-story-platform-community-engagement)) | Not confirmed **(unverified)** | Map points; date filter; can overlay SWITRS fatal/serious crashes ([same page](https://safetrec.berkeley.edu/tools/street-story-platform-community-engagement)) | Public reports, downloadable maps/tables ([same page](https://safetrec.berkeley.edu/tools/street-story-platform-community-engagement)) | Live | **Low–Medium** (OC volume unknown) | Ages 13+ only, self-selected reporters; the OC city report page renders dynamically, so we could not read counts |
| **OTS Crash Rankings** | CA Office of Traffic Safety | City and county rankings by crash type, from SWITRS ([method](https://www.ots.ca.gov/media-and-research/crash-rankings)) | No. "Bicyclists" and "Bicyclists <15" only | City-year totals | Web pages per city-year | Example pages for 2023 exist ([Riverside 2023](https://www.ots.ca.gov/rankings/riverside-2023)) (search snippet) | **Low** | Victim counts, not crash locations; incorporated cities only |
| **SHSP Crash Data Dashboard** | Caltrans | Fatal and serious-injury crashes, last 10 years, from finalized FARS + SWITRS ([Caltrans SHSP](https://dot.ca.gov/programs/safety-programs/shsp)) | No e-bike filter found **(unverified)** | Filters by county, city, crash time, party/victim demographics ([same](https://dot.ca.gov/programs/safety-programs/shsp)) | Dashboard | Finalized years only | **Low** | Severe crashes only; lags |
| **FARS** | NHTSA | U.S. traffic deaths | Since 2022, e-bike riders are non-motorists with new Device Type / Motorization fields ([FARS manual](https://rosap.ntl.bts.gov/view/dot/89797/dot_89797_DS1.pdf)) | Crash-level location | Annual files | Through 2024 ([manual title](https://rosap.ntl.bts.gov/view/dot/89797/dot_89797_DS1.pdf)) | **Low** | Fatal only. Single-vehicle e-bike crashes are no longer captured from 2022 ([same](https://rosap.ntl.bts.gov/view/dot/89797/dot_89797_DS1.pdf)) |
| **NEISS** | U.S. Consumer Product Safety Commission | National sample of ER visits linked to products ([NEISS](https://www.cpsc.gov/Research--Statistics/NEISS-Injury-Data)) | **Yes.** 5045 e-bikes (from 2024); 5022 powered scooters, 5025 hoverboards/powered skateboards (from 2020) ([comparability table](https://www.cpsc.gov/s3fs-public/2024-Comparability-Table.pdf?VersionId=KMM3HniH2eCRV5FMMVU5yidJX5tKRZfa)) | No geography beyond the national level; place type (e.g., street) and treatment date ([query builder](https://www.cpsc.gov/Research--Statistics/NEISS-Injury-Data/Instructions-for-Using-the-NEISS-Estimates-Query-Builder)) | Query builder + case download with narratives ([same](https://www.cpsc.gov/Research--Statistics/NEISS-Injury-Data/Instructions-for-Using-the-NEISS-Estimates-Query-Builder)) | Annual | **Medium** (stories and age patterns, not OC maps) | National estimate only; e-bikes went under 3215 "mopeds or power-assisted cycles" before 2024 |
| **HCAI ED and inpatient data** | CA Dept. of Health Care Access and Information | Every ED encounter, including patient ZIP and external-cause codes ([HCAI ED](https://hcai.ca.gov/data/healthcare-utilization/emergency-department)) | Possible via ICD-10-CM e-bike codes (see below) | Patient residence ZIP and county, not crash site | Public products are aggregated; patient-level Limited Data Sets go only to hospitals and local health departments ([HCAI LDS](https://hcai.ca.gov/data/request-data/limited-data-request-information)) | 2025 is the latest year ([same](https://hcai.ca.gov/data/request-data/limited-data-request-information)) | **Low** directly; **Medium** via OC Health Care Agency | Public external-cause counts are statewide; county files don't carry cause ([HCAI ED](https://hcai.ca.gov/data/healthcare-utilization/emergency-department)) |
| **CDPH EpiCenter** | CA Dept. of Public Health | Injury deaths, hospitalizations and ED visits by cause ([EpiCenter](https://skylab4.cdph.ca.gov/epicenter)) | Not separately. CDC's injury matrix puts e-bike ICD codes in "pedal cyclist, other" ([CDC matrix notes](https://ftp.cdc.gov/pub/health_statistics/nchs/injury/tools/Tech%20Notes%20-%20Changes%20to%20the%20matrix%2002032025.pdf)) | County of residence ([EpiCenter](https://skylab4.cdph.ca.gov/epicenter)) | Web query | Update log lists 2023 ED and hospital data added in 2025 ([updates](https://skylab4.cdph.ca.gov/epicenter/_w_1368e67b)) (search snippet; newer years unverified) | **Low** | Our inference: e-bike visits are likely mixed into the cyclist category |
| **CMOD (Crash Medical Outcomes Data)** | CDPH, with OTS funding | Links crash reports to medical outcomes ([OTS data sources](https://www.ots.ca.gov/data-sources)) | Unknown | Unknown | Ask CDPH | Unknown | **Low** for Build Day | Not public as a download **(unverified)** |
| **CHOC / Rady Children's Health OC trauma counts** | Hospital | E-bike trauma patients: 1 in 2021, 125 in 2024, 201 in 2025 ([CHOC](https://care.choc.org/new-rady-childrens-led-e-bike-study-addresses-speed-related-trauma-risk-for-kids-and-teens)) | Yes | Hospital-level; top patient cities were HB, Irvine, Santa Ana, Orange and Newport Beach (2019–24) ([ABC7](https://abc7.com/post/childrens-hospital-orange-county-seeing-most-bike-injuries-huntington-beach-irvine-santa-ana-newport/15961575)) | Press releases only | Annual | **Medium** (pitch) | No crash locations; one hospital |
| **Providence Mission Hospital** | Hospital | 136 e-bike injuries Jan–Sep 2026 vs 94 a year earlier ([KTLA](https://ktla.com/news/orange-county/e-bike-injuries-jump-45-at-orange-county-hospital-as-officials-warn-parents)) | Yes | Hospital-level | Press only | Ad hoc | **Medium** (pitch) | Same |
| **OC EMS trauma registry and OC-MEDS** | OC Health Care Agency, EMS | 4 OC trauma centers (+1 in Long Beach) report to the registry, NTDB and the state EMS Authority ([OC EMS PRQ](https://www.ochealthinfo.com/sites/hca/files/import/data/files/95123.pdf)) | Unknown | Likely incident addresses in EMS records **(unverified)** | Not public | — | **Medium** if partnered | Needs a data agreement |
| **OC E-Bike Injury Prevention Collaborative** | OCDE + OC Health Care Agency (since 2024) ([OCDE](https://newsroom.ocde.us/what-parents-should-know-about-e-bikes-and-youth-safety-in-orange-county)) | Countywide coalition of hospitals, police and schools | — | — | No public dataset found | — | **Partner, not a dataset** | The DA's "number one reason for child ER admissions" claim has no published dataset behind it ([OCDA](https://ocdistrictattorney.gov/press/media-advisory-orange-county-district-attorney-todd-spitzer-to-hold-buy-back-safety-press-conference-with-the-orange-county-e-bike-injury-prevention-collaborative-california-office)) |
| **Santa Ana police CAD incidents** | City of Santa Ana | Six months of CAD incidents, both public calls and officer-initiated ([Santa Ana](https://santa-ana.gov/police-incidents)) | Depends on incident types **(unverified; CSV did not open)** | Date/time, type, priority, location ([same](https://santa-ana.gov/police-incidents)) | CSV ([link](https://santaana.openbook.questica.com/api/CSV/e504bbcd-065a-473a-8168-b791d8f78847/link)) | Rolling 6 months | **High** for a Santa Ana pilot | Location precision unknown |
| **Costa Mesa Police Incidents Viewer** | City of Costa Mesa | Police and fire calls for the last 24 hours to 14 days ([city news](https://www.costamesaca.gov/Home/Components/News/News/4519/40)) | Call type only | City block, time, call type; ~30-min delay ([same](https://www.costamesaca.gov/Home/Components/News/News/4519/40)) | Esri web map ([viewer](https://apps.costamesaca.gov/gismaps1/apps/experiencebuilder/experience?id=906826b049794ca493700acc0f2e91ac)) | Live | **Medium** | No bulk history; would need daily scraping |
| **Fullerton Calls For Service** | Fullerton PD | Calls-for-service search app ([Fullerton](https://www.cityoffullerton.com/government/departments/police/information/calls-for-service)) | Unknown | Unknown (app is dynamic) | Web app | Unknown | **Low–Medium** | Could not read the contents |
| **Anaheim open data** | City of Anaheim | Arrest logs, crime mapping, "Anaheim Anytime" service requests (2017 listing) ([listing](https://local.anaheim.net/images/articles/junar/ODPortalDatasetListing.pdf)) | No | Varies | Portal | 2017 listing; current status **(unverified)** | **Low** | The calls-for-service page did not load **(unverified)** |
| **HB micromobility nuisance calls** | Huntington Beach PD | 1,300+ micromobility nuisance calls since May 2023, from traffic violations to near misses ([HB city](https://www.huntingtonbeachca.gov/news_detail_T4_R419.php)) | Yes, in dispatch | In the CAD system; not published | CPRA request | — | **High** if obtained | Exists as a count in a press release, not as data |
| **Any OC police CAD, via public records request** | Each police department / OC Sheriff | Time, substance and location of all calls must be disclosed ([Gov. Code 7923.615](https://codes.findlaw.com/ca/government-code/gov-sect-7923-615)) | Depends on call codes | Address or block, time | CPRA request; electronic format on request ([RCFP](https://www.rcfp.org/open-government-guide/california)) | Request-dependent | **High** | Takes weeks; codes differ by agency |
| **RidePermit registry** | Private vendor | Student e-bike registration; schools and SROs can log incidents ([Voice of OC](https://voiceofoc.org/2026/08/e-bike-safety-registry-launches-in-orange-county-looks-to-partner-with-schools-police)) | Yes | Per student, so very sensitive | Private | Since July 2026 | **Medium** as a future partner | Individual-level data; must not enter our public views |
| **Strava Metro** | Strava | De-identified, aggregated bike and walk trips ([Strava Metro](https://metro.strava.com)) | Not confirmed **(unverified)** | Street segments, time bins **(unverified)** | Free for approved partners ([same](https://metro.strava.com)) | Ongoing | **Low–Medium** | Our inference: users skew adult and recreational; few middle-schoolers |
| **BikeMaps.org** | Univ. of Victoria SPAR lab | Global crowdsourced collisions, near misses, hazards and thefts ([PMC paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC4378118)) | No | Point and time | Dashboard ([vis](https://bikemaps.org/vis)); bulk download **(unverified)** | Live | **Low** (OC volume likely tiny) | Skews toward younger, tech-savvy adults ([Findings](https://findingspress.org/article/142431-predictors-of-biking-behavior-changes-after-a-safety-incident)) |
| **OpenStreetMap bike infrastructure** | OSM community | Cycleways (`highway=cycleway`), on-street lanes and tracks (`cycleway=lane/track`) ([OSM wiki](https://wiki.openstreetmap.org/wiki/Key:cycleway)) | — | Street geometry | Overpass / extracts | Continuous | **Medium** (context: sidewalk riding next to roads with no bike lane) | Completeness varies |
| **CDE Public Schools and Districts file** | California Dept. of Education | Every public school, with CDS code, grade span and coordinates ([file structure](https://www.cde.ca.gov/ds/si/ds/fspubschls.asp)) | — | School lat/lon | XLSX/TXT ([downloads](https://www.cde.ca.gov/ds/si/ds/pubschls.asp)) | Live ("real-time") | **High** | Some coordinates offset, per TIMS ([SRTS help](https://tims.berkeley.edu/help/tools/analysis/srts-viewer.php)) |
| **CA School District Areas 2025-26** | CDE | Authoritative district boundaries, with a DistrictType field ([data.ca.gov](https://data.ca.gov/@california-department-of-education/california-school-district-areas-2025-26)) | — | Polygons | Shapefile/GeoJSON/CSV ([catalog](https://catalog.data.gov/dataset/california-school-district-areas-2025-26)) | 2025-26 school year | **High** | Elementary and high districts overlap |
| **NCES EDGE district boundaries** | U.S. Dept. of Education | National composite district boundaries ([EDGE](https://nces.ed.gov/programs/edge/geographic/districtboundaries)) | — | Polygons | Shapefile | Annual | **Medium** (CDE layer is better for CA) | Large files |
| **National Center for SRTS Student Travel Tally / Parent Survey** | National Center for Safe Routes to School (FHWA-funded) | Standardized mode-to-school tallies; used by ~12,800 schools by 2015 ([FHWA](https://www.fhwa.dot.gov/environment/safe_routes_to_school/resources/ten_year_report/fhwahep16004.pdf)) | E-bike category not confirmed **(unverified)** | School-day level | Per-school reports | Varies by school | **Medium** (a ready-made exposure instrument) | Few OC schools may use it **(unverified)** |
| **Caltrans Active Transportation Count Dataset** | Caltrans | Hourly bike and pedestrian counts at pilot sites on state highways since 2023 ([data.ca.gov](https://data.ca.gov/@caltrans/at-count-dataset)) | No | Site lat/lon, hour | CSV 2023–2025 | Updated Oct 2026 | **Low** (PCH aside) | State highways only; incomplete coverage ([same](https://data.ca.gov/@caltrans/at-count-dataset)) |

---

## CCRS in detail

### What is there

- **Owner and refresh:** The California Highway Patrol publishes CCRS under a public-domain licence. The portal lists the frequency as daily, and the page showed "last updated December 12, 2026" ([dataset page](https://data.ca.gov/dataset/ccrs)).
- **Tables and years:** There are 34 resources: a "Raw Data Template" DOCX plus three CSVs per year for **2016 through 2026**: `Crashes_YYYY`, `Parties_YYYY` and `InjuredWitnessPassengers_YYYY` ([package_show API](https://data.ca.gov/api/3/action/package_show?id=ccrs)). Example sizes: Crashes_2025 has 402,704 rows, Parties_2025 has 785,560 rows and InjuredWitnessPassengers_2025 has 483,298 rows ([same](https://data.ca.gov/api/3/action/package_show?id=ccrs)).
- **Resource IDs**, from [package_show](https://data.ca.gov/api/3/action/package_show?id=ccrs):

| Year | Crashes | Parties | InjuredWitnessPassengers |
|---|---|---|---|
| 2026 | `b8ce0ca4-b4e9-490d-b4d1-1f4ec48cbefb` | `348a4266-bbb6-439f-b6c7-0018cc79f0fe` | `bbe0c38e-d0eb-4152-86e2-0b0895e66ba9` |
| 2025 | `9f4fc839-122d-4595-a146-43bc4ed16f46` | `07701a08-4f29-418f-9066-34f19d913ca7` | `10184ea3-7411-42d8-87a6-17039b58f04b` |
| 2024 | `f775df59-b89b-4f82-bd3d-8807fa3a22a0` | `93892d36-017b-4a2a-bc0b-f1f385060b96` | `a36a0078-d7e1-4244-8337-0a59433c9b84` |
| 2023 | `436642c0-cd04-4a4c-b45e-564b66437476` | `84376be5-548b-44e3-8ebc-73e8a2ca9945` | `1dfc36fa-a5dd-4616-b9b0-ff55699e299a` |
| 2022 | `7828780b-117b-455e-9275-986ad3ffde50` | `9ef51178-51cb-4939-9344-2d0907740580` | `2d9e8bef-d5a2-402e-82eb-6386ad4d09f7` |
| 2021 | `d08692e2-6d36-487e-bca0-28cd127a626f` | `754fe00c-f3bf-4f2f-80d0-ed4aa7b89b77` | `616a9850-27cb-4012-b6e7-90a2e495900a` |
| 2020 | `a2e0605d-0695-4bce-806d-4d0dda7ace68` | `ebfed5da-82d6-4af2-bf40-b9516d7935a9` | `459a4ce9-2a2a-4c50-a3fc-cfd6d4cbfa6e` |
| 2019 | `2b4c7d03-e684-435e-80da-17935de9499f` | `1a06775e-7d4a-4574-b3d4-f815d02d236a` | `8ad780b4-0a05-4258-a461-57254888eb1a` |
| 2018 | `a4b57216-5110-43d3-884c-d95366b19158` | `42f3f3d1-c130-4ebc-9536-98bf7880b0b9` | `ca547c12-f64d-4b6a-8f25-7075f6d6ec0b` |
| 2017 | `4784664d-b7cf-4427-af25-7c7307bad56c` | `e8c625e8-674a-49f2-abe9-405267613045` | `fcb4f72e-db37-4379-8b78-25aad557d6cb` |
| 2016 | `3d5f2586-cf68-4213-aa1c-60df37399d10` | `2e8e3d81-4615-4b8e-ab7f-408f10f64bba` | `ea0bb73d-c41c-4d15-8a88-0c2a51fcd33a` |

### How to download

- **CSV URL pattern**, from the `url` field in [package_show](https://data.ca.gov/api/3/action/package_show?id=ccrs):
  `https://publish.data.ca.gov/dataset/80c6a49d-c6b3-40ba-86d8-379c9741b4be/resource/<RESOURCE_ID>/download/<name>.csv`
  For example, `.../resource/9f4fc839-122d-4595-a146-43bc4ed16f46/download/crashes_2025.csv`. The files are roughly 50–250 MB each.
- **CKAN DataStore API.** Every CSV is loaded into the DataStore ([`datastore_active: true`](https://data.ca.gov/api/3/action/package_show?id=ccrs)). The resource pages list these endpoints ([Parties_2026 page](https://data.ca.gov/@california-highway-patrol/ccrs/r/348a4266-bbb6-439f-b6c7-0018cc79f0fe)):
  - `https://data.ca.gov/api/3/action/datastore_search?resource_id=<ID>&limit=5`
  - `https://data.ca.gov/api/3/action/datastore_search_sql?sql=<URL-encoded SQL>`. The table name is the resource ID in double quotes.
  - OData: `https://publish.data.ca.gov/datastore/odata3.0/<ID>?$top=5`
- **We tested the SQL endpoint on 2026-12-12, and it works.** It handled a JOIN between the Crashes and Parties tables, `COUNT(DISTINCT …)`, `CASE`, numeric `WHERE` and `CAST(… AS INTEGER)` ([queries below](#queries-we-ran)).
  - Two kinds of query **failed through our fetch tool**: queries with single-quoted string literals (e.g. `WHERE "IsDeleted" = 'False'`) and `EXTRACT(HOUR FROM …)`.
  - These may be failures of the tool rather than of the API, or the portal may block some functions **(unverified)**. Test them from Python first.
  - **Workaround:** filter on numeric columns only (`County Code`, `Vehicle1TypeId`, `StatedAge`), use `CAST("Crash Time Description" AS INTEGER)/100` for the hour, and apply string filters on the client side.

### Field names that matter

Join on `Crashes."Collision Id"` (with a space) = `Parties."CollisionId"` = `InjuredWitnessPassengers."CollisionId"`. Victims link to their party through `PartyNumber`. Field lists come from the data dictionaries on the [Crashes_2026](https://data.ca.gov/@california-highway-patrol/ccrs/r/b8ce0ca4-b4e9-490d-b4d1-1f4ec48cbefb), [Parties_2026](https://data.ca.gov/@california-highway-patrol/ccrs/r/348a4266-bbb6-439f-b6c7-0018cc79f0fe) and [InjuredWitnessPassengers_2023](https://data.ca.gov/@california-highway-patrol/ccrs/r/1dfc36fa-a5dd-4616-b9b0-ff55699e299a) pages.

- **Crashes:**
  - `Collision Id`
  - `Crash Date Time`: local time, no offset, e.g. `2026-01-09T09:47:00` ([sample row](#q8))
  - `Crash Time Description`: text "HHMM"
  - `Day Of Week`, `City Name`, `City Code`, `County Code`
  - `Latitude`, `Longitude`
  - `PrimaryRoad`, `SecondaryRoad`, `SecondaryDistance`, `SecondaryDirection`
  - `NumberInjured`, `NumberKilled`
  - `Collision Type Description`, `Primary Collision Factor Violation`, `LightingDescription`
  - `IsDeleted`, `Is Preliminary`, `Report Version`
- **Parties:**
  - `PartyNumber`, `PartyType` (e.g. "Bicyclist")
  - `IsAtFault`, `StatedAge`
  - `Vehicle1TypeId`, `Vehicle1TypeDesc`, `Vehicle1Make`, `Vehicle1Model`, plus a `Vehicle2…` set
  - `SpeedLimit`, `MovementPrecCollDescription`
  - `SafetyEquipmentDescription` (helmet use is likely here **(unverified)**)
- **InjuredWitnessPassengers:**
  - `StatedAge`, `ExtentOfInjuryCode`, `InjuredPersonType`
  - `IsWitnessOnly`, `IsPassengerOnly`, `SafetyEquipmentDescription`, `PartyNumber`

### Vehicle codes (confirmed from the live data)

We grouped all 2026 party rows by `Vehicle1TypeId` and `Vehicle1TypeDesc` ([our query](#q1)). TIMS's SWITRS codebook gives matching labels for the CHP vehicle-type field ([TIMS codebook](https://tims.berkeley.edu/help/crashdata/switrs-codebook.php)).

| Code | CCRS description (live data) | TIMS codebook label | Use |
|---|---|---|---|
| **91** | ElectricBicycles | Electric Bicycle (Class 1, 2, 3) | `vehicle: ebike` |
| **94** | GoPedZipElectricScooterAndMotorboard | Motorized Transportation Device | `vehicle: scooter` |
| **93** | ElectricallyMotorizedBoards | Electrically Motorized Board | scooter-like |
| 4 | Bicycle | Bicycle | comparison / possible miscoded e-bikes |
| 5 | MotorizedBicycle | Motorized Bicycle | possible e-bike or e-moto |
| 3 | MotorDrivenCycleScooter15HpOrLess | Motor-Driven Cycle (<15 hp) | possible e-moto |
| 90 | OffHighwayElectricMotorcycle | — | possible e-moto |

The 91 and 94 codes match the published analyses ([SJSU/MTI](https://transweb.sjsu.edu/sites/default/files/2423-Agrawal-Electric-Bicycle-Safety-Data-Policy.pdf), [North County methods](https://devotedinjurylawyers.com/research/north-county-e-bike-crashes/methods.pdf)). Treating codes 3, 5 and 90 as "possible e-moto" is **our inference**, not a CHP definition. We could not open the Raw Data Template DOCX to cross-check **(unverified)**.

### County, coordinates, age

- **Orange County = `County Code` 30** (numeric). Filtering 2026 crashes on 30 returns only OC's 34 cities plus "Unincorporated" ([our query](#q2)).
- **Lat/lon coverage varies by city.** For all 2026 crashes, Irvine has 1,796 of 1,886 records with coordinates and Costa Mesa 1,099 of 1,163. Laguna Beach has only 33 of 529, La Habra 3 of 303, Cypress 2 of 228 and Yorba Linda 5 of 200 ([our query](#q2)). For OC e-bike crashes in 2025, 291 of 390 have coordinates ([our query](#q3)).
  - **Fallback:** geocode `PrimaryRoad` + `SecondaryRoad` + offset, or use TIMS's SafeTREC geocode. TIMS matches records to intersections by primary road, secondary road, county and city, then applies the officer's offset ([TIMS geocoding](https://tims.berkeley.edu/help/crashdata/switrs-geocoding.php)).
- **Age:** `Parties.StatedAge` and `InjuredWitnessPassengers.StatedAge`. Some agencies send no party ages at all. In San Diego County, Oceanside PD and the Sheriff were examples ([North County methods](https://devotedinjurylawyers.com/research/north-county-e-bike-crashes/methods.pdf)).

### What our queries found for Orange County (floor counts, not published statistics)

- **2025:** 390 crashes had an e-bike (91) party. In 120 of them the e-bike rider was 10–17, and 291 have coordinates. 112 crashes had a code-94 party, 18 of them with a rider aged 10–17 ([our query](#q3)).
- **2026 to date** (file updated Dec 9): 488 crashes had an e-bike party and 116 a code-94 party. There were 147 e-bike party rows aged 10–17 ([our query](#q4)), in 143 distinct crashes ([our query](#q5)).
- **Time of day for e-bike crashes with a rider aged 10–17:**
  - 2026: 92 of 143 (64%) fell in hours 7–8 or 14–16 ([our query](#q5)).
  - 2025: 62 of 120 (52%) fell in the same hours ([our query](#q6)).
  - These hour bins are a little wider than the DATA.md commute windows, and we did not filter to weekdays.
  - An hour value of "25" appears in both years, so some time fields are bad.
- **Coding varies by city (2025: e-bike-coded crashes / bicycle-coded crashes):**

  | City | E-bike (91) | Bicycle (4) |
  |---|---|---|
  | Santa Ana | 10 | 205 |
  | Anaheim | 12 | 111 |
  | Garden Grove | 2 | 88 |
  | Laguna Beach | 0 | 18 |
  | Huntington Beach | 88 | 116 |
  | Irvine | 60 | 92 |
  | Newport Beach | 65 | 52 |

  Source: [our query](#q7). Westminster shows only 1 bicycle crash, which suggests incomplete submission from some agencies **(our inference)**.
- `IsDeleted` was **not** filtered in these counts, because string filters failed in our tool. Drop rows where `IsDeleted = "True"` on the client side.

### Sample query (row-level, ready for `pipelines/crashes.py`)

```python
import requests
from datetime import datetime

CRASHES = "9f4fc839-122d-4595-a146-43bc4ed16f46"   # Crashes_2025
PARTIES = "07701a08-4f29-418f-9066-34f19d913ca7"   # Parties_2025
SQL = f'''
SELECT c."Collision Id", c."Crash Date Time", c."Crash Time Description", c."City Name",
       c."Latitude", c."Longitude", c."PrimaryRoad", c."SecondaryRoad",
       c."NumberInjured", c."NumberKilled", c."IsDeleted", c."Is Preliminary",
       p."PartyNumber", p."PartyType", p."Vehicle1TypeId", p."StatedAge", p."IsAtFault"
FROM "{CRASHES}" c JOIN "{PARTIES}" p ON c."Collision Id" = p."CollisionId"
WHERE c."County Code" = 30 AND p."Vehicle1TypeId" IN (91, 93, 94)
'''
r = requests.get("https://data.ca.gov/api/3/action/datastore_search_sql",
                 params={"sql": SQL}, timeout=180)
rows = [x for x in r.json()["result"]["records"] if x["IsDeleted"] != "True"]
for x in rows:
    t = datetime.fromisoformat(x["Crash Date Time"])
    x["minor_party"] = x["StatedAge"] is not None and 10 <= x["StatedAge"] <= 17
    x["in_commute_window"] = t.weekday() < 5 and (
        (7*60 <= t.hour*60+t.minute <= 8*60+45) or (14*60 <= t.hour*60+t.minute <= 16*60+30))
    del x["StatedAge"]   # privacy: keep only the boolean (DATA.md crashes.json)
```

- A smaller version of this query (`LIMIT 3`) ran successfully against the 2026 tables ([our query](#q8)).
- CKAN usually caps the rows a SQL call returns **(portal limit unverified)**. OC returns about 500 rows per year, so a single call should be enough.
- AGENTS.md warns that data.ca.gov may be unreachable from cloud sandboxes. If so, run this on a laptop.
- **Privacy:**
  - Store only `minor_party`, never exact ages.
  - Drop the gender and race fields.
  - Never join to the news layer in a way that could re-identify a child.

### Known caveats

1. **Coding is inconsistent.**
   - Code 91 does not record the e-bike class, and some "e-bikes" are likely e-motorcycles. Coding varies by agency ([North County methods](https://devotedinjurylawyers.com/research/north-county-e-bike-crashes/methods.pdf); OC example [above](#q7)).
   - A UC San Diego study of 2018–2024 data found most e-bike cases through brand/model text rather than code 91 alone. Of 4,035 e-bike cases, 2,756 were identified only by brand or model ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13384186)).
   - **Recommendation:** also text-match `Vehicle1Make` and `Vehicle1Model`.
2. **Police-reported only.** Solo falls and crashes away from public roads are under-represented ([North County methods](https://devotedinjurylawyers.com/research/north-county-e-bike-crashes/methods.pdf)).
3. **Lag and partial years.** CHP data entry typically lags 12–18 months, and provisional years grow over time ([TIMS SWITRS help](https://tims.berkeley.edu/help/crashdata/switrs.php)). Some agencies' reports can be missing for months; Sheriff reports for Jan–May 2025 were missing in San Diego County ([North County methods](https://devotedinjurylawyers.com/research/north-county-e-bike-crashes/methods.pdf)). OC equivalents are **unverified**.
4. **Missing coordinates** for about 25% of OC e-bike crashes, concentrated in certain cities ([our query](#q2)).
5. **Bad values**, such as an hour of "25" ([our query](#q5)).
6. **No exposure denominator.** Population is not exposure ([North County methods](https://devotedinjurylawyers.com/research/north-county-e-bike-crashes/methods.pdf)).

---

## Other sources: key details

### Crash and injury
- **TIMS:**
  - TIMS has posted CHP's latest extract each quarter ([SWITRS help](https://tims.berkeley.edu/help/crashdata/switrs.php)). It offers only the last 10 years of final data plus recent provisional data ([about](https://tims.berkeley.edu/about.php)).
  - Its Safe Routes to School Crash Map Viewer uses CDE school locations and 0.25/0.5-mile buffers. It exports the crash list to CSV ([SRTS help](https://tims.berkeley.edu/help/tools/analysis/srts-viewer.php)).
  - The raw data includes CHP vehicle type, with code 91 listed as Electric Bicycle (Class 1, 2, 3) ([codebook](https://tims.berkeley.edu/help/crashdata/switrs-codebook.php)). Whether the point-and-click party filter exposes 91 is **unverified**.
  - A Sep 2026 TIMS news item mentions "School Boundaries"; we saw the title only **(unverified)** ([TIMS home](https://tims.berkeley.edu)).
- **Street Story:** Free, anonymous, for Californians 13 and older. It records crashes, near misses, hazards and safe places, and the maps and tables can be downloaded ([SafeTREC](https://safetrec.berkeley.edu/tools/street-story-platform-community-engagement)). A custom-boundary feature lets an agency draw its own area ([same](https://safetrec.berkeley.edu/tools/street-story-platform-community-engagement)). This is the closest existing tool to our community layer, so the team should position our tool against it.
- **FARS:** Starting with 2022 data, motorized bicycles are not motor vehicles. Their riders are coded as non-motorists, using the new `DEVTYPE` and `DEVMOTOR` elements ([FARS manual](https://rosap.ntl.bts.gov/view/dot/89797/dot_89797_DS1.pdf)).
- **NTSB (2022)** named three gaps: e-scooter and e-bike codes in police crash data, e-bike coding in injury surveillance, and trip data to measure risk ([NTSB SRR-22-01](https://www.ntsb.gov/safety/safety-studies/Documents/SRR2201.pdf)).

### Health
- **NEISS product codes** ([comparability table](https://www.cpsc.gov/s3fs-public/2024-Comparability-Table.pdf?VersionId=KMM3HniH2eCRV5FMMVU5yidJX5tKRZfa)):
  - From Jan 2024: **5045** e-bikes and **5046** power-assisted cycles not classified elsewhere. Together these replace **3215** "mopeds or power-assisted cycles," which ran from 1978 to 2023.
  - From Jan 2020: **5022** powered scooters, 5023 unpowered scooters, 5024 unspecified scooters and **5025** hoverboards and powered skateboards.
  - Bicycles are 5040.
- **NEISS query builder:** It covers the most recent 20 years. Case downloads include a narrative and the location of the incident ([CPSC](https://www.cpsc.gov/Research--Statistics/NEISS-Injury-Data/Instructions-for-Using-the-NEISS-Estimates-Query-Builder)). The sample is about 100 hospitals ([NEISS FAQ](https://www.cpsc.gov/Research--Statistics/NEISS-Injury-Data/Neiss-Frequently-Asked-Questions)) (search snippet).
- **CPSC estimates:**
  - About 59,200 ED visits for e-bikes in 2024.
  - For 2017–2024: 155,200 for e-bikes, 380,000 for e-scooters and 163,300 for self-balancing scooters ([CPSC 2017–2024 report](https://www.cpsc.gov/s3fs-public/Micromobility_Products-Related_Deaths_Injuries_and_Hazard_Patterns_2017-2024.pdf)).
- **ICD-10-CM e-bike and e-scooter codes now exist:**
  - **E-bikes:** codes for e-bike riders sit inside V20–V29 (e.g. V20.01, V28.01, V28.31). The category added the inclusion terms "electric bicycle," "e-bike" and "e-bicycle" in the FY2023 update ([AAPC](https://www.aapc.com/blog/88525-get-specific-when-coding-e-bike-injuries); [CDC proposal](https://www.cdc.gov/nchs/icd/Sept2021-TopicPacket.pdf)). They took effect 10/1/2022 ([NYC DDC slides](https://www.nyc.gov/assets/ddc/downloads/town-and-gown/VisionZeroPartVI/2_Jonathan-FromInjurytoCoding.pdf)).
  - **E-scooters:** V00.84x covers standing micro-mobility conveyances, e.g. V00.841 "fall from standing electric scooter." These came in a set of micromobility codes implemented 10/1/2020 ([same slides](https://www.nyc.gov/assets/ddc/downloads/town-and-gown/VisionZeroPartVI/2_Jonathan-FromInjurytoCoding.pdf)).
  - **Caveat:** CDC's injury matrix maps e-bike rider codes to "Pedal cyclist, other" ([CDC matrix notes](https://ftp.cdc.gov/pub/health_statistics/nchs/injury/tools/Tech%20Notes%20-%20Changes%20to%20the%20matrix%2002032025.pdf)). Dashboards built on the matrix therefore blend e-bikes with bicycles.
- **HCAI:**
  - ED records include patient ZIP and external-cause codes ([HCAI ED](https://hcai.ca.gov/data/healthcare-utilization/emergency-department)).
  - Public products: statewide external-cause code frequencies, and county frequencies by patient county of residence, which carry no cause field ([same](https://hcai.ca.gov/data/healthcare-utilization/emergency-department)).
  - Patient-level Limited Data Sets go only to licensed hospitals and local health departments, under AB 2876 ([HCAI](https://hcai.ca.gov/data/request-data/limited-data-request-information)).
  - **So OC Health Care Agency could run an e-bike ED count by ZIP; we cannot.**
- **OC trauma system:** Trauma registry data feeds the National Trauma Data Bank and the state EMS Authority ([OC EMS PRQ](https://www.ochealthinfo.com/sites/hca/files/import/data/files/95123.pdf)). We found no public e-bike trauma report from OC EMS.

### Local operational data
- **Santa Ana** is the only OC city we found that publishes a bulk CAD extract ([Santa Ana](https://santa-ana.gov/police-incidents)).
- **Costa Mesa** maps calls at block level with a delay ([Costa Mesa](https://www.costamesaca.gov/Home/Components/News/News/4519/40)).
- **Fullerton** has a calls-for-service lookup ([Fullerton](https://www.cityoffullerton.com/government/departments/police/information/calls-for-service)).
- **Not found for Irvine, Huntington Beach or Newport Beach:** a public calls-for-service dataset, an open-data portal, or an e-bike category in their 311 apps **(unverified; a research pass found none)**.
- **No OC city publishes an e-bike complaint or enforcement dashboard** that we could find.
- **Public records route for dispatch data:**
  - Police must make public the time, substance and location of all complaints or requests for assistance, plus the time and nature of the response ([Gov. Code 7923.615](https://codes.findlaw.com/ca/government-code/gov-sect-7923-615)).
  - A court of appeal refused to read a time limit into that duty, in a case where a department had cut a six-month request down to 60 days ([RCFP on *Fredericks v. Superior Court*](https://www.rcfp.org/open-government-guide/california)).
  - Agencies must provide electronic records in electronic format when asked ([RCFP, §7922.570](https://www.rcfp.org/open-government-guide/california)).
  - **Ask for:** a CSV of all CAD incidents from Aug 2025 to now whose call type, disposition or comments mention bike, e-bike, scooter or micromobility. Fields: date/time, call type, priority, block-level location, disposition. Explicitly exclude caller and subject identities.

---

## Use on Build Day: the top 5

1. **CCRS → `data/crashes.json`** (High)
   - Run the [sample query](#sample-query-row-level-ready-for-pipelinescrashespy) for 2023–2026, one call per year with that year's resource IDs.
   - Drop deleted rows, compute `minor_party` and `in_commute_window`, map 91 → `ebike` and 94/93 → `scooter`, and set `severity` from `NumberKilled` / `NumberInjured`.
   - Where `Latitude` is null, geocode `PrimaryRoad` & `SecondaryRoad` to an intersection, or leave it at street level.
   - Label every count as a floor, and show the coding-variation table so nobody reads Santa Ana's low number as "safe."
2. **CDE schools + district boundaries → `data/schools.json` and the pilot polygon** (High)
   - Download the Public Schools TXT ([link](https://sd.cde.ca.gov/schooldirectory/report?rid=dl1&tp=txt)) and filter on `County` = Orange, `StatusType` = Active, plus the pilot `District`. `Latitude`/`Longitude` give the school points ([field list](https://www.cde.ca.gov/ds/si/ds/fspubschls.asp)).
   - Pull the district polygon from the 2025-26 District Areas GeoJSON ([download](https://gis.data.ca.gov/api/download/v1/items/48870daecfe14c6ab376f6a673491914/geojson?layers=0)).
   - Compute `nearest_school_id` and `distance_to_school_m` for each crash.
3. **TIMS Safe Routes to School Crash Map** (Medium; manual)
   - For 2–3 pilot schools, export the crash list CSV within 0.5 mile ([SRTS help](https://tims.berkeley.edu/help/tools/analysis/srts-viewer.php)) and use its geocoded points to sanity-check and fill our missing coordinates.
   - Screenshot it as "what districts can see today": bikes only, no e-bike split, injuries only. That is the gap we fill.
4. **Dispatch layer, real or requested** (High for the pitch)
   - Try the Santa Ana CAD CSV ([link](https://santaana.openbook.questica.com/api/CSV/e504bbcd-065a-473a-8168-b791d8f78847/link)) and keyword-filter the incident types for bike, scooter and juvenile-traffic codes.
   - If those codes exist, put block-level counts by school-commute hour on the map as `kind: complaint`.
   - If the CSV won't open, show HB's "1,300+ calls, not on a map" fact ([HB](https://www.huntingtonbeachca.gov/news_detail_T4_R419.php)) next to a drafted CPRA request (§7923.615) as the next step.
5. **NEISS narratives + OC hospital numbers for the story** (Medium)
   - In the query builder, select codes 5045, 5022 and 5025, ages 10–17, 2024–2025, and download cases with narratives ([how](https://www.cpsc.gov/Research--Statistics/NEISS-Injury-Data/Instructions-for-Using-the-NEISS-Estimates-Query-Builder)).
   - Have Claude tag the narratives by mechanism (fall, struck by car, hit a pedestrian) to show what the crash layer misses.
   - Pair this with the CHOC/Rady trauma counts (1 → 201, 2021 → 2025) ([CHOC](https://care.choc.org/new-rady-childrens-led-e-bike-study-addresses-speed-related-trauma-risk-for-kids-and-teens)) and Providence Mission's 136 vs 94 ([KTLA](https://ktla.com/news/orange-county/e-bike-injuries-jump-45-at-orange-county-hospital-as-officials-warn-parents)).

---

## Gaps nobody measures (supports the pitch)

- **Exposure: how many students ride, on which streets, at what times.**
  - Caltrans counts cover state highways only ([Caltrans](https://data.ca.gov/@caltrans/at-count-dataset)).
  - Strava Metro is partner-only, and its users are unlikely to be middle-schoolers **(our inference)**.
  - The national SRTS tally instrument exists but is not known to have an e-bike category **(unverified)**.
  - NTSB flagged trip data as a national gap in 2022 ([NTSB](https://www.ntsb.gov/safety/safety-studies/Documents/SRR2201.pdf)).
  - Without exposure, a hotspot may just be a busy corridor.
- **Behavior on the route.** No dataset we found records sidewalk riding, wrong-way riding, double riding or helmet use near OC schools. OTS lists child helmet compliance (ages 5–18) as a program goal ([OTS](https://www.ots.ca.gov/grants/pedestrian-and-bicycle-safety)) (search snippet), but we found no OC measurement.
- **Near misses and nuisance.** These exist only inside CAD systems: HB's 1,300+ calls ([HB](https://www.huntingtonbeachca.gov/news_detail_T4_R419.php)). Only Santa Ana publishes a bulk CAD extract.
- **Where injuries happen.** Hospital data records residence ZIP or county ([HCAI](https://hcai.ca.gov/data/healthcare-utilization/emergency-department), [EpiCenter](https://skylab4.cdph.ca.gov/epicenter)). Trauma centers publish totals, not places.
- **Solo falls and off-road crashes.** These are mostly missing from police data ([North County methods](https://devotedinjurylawyers.com/research/north-county-e-bike-crashes/methods.pdf)). FARS stopped capturing single-vehicle e-bike crashes in 2022 ([FARS](https://rosap.ntl.bts.gov/view/dot/89797/dot_89797_DS1.pdf)).
- **Device truth.** Code 91 does not say Class 1/2/3 versus e-moto, and some cities barely use it (Santa Ana 10 vs 205 bicycle crashes in 2025, [our query](#q7)). No dataset tells a district whether its problem is legal e-bikes or illegal e-motos.
- **Program outcomes.** We found no public data, from any OC district or vendor, measuring rider behavior before and after a permit or course. RidePermit's registry can log incidents per student ([Voice of OC](https://voiceofoc.org/2026/08/e-bike-safety-registry-launches-in-orange-county-looks-to-partner-with-schools-police)). That is individual-level data, not an aggregate outcome measure.
- **Timeliness.** Official crash data lags 12–18 months ([TIMS](https://tims.berkeley.edu/help/crashdata/switrs.php)). A principal needs last week.

---

## Queries we ran

All of these were run on 2026-12-12 against data.ca.gov `datastore_search_sql`. Click a link to re-run it.

- <a id="q1"></a>**Q1:** vehicle type codes, all 2026 parties: [run](https://data.ca.gov/api/3/action/datastore_search_sql?sql=SELECT%20%22Vehicle1TypeId%22%2C%20%22Vehicle1TypeDesc%22%2C%20COUNT(*)%20AS%20n%20FROM%20%22348a4266-bbb6-439f-b6c7-0018cc79f0fe%22%20GROUP%20BY%201%2C2%20ORDER%20BY%201)
- <a id="q2"></a>**Q2:** OC (County Code 30) 2026 crashes by city, with lat/lon coverage: [run](https://data.ca.gov/api/3/action/datastore_search_sql?sql=SELECT%20%22City%20Name%22%2C%20COUNT(*)%20AS%20n%2C%20COUNT(%22Latitude%22)%20AS%20with_lat%20FROM%20%22b8ce0ca4-b4e9-490d-b4d1-1f4ec48cbefb%22%20WHERE%20%22County%20Code%22%20%3D%2030%20GROUP%20BY%201%20ORDER%20BY%202%20DESC)
- <a id="q3"></a>**Q3:** OC 2025 e-bike/scooter crashes, riders 10–17, with lat/lon: [run](https://data.ca.gov/api/3/action/datastore_search_sql?sql=SELECT%20p.%22Vehicle1TypeId%22%2C%20COUNT(DISTINCT%20c.%22Collision%20Id%22)%20AS%20crashes%2C%20COUNT(DISTINCT%20CASE%20WHEN%20p.%22StatedAge%22%20BETWEEN%2010%20AND%2017%20THEN%20c.%22Collision%20Id%22%20END)%20AS%20crashes_rider_10_17%2C%20COUNT(DISTINCT%20CASE%20WHEN%20c.%22Latitude%22%20IS%20NOT%20NULL%20THEN%20c.%22Collision%20Id%22%20END)%20AS%20with_latlon%20FROM%20%229f4fc839-122d-4595-a146-43bc4ed16f46%22%20c%20JOIN%20%2207701a08-4f29-418f-9066-34f19d913ca7%22%20p%20ON%20c.%22Collision%20Id%22%20%3D%20p.%22CollisionId%22%20WHERE%20c.%22County%20Code%22%20%3D%2030%20AND%20p.%22Vehicle1TypeId%22%20IN%20(91%2C94)%20GROUP%20BY%201)
- <a id="q4"></a>**Q4:** OC 2026 crashes by micromobility vehicle type: [run](https://data.ca.gov/api/3/action/datastore_search_sql?sql=SELECT%20p.%22Vehicle1TypeId%22%2C%20p.%22Vehicle1TypeDesc%22%2C%20COUNT(DISTINCT%20c.%22Collision%20Id%22)%20AS%20crashes%2C%20SUM(CASE%20WHEN%20p.%22StatedAge%22%20BETWEEN%2010%20AND%2017%20THEN%201%20ELSE%200%20END)%20AS%20parties_age_10_17%20FROM%20%22b8ce0ca4-b4e9-490d-b4d1-1f4ec48cbefb%22%20c%20JOIN%20%22348a4266-bbb6-439f-b6c7-0018cc79f0fe%22%20p%20ON%20c.%22Collision%20Id%22%20%3D%20p.%22CollisionId%22%20WHERE%20c.%22County%20Code%22%20%3D%2030%20AND%20p.%22Vehicle1TypeId%22%20IN%20(3%2C4%2C5%2C90%2C91%2C93%2C94)%20GROUP%20BY%201%2C2%20ORDER%20BY%201)
- <a id="q5"></a>**Q5:** OC 2026 e-bike crashes with a rider 10–17, by hour: [run](https://data.ca.gov/api/3/action/datastore_search_sql?sql=SELECT%20CAST(c.%22Crash%20Time%20Description%22%20AS%20INTEGER)%2F100%20AS%20hr%2C%20COUNT(DISTINCT%20c.%22Collision%20Id%22)%20AS%20n%20FROM%20%22b8ce0ca4-b4e9-490d-b4d1-1f4ec48cbefb%22%20c%20JOIN%20%22348a4266-bbb6-439f-b6c7-0018cc79f0fe%22%20p%20ON%20c.%22Collision%20Id%22%20%3D%20p.%22CollisionId%22%20WHERE%20c.%22County%20Code%22%20%3D%2030%20AND%20p.%22Vehicle1TypeId%22%20%3D%2091%20AND%20p.%22StatedAge%22%20BETWEEN%2010%20AND%2017%20GROUP%20BY%201%20ORDER%20BY%201)
- <a id="q6"></a>**Q6:** the same for 2025: [run](https://data.ca.gov/api/3/action/datastore_search_sql?sql=SELECT%20CAST(c.%22Crash%20Time%20Description%22%20AS%20INTEGER)%2F100%20AS%20hr%2C%20COUNT(DISTINCT%20c.%22Collision%20Id%22)%20AS%20n%20FROM%20%229f4fc839-122d-4595-a146-43bc4ed16f46%22%20c%20JOIN%20%2207701a08-4f29-418f-9066-34f19d913ca7%22%20p%20ON%20c.%22Collision%20Id%22%20%3D%20p.%22CollisionId%22%20WHERE%20c.%22County%20Code%22%20%3D%2030%20AND%20p.%22Vehicle1TypeId%22%20%3D%2091%20AND%20p.%22StatedAge%22%20BETWEEN%2010%20AND%2017%20GROUP%20BY%201%20ORDER%20BY%201)
- <a id="q7"></a>**Q7:** OC 2025 e-bike vs bicycle vs scooter crashes by city: [run](https://data.ca.gov/api/3/action/datastore_search_sql?sql=SELECT%20c.%22City%20Name%22%2C%20COUNT(DISTINCT%20CASE%20WHEN%20p.%22Vehicle1TypeId%22%20%3D%2091%20THEN%20c.%22Collision%20Id%22%20END)%20AS%20ebike%2C%20COUNT(DISTINCT%20CASE%20WHEN%20p.%22Vehicle1TypeId%22%20%3D%204%20THEN%20c.%22Collision%20Id%22%20END)%20AS%20bicycle%2C%20COUNT(DISTINCT%20CASE%20WHEN%20p.%22Vehicle1TypeId%22%20%3D%2094%20THEN%20c.%22Collision%20Id%22%20END)%20AS%20scooter%20FROM%20%229f4fc839-122d-4595-a146-43bc4ed16f46%22%20c%20JOIN%20%2207701a08-4f29-418f-9066-34f19d913ca7%22%20p%20ON%20c.%22Collision%20Id%22%20%3D%20p.%22CollisionId%22%20WHERE%20c.%22County%20Code%22%20%3D%2030%20AND%20p.%22Vehicle1TypeId%22%20IN%20(4%2C91%2C94)%20GROUP%20BY%201%20ORDER%20BY%203%20DESC)
- <a id="q8"></a>**Q8:** row-level sample (`LIMIT 3`), 2026: [run](https://data.ca.gov/api/3/action/datastore_search_sql?sql=SELECT%20c.%22Collision%20Id%22%2C%20c.%22Crash%20Date%20Time%22%2C%20c.%22City%20Name%22%2C%20c.%22Latitude%22%2C%20c.%22Longitude%22%2C%20c.%22NumberInjured%22%2C%20c.%22NumberKilled%22%2C%20c.%22PrimaryRoad%22%2C%20c.%22SecondaryRoad%22%2C%20p.%22PartyNumber%22%2C%20p.%22PartyType%22%2C%20p.%22Vehicle1TypeId%22%2C%20p.%22StatedAge%22%2C%20p.%22IsAtFault%22%20FROM%20%22b8ce0ca4-b4e9-490d-b4d1-1f4ec48cbefb%22%20c%20JOIN%20%22348a4266-bbb6-439f-b6c7-0018cc79f0fe%22%20p%20ON%20c.%22Collision%20Id%22%20%3D%20p.%22CollisionId%22%20WHERE%20c.%22County%20Code%22%20%3D%2030%20AND%20p.%22Vehicle1TypeId%22%20IN%20(91%2C94)%20LIMIT%203)

## Sources

**State crash data**
- CHP, CCRS dataset page: https://data.ca.gov/dataset/ccrs
- CCRS package metadata (resource IDs, row counts, download URLs): https://data.ca.gov/api/3/action/package_show?id=ccrs
- Crashes_2026 data dictionary + API endpoints: https://data.ca.gov/@california-highway-patrol/ccrs/r/b8ce0ca4-b4e9-490d-b4d1-1f4ec48cbefb
- Parties_2026 data dictionary: https://data.ca.gov/@california-highway-patrol/ccrs/r/348a4266-bbb6-439f-b6c7-0018cc79f0fe
- InjuredWitnessPassengers_2023 data dictionary: https://data.ca.gov/@california-highway-patrol/ccrs/r/1dfc36fa-a5dd-4616-b9b0-ff55699e299a

**Crash data methods and studies**
- North County e-bike crash report, methods: https://devotedinjurylawyers.com/research/north-county-e-bike-crashes/methods.pdf
- Austin et al., An exponential increase in e-bike injuries in California (PMC): https://pmc.ncbi.nlm.nih.gov/articles/PMC13384186
- Mineta Transportation Institute, E-bike safety data and policy: https://transweb.sjsu.edu/sites/default/files/2423-Agrawal-Electric-Bicycle-Safety-Data-Policy.pdf

**SafeTREC (TIMS and Street Story)**
- TIMS home: https://tims.berkeley.edu
- TIMS about / terms: https://tims.berkeley.edu/about.php
- TIMS tools overview: https://tims.berkeley.edu/tools/visualization.php
- TIMS SWITRS codebook: https://tims.berkeley.edu/help/crashdata/switrs-codebook.php
- TIMS SWITRS help (lag): https://tims.berkeley.edu/help/crashdata/switrs.php
- TIMS geocoding: https://tims.berkeley.edu/help/crashdata/switrs-geocoding.php
- TIMS Safe Routes to School viewer help: https://tims.berkeley.edu/help/tools/analysis/srts-viewer.php
- SafeTREC Street Story: https://safetrec.berkeley.edu/tools/street-story-platform-community-engagement

**State and federal traffic safety**
- OTS crash rankings method: https://www.ots.ca.gov/media-and-research/crash-rankings
- OTS Riverside 2023 rankings page: https://www.ots.ca.gov/rankings/riverside-2023
- OTS data sources (CMOD, CEMSIS): https://www.ots.ca.gov/data-sources
- OTS pedestrian and bicycle safety goals: https://www.ots.ca.gov/grants/pedestrian-and-bicycle-safety
- Caltrans SHSP and crash dashboard: https://dot.ca.gov/programs/safety-programs/shsp
- NHTSA FARS Analytical User's Manual 1975–2024: https://rosap.ntl.bts.gov/view/dot/89797/dot_89797_DS1.pdf
- NTSB SRR-22-01 Micromobility data challenges: https://www.ntsb.gov/safety/safety-studies/Documents/SRR2201.pdf

**Injury and health data**
- CPSC NEISS: https://www.cpsc.gov/Research--Statistics/NEISS-Injury-Data
- CPSC NEISS query builder instructions: https://www.cpsc.gov/Research--Statistics/NEISS-Injury-Data/Instructions-for-Using-the-NEISS-Estimates-Query-Builder
- CPSC NEISS FAQ: https://www.cpsc.gov/Research--Statistics/NEISS-Injury-Data/Neiss-Frequently-Asked-Questions
- CPSC NEISS product code comparability table: https://www.cpsc.gov/s3fs-public/2024-Comparability-Table.pdf?VersionId=KMM3HniH2eCRV5FMMVU5yidJX5tKRZfa
- CPSC micromobility report 2017–2024: https://www.cpsc.gov/s3fs-public/Micromobility_Products-Related_Deaths_Injuries_and_Hazard_Patterns_2017-2024.pdf
- HCAI ED encounters: https://hcai.ca.gov/data/healthcare-utilization/emergency-department
- HCAI Limited Data Sets: https://hcai.ca.gov/data/request-data/limited-data-request-information
- CDPH EpiCenter: https://skylab4.cdph.ca.gov/epicenter
- CDPH EpiCenter updates: https://skylab4.cdph.ca.gov/epicenter/_w_1368e67b

**ICD-10-CM coding**
- CDC NCHS, ICD-10 C&M topic packet (Sept 2021): https://www.cdc.gov/nchs/icd/Sept2021-TopicPacket.pdf
- CDC NCHS, injury matrix tech notes: https://ftp.cdc.gov/pub/health_statistics/nchs/injury/tools/Tech%20Notes%20-%20Changes%20to%20the%20matrix%2002032025.pdf
- AAPC, e-bike injury coding: https://www.aapc.com/blog/88525-get-specific-when-coding-e-bike-injuries
- NYC DDC, Micromobility: From Injury to Coding: https://www.nyc.gov/assets/ddc/downloads/town-and-gown/VisionZeroPartVI/2_Jonathan-FromInjurytoCoding.pdf

**Orange County hospitals, health and coalitions**
- CHOC / Rady Children's OC e-bike study news: https://care.choc.org/new-rady-childrens-led-e-bike-study-addresses-speed-related-trauma-risk-for-kids-and-teens
- ABC7, CHOC top cities: https://abc7.com/post/childrens-hospital-orange-county-seeing-most-bike-injuries-huntington-beach-irvine-santa-ana-newport/15961575
- KTLA, Providence Mission e-bike injuries: https://ktla.com/news/orange-county/e-bike-injuries-jump-45-at-orange-county-hospital-as-officials-warn-parents
- OC Health Care Agency EMS, trauma system PRQ: https://www.ochealthinfo.com/sites/hca/files/import/data/files/95123.pdf
- OCDE Newsroom, E-Bike Injury Prevention Collaborative: https://newsroom.ocde.us/what-parents-should-know-about-e-bikes-and-youth-safety-in-orange-county
- OC District Attorney media advisory (Sep 9, 2026): https://ocdistrictattorney.gov/press/media-advisory-orange-county-district-attorney-todd-spitzer-to-hold-buy-back-safety-press-conference-with-the-orange-county-e-bike-injury-prevention-collaborative-california-office
- Voice of OC, RidePermit registry: https://voiceofoc.org/2026/08/e-bike-safety-registry-launches-in-orange-county-looks-to-partner-with-schools-police

**OC city police data**
- Huntington Beach, student e-bike program and 1,300+ calls: https://www.huntingtonbeachca.gov/news_detail_T4_R419.php
- Santa Ana police incidents (CAD): https://santa-ana.gov/police-incidents
- Costa Mesa, interactive calls-for-service maps: https://www.costamesaca.gov/Home/Components/News/News/4519/40
- Costa Mesa Police Incidents Viewer: https://apps.costamesaca.gov/gismaps1/apps/experiencebuilder/experience?id=906826b049794ca493700acc0f2e91ac
- Fullerton calls for service: https://www.cityoffullerton.com/government/departments/police/information/calls-for-service
- Anaheim open data dataset listing: https://local.anaheim.net/images/articles/junar/ODPortalDatasetListing.pdf

**Public records law**
- Cal. Gov. Code §7923.615 (FindLaw): https://codes.findlaw.com/ca/government-code/gov-sect-7923-615
- Reporters Committee, California open government guide: https://www.rcfp.org/open-government-guide/california

**Exposure and context data**
- Strava Metro: https://metro.strava.com
- BikeMaps.org paper (PMC): https://pmc.ncbi.nlm.nih.gov/articles/PMC4378118
- BikeMaps.org visualization: https://bikemaps.org/vis
- Findings, BikeMaps demographic bias: https://findingspress.org/article/142431-predictors-of-biking-behavior-changes-after-a-safety-incident
- OpenStreetMap wiki, Key:cycleway: https://wiki.openstreetmap.org/wiki/Key:cycleway

**Schools and boundaries**
- CDE Public Schools and Districts data files: https://www.cde.ca.gov/ds/si/ds/pubschls.asp
- CDE file structure: https://www.cde.ca.gov/ds/si/ds/fspubschls.asp
- CDE California School District Areas 2025-26: https://data.ca.gov/@california-department-of-education/california-school-district-areas-2025-26
- Data.gov catalog entry (download URLs): https://catalog.data.gov/dataset/california-school-district-areas-2025-26
- NCES EDGE district boundaries: https://nces.ed.gov/programs/edge/geographic/districtboundaries
- FHWA, 10 years of Safe Routes to School: https://www.fhwa.dot.gov/environment/safe_routes_to_school/resources/ten_year_report/fhwahep16004.pdf
- Caltrans Active Transportation Count Dataset: https://data.ca.gov/@caltrans/at-count-dataset
