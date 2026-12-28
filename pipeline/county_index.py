#!/usr/bin/env python3
"""County index refactor / validate / manifest generation.

Source of truth (Jennings 2026-12-28):
  models/<state>/<county_slug>/index.yaml
  models/<state>/<county_slug>/models-by-gers/<GERS_ID>.gltf

index.yaml schema nrhp-county-index/v1: see models/INDEX_SCHEMA.md
Commands:
  refactor   old models/<state>/by-gers/<gers>/{metadata.json,model.gltf} -> county tree
  validate   parse every index.yaml, check files/hashes/status/counts
  manifest   regenerate models/<state>/manifest-web.json from county indexes (publishable only)
"""
import argparse, hashlib, json, re, shutil, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
STATES = ["montana", "oregon", "florida"]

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

def refactor():
    for state in STATES:
        old = ROOT / "models" / state / "by-gers"
        if not old.exists():
            print(state, "no by-gers, skip"); continue
        manifest_path = ROOT / "models" / state / "manifest-web.json"
        web_by_gers = {}
        if manifest_path.exists():
            for e in json.load(open(manifest_path)).get("models", []):
                web_by_gers.setdefault(e["gers"], []).append(e)
        counties = {}
        for packet in sorted(old.iterdir()):
            if not packet.is_dir():
                continue
            gers = packet.name
            m = json.load(open(packet / "metadata.json"))
            county_raw = county_of(m)
            parts = split_counties(county_raw)
            primary, also = parts[0], parts[1:]
            cslug = slug(primary)
            model_src = packet / "model.gltf"
            has_model = model_src.exists()
            held, reason = held_of(m)
            web = web_by_gers.get(gers, [])
            # A GERS in the publishable manifest is finished even if packet
            # metadata carries a stale held flag for a different shared ref.
            status = "finished" if web else ("held" if held else ("finished" if has_model else "queued"))
            held_refs = [r for r in refs_of(m) if held and r not in {w.get("ref") for w in web}]
            refs = refs_of(m)
            for w in web_by_gers.get(gers, []):  # shared-GERS refs live in manifest
                if w.get("ref") and w["ref"] not in refs:
                    refs.append(w["ref"])
            entry = {
                "gersId": gers,
                "nrhpRefs": refs,
                "status": status,               # finished | held | queued
                "publishable": status == "finished",
                "held": status == "held",
                "heldReason": reason if status == "held" else None,
                "heldRefs": held_refs,
                "staleHeldReason": reason if held and status != "held" else None,
                "county": primary,
                "countySlug": cslug,
                "alsoInCounties": also,
                "modelFile": f"models-by-gers/{gers}.gltf" if has_model else None,
                "modelPath": f"models/{state}/{cslug}/models-by-gers/{gers}.gltf" if has_model else None,
                "bytes": model_src.stat().st_size if has_model else None,
                "sha256": sha256(model_src) if has_model else None,
                "web": web_by_gers.get(gers, []),   # slim manifest entries, path updated on manifest regen
                "metadata": m,                       # full original packet metadata, verbatim
            }
            counties.setdefault(cslug, {"county": primary, "models": {}})["models"][gers] = entry
            if has_model:
                dest = ROOT / "models" / state / cslug / "models-by-gers" / f"{gers}.gltf"
                dest.parent.mkdir(parents=True, exist_ok=True)
                if dest.exists() and sha256(dest) != entry["sha256"]:
                    sys.exit(f"hash conflict {dest}")
                shutil.copy2(model_src, dest)
        for cslug, data in sorted(counties.items()):
            models = data["models"]
            index = {
                "schema": "nrhp-county-index/v1",
                "state": state,
                "county": data["county"],
                "countySlug": cslug,
                "counts": {
                    "entries": len(models),
                    "finished": sum(e["status"] == "finished" for e in models.values()),
                    "held": sum(e["status"] == "held" for e in models.values()),
                    "queued": sum(e["status"] == "queued" for e in models.values()),
                    "publishableRefs": sum(len(e.get("web") or []) or (len(e["nrhpRefs"]) if e["publishable"] else 0) for e in models.values()),
                },
                "models": models,
            }
            out = ROOT / "models" / state / cslug / "index.yaml"
            out.parent.mkdir(parents=True, exist_ok=True)
            with open(out, "w") as f:
                yaml.safe_dump(index, f, sort_keys=False, allow_unicode=True, width=120)
            # counties with no models still get models-by-gers/ placeholder note via index only
        print(state, "counties", len(counties),
              "entries", sum(len(c["models"]) for c in counties.values()))
    print("refactor done; old by-gers dirs left in place until validate passes")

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
                if e["status"] == "finished": finished += 1; pub_refs += len(e.get("web") or []) or len(e["nrhpRefs"])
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

def load_anchors():
    """Verified sculpt-origin anchors (pipeline/model_anchors.py).

    County-index web lon/lat is not reliably the sculpt origin: late /
    assumptive matches carry the NRHP locator point (Civic Center was
    57.7 m off its footprint). Verified anchors override it everywhere
    a model is placed; unverified entries keep the index anchor.
    """
    p = ROOT / "models" / "model-anchors.json"
    if not p.exists():
        return {}
    return {g: a for g, a in json.load(open(p)).get("anchors", {}).items()
            if a.get("verified")}

def manifest():
    anchors = load_anchors()
    for state in STATES:
        models = []
        for idx, data in load_indexes(state):
            for gers, e in data["models"].items():
                if not e["publishable"]:
                    continue
                for web in e.get("web") or []:
                    w = dict(web); w["path"] = e["modelPath"]
                    a = anchors.get(gers)
                    if a:
                        w["lon"], w["lat"] = a["lon"], a["lat"]
                        w["anchorMethod"] = a["method"]
                    models.append(w)
        if models:
            out = ROOT / "models" / state / "manifest-web.json"
            json.dump({"state": state, "count": len(models),
                       "generatedFrom": "models/%s/<county>/index.yaml" % state,
                       "models": models}, open(out, "w"), indent=1)
            print(state, "manifest", len(models), out)
        else:
            print(state, "no publishable models, no manifest")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["refactor", "validate", "manifest"])
    a = ap.parse_args()
    if a.cmd == "refactor": refactor()
    elif a.cmd == "validate": sys.exit(0 if validate() else 1)
    else: manifest()
