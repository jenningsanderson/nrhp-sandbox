#!/usr/bin/env python3
"""List the Register buildings that need mapping before they can be modelled.

    uv run build-mapping-tasks [montana ...]

Compares the National Register's points with our indexes and with the newest
Overture buildings, and writes one file per kind of problem to mapping-tasks/:

  draw.geojson    nothing is mapped near the Register's point
  find.geojson    buildings are mapped there, but we don't know which is listed
  redraw.geojson  the matched footprint is too big, too small, or the wrong shape

Each feature is one MapRoulette task. Nothing is uploaded.
"""
import argparse, json, math, re, subprocess, sys, time, urllib.parse
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "mapping-tasks"
REGISTER = ("https://mapservices.nps.gov/arcgis/rest/services/cultural_resources/"
            "nrhp_locations/MapServer/0/query")
NEAR_M = 50     # Register points are often this far off
SEARCH_M = 150

# Our notes on why a footprint doesn't fit, sorted into what a mapper would see. First match wins.
PROBLEMS = [
    ("another building", r"named '|wrong building|successor"),
    ("too small", r"fragment|undersized|far too small|too small for|covers only|only part of|only one of|main block only|slice of|/partial"),
    ("too big", r"merg|oversize|over-?extent|far larger|block-scale|whole block|cannot contain|covers "),
    ("wrong shape", r"clearly wrong|wrong|rematch|contradict"),
]
# Notes on finished models are often graded; only the serious ones need a mapper.
FINE = re.compile(r"^\W*(minor|moderate|partial:|none\b)|:\s*good\b|\b(used|followed) as-is\b|consistent with|not held", re.I)
WHAT = {
    "another building": "The outline we matched seems to be a different building.",
    "too small": "The outline seems to cover only part of the building.",
    "too big": "The outline seems to cover more than this building, such as a neighbour, garage or addition.",
    "wrong shape": "The outline doesn't fit the building described in the nomination.",
}
NO_FOOTPRINT = re.compile(r"no defensible footprint|no footprint for|0 buildings in|only footprint", re.I)


def problem(note, name=""):
    """What's wrong with a footprint according to our note, or None if it fits or the note is about something else."""
    if not note or FINE.search(note): return None
    found = next((kind for kind, words in PROBLEMS if re.search(words, note, re.I)), None)
    if found == "another building":  # the outline may simply carry this building's own name
        words = lambda text: {w for w in re.findall(r"[a-z]{4,}", text.lower())} - {"building", "house", "school", "church", "hall", "county"}
        named = re.search(r"named '([^']+)'", note)
        if named and words(name) and words(name) <= words(named[1]): return problem(note.replace(named[0], ""), name)
    return found


def metres(a, b):
    """Distance between two lon/lat points, good enough for a few hundred metres."""
    return math.hypot((a[0] - b[0]) * 111320 * math.cos(math.radians(a[1])), (a[1] - b[1]) * 110540)


def distance(point, geometry):
    """Metres from a lon/lat point to a shapely geometry (0 inside it)."""
    from shapely.geometry import Point
    from shapely.ops import nearest_points
    here = Point(point)
    near = nearest_points(geometry, here)[0]
    return metres(point, (near.x, near.y))


def register(state, refresh=False):
    """Reference number -> Register record with a public point. The Park Service leaves out restricted sites.

    Its service turns requests away when asked too often, so the answer is kept in .cache-register/.
    """
    cache = ROOT / ".cache-register" / f"{state}.json"
    if refresh or not cache.exists():
        found = {}
        while True:
            query = urllib.parse.urlencode({"where": f"State='{state.replace('_', ' ').upper()}'", "outSR": 4326, "resultRecordCount": 1000,
                                            "f": "geojson", "outFields": "*", "resultOffset": len(found)}, safe="*")
            got = subprocess.run(["curl", "-sSf", "-m", "90", f"{REGISTER}?{query}"], capture_output=True, text=True)
            page = json.loads(got.stdout) if got.returncode == 0 else {}
            if "features" not in page:
                raise SystemExit(f"The Park Service's map service refused the request for {state} ({got.stderr.strip() or page}). Try again later.")
            found |= {f["id"]: f["properties"] | {"point": f["geometry"]["coordinates"][:2]} for f in page["features"]}
            if len(page["features"]) < 1000: break
            time.sleep(2)
        cache.parent.mkdir(exist_ok=True); cache.write_text(json.dumps(list(found.values())))
    records = {}
    for r in json.loads(cache.read_text()): records.setdefault(r["NRIS_Refnum"], r)
    return records


def indexed(state):
    """Reference number -> (index entry, note on a poor footprint)."""
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    out = {}
    for index in sorted((ROOT / "models" / state).glob("*/index.yaml")):
        for e in (yaml.load(index.read_text(), loader).get("models") or {}).values():
            for ref in map(str, e.get("nrhpRefs") or []):
                if e["status"] == "finished":
                    notes = [w.get("footprintMismatch") for w in e.get("web") or [] if str(w.get("ref")) == ref]
                    note = next((n for n in notes if isinstance(n, str)), None)
                else: note = e.get("heldReason")
                out[ref] = (e, note)
    return out


