"""Pull Orange County e-bike and scooter crashes from the state crash database into data/crashes.json.

Source: CHP's California Crash Reporting System (CCRS) on data.ca.gov (public domain), queried
through the CKAN DataStore SQL API. Field names, codes and caveats: docs/research/datasets.md.

Run on a laptop (cloud sandboxes often can't reach data.ca.gov):
    uv run python -m pipelines.crashes                 # 2024-2026
    uv run python -m pipelines.crashes --years 2025 2026

Counts are a floor: police agencies code e-bikes (vehicle type 91) very unevenly.
"""

from __future__ import annotations

import argparse
import json
import math
import time
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

API = "https://data.ca.gov/api/3/action/datastore_search_sql"
DATASET_PAGE = "https://data.ca.gov/dataset/ccrs"

# (Crashes, Parties) resource IDs per year, from package_show?id=ccrs (checked 2026-12-12)
RESOURCES = {
    2026: ("b8ce0ca4-b4e9-490d-b4d1-1f4ec48cbefb", "348a4266-bbb6-439f-b6c7-0018cc79f0fe"),
    2025: ("9f4fc839-122d-4595-a146-43bc4ed16f46", "07701a08-4f29-418f-9066-34f19d913ca7"),
    2024: ("f775df59-b89b-4f82-bd3d-8807fa3a22a0", "93892d36-017b-4a2a-bc0b-f1f385060b96"),
    2023: ("436642c0-cd04-4a4c-b45e-564b66437476", "84376be5-548b-44e3-8ebc-73e8a2ca9945"),
}
ORANGE_COUNTY = 30
VEHICLE_CODES = {91: "ebike", 94: "scooter"}  # 94 = scooter / motorized board
PAGE = 1000

# Commute windows from docs/DATA.md (weekdays; school holidays are not filtered out)
COMMUTE_WINDOWS = [((7, 0), (8, 45)), ((14, 0), (16, 30))]

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "crashes.json"
SCHOOLS = ROOT / "data" / "schools.json"


def build_sql(crashes_id: str, parties_id: str, offset: int) -> str:
    codes = ",".join(str(c) for c in VEHICLE_CODES)
    return (
        'SELECT c."Collision Id", c."Crash Date Time", c."City Name", c."Latitude", c."Longitude", '
        'c."PrimaryRoad", c."SecondaryRoad", c."NumberInjured", c."NumberKilled", c."IsDeleted", '
        'p."Vehicle1TypeId", p."StatedAge" '
        f'FROM "{crashes_id}" c JOIN "{parties_id}" p ON c."Collision Id" = p."CollisionId" '
        f'WHERE c."County Code" = {ORANGE_COUNTY} AND p."Vehicle1TypeId" IN ({codes}) '
        f'ORDER BY c."Collision Id", p."PartyNumber" LIMIT {PAGE} OFFSET {offset}'
    )


def fetch(sql: str) -> list[dict]:
    url = API + "?" + urllib.parse.urlencode({"sql": sql})
    req = urllib.request.Request(url, headers={"User-Agent": "tavilybuild-crashes/0.1"})
    with urllib.request.urlopen(req, timeout=90) as resp:
        body = json.load(resp)
    if not body.get("success"):
        raise RuntimeError(f"CCRS query failed: {body.get('error')}")
    return body["result"]["records"]


def fetch_year(year: int, fetcher=fetch) -> list[dict]:
    crashes_id, parties_id = RESOURCES[year]
    rows, offset = [], 0
    while True:
        page = fetcher(build_sql(crashes_id, parties_id, offset))
        rows.extend(page)
        if len(page) < PAGE:
            return rows
        offset += PAGE
        time.sleep(0.5)


def in_commute_window(dt: datetime) -> bool:
    if dt.weekday() >= 5:
        return False
    hm = (dt.hour, dt.minute)
    return any(start <= hm <= end for start, end in COMMUTE_WINDOWS)


