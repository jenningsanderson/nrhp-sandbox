#!/usr/bin/env python3
"""Build models/nrhp_buildings.parquet (GeoParquet) from county index.yaml files.

Protocol: pipeline/PUBLISHING.md. Source of truth stays county index.yaml +
models-by-gers/<GERS>.gltf files; parquet is a generated distribution artifact.
Geometry = 3D envelope: footprint Polygon Z (every vertex z = total height,
min_z=0) + bbox covering struct + height_m/min_z/max_z columns.
lon/lat = MODEL ANCHOR = sculpt origin. County-index web lon/lat is NOT
reliably that origin: assumptive/late matches carry the NRHP locator
point (Algeria Shrine Temple / Helena Civic Center sat 57.7 m NE of its
Overture footprint), original matches a rounded centroid (median 2.9 m
off origin). Verified anchors from models/model-anchors.json
(pipeline/model_anchors.py: footprint ring vertex-mean, model bounds
checked against footprint bounds) override the index anchor, and the
registry footprint WKB gives the Polygon Z envelope in CI where no
footprint cache exists. Never the NRHP circumscribed polygon centroid
(Capitol 177 m, Pittock ~1 km, 2026-12-28).
Model blob = GLB binary converted from source glTF (sha256 column = source glTF sha, verified); GLB+ZSTD ~7% smaller and parses directly.
PUBLISHED parquet contains ONLY hand-built models: status=finished,
publishable=true, manual=true. Held/queued/unmatched are excluded
(they remain in county index.yaml; build with --include-unpublished
for a separate local unpublished file, never published to S3).
"""
import glob, hashlib, json, math, os, sys
import yaml
from shapely import from_wkb, to_wkb
from shapely.geometry import Polygon, Point, shape
import pyarrow as pa
import pyarrow.parquet as pq

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.expanduser("~/workspace/helena-procedural-buildings/.cache-nrhp-match")
OUT = os.path.join(ROOT, "models", "nrhp_buildings.parquet")
INCLUDE_UNPUBLISHED = "--include-unpublished" in sys.argv
if INCLUDE_UNPUBLISHED:
    OUT = os.path.join(ROOT, "models", "nrhp_buildings_unpublished.parquet")

def load_footprints():
    fp = {}
    for state in ("montana", "oregon", "florida"):
        for name in (f"overture-{state}.json", f"overture-{state}-buildings.json"):
            p = os.path.join(CACHE, name)
            if not os.path.exists(p):
                continue
            with open(p) as f:
                data = json.load(f)
            for b in data.get("buildings", []):
                if b.get("geometry_wkb_hex"):
                    fp.setdefault(b["id"], b)
            print(f"{name}: cumulative footprints {len(fp)}")
            break
    return fp

def hilbert(x, y, bits=16):
    # Standard xy2d Hilbert curve. (Previous rotation was wrong: row-group
    # bboxes spanned half a state, so a Helena viewport fetched 4 groups /
    # 4.2 MB. Proper curve + extent normalization: 2 groups / 1.2 MB.)
    n = 1 << bits; d = 0; s = n // 2
    while s:
        rx = 1 if (x & s) else 0; ry = 1 if (y & s) else 0
        d += s * s * ((3 * rx) ^ ry)
        if ry == 0:
            if rx == 1: x, y = s - 1 - x, s - 1 - y
            x, y = y, x
        s //= 2
    return d

def to_glb(gltf_bytes):
    """glTF JSON + base64 buffer -> GLB. Lossless for our single-buffer models."""
    import base64, struct
    j = json.loads(gltf_bytes); binb = b""
    for buf in j.get("buffers", []):
        uri = buf.pop("uri", "")
        if uri.startswith("data:"):
            binb += base64.b64decode(uri.split(",", 1)[1])
    js = json.dumps(j, separators=(",", ":")).encode()
    js += b" " * ((4 - len(js) % 4) % 4)
    binb += b"\0" * ((4 - len(binb) % 4) % 4)
    return (struct.pack("<III", 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(binb))
            + struct.pack("<I4s", len(js), b"JSON") + js
            + struct.pack("<I4s", len(binb), b"BIN\0") + binb)

def load_anchors():
    p = os.path.join(ROOT, "models", "model-anchors.json")
    if not os.path.exists(p):
        return {}
    return json.load(open(p)).get("anchors", {})