def sort_out(record, entry, note, near, footprint):
    """(file, problem) for one Register building, or None when mapping wouldn't help.

    near: distances in metres to buildings around the point. footprint: the matched building, if it still exists.
    """
    if record["ResType"] != "building" or record["STATUS"] != "Listed": return None
    status = entry["status"] if entry else "not indexed"
    if status in ("finished", "held") and not NO_FOOTPRINT.search(note or ""):
        wrong = problem(note, record["RESNAME"])
        if wrong == "another building": return "find", wrong
        return ("redraw", wrong) if wrong and footprint else None
    if status == "queued": return None
    return ("find", "several nearby" if sum(d <= NEAR_M for d in near) > 1 else "one nearby") if any(d <= NEAR_M for d in near) else ("draw", "nothing nearby")


def feature(ref, state, record, kind, wrong, footprint):
    from shapely.geometry import mapping
    osm = next((s["record_id"] for s in (footprint or {}).get("sources") or [] if s.get("dataset") == "OpenStreetMap" and s.get("record_id")), None)
    osm = re.match(r"([nwr])(\d+)", osm) if osm else None
    where = ", ".join(x for x in (record["Address"], record["City"], f"{record['County']} County") if x and x.strip())
    house = re.match(r"\d", record["Address"] or "")
    props = {"ref": ref, "name": record["RESNAME"], "where": where, "state": state,
             "problem": WHAT.get(wrong, ""), "problemType": wrong,
             "register": f"https://npgallery.nps.gov/AssetDetail/NRIS/{ref}",
             "nomination": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{ref}.pdf",
             "photos": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{ref}.pdf",
             "mr:priority": "high" if record["Is_NHL"] else "medium" if house else "low"}
    if footprint:
        props["outlineFrom"] = "OpenStreetMap" if osm else "a computer-drawn dataset, so it is probably not in OpenStreetMap"
        if osm: props["osm"] = f"https://www.openstreetmap.org/{ {'n': 'node', 'w': 'way', 'r': 'relation'}[osm[1]]}/{osm[2]}"
        props["gersId"] = footprint["id"]
    geometry = mapping(footprint["shape"]) if kind == "redraw" else {"type": "Point", "coordinates": [round(v, 7) for v in record["point"]]}
    return {"type": "Feature", "id": f"nrhp-{ref}", "properties": props, "geometry": geometry}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("states", nargs="*", help="state folders under models/ (default: all)")
    ap.add_argument("--refresh", action="store_true", help="download the Register's records again")
    args = ap.parse_args(); states = args.states or sorted(p.name for p in (ROOT / "models").iterdir() if p.is_dir())
    from shapely import STRtree, from_wkb
    from shapely.geometry import Point
    from pipeline.overture import buildings_near
    say = lambda text: print(text, file=sys.stderr, flush=True)

    records, entries = {}, {}
    for state in states:
        say(f"Reading {state} from the National Register...")
        entries |= {(state, r): e for r, e in indexed(state).items()}
        records |= {(state, r): x for r, x in register(state, args.refresh).items()}
    todo = {k: x for k, x in records.items() if x["ResType"] == "building" and
            (k not in entries or entries[k][0]["status"] != "finished" or problem(entries[k][1], x["RESNAME"]))}
    say(f"Looking for {len(todo)} buildings in Overture (about a minute)...")
    points = [x["point"] for x in todo.values()] + [[w["lon"], w["lat"]] for k in todo if k in entries for w in entries[k][0].get("web") or [] if w.get("lon")]
    release, rows = buildings_near(points, ["id", "geometry", "sources"], 0.0025)
    for r in rows: r["shape"] = from_wkb(r["geometry"])
    by_id = {r["id"]: r for r in rows}; rows = list(by_id.values()); tree = STRtree([r["shape"] for r in rows])

    files, skipped = {"draw": [], "find": [], "redraw": []}, Counter()
    for (state, ref), record in sorted(todo.items()):
        entry, note = entries.get((state, ref), (None, None))
        around = [distance(record["point"], rows[i]["shape"]) for i in tree.query(Point(record["point"]).buffer(0.0025))]
        footprint = by_id.get(entry.get("gersId")) if entry else None
        found = sort_out(record, entry, note, [d for d in around if d <= SEARCH_M], footprint)
        if not found: skipped[entry["status"] if entry else "not indexed"] += 1; continue
        files[found[0]].append(feature(ref, state, record, *found, footprint if found[0] == "redraw" else None))
    OUT.mkdir(exist_ok=True)
    for name, features in files.items():
        body = ",\n".join(json.dumps(f, ensure_ascii=False) for f in features)
        (OUT / f"{name}.geojson").write_text('{"type": "FeatureCollection", "features": [\n' + body + "\n]}\n")
        print(name, len(features), dict(Counter(f["properties"]["state"] for f in features)), dict(Counter(f["properties"]["problemType"] for f in features)))
    print(f"Overture {release}. No mapping needed: {dict(skipped)}")


if __name__ == "__main__":
    main()
