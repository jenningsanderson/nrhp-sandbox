#!/usr/bin/env python3
"""Refill the Overture footprint caches that sculpt scripts read.

Montana and Washington scripts root their model in a footprint read from
.cache-nrhp-match/, which isn't in git. ensure() fills in whatever is
missing: first from models/<state>/<county>/footprints.json (in git, the
footprints the models were sculpted from), then from Overture's public S3 bucket. Oregon
needs no cache; its footprints are in conflation/oregon/queue.json.

build-state-parquet and the shared helpers in manual/ call this. To fill a
cache by hand: uv run refill-footprints montana
"""
import argparse, json, os, struct, sys, tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
BUCKET = "overturemaps-us-west-2"
# state -> (cache file, the Overture release its models were sculpted from)
CACHES = {
    "montana": (".cache-nrhp-match/overture-montana.json", "2026-11-18.0"),
    "washington": (".cache-nrhp-match/wa-2026-12-16.0/overture-washington-buildings.json", "2026-12-16.0"),
}


def _say(message):
    print(message, file=sys.stderr, flush=True)


def _wanted(state):
    """GERS id -> (lon, lat) or None, for every indexed building with a sculpt script."""
    out = {}
    for index in sorted((ROOT / "models" / state).glob("*/index.yaml")):
        for gers, e in ((yaml.load(index.read_text(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)) or {}).get("models") or {}).items():
            if gers and any((index.parent / str(r) / "sculpt.py").exists() for r in e.get("nrhpRefs") or []):
                out[gers] = next(((w["lon"], w["lat"]) for w in e.get("web") or [] if w.get("lon")), None)
    return out


def _pick_release(pinned, available):
    """Overture only keeps its latest releases, so the pinned one will go away."""
    if pinned in available:
        return pinned
    newest = max(available)
    _say(f"Overture release {pinned} is no longer online; using {newest}. Footprints may differ slightly.")
    return newest


def _fetch(gers, points, pinned):
    """Read these buildings from Overture. points only narrows the search area."""
    import pyarrow.dataset as ds, pyarrow.fs as fs
    s3 = fs.S3FileSystem(anonymous=True, region="us-west-2")
    release = _pick_release(pinned, [i.base_name for i in s3.get_file_info(fs.FileSelector(f"{BUCKET}/release/"))
                                     if i.type == fs.FileType.Directory])
    _say(f"Fetching {len(gers)} footprints from Overture {release} (about a minute)...")
    lons, lats = zip(*points); margin = 0.05
    box = lambda k: ds.field("bbox", k)
    where = ((box("xmin") < max(lons) + margin) & (box("xmax") > min(lons) - margin)
             & (box("ymin") < max(lats) + margin) & (box("ymax") > min(lats) - margin)
             & ds.field("id").isin(sorted(gers)))
    table = ds.dataset(f"{BUCKET}/release/{release}/theme=buildings/type=building/", filesystem=s3,
                       format="parquet").to_table(columns=["id", "geometry", "height", "num_floors"], filter=where)
    return [{"id": r["id"], "geometry_wkb_hex": r["geometry"].hex(), "height": r["height"],
             "num_floors": r["num_floors"]} for r in table.to_pylist()]


def saved(root=None, state="*"):
    """GERS id -> WKB hex, for the footprints kept in git."""
    out = {}
    for path in sorted((root or ROOT).glob(f"models/{state}/*/footprints.json")):
        out.update(json.loads(path.read_text()))
    return out


def rings(wkb_hex):
    """[outer ring, *holes] as (lon, lat) points, closing point included.

    A MultiPolygon gives the part whose outer ring has the most points."""
    raw = bytes.fromhex(wkb_hex); off = 0

    def read(fmt):
        nonlocal off
        values = struct.unpack_from(("<" if raw[0] == 1 else ">") + fmt, raw, off)
        off += struct.calcsize("<" + fmt)
        return values

    def geometry():
        nonlocal off
        off += 1
        kind, count = read("II")
        if kind % 1000 == 6:
            return max((geometry() for _ in range(count)), key=lambda part: len(part[0]))
        return [[read("dd") for _ in range(read("I")[0])] for _ in range(count)]
    return geometry()


def origin(ring):
    """The (lon, lat) a model is placed at: the mean of its ring's points."""
    return sum(p[0] for p in ring) / len(ring), sum(p[1] for p in ring) / len(ring)


def ensure(state, gers=None):
    """Make sure the state's cache holds one building, or all indexed ones. Keeps what is there."""
    if state not in CACHES:
        return
    rel, pinned = CACHES[state]; path = ROOT / rel
    data = json.loads(path.read_text()) if path.exists() else []
    buildings = data["buildings"] if isinstance(data, dict) else data
    have = {b["id"] for b in buildings}
    if gers in have:
        return
    wanted = _wanted(state)
    missing = ({gers} if gers else set(wanted)) - have
    if not missing:
        return
    kept = saved(ROOT, state)
    found = [{"id": g, "geometry_wkb_hex": kept[g]} for g in sorted(missing) if g in kept]
    left = missing - {b["id"] for b in found}
    if left:
        near = [wanted.get(g) for g in left]
        found += _fetch(left, near if all(near) else [p for p in wanted.values() if p], pinned)
        left -= {b["id"] for b in found}
    if left:
        _say(f"No footprint found for {', '.join(sorted(left))}")
    buildings = buildings + found
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write then rename, so another script never reads half a file.
    fd, tmp = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    with os.fdopen(fd, "w") as f:
        json.dump({**(data if isinstance(data, dict) else {}), "buildings": buildings}
                  if state == "montana" else buildings, f)
    os.replace(tmp, path)
    _say(f"{rel}: added {len(found)} footprints, {len(buildings)} total")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("state", choices=sorted(CACHES))
    ensure(ap.parse_args().state)


if __name__ == "__main__":
    main()
