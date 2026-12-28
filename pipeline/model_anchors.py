#!/usr/bin/env python3
"""Audit/fix model placement anchors: model origin vs Overture footprint.

Root cause (2026-12-28, Algeria Shrine Temple / Helena Civic Center):
every bespoke sculpt builder roots the model at the footprint ring
vertex-mean (lon0/lat0 = mean of ring vertices, glTF x=east, z=-north),
but county-index web lon/lat -- the anchor the map and GeoParquet place
the model at -- was often something else: the NRHP locator point for
assumptive/late matches (Civic Center: 57.7 m NE of its footprint) or a
rounded footprint centroid for original matches (median ~2.9 m off the
sculpt origin). Overture footprints are right; the anchor must be the
sculpt origin so model bounds land on footprint bounds.

This tool builds models/model-anchors.json: per GERS, the sculpt-origin
anchor (footprint ring vertex-mean), footprint bbox + WKB (so CI can
build the Polygon Z envelope without a footprint cache), and validation
of model bounds vs footprint bounds. An anchor is only marked verified
when model width/depth and bounds centre match the footprint; otherwise
it is flagged unverified and consumers keep the index anchor (complexes,
reassigned footprints not in cache, merged footprints).

Footprint sources, in preference order: conflation phase1/group JSON
(latest Overture, churn sculpt source), review-queue candidates, local
Overture cache (2026-11-18). Future sculpt runs must record the anchor
in the county index at sculpt time; this registry is the backfill and
the CI-consumable copy.

Usage: python3 pipeline/model_anchors.py [--check]
"""
import glob, json, math, os, sys
import yaml
from shapely import from_wkb, to_wkb
from shapely.geometry import shape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.expanduser("~/workspace/helena-procedural-buildings/.cache-nrhp-match")
OUT = os.path.join(ROOT, "models", "model-anchors.json")


def collect_geometries(obj, out, source):
    if isinstance(obj, dict):
        gers = obj.get("gers") or obj.get("id") or obj.get("gersId")
        geom = obj.get("geometry")
        if isinstance(gers, str) and isinstance(geom, dict) and geom.get("type") in ("Polygon", "MultiPolygon"):
            out.setdefault(gers, []).append((source, geom))
        for v in obj.values():
            collect_geometries(v, out, source)
    elif isinstance(obj, list):
        for v in obj:
            collect_geometries(v, out, source)


def load_footprints():
    """gers -> list of (source, shapely geom), best source first."""
    raw = {}
    for pat in ("conflation/**/phase1*.json", "conflation/**/group*.json",
                "conflation/montana-review-queue.json"):
        for p in sorted(glob.glob(os.path.join(ROOT, pat), recursive=True)):
            try:
                collect_geometries(json.load(open(p)), raw, os.path.relpath(p, ROOT))
            except Exception as e:
                print("skip", p, e)
    fp = {}
    for gers, lst in raw.items():
        seen = []
        for source, geom in lst:
            try:
                g = shape(geom)
            except Exception:
                continue
            if g.is_valid and not g.is_empty and all(not g.equals(s[1]) for s in seen):
                seen.append((source, g))
        if seen:
            fp[gers] = seen
    for name in ("overture-montana.json", "overture-oregon-buildings.json"):
        p = os.path.join(CACHE, name)
        if not os.path.exists(p):
            continue
        data = json.load(open(p))
        for b in (data.get("buildings", []) if isinstance(data, dict) else data):
            if b.get("geometry_wkb_hex"):
                g = from_wkb(bytes.fromhex(b["geometry_wkb_hex"]))
                lst = fp.setdefault(b["id"], [])
                if all(not g.equals(s[1]) for s in lst):
                    lst.append((f"cache:{name}", g))
    return fp


def ring_of(g):
    if g.geom_type == "Polygon":
        return list(g.exterior.coords)
    if g.geom_type == "MultiPolygon":
        return list(max(g.geoms, key=lambda p: p.area).exterior.coords)
    return []


def model_bounds(path):
    d = json.load(open(path))
    mins, maxs = [1e18] * 3, [-1e18] * 3
    for a in d.get("accessors", []):
        if a.get("type") == "VEC3" and "min" in a:
            for i in range(3):
                mins[i] = min(mins[i], a["min"][i])
                maxs[i] = max(maxs[i], a["max"][i])
    # glTF x=east, y=up, z=-north
    return dict(xmin=mins[0], xmax=maxs[0], ymin=-maxs[2], ymax=-mins[2],
                w=maxs[0] - mins[0], d=maxs[2] - mins[2])


