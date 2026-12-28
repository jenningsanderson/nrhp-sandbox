#!/usr/bin/env python3
"""Validate NRHP IDs already present in OSM for Oregon/Montana candidates.

Fetches current OSM element tags via the OSM API multi-fetch endpoints for
every candidate element, then classifies each record:
  already-correct  ref:nrhp present and equals the NRHP ref
  missing-id       element exists, no ref:nrhp yet (our proposed diff applies)
  conflict-id      ref:nrhp present but different (human review; never overwrite)
  malformed-id     ref:nrhp present but not 8-9 digits
  element-missing  element deleted/redacted since the Overture release
Also records version drift versus Overture's source version and heritage
tag completeness. Read-only; never edits OSM.
"""
import csv
import json
import re
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "public" / "data" / "osm-change"
API = "https://api.openstreetmap.org/api/0.6"
HEADERS = {"User-Agent": "helena-nrhp-review/0.1 (NRHP ID validation research)"}
BATCH = 200


def fetch_batch(session, element_type, ids):
    """Return {id: element}. Bisect on 404 so one deleted element
    does not sink the batch."""
    if not ids:
        return {}
    url = f"{API}/{element_type}s.json?{element_type}s=" + ",".join(str(i) for i in ids)
    response = session.get(url, headers=HEADERS, timeout=60)
    if response.status_code == 404:
        if len(ids) == 1:
            return {}
        mid = len(ids) // 2
        return {**fetch_batch(session, element_type, ids[:mid]),
                **fetch_batch(session, element_type, ids[mid:])}
    response.raise_for_status()
    return {element["id"]: element for element in response.json()["elements"]}


def classify(record, element):
    if element is None:
        return "element-missing"
    tags = element.get("tags") or {}
    current = tags.get("ref:nrhp")
    if current is None:
        return "missing-id"
    values = [value.strip() for value in current.split(";")]
    if not all(re.fullmatch(r"[0-9]{8,9}", value) for value in values):
        return "malformed-id"
    return "already-correct" if record["nrhp"]["ref"] in values else "conflict-id"


def validate(state, session):
    data = json.loads((DIR / f"{state}-candidates.json").read_text())
    records = [r for r in data["records"] if r["osm"]]
    elements = {}
    for element_type in ("way", "relation", "node"):
        ids = sorted({r["osm"]["elementId"] for r in records if r["osm"]["elementType"] == element_type})
        for start in range(0, len(ids), BATCH):
            elements.update({(element_type, i): e for i, e in
                             fetch_batch(session, element_type, ids[start:start + BATCH]).items()})
            time.sleep(0.2)
    checked_at = datetime.now(timezone.utc).isoformat()
    rows = []
    for record in records:
        element = elements.get((record["osm"]["elementType"], record["osm"]["elementId"]))
        tags = (element or {}).get("tags") or {}
        rows.append({
            "recordId": record["recordId"], "tier": record["tier"], "state": state,
            "nrhpRef": record["nrhp"]["ref"], "nrhpName": record["nrhp"]["name"],
            "city": record["nrhp"]["city"],
            "osmElement": f"{record['osm']['elementType']}/{record['osm']['elementId']}",
            "versionAtMatch": record["osm"]["versionAtMatch"],
            "currentVersion": element["version"] if element else None,
            "versionDrift": bool(element and record["osm"]["versionAtMatch"] is not None
                                 and element["version"] != record["osm"]["versionAtMatch"]),
            "classification": classify(record, element),
            "currentRefNrhp": tags.get("ref:nrhp"),
            "heritage": tags.get("heritage"), "heritageOperator": tags.get("heritage:operator"),
            "buildingTag": tags.get("building"), "nameTag": tags.get("name"),
            "wikidataTag": tags.get("wikidata"),
            "currentTags": tags, "checkedAt": checked_at,
        })
    summary = {
        "state": state, "checkedAt": checked_at, "candidateElements": len(rows),
        "classifications": dict(Counter(r["classification"] for r in rows)),
        "byTier": {tier: dict(Counter(r["classification"] for r in rows if r["tier"] == tier))
                   for tier in ("A", "B", "review")},
        "versionDrift": sum(r["versionDrift"] for r in rows),
        "alreadyCorrectWithHeritage": sum(1 for r in rows if r["classification"] == "already-correct"
                                          and r["heritage"] == "2" and r["heritageOperator"] == "nrhp"),
    }
    (DIR / f"{state}-validation.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=1))
    with open(DIR / f"{state}-validation.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[k for k in rows[0] if k != "currentTags"])
        writer.writeheader()
        writer.writerows({k: v for k, v in r.items() if k != "currentTags"} for r in rows)
    print(json.dumps(summary, indent=1))
    return summary


if __name__ == "__main__":
    session = requests.Session()
    for state in ("oregon", "montana"):
        validate(state, session)
