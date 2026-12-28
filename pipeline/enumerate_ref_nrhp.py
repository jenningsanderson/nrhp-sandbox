#!/usr/bin/env python3
"""Independent enumeration of ref:nrhp in Geofabrik OR/MT extracts (2026-12-12),
classified against the NRHP match/candidate data in helena-procedural-buildings.
Read-only w.r.t. the repo; outputs land beside this script."""
import json, re, collections, csv, pathlib
import osmium

HERE = pathlib.Path(__file__).parent
REPO = pathlib.Path.home() / "workspace/helena-procedural-buildings/public/data"
REF_RE = re.compile(r"^\d{8,9}$")

def enumerate_ref_nrhp(path):
    rows = []
    fp = osmium.FileProcessor(str(path)).with_filter(osmium.filter.KeyFilter("ref:nrhp"))
    for obj in fp:
        tags = dict(obj.tags)
        kind = "node" if obj.is_node() else "way" if obj.is_way() else "relation"
        rows.append({
            "element": f"{kind}/{obj.id}",
            "version": obj.version,
            "timestamp": obj.timestamp.isoformat() if obj.timestamp else None,
            "refNrhpRaw": tags.get("ref:nrhp"),
            "building": tags.get("building"),
            "name": tags.get("name"),
            "heritage": tags.get("heritage"),
            "heritageOperator": tags.get("heritage:operator"),
            "wikidata": tags.get("wikidata"),
            "historic": tags.get("historic"),
            "tags": tags,
        })
    return rows

def load_state(state):
    matches = json.load(open(REPO / f"nrhp-match/{state}-matches.json"))["rows"]
    cands = json.load(open(REPO / f"osm-change/{state}-candidates.json"))["records"]
    cand_by_element = {}
    for c in cands:
        osm = c.get("osm") or {}
        if osm.get("elementId"):
            cand_by_element[f"{osm['elementType']}/{osm['elementId']}"] = c["nrhp"]["ref"]
    return {r["ref"]: r for r in matches}, cand_by_element

results = {}
nrhp = {}
cand = {}
for state in ("oregon", "montana"):
    nrhp[state], cand[state] = load_state(state)

for state in ("oregon", "montana"):
    rows = enumerate_ref_nrhp(HERE / f"{state}-261212.osm.pbf")
    other = "montana" if state == "oregon" else "oregon"
    ref_counts = collections.Counter(r["refNrhpRaw"].strip() for r in rows)
    for r in rows:
        ref = (r["refNrhpRaw"] or "").strip()
        r["refNrhp"] = ref
        r["malformed"] = not bool(REF_RE.match(ref))
        r["duplicateRefElements"] = ref_counts[ref]
        rec = nrhp[state].get(ref)
        r["nrhpCategory"] = rec["resourceType"] if rec else None
        r["nrhpName"] = rec["name"] if rec else None
        r["nrhpCity"] = rec["city"] if rec else None
        r["nrhpMatchStatus"] = rec["matchStatus"] if rec else None
        r["inOtherStateList"] = ref in nrhp[other]
        cand_ref = cand[state].get(r["element"])
        r["candidateRefForElement"] = cand_ref
        if r["malformed"]:
            r["classification"] = "malformed-ref"
        elif cand_ref == ref:
            r["classification"] = "known-matched-correct"
        elif cand_ref:
            r["classification"] = "known-conflict"
        elif rec and rec["resourceType"] == "building":
            r["classification"] = "tagged-building-not-our-match"
        elif rec:
            r["classification"] = f"tagged-{rec['resourceType']}-not-building-scope"
        elif r["inOtherStateList"]:
            r["classification"] = "ref-in-other-test-state"
        else:
            r["classification"] = "ref-not-in-state-nrhp-list"
        r["heritageComplete"] = r["heritage"] == "2" and r["heritageOperator"] == "nrhp"
    results[state] = rows
    json.dump(rows, open(HERE / f"{state}-ref-nrhp-elements.json", "w"), indent=1)
    with open(HERE / f"{state}-ref-nrhp-elements.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["element","ref:nrhp","building","name","classification","nrhpCategory","nrhpName","nrhpCity","nrhpMatchStatus","duplicateRefElements","heritageComplete","version"])
        for r in sorted(rows, key=lambda x: (x["classification"], x["refNrhp"])):
            w.writerow([r["element"], r["refNrhpRaw"], r["building"], r["name"], r["classification"],
                        r["nrhpCategory"], r["nrhpName"], r["nrhpCity"], r["nrhpMatchStatus"],
                        r["duplicateRefElements"], r["heritageComplete"], r["version"]])

summary = {}
for state, rows in results.items():
    b = [r for r in rows if r["building"]]
    summary[state] = {
        "extract": f"{state}-261212.osm.pbf (Geofabrik, 2026-12-12)",
        "elementsWithRefNrhp": len(rows),
        "byElementType": dict(collections.Counter(r["element"].split("/")[0] for r in rows)),
        "buildingTagged": len(b),
        "classificationAll": dict(collections.Counter(r["classification"] for r in rows)),
        "classificationBuildingTagged": dict(collections.Counter(r["classification"] for r in b)),
        "uniqueRefs": len({r["refNrhp"] for r in rows}),
        "duplicateRefs": {ref: n for ref, n in collections.Counter(r["refNrhp"] for r in rows).items() if n > 1},
        "heritageComplete": sum(r["heritageComplete"] for r in rows),
        "heritageCompleteBuildingTagged": sum(r["heritageComplete"] for r in b),
    }
json.dump(summary, open(HERE / "summary.json", "w"), indent=1)
print(json.dumps(summary, indent=1))
