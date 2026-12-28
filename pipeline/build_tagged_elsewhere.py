#!/usr/bin/env python3
"""Build already-tagged-elsewhere review records from ref:nrhp enumeration.

Buildings only: building-tagged OSM elements carrying a building-category
NRHP ref that is not the element our Overture match selected. These are
match evidence / conflict review records, not proposed tag additions.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "public" / "data" / "osm-change"


def main():
    records = []
    for state in ("oregon", "montana"):
        elements = json.loads((DIR / f"{state}-ref-nrhp-elements.json").read_text())
        for element in elements:
            if element["classification"] != "tagged-building-not-our-match" or not element["building"]:
                continue
            element_type, element_id = element["element"].split("/")
            records.append({
                "recordId": f"nrhp-{element['refNrhp']}-tagged-{element_type}{element_id}",
                "status": "already-tagged-elsewhere",
                "tier": "tagged-elsewhere",
                "state": state,
                "nrhp": {"ref": element["refNrhp"], "name": element["nrhpName"],
                         "address": "", "city": element["nrhpCity"], "county": ""},
                "osm": {"elementType": element_type, "elementId": int(element_id),
                        "versionAtMatch": element["version"]},
                "overture": {"buildingId": None, "release": "2026-11-18.0", "sources": []},
                "match": {"confidence": "osm-tagged", "provisional": False,
                          "provisionalReasons": [], "score": None,
                          "evidence": f"OSM element already carries ref:nrhp={element['refNrhpRaw']}; "
                                      f"NRHP record status in pipeline: {element['nrhpMatchStatus']}"},
                "proposedTags": {},
                "validation": {"gates": {"identity": "pass", "element-current": "pass",
                                         "no-tag-conflict": "pending", "evidence": "pass",
                                         "duplicates": "pending", "provenance": "pass",
                                         "freshness": "pending"},
                               "notes": ["Already tagged in OSM on an element our match did not select. "
                                         "Review whether this element or our matched footprint is correct; "
                                         "do not add a duplicate ref:nrhp."]},
                "validationResult": {"classification": "already-tagged-elsewhere",
                                     "checkedAt": element["timestamp"],
                                     "currentRefNrhp": element["refNrhpRaw"],
                                     "currentTags": element["tags"],
                                     "versionAtMatch": element["version"],
                                     "currentVersion": element["version"], "versionDrift": False},
                "lat": None, "lon": None,
            })
    records.sort(key=lambda r: (r["state"], r["nrhp"]["name"]))
    (DIR / "tagged-elsewhere.json").write_text(json.dumps(
        {"summary": {"records": len(records),
                     "byState": {s: sum(r["state"] == s for r in records) for s in ("oregon", "montana")}},
         "records": records}, indent=1))
    print(f"{len(records)} already-tagged-elsewhere building records")


if __name__ == "__main__":
    main()
