#!/usr/bin/env python3
"""County index validation.

Source of truth (Jennings 2026-12-28):
  models/<state>/<county_slug>/index.yaml
  models/<state>/<county_slug>/models-by-gers/<GERS_ID>.gltf

index.yaml schema nrhp-county-index/v1: see models/INDEX_SCHEMA.md
Command:
  validate   parse every index.yaml, check files/hashes/status/counts

There is no web manifest: the published GeoParquet is the only catalog
(dots/search/extrusion exclusion/model blobs). Do not regenerate one.
"""
import argparse, hashlib, json, re, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
STATES = sorted(p.name for p in (ROOT / "models").iterdir() if p.is_dir()) if (ROOT / "models").exists() else []

def slug(county: str) -> str:
    s = county.strip().lower().replace("&", " and ")
    s = re.sub(r"[^a-z0-9]+", "_", s).strip("_")
    return s or "unknown"

def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def county_of(m: dict) -> str:
    return ((m.get("nrhp") or {}).get("county") or (m.get("model") or {}).get("county")
            or m.get("county") or "Unknown")

def refs_of(m: dict) -> list:
    refs = (m.get("nrhpRefs") or (m.get("model") or {}).get("nrhpRefs")
            or [m.get("nrhpRef") or (m.get("nrhp") or {}).get("ref")
                or (m.get("model") or {}).get("nrhpRef")])
    return [str(r) for r in refs if r]

def held_of(m: dict):
    bm = m.get("bestModel") if isinstance(m.get("bestModel"), dict) else {}
    held = bool(m.get("held") or (m.get("model") or {}).get("held") or bm.get("held")
                or bm.get("kind") == "held")
    reason = (m.get("heldReason") or (m.get("model") or {}).get("heldReason")
              or bm.get("heldReason") or bm.get("note"))
    return held, reason

def split_counties(county: str):
    """Multi-county values separated by ; or / ; 'Lewis and Clark' is one county."""
    parts = [p.strip() for p in re.split(r"[;/]", county) if p.strip()]
    return parts or ["Unknown"]

def load_indexes(state):
    for idx in sorted((ROOT / "models" / state).glob("*/index.yaml")):
        yield idx, yaml.safe_load(open(idx))

def validate():
    ok = True
    for state in STATES:
        total = finished = held = queued = pub_refs = files = 0
        seen_gers, hashes = set(), {}
        for idx, data in load_indexes(state):
            assert data["schema"] == "nrhp-county-index/v1", idx
            for gers, e in data["models"].items():
                total += 1
                if gers in seen_gers:
                    print("DUPLICATE GERS", state, gers); ok = False
                seen_gers.add(gers)
                assert (e["gersId"] == gers or (e["gersId"] is None and gers.startswith("unmatched-"))) and e["status"] in ("finished", "held", "queued", "unmatched")
                assert e["publishable"] == (e["status"] == "finished")
                if e["status"] == "finished": finished += 1; pub_refs += len(e["nrhpRefs"])
                elif e["status"] == "held": held += 1
                else: queued += 1
                if e["modelFile"]:
                    p = idx.parent / e["modelFile"]
                    if not p.exists():
                        print("MISSING", p); ok = False; continue
                    files += 1
                    if p.stat().st_size != e["bytes"] or sha256(p) != e["sha256"]:
                        print("HASH/BYTES MISMATCH", p); ok = False
                    hashes.setdefault(e["sha256"], []).append(gers)
                elif e["status"] not in ("queued", "held", "unmatched"):
                    print("NO FILE BUT NOT QUEUED", state, gers); ok = False
            # every file on disk indexed
            on_disk = {p.stem for p in (idx.parent / "models-by-gers").glob("*.gltf")} \
                if (idx.parent / "models-by-gers").exists() else set()
            indexed = {g for g, e in data["models"].items() if e["modelFile"]}
            if on_disk != indexed:
                print("UNINDEXED/MISSING FILES", idx, on_disk ^ indexed); ok = False
        dup_hashes = {h: g for h, g in hashes.items() if len(g) > 1}
        print(f"{state}: entries={total} finished={finished} held={held} queued={queued} "
              f"publishableRefs={pub_refs} modelFiles={files} duplicateHashes={len(dup_hashes)}")
    print("VALIDATE", "OK" if ok else "FAILED")
    return ok


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["validate"])
    a = ap.parse_args()
    sys.exit(0 if validate() else 1)