def evaluate(g, mb):
    """Sculpt origin + bounds match for one footprint candidate."""
    ring = ring_of(g)
    if len(ring) < 4:
        return None
    olon = sum(p[0] for p in ring) / len(ring)
    olat = sum(p[1] for p in ring) / len(ring)
    kx = 111320 * math.cos(math.radians(olat))
    pts = [[(x - olon) * kx, (y - olat) * 110540] for x, y in ring]
    fp = dict(xmin=min(p[0] for p in pts), xmax=max(p[0] for p in pts),
              ymin=min(p[1] for p in pts), ymax=max(p[1] for p in pts))
    fp["w"] = fp["xmax"] - fp["xmin"]; fp["d"] = fp["ymax"] - fp["ymin"]
    if not mb or fp["w"] <= 0 or fp["d"] <= 0:
        return dict(olon=olon, olat=olat, fp=fp, verified=False, centre_off=None,
                    wr=None, dr=None)
    wr, dr = mb["w"] / fp["w"], mb["d"] / fp["d"]
    cx = (mb["xmin"] + mb["xmax"]) / 2 - (fp["xmin"] + fp["xmax"]) / 2
    cy = (mb["ymin"] + mb["ymax"]) / 2 - (fp["ymin"] + fp["ymax"]) / 2
    centre = math.hypot(cx, cy)
    verified = (0.7 <= wr <= 1.4 and 0.7 <= dr <= 1.4
                and centre <= max(5.0, 0.25 * max(fp["w"], fp["d"])))
    return dict(olon=olon, olat=olat, fp=fp, verified=verified,
                centre_off=centre, wr=wr, dr=dr)


def main():
    check = "--check" in sys.argv
    footprints = load_footprints()
    anchors, stats = {}, {"finished": 0, "verified": 0, "unverified": 0,
                          "no_footprint": 0, "moved_gt5": 0, "moved_gt20": 0}
    worst = []
    for idx_path in sorted(glob.glob(os.path.join(ROOT, "models", "*", "*", "index.yaml"))):
        idx = yaml.safe_load(open(idx_path))
        for gers, e in (idx.get("models") or {}).items():
            if e.get("status") != "finished" or not e.get("publishable"):
                continue
            web = (e.get("web") or [{}])[0]
            if not web.get("manual"):
                continue
            stats["finished"] += 1
            mp = os.path.join(ROOT, e["modelPath"]) if e.get("modelPath") else None
            mb = model_bounds(mp) if mp and os.path.exists(mp) else None
            cands = footprints.get(gers) or []
            if not cands:
                stats["no_footprint"] += 1
                continue
            best = None
            for source, g in cands:
                ev = evaluate(g, mb)
                if ev is None:
                    continue
                score = (ev["verified"], -(ev["centre_off"] or 1e9))
                if best is None or score > best[0]:
                    best = (score, source, g, ev)
            if best is None:
                stats["no_footprint"] += 1
                continue
            _, source, g, ev = best
            lon, lat = web.get("lon"), web.get("lat")
            off = None
            if lon is not None and lat is not None:
                off = math.hypot((lon - ev["olon"]) * 111320 * math.cos(math.radians(ev["olat"])),
                                 (lat - ev["olat"]) * 110540)
            if ev["verified"]:
                stats["verified"] += 1
                if off and off > 5:
                    stats["moved_gt5"] += 1
                if off and off > 20:
                    stats["moved_gt20"] += 1
                    worst.append((off, e.get("nrhpRefs"), web.get("name")))
            else:
                stats["unverified"] += 1
            anchors[gers] = {
                "lon": ev["olon"], "lat": ev["olat"],
                "method": "footprint-ring-vertex-mean (sculpt origin)",
                "verified": ev["verified"],
                "footprintSource": source,
                "bbox": [g.bounds[0], g.bounds[1], g.bounds[2], g.bounds[3]],
                "footprintWkbHex": to_wkb(g).hex(),
                "indexAnchorOffsetM": round(off, 2) if off is not None else None,
                "boundsCentreOffsetM": round(ev["centre_off"], 2) if ev["centre_off"] is not None else None,
                "widthRatio": round(ev["wr"], 3) if ev["wr"] else None,
                "depthRatio": round(ev["dr"], 3) if ev["dr"] else None,
                "nrhpRefs": e.get("nrhpRefs"), "name": web.get("name"),
            }
    print(stats)
    for off, refs, name in sorted(worst, reverse=True)[:15]:
        print(f"  moved {off:.1f} m {refs} {name}")
    civic = anchors.get("0e68ba88-65ff-4ab0-a54a-5c3d34eb55f6")
    print("Civic Center anchor:", civic)
    if not check:
        out = {"schema": "model-anchors/v1",
               "note": "Sculpt-origin anchor per GERS; verified anchors override county-index web lon/lat in manifest + GeoParquet. Unverified = bounds do not match footprint, keep index anchor, review manually.",
               "stats": stats, "anchors": anchors}
        with open(OUT, "w") as f:
            json.dump(out, f, separators=(",", ":"))
        print("wrote", OUT, os.path.getsize(OUT) // 1024, "KB")


if __name__ == "__main__":
    main()
