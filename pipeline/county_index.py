#!/usr/bin/env python3
"""County index validation.

Source of truth (Jennings 2026-12-28):
  models/<state>/<county_slug>/index.yaml
  models/<state>/<county_slug>/<NRHP_REF>/sculpt.py + README.md
GitHub is code only: model binaries/packages/parquet are generated
(zip/S3), never committed, so validation checks sculpt scripts, not
model files. Every model ships with quality noted; status/heldReason
record quality/identity, they do not withhold a model.

index.yaml schema nrhp-county-index/v1: see models/INDEX_SCHEMA.md
Command:
  validate   parse every index.yaml, check files/hashes/status/counts

There is no web manifest: the published GeoParquet is the only catalog
(dots/search/extrusion exclusion/model blobs). Do not regenerate one.
"""
import argparse, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
STATES = sorted(p.name for p in (ROOT / "models").iterdir() if p.is_dir()) if (ROOT / "models").exists() else []

# What stops a footprint from fitting its building: the allowed values of `footprintProblem`.
FOOTPRINT_PROBLEMS = {
    "none": "the footprint fits, or is close enough to build on",
    "too-big": "it also covers something else, or is much larger than the building",
    "too-small": "it covers only part of the building",
    "wrong-shape": "its size, shape or direction contradicts the nomination",
    "wrong-building": "it belongs to a different building",
    "unsure-match": "we can't tell whether it is this building",
    "one-of-several": "the listing has several buildings and this is only one of them",
    "missing": "Overture has no footprint for the building",
    "demolished": "the building no longer exists",
    "unchecked": "nobody has recorded whether it fits (older entries only)",
}

def load_indexes(state):
    for idx in sorted((ROOT / "models" / state).glob("*/index.yaml")):
        yield idx, yaml.safe_load(open(idx))

def validate():
    ok = True
    for state in STATES:
        total = finished = held = queued = pub_refs = files = 0
        seen_gers = set()
        for idx, data in load_indexes(state):
            assert data["schema"] == "nrhp-county-index/v1", idx
            for gers, e in data["models"].items():
                total += 1
                if gers in seen_gers:
                    print("DUPLICATE GERS", state, gers); ok = False
                seen_gers.add(gers)
                assert (e["gersId"] == gers or (e["gersId"] is None and gers.startswith("unmatched-"))) and e["status"] in ("finished", "held", "queued", "unmatched")
                # legacy publishable flag mirrors finished; shipping is
                # ship-everything-with-quality, see INDEX_SCHEMA.md
                if e["status"] in ("finished", "held") and e.get("footprintProblem") not in FOOTPRINT_PROBLEMS:
                    print("BAD footprintProblem", idx, gers, e.get("footprintProblem")); ok = False
                if e["status"] == "finished": finished += 1; pub_refs += len(e["nrhpRefs"])
                elif e["status"] == "held": held += 1
                else: queued += 1
                for ref in e["nrhpRefs"]:
                    if (idx.parent / str(ref) / "sculpt.py").exists():
                        files += 1
            # every sculpt script on disk is indexed
            on_disk = {p.parent.name for p in idx.parent.glob("*/sculpt.py")}
            indexed = {str(r) for e in data["models"].values() for r in e["nrhpRefs"]}
            if not on_disk <= indexed:
                print("UNINDEXED SCULPT SCRIPTS", idx, on_disk - indexed); ok = False
        print(f"{state}: entries={total} finished={finished} held={held} queued={queued} "
              f"publishableRefs={pub_refs} sculptScripts={files}")
    print("VALIDATE", "OK" if ok else "FAILED")
    return ok


def main():
    ap = argparse.ArgumentParser(prog="validate-county-indexes")
    ap.add_argument("cmd", nargs="?", choices=["validate"], default="validate")
    ap.parse_args()
    sys.exit(0 if validate() else 1)


if __name__ == "__main__":
    main()