def haversine_m(lat1, lon1, lat2, lon2) -> float:
    r = 6_371_000
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def to_records(rows: list[dict], year: int, schools: list[dict]) -> list[dict]:
    """One record per crash. Party ages are reduced to a minor yes/no; exact ages are not kept."""
    crashes_id, _ = RESOURCES[year]
    by_id: dict[int, dict] = {}
    for row in rows:
        if str(row.get("IsDeleted")).lower() == "true":
            continue
        cid = int(row["Collision Id"])
        rec = by_id.setdefault(cid, {"row": row, "vehicles": set(), "ages": []})
        rec["vehicles"].add(VEHICLE_CODES.get(int(row["Vehicle1TypeId"]), "unknown"))
        if row.get("StatedAge") not in (None, "", 0):
            rec["ages"].append(int(row["StatedAge"]))

    records = []
    for cid, rec in by_id.items():
        row = rec["row"]
        dt = datetime.fromisoformat(row["Crash Date Time"])
        lat = float(row["Latitude"]) if row.get("Latitude") is not None else None
        lon = float(row["Longitude"]) if row.get("Longitude") is not None else None
        injured, killed = int(row.get("NumberInjured") or 0), int(row.get("NumberKilled") or 0)
        ages = rec["ages"]
        minor = True if any(a < 18 for a in ages) else (False if ages else None)
        roads = " & ".join(r for r in (row.get("PrimaryRoad"), row.get("SecondaryRoad")) if r)

        nearest_id, nearest_m = None, None
        if lat is not None and lon is not None and schools:
            best = min(schools, key=lambda s: haversine_m(lat, lon, s["lat"], s["lon"]))
            nearest_id = best["school_id"]
            nearest_m = round(haversine_m(lat, lon, best["lat"], best["lon"]))

        records.append(
            {
                "collision_id": str(cid),
                "datetime": dt.isoformat(),
                "city": row.get("City Name"),
                "place_text": f"{roads}, {row.get('City Name')}" if roads else row.get("City Name"),
                "lat": lat,
                "lon": lon,
                "vehicles": sorted(rec["vehicles"]),
                "severity": "fatal" if killed else ("injury" if injured else "contact"),
                "number_injured": injured,
                "number_killed": killed,
                "minor_party": minor,
                "in_commute_window": in_commute_window(dt),
                "nearest_school_id": nearest_id,
                "distance_to_school_m": nearest_m,
                "sources": [
                    {
                        "url": f"https://data.ca.gov/@california-highway-patrol/ccrs/r/{crashes_id}",
                        "title": f"CHP California Crash Reporting System, Crashes_{year}",
                    }
                ],
            }
        )
    return records


def summarize(records: list[dict]) -> str:
    n = len(records)
    minors = [r for r in records if r["minor_party"]]
    commute = [r for r in minors if r["in_commute_window"]]
    geo = sum(1 for r in records if r["lat"] is not None)
    ebike = sum(1 for r in records if "ebike" in r["vehicles"])
    return (
        f"{n} crashes ({ebike} with an e-bike), {geo} with coordinates; "
        f"{len(minors)} involve a rider under 18, {len(commute)} of those in weekday commute windows"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Orange County e-bike/scooter crashes from CCRS.")
    parser.add_argument("--years", type=int, nargs="+", default=[2024, 2025, 2026], choices=sorted(RESOURCES))
    args = parser.parse_args()

    schools = json.loads(SCHOOLS.read_text()) if SCHOOLS.exists() else []
    all_records = []
    for year in args.years:
        try:
            rows = fetch_year(year)
        except OSError as exc:
            raise SystemExit(
                f"Could not reach data.ca.gov ({exc}). Run this on a laptop; cloud sandboxes often block it."
            )
        recs = to_records(rows, year, schools)
        print(f"{year}: {summarize(recs)}")
        all_records.extend(recs)

    all_records.sort(key=lambda r: r["datetime"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(all_records, indent=1, ensure_ascii=False) + "\n")
    print(f"Wrote {len(all_records)} crashes to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
