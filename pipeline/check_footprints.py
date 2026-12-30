#!/usr/bin/env python3
"""List buildings whose Overture footprint changed since they were sculpted.

    uv run check-footprints [montana ...]

Every index entry records the GERS ID and `version` its model was built on.
Overture raises `version` when a building changes, so a different number (or
a missing building) means the model may need another look. For one building,
Overture's registry is quicker: uvx overturemaps gers <id>
"""
import argparse, ast, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
BUCKET = "overturemaps-us-west-2"
FOOTPRINTS = re.compile(r"^FOOTPRINTS=(\[.*?^\])", re.M | re.S)


def recorded(states):
    """GERS id -> {state, county, ref, version, point}, read from the sculpt scripts."""
    out = {}
    for state in states:
        for script in sorted((ROOT / "models" / state).glob("*/*/sculpt.py")):
            m = FOOTPRINTS.search(script.read_text())
            for f in ast.literal_eval(m[1]) if m else []:
                out[f["gersId"]] = {"state": state, "county": script.parts[-3], "ref": script.parts[-2],
                                    "version": f["version"], "point": f["outline"][0]}
    return out


def compare(buildings, current):
    """(changed, gone): the recorded buildings that differ from {GERS id: version}."""
    changed = {g: b | {"now": current[g]} for g, b in buildings.items() if g in current and current[g] != b["version"]}
    return changed, {g: b for g, b in buildings.items() if g not in current}


def current_versions(buildings):
    """Release name and {GERS id: version}, reading only the parts of the newest release that cover these buildings."""
    import pyarrow as pa, pyarrow.compute as pc, pyarrow.fs as fs, pyarrow.parquet as pq
    s3 = fs.S3FileSystem(anonymous=True, region="us-west-2")
    ls = lambda path: s3.get_file_info(fs.FileSelector(f"{BUCKET}/{path}"))
    release = max(i.base_name for i in ls("release/") if i.type == fs.FileType.Directory)
    ids = pa.array(list(buildings)); points = [b["point"] for b in buildings.values()]; near = 3e-4

    def groups(path):
        meta = pq.ParquetFile(path, filesystem=s3).metadata
        col = {meta.row_group(0).column(i).path_in_schema: i for i in range(meta.num_columns)}
        for g in range(meta.num_row_groups):
            s = lambda k: meta.row_group(g).column(col["bbox." + k]).statistics
            x0, x1, y0, y1 = s("xmin").min, s("xmax").max, s("ymin").min, s("ymax").max
            if any(x0 - near <= x <= x1 + near and y0 - near <= y <= y1 + near for x, y in points): yield path, g

    def read(part):
        t = pq.ParquetFile(part[0], filesystem=s3).read_row_group(part[1], columns=["id", "version"], use_threads=False)
        return t.filter(pc.is_in(t["id"], value_set=ids)).to_pylist()

    files = [i.path for i in ls(f"release/{release}/theme=buildings/type=building/") if i.path.endswith(".parquet")]
    with ThreadPoolExecutor(16) as pool:
        parts = [p for found in pool.map(lambda f: list(groups(f)), files) for p in found]
        return release, {r["id"]: r["version"] for rows in pool.map(read, parts) for r in rows}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("states", nargs="*", help="state folders under models/ (default: all)")
    states = ap.parse_args().states or sorted(p.name for p in (ROOT / "models").iterdir() if p.is_dir())
    buildings = recorded(states)
    print(f"Checking {len(buildings)} footprints against Overture (about a minute)...", file=sys.stderr, flush=True)
    release, now = current_versions(buildings)
    changed, gone = compare(buildings, now)
    for g, b in changed.items(): print(f"changed  {b['state']}/{b['county']}/{b['ref']}  {g}  version {b['version']} -> {b['now']}")
    for g, b in gone.items(): print(f"gone     {b['state']}/{b['county']}/{b['ref']}  {g}  version {b['version']}")
    print(f"{len(changed)} changed and {len(gone)} gone in Overture {release}, out of {len(buildings)}", file=sys.stderr)


if __name__ == "__main__":
    main()