def main():
    footprints = load_footprints()
    anchors = load_anchors()
    rows = []
    stats = {"no_footprint": 0, "point_geom": 0, "blob": 0, "raw_bytes": 0,
             "anchor_verified": 0, "anchor_unverified": 0, "anchor_missing": 0}
    for idx_path in sorted(glob.glob(os.path.join(ROOT, "models", "*", "*", "index.yaml"))):
        with open(idx_path) as f:
            idx = yaml.safe_load(f)
        state, county = idx["state"], idx["county"]
        for gers, e in (idx.get("models") or {}).items():
            meta = e.get("metadata") or {}
            web = (e.get("web") or [{}])[0]
            manual = bool(web.get("manual") or (meta.get("bestModel") or {}).get("manual")
                          if isinstance(meta.get("bestModel"), dict) else web.get("manual"))
            if not INCLUDE_UNPUBLISHED and not (
                    e.get("status") == "finished" and e.get("publishable") and manual):
                continue  # published parquet: hand-built models only
            nrhp = meta.get("nrhp") or {}
            name = web.get("name") or nrhp.get("name")
            city = web.get("city") or nrhp.get("city")
            address = web.get("address") or nrhp.get("address")
            height = web.get("total")
            for _k in ("model","bestModel"):
                if height is None and isinstance(meta.get(_k),dict):
                    height = meta[_k].get("totalHeightM")
            lon = web.get("lon") or (nrhp.get("point") or [None, None])[0]
            lat = web.get("lat") or (nrhp.get("point") or [None, None])[1]
            # Verified sculpt-origin anchor overrides index web lon/lat
            # (which may be the NRHP locator point, not the footprint).
            anchor = anchors.get(gers)
            if anchor and anchor.get("verified"):
                lon, lat = anchor["lon"], anchor["lat"]
                stats["anchor_verified"] += 1
            elif anchor:
                stats["anchor_unverified"] += 1
            else:
                stats["anchor_missing"] += 1
            # geometry: footprint Polygon Z envelope, else Point at model
            # anchor. NEVER the NRHP circumscribed polygon: its centroid is
            # the grounds/district centre, not the building, and using it
            # as lon/lat misplaced models by up to ~1 km.
            geom = None; geom_source = None
            if anchor and anchor.get("verified") and anchor.get("footprintWkbHex"):
                geom = from_wkb(bytes.fromhex(anchor["footprintWkbHex"]))
                geom_source = "overture-footprint"
            b = footprints.get(gers)
            if geom is None and b:
                geom = from_wkb(bytes.fromhex(b["geometry_wkb_hex"]))
                geom_source = "overture-footprint"
                if height is None:
                    height = b.get("height")
            if geom is None and lon is not None:
                geom = Point(lon, lat); geom_source = "anchor-point"; stats["point_geom"] += 1
            if geom is None:
                stats["no_footprint"] += 1
                continue
            if height is None:
                height = 0.0
            # lift to Polygon Z envelope (z = total height); points stay 2D w/ height col
            if geom.geom_type in ("Polygon", "MultiPolygon"):
                polys = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
                lifted = []
                for p in polys:
                    ext = [(x, y, float(height)) for x, y in p.exterior.coords]
                    ints = [[(x, y, float(height)) for x, y in r.coords] for r in p.interiors]
                    lifted.append(Polygon(ext, ints))
                from shapely.geometry import MultiPolygon
                geom_z = lifted[0] if len(lifted) == 1 else MultiPolygon(lifted)
            else:
                geom_z = geom
            minx, miny, maxx, maxy = geom.bounds
            # model blob
            blob = None; sha = e.get("sha256"); nbytes = e.get("bytes")
            if e.get("modelPath"):
                mp = os.path.join(ROOT, e["modelPath"])
                if os.path.exists(mp):
                    blob = open(mp, "rb").read()
                    real = hashlib.sha256(blob).hexdigest()
                    assert sha is None or real == sha, f"sha mismatch {gers}"
                    sha, nbytes = real, len(blob)
                    stats["blob"] += 1; stats["raw_bytes"] += len(blob)
            prov = meta.get("provenance") or {}
            materials = web.get("materials") or prov.get("materials") or meta.get("materials") or {}
            match = meta.get("match") or {}
            # Model anchor: index web lon/lat (sculpt origin). Only fall
            # back to footprint centroid when the index has no anchor.
            if lon is not None and lat is not None:
                cx, cy = float(lon), float(lat)
            else:
                cx, cy = geom.centroid.x, geom.centroid.y
            rows.append({
                "gers_id": gers,
                "nrhp_refs": e.get("nrhpRefs") or [],
                "name": name, "state": state, "county": county,
                "city": city, "address": address,
                "status": e.get("status"), "publishable": bool(e.get("publishable")),
                "held_reason": e.get("heldReason"),
                "lon": cx, "lat": cy,
                "height_m": float(height), "min_z": 0.0, "max_z": float(height),
                "geometry_source": geom_source,
                "bbox": {"xmin": minx, "ymin": miny, "xmax": maxx, "ymax": maxy},
                "geometry": to_wkb(geom_z, output_dimension=3 if geom_z.has_z else 2),
                "model_blob": to_glb(blob) if blob else None,
                "model_format": "glb" if blob else None,
                "model_bytes": nbytes if blob else None,
                "model_sha256": sha if blob else None,
                "model_path": e.get("modelPath"),
                "match_score": match.get("score"),
                "match_evidence": json.dumps(match, default=str) if match else None,
                "materials_json": json.dumps(materials, default=str) if materials else None,
                "provenance_json": json.dumps(
                    {"provenance": prov, "bestModel": meta.get("bestModel") if isinstance(meta.get("bestModel"),dict) else None,
                     "independentReview": meta.get("independentReview"),
                     "gaps": web.get("gaps"), "footprintMismatch": web.get("footprintMismatch"),
                     "iterations": web.get("iterations"), "triangles": web.get("triangles")},
                    default=str),
            })
    # Geographic sort: Hilbert over the DATASET extent (not global lon/lat,
    # not partitioned by state -- both wreck row-group locality).
    if rows:
        minx = min(r["lon"] for r in rows); maxx = max(r["lon"] for r in rows)
        miny = min(r["lat"] for r in rows); maxy = max(r["lat"] for r in rows)
        rows.sort(key=lambda r: hilbert(
            int((r["lon"] - minx) / max(maxx - minx, 1e-9) * 65535),
            int((r["lat"] - miny) / max(maxy - miny, 1e-9) * 65535)))
    print(f"rows {len(rows)} stats {stats}")
    import collections
    print(collections.Counter((r["state"], r["status"]) for r in rows))
    print(collections.Counter(r["geometry_source"] for r in rows))
    bbox_type = pa.struct([("xmin", pa.float64()), ("ymin", pa.float64()),
                           ("xmax", pa.float64()), ("ymax", pa.float64())])
    schema = pa.schema([
        ("gers_id", pa.string()), ("nrhp_refs", pa.list_(pa.string())),
        ("name", pa.string()), ("state", pa.string()), ("county", pa.string()),
        ("city", pa.string()), ("address", pa.string()),
        ("status", pa.string()), ("publishable", pa.bool_()),
        ("held_reason", pa.string()),
        ("lon", pa.float64()), ("lat", pa.float64()),
        ("height_m", pa.float64()), ("min_z", pa.float64()), ("max_z", pa.float64()),
        ("geometry_source", pa.string()),
        ("bbox", bbox_type), ("geometry", pa.binary()),
        ("model_blob", pa.large_binary()), ("model_format", pa.string()),
        ("model_bytes", pa.int64()), ("model_sha256", pa.string()),
        ("model_path", pa.string()),
        ("match_score", pa.float64()), ("match_evidence", pa.string()),
        ("materials_json", pa.string()), ("provenance_json", pa.string()),
    ])
    table = pa.Table.from_pylist(rows, schema=schema)
    geo_meta = {
        "version": "1.1.0", "primary_column": "geometry",
        "columns": {"geometry": {
            "encoding": "WKB",
            "geometry_types": ["Polygon Z", "MultiPolygon Z", "Point"],
            "crs": {"$schema": "https://proj.org/schemas/v0.7/projjson.schema.json",
                    "type": "GeographicCRS", "name": "WGS 84",
                    "datum_ensemble": {"name": "World Geodetic System 1984 ensemble",
                        "members": [{"name": "World Geodetic System 1984 (Transit)",
                                     "id": {"authority": "EPSG", "code": 1166}}],
                        "ellipsoid": {"name": "WGS 84", "semi_major_axis": 6378137,
                                      "inverse_flattening": 298.257223563},
                        "accuracy": "2.0"},
                    "coordinate_system": {"subtype": "ellipsoidal",
                        "axis": [{"name": "Geodetic latitude", "abbreviation": "Lat",
                                  "direction": "north", "unit": "degree"},
                                 {"name": "Geodetic longitude", "abbreviation": "Lon",
                                  "direction": "east", "unit": "degree"}]},
                    "id": {"authority": "EPSG", "code": 4326}},
            "covering": {"bbox": {"xmin": ["bbox", "xmin"], "ymin": ["bbox", "ymin"],
                                  "xmax": ["bbox", "xmax"], "ymax": ["bbox", "ymax"]}},
        }},
    }
    table = table.replace_schema_metadata({"geo": json.dumps(geo_meta)})
    pq.write_table(table, OUT, compression="zstd", compression_level=19,
                   row_group_size=32, write_statistics=True)
    print(f"wrote {OUT} {os.path.getsize(OUT)/1e6:.1f} MB raw_glTF {stats['raw_bytes']/1e6:.1f} MB")

if __name__ == "__main__":
    main()
