#!/usr/bin/env python3
"""Build validated-change-record candidates for OSM from NRHP match lists.

OSM is the best source and update target. Overture's pinned release is the
working dataset/snapshot used for candidate discovery, exactly as Overture
works: each release is a versioned conflation of OSM and other sources.
Records start as needs-osm-check because Overture source element versions
can be stale relative to current OSM. This script never edits OSM.
"""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MATCH_DIR = ROOT / "public" / "data" / "nrhp-match"
OUT_DIR = ROOT / "public" / "data" / "osm-change"
STATES = ["oregon", "montana"]


def parse_osm_id(record_id):
    m = re.match(r"^([nwr])(\d+)(?:@(\d+))?$", record_id or "")
    if not m:
        return None
    return {
        "elementType": {"n": "node", "w": "way", "r": "relation"}[m.group(1)],
        "elementId": int(m.group(2)),
        "versionAtMatch": int(m.group(3)) if m.group(3) else None,
        "checkedAt": None,
        "currentTags": None,
    }


def tier(row):
    if not row["osmSourced"]:
        return "missing-osm-building"
    if row["provisional"]:
        return "review"
    if row["confidence"] == "high":
        return "A"
    return "B"


def proposed_tags(row):
    tags = {
        "ref:nrhp": row["ref"],
        "heritage": "2",
        "heritage:operator": "nrhp",
        "heritage:website": f"https://npgallery.nps.gov/AssetDetail/NRIS/{row['ref']}",
    }
    cert = (row.get("certDate") or "").strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", cert):
        tags["nrhp:inscription_date"] = cert
    return tags


def build(state):
    data = json.loads((MATCH_DIR / f"{state}-matches.json").read_text())
    release = data["summary"]["overtureRelease"]
    records = []
    for row in data["rows"]:
        if row["matchStatus"] != "matched" or row["resourceType"] != "building":
            continue
        t = tier(row)
        osm = parse_osm_id(row["osmRecordIds"][0]) if row.get("osmRecordIds") else None
        records.append({
            "recordId": f"nrhp-{row['ref']}-" + (f"osm-{osm['elementType'][0]}{osm['elementId']}" if osm else "missing-osm"),
            "status": "needs-osm-check" if osm else "candidate",
            "tier": t,
            "recordType": "tag-existing-osm-element" if osm else "missing-osm-building",
            "state": state,
            "nrhp": {
                "ref": row["ref"], "name": row["name"], "category": row["resourceType"],
                "address": row.get("address"), "city": row.get("city"),
                "county": row.get("county"), "certDate": row.get("certDate"),
                "isNationalHistoricLandmark": bool(row.get("isNationalHistoricLandmark")),
            },
            "osm": osm,
            "overture": {
                "buildingId": row.get("buildingId"), "release": release,
                "sources": row.get("sources") or [], "lon": row.get("lon"), "lat": row.get("lat"),
            },
            "match": {
                "confidence": row["confidence"], "provisional": bool(row["provisional"]),
                "provisionalReasons": row.get("provisionalReasons") or [],
                "score": row.get("score"), "runnerUpScore": row.get("runnerUpScore"),
                "evidence": row.get("evidence") or [],
            },
            "proposedTags": proposed_tags(row) if osm else {},
            "validation": {
                "gates": {
                    "identity": "pass", "element-current": "pending",
                    "no-tag-conflict": "pending", "evidence": "pass" if t in ("A", "B") else "pending",
                    "duplicates": "pending", "provenance": "pass", "freshness": "pending",
                },
                "reviewer": None, "notes": [],
            },
            "submission": {"changesetId": None, "submittedAt": None},
        })
    # Duplicate gate: same NRHP ref or same OSM element claimed twice.
    from collections import Counter
    ref_counts = Counter(r["nrhp"]["ref"] for r in records)
    osm_counts = Counter((r["osm"]["elementType"], r["osm"]["elementId"]) for r in records if r["osm"])
    for r in records:
        dup = ref_counts[r["nrhp"]["ref"]] > 1 or (r["osm"] and osm_counts[(r["osm"]["elementType"], r["osm"]["elementId"])] > 1)
        r["validation"]["gates"]["duplicates"] = "fail" if dup else "pass"
        if dup:
            r["validation"]["notes"].append("Duplicate NRHP ref or OSM element claim; needs complex/relation review.")
    records.sort(key=lambda r: ({"A": 0, "B": 1, "review": 2, "missing-osm-building": 3}[r["tier"]], r["nrhp"]["name"]))
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    summary = {"state": state, "overtureRelease": release, "records": len(records),
               "tiers": dict(Counter(r["tier"] for r in records))}
    (OUT_DIR / f"{state}-candidates.json").write_text(json.dumps({"summary": summary, "records": records}, indent=1))
    with open(OUT_DIR / f"{state}-candidates.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["recordId", "status", "tier", "nrhpRef", "nrhpName", "city", "county",
                    "osmElement", "osmVersionAtMatch", "overtureBuildingId", "overtureRelease",
                    "confidence", "provisional", "score", "evidence", "proposedTags"])
        for r in records:
            w.writerow([r["recordId"], r["status"], r["tier"], r["nrhp"]["ref"], r["nrhp"]["name"],
                        r["nrhp"]["city"], r["nrhp"]["county"],
                        f"{r['osm']['elementType']}/{r['osm']['elementId']}" if r["osm"] else "",
                        r["osm"]["versionAtMatch"] if r["osm"] else "",
                        r["overture"]["buildingId"], release, r["match"]["confidence"],
                        r["match"]["provisional"], r["match"]["score"],
                        "; ".join(r["match"]["evidence"]),
                        "; ".join(f"{k}={v}" for k, v in r["proposedTags"].items())])
    print(json.dumps(summary))
    return summary


if __name__ == "__main__":
    for state in STATES:
        build(state)
