#!/usr/bin/env python3
"""List buildings whose Overture footprint changed since they were sculpted.

    uv run check-footprints [montana ...]

Every index entry records the GERS ID and `version` its model was built on.
Overture raises `version` when a building changes, so a different number (or
a missing building) means the model may need another look. For one building,
Overture's registry is quicker: uvx overturemaps gers <id>
"""
import argparse, ast, re, sys
from pathlib import Path

from pipeline.overture import buildings_near

ROOT = Path(__file__).resolve().parents[1]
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


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("states", nargs="*", help="state folders under models/ (default: all)")
    states = ap.parse_args().states or sorted(p.name for p in (ROOT / "models").iterdir() if p.is_dir())
    buildings = recorded(states)
    print(f"Checking {len(buildings)} footprints against Overture (about a minute)...", file=sys.stderr, flush=True)
    release, rows = buildings_near([b["point"] for b in buildings.values()], ["id", "version"], 3e-4, ids=buildings)
    changed, gone = compare(buildings, {r["id"]: r["version"] for r in rows})
    for g, b in changed.items(): print(f"changed  {b['state']}/{b['county']}/{b['ref']}  {g}  version {b['version']} -> {b['now']}")
    for g, b in gone.items(): print(f"gone     {b['state']}/{b['county']}/{b['ref']}  {g}  version {b['version']}")
    print(f"{len(changed)} changed and {len(gone)} gone in Overture {release}, out of {len(buildings)}", file=sys.stderr)


if __name__ == "__main__":
    main()
