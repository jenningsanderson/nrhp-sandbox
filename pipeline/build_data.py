#!/usr/bin/env python3
"""Build Helena procedural-building data and a ranked mapping-quality list.

Uses the vendored Overture range-reader in pipeline/overture_reader.py to
avoid transferring whole Overture part files.
Scope is the Overture divisions locality polygon for Helena, Montana.
"""
from __future__ import annotations

import csv
import json
import math
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import overture_reader as bd  # noqa: E402
from shapely.geometry import mapping  # noqa: E402
from shapely.strtree import STRtree  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
bd.CACHE = ROOT / ".cache"
OUT = ROOT / "public" / "data"
BROAD_BBOX = (-112.15, 46.52, -111.88, 46.68)
RELEASE = "2026-11-18.0"

BUILDING_COLUMNS = [
    "id", "names", "sources", "level", "height", "min_height",
    "is_underground", "num_floors", "num_floors_underground", "subtype",
    "class", "facade_color", "facade_material", "roof_material",
    "roof_shape", "roof_color", "roof_height", "roof_direction",
    "roof_orientation", "geometry", "has_parts", "version", "bbox",
]


def primary_name(row: dict[str, Any]) -> str | None:
    names = row.get("names")
    if isinstance(names, dict):
        return bd.clean_text(names.get("primary"))
    return None


def source_datasets(row: dict[str, Any]) -> list[str]:
    out = []
    for source in row.get("sources") or []:
        if isinstance(source, dict) and not source.get("property"):
            dataset = source.get("dataset")
            if dataset and dataset not in out:
                out.append(dataset)
    return out


def rounded_geom(geom: Any, precision: int = 6) -> dict[str, Any]:
    data = mapping(geom)

    def rnd(value: Any) -> Any:
        if isinstance(value, (list, tuple)):
            return [rnd(v) for v in value]
        return round(float(value), precision)

    return {"type": data["type"], "coordinates": rnd(data["coordinates"])}


def address_label(row: dict[str, Any]) -> str | None:
    number = bd.clean_text(str(row.get("number") or ""))
    street = bd.clean_text(row.get("street"))
    unit = bd.clean_text(row.get("unit"))
    label = " ".join(part for part in [number, street] if part)
    if unit:
        label = f"{label} #{unit}".strip()
    return label or None


def place_category(row: dict[str, Any]) -> str | None:
    categories = row.get("categories") or {}
    if isinstance(categories, dict):
        return bd.clean_text(categories.get("primary"))
    return None


def estimated_height(row: dict[str, Any], area: float) -> tuple[float, str]:
    height = row.get("height")
    if height and float(height) > 0:
        return round(float(height), 2), "overture-height"
    floors = row.get("num_floors")
    if floors and int(floors) > 0:
        return round(max(2.8, int(floors) * 3.2), 2), "overture-floors"
    cls = (row.get("class") or "").lower()
    subtype = (row.get("subtype") or "").lower()
    if cls in {"garage", "shed", "shelter", "carport"}:
        return 3.0, "class-default"
    if cls in {"house", "detached", "semidetached_house", "residential"} or subtype == "residential":
        return (5.6 if area > 180 else 4.6), "class-default"
    if cls in {"apartments", "office", "commercial", "retail", "school", "hospital", "government"}:
        return 9.0, "class-default"
    if cls in {"warehouse", "industrial", "hangar"}:
        return 7.0, "class-default"
    if area > 2500:
        return 9.0, "area-default"
    if area > 700:
        return 6.5, "area-default"
    if area < 45:
        return 3.0, "area-default"
    return 5.0, "area-default"


def estimated_floors(row: dict[str, Any], height: float) -> int:
    floors = row.get("num_floors")
    if floors and int(floors) > 0:
        floor_height = height / int(floors)
        if 2.2 <= floor_height <= 5.5:
            return int(floors)
    return max(1, round(height / 3.2))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    bd.CACHE.mkdir(parents=True, exist_ok=True)
    release = bd.overture_latest_release() if RELEASE == "latest" else RELEASE
    print(f"Overture release {release}")

    divisions, _ = bd.read_overture_type(
        release, "divisions", "division_area", BROAD_BBOX,
        ["id", "names", "subtype", "class", "country", "region",
         "admin_level", "geometry", "bbox", "sources"],
    )
    helena = next(
        row for row in divisions
        if primary_name(row) == "Helena" and row.get("subtype") == "locality"
    )
    boundary = bd.geom_from_row(helena)
    bbox = tuple(boundary.bounds)
    print(f"Helena boundary {helena['id']} bbox={bbox}")

    buildings_raw, _ = bd.read_overture_type(
        release, "buildings", "building", bbox, BUILDING_COLUMNS
    )
    addresses_raw, _ = bd.read_overture_type(
        release, "addresses", "address", bbox,
        ["id", "number", "street", "unit", "postcode", "address_levels",
         "sources", "geometry", "bbox"],
    )
    places_raw, _ = bd.read_overture_type(
        release, "places", "place", bbox,
        ["id", "names", "categories", "confidence", "addresses",
         "sources", "geometry", "bbox", "version"],
    )
    roads_raw, _ = bd.read_overture_type(
        release, "transportation", "segment", bbox,
        ["id", "names", "sources", "subtype", "class", "road",
         "geometry", "bbox"],
    )
    print(
        f"raw buildings={len(buildings_raw)} addresses={len(addresses_raw)} "
        f"places={len(places_raw)} roads={len(roads_raw)}"
    )

    address_items = [
        (row, geom) for row in addresses_raw
        if (geom := bd.geom_from_row(row)) is not None and not geom.is_empty
    ]
    place_items = [
        (row, geom) for row in places_raw
        if (geom := bd.geom_from_row(row)) is not None and not geom.is_empty
    ]
    address_tree = STRtree([geom for _, geom in address_items])
    place_tree = STRtree([geom for _, geom in place_items])

    features: list[dict[str, Any]] = []
    matching: list[dict[str, Any]] = []

    for row in buildings_raw:
        geom = bd.geom_from_row(row)
        if geom is None or geom.is_empty or geom.geom_type not in {"Polygon", "MultiPolygon"}:
            continue
        if not boundary.covers(geom.representative_point()):
            continue
        if row.get("is_underground"):
            continue
        geom_utm = bd.to_utm(geom)
        area = float(geom_utm.area)
        if area < 4:
            continue
        centroid = geom.representative_point()
        height, height_source = estimated_height(row, area)
        floors = estimated_floors(row, height)
        name = primary_name(row)
        cls = bd.clean_text(row.get("class"))
        subtype = bd.clean_text(row.get("subtype"))
        sources = source_datasets(row)

        address_hits = [
            address_items[i] for i in address_tree.query(geom)
            if geom.covers(address_items[i][1])
        ]
        nearest_address = None
        nearest_address_m = None
        if address_hits:
            nearest_address = address_hits[0][0]
            nearest_address_m = 0.0
        else:
            nearest_idx = address_tree.nearest(geom)
            if nearest_idx is not None:
                candidate_row, candidate_geom = address_items[int(nearest_idx)]
                distance = float(bd.to_utm(geom).distance(bd.to_utm(candidate_geom)))
                nearest_address_m = round(distance, 1)
                if distance <= 25:
                    nearest_address = candidate_row
        address = address_label(nearest_address) if nearest_address else None

        place_hits = [
            place_items[i] for i in place_tree.query(geom)
            if geom.covers(place_items[i][1])
        ]
        place_names = [primary_name(place) for place, _ in place_hits]
        place_names = [value for value in place_names if value]
        place_categories = [place_category(place) for place, _ in place_hits]
        place_categories = [value for value in place_categories if value]

        issues: list[str] = []
        deficit = 0
        if not row.get("height"):
            issues.append("missing height")
            deficit += 34
        if not row.get("num_floors"):
            issues.append("missing floor count")
            deficit += 8
        if not cls and not subtype:
            issues.append("missing class/subtype")
            deficit += 26
        elif not cls:
            issues.append("missing class")
            deficit += 10
        if not address_hits:
            if nearest_address:
                issues.append(f"no address point inside footprint; nearest {nearest_address_m} m")
                deficit += 10
            else:
                issues.append("no address match within 25 m")
                deficit += 22
        if not row.get("roof_shape"):
            issues.append("missing roof shape")
            deficit += 5
        if not row.get("facade_material") and not row.get("facade_color"):
            issues.append("missing facade material/color")
            deficit += 5
        if row.get("has_parts"):
            issues.append("has_parts but no building_part records in Helena extract")
            deficit += 12
        if "Microsoft ML Buildings" in sources:
            issues.append("ML-derived footprint")
            deficit += 8
        elif "Esri Community Maps" in sources and "OpenStreetMap" not in sources:
            issues.append("non-OSM footprint source")
            deficit += 4
        if row.get("height") and row.get("num_floors"):
            floor_height = float(row["height"]) / int(row["num_floors"])
            if floor_height < 2.2 or floor_height > 5.5:
                issues.append(f"implausible height/floor ratio {floor_height:.1f} m")
                deficit += 18
        if area > 5000 and not name and not place_names:
            issues.append("large unnamed footprint")
            deficit += 14

        # Importance: mapping a large, named, civic/commercial, or place-matched
        # building improves the city model more than mapping a small shed.
        importance = min(34, math.log10(max(area, 10)) * 9)
        if name:
            importance += 16
        if place_names:
            importance += 18
        if address:
            importance += 5
        if subtype in {"civic", "education", "medical", "commercial", "entertainment"}:
            importance += 16
        if cls in {"school", "hospital", "government", "office", "retail", "commercial", "apartments"}:
            importance += 14
        if height >= 15:
            importance += 10
        elif height >= 9:
            importance += 5
        priority = round(deficit * 1.55 + importance, 1)

        if address_hits and place_hits:
            match_status = "address+place"
        elif address_hits:
            match_status = "address"
        elif place_hits:
            match_status = "place"
        elif nearest_address:
            match_status = "near-address"
        else:
            match_status = "unmatched"

        if row.get("height") and (cls or subtype):
            readiness = "ready"
        elif row.get("height") or cls or subtype:
            readiness = "partial"
        else:
            readiness = "generic-inferred"

        simplified = geom.simplify(0.000004, preserve_topology=True)
        if simplified.is_empty:
            simplified = geom
        props = {
            "id": row["id"],
            "name": name,
            "address": address,
            "place": place_names[0] if place_names else None,
            "placeCategory": place_categories[0] if place_categories else None,
            "heightM": height,
            "heightSource": height_source,
            "floors": floors,
            "floorsSource": "overture" if row.get("num_floors") else "estimated",
            "class": cls,
            "subtype": subtype,
            "areaM2": round(area),
            "roofShape": bd.clean_text(row.get("roof_shape")),
            "sources": sources,
            "matchStatus": match_status,
            "addressMatches": len(address_hits),
            "placeMatches": len(place_hits),
            "nearestAddressM": nearest_address_m,
            "readiness": readiness,
            "priorityScore": priority,
            "issues": issues,
            "lon": round(centroid.x, 6),
            "lat": round(centroid.y, 6),
        }
        features.append({
            "type": "Feature",
            "geometry": rounded_geom(simplified),
            "properties": props,
        })
        matching.append({
            "priorityScore": priority,
            "deficitScore": deficit,
            "importanceScore": round(importance, 1),
            "id": row["id"],
            "name": name or "",
            "address": address or "",
            "place": place_names[0] if place_names else "",
            "placeCategory": place_categories[0] if place_categories else "",
            "class": cls or "",
            "subtype": subtype or "",
            "areaM2": round(area),
            "heightM": height,
            "heightSource": height_source,
            "floors": floors,
            "matchStatus": match_status,
            "addressMatches": len(address_hits),
            "placeMatches": len(place_hits),
            "nearestAddressM": nearest_address_m,
            "readiness": readiness,
            "sources": ";".join(sources),
            "issues": "; ".join(issues),
            "lon": round(centroid.x, 6),
            "lat": round(centroid.y, 6),
            "osmSearch": f"https://www.openstreetmap.org/search?query={centroid.y:.6f}%2C{centroid.x:.6f}",
        })

    matching.sort(key=lambda item: (-item["priorityScore"], -item["areaM2"], item["id"]))
    for rank, item in enumerate(matching, start=1):
        item["rank"] = rank
    rank_by_id = {item["id"]: item["rank"] for item in matching}
    for feature in features:
        feature["properties"]["mappingRank"] = rank_by_id[feature["properties"]["id"]]

    road_features = []
    for row in roads_raw:
        geom = bd.geom_from_row(row)
        if geom is None or geom.is_empty:
            continue
        if not boundary.intersects(geom):
            continue
        clipped = geom.intersection(boundary)
        if clipped.is_empty or clipped.geom_type not in {
            "LineString", "MultiLineString", "GeometryCollection"
        }:
            continue
        # Keep line components only.
        if clipped.geom_type == "GeometryCollection":
            lines = [part for part in clipped.geoms if part.geom_type in {"LineString", "MultiLineString"}]
            if not lines:
                continue
            from shapely.geometry import MultiLineString
            coords = []
            for part in lines:
                if part.geom_type == "LineString":
                    coords.append(list(part.coords))
                else:
                    coords.extend(list(line.coords) for line in part.geoms)
            clipped = MultiLineString(coords)
        road_features.append({
            "type": "Feature",
            "geometry": rounded_geom(clipped.simplify(0.000004, preserve_topology=True)),
            "properties": {
                "id": row["id"],
                "name": primary_name(row),
                "class": bd.clean_text(row.get("class")),
                "subtype": bd.clean_text(row.get("subtype")),
            },
        })

    def count(predicate) -> int:
        return sum(1 for feature in features if predicate(feature["properties"]))

    manifest = {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "overtureRelease": release,
        "scope": "Overture divisions locality polygon for Helena, Montana; building representative point inside boundary",
        "boundaryId": helena["id"],
        "bbox": list(bbox),
        "center": [-112.039, 46.595],
        "counts": {
            "buildings": len(features),
            "roads": len(road_features),
            "addressMatched": count(lambda p: p["addressMatches"] > 0),
            "placeMatched": count(lambda p: p["placeMatches"] > 0),
            "unmatched": count(lambda p: p["matchStatus"] == "unmatched"),
            "nearAddressOnly": count(lambda p: p["matchStatus"] == "near-address"),
            "overtureHeight": count(lambda p: p["heightSource"] == "overture-height"),
            "estimatedHeight": count(lambda p: p["heightSource"] != "overture-height"),
            "ready": count(lambda p: p["readiness"] == "ready"),
            "partial": count(lambda p: p["readiness"] == "partial"),
            "genericInferred": count(lambda p: p["readiness"] == "generic-inferred"),
        },
        "classCounts": Counter(
            feature["properties"]["class"] or "(missing)" for feature in features
        ).most_common(20),
        "sourceCounts": Counter(
            source for feature in features for source in feature["properties"]["sources"]
        ).most_common(),
        "method": {
            "procedural": "Every in-boundary Overture footprint is generated in the browser as merged wall/roof geometry with a window-grid facade texture; residential-scale buildings get inferred hip/gable-like roofs, larger/commercial buildings flat roofs unless Overture roof_shape says otherwise.",
            "matching": "Address and place points inside the footprint are matches; otherwise nearest address within 25 m is near-address. Priority combines attribute deficits with building importance (area, name/place, civic/commercial class, height).",
            "limitations": [
                "Facade material/color are absent for Helena buildings in this extract, so palettes are inferred from class/subtype and a deterministic per-building variation.",
                "Roof shape is almost entirely absent, so residential roofs are inferred and should not be read as surveyed geometry.",
                "Height is missing for a large minority; those heights are class/area defaults.",
                "This is a city-model prototype, not a surveyed LoD2/LoD3 dataset.",
            ],
        },
    }

    # Chunk buildings so every repository file stays comfortably below
    # GitHub snapshot-push limits; the frontend merges chunks on load.
    chunk_count = 8
    chunk_size = math.ceil(len(features) / chunk_count)
    building_chunks = []
    for index in range(chunk_count):
        chunk = features[index * chunk_size:(index + 1) * chunk_size]
        if not chunk:
            continue
        name = f"buildings-{index + 1:02d}.geojson"
        building_chunks.append(name)
        (OUT / name).write_text(json.dumps(
            {"type": "FeatureCollection", "features": chunk}, separators=(",", ":")
        ))
    manifest["buildingChunks"] = building_chunks
    (OUT / "roads.geojson").write_text(json.dumps(
        {"type": "FeatureCollection", "features": road_features}, separators=(",", ":")
    ))
    (OUT / "boundary.geojson").write_text(json.dumps({
        "type": "FeatureCollection",
        "features": [{
            "type": "Feature",
            "geometry": rounded_geom(boundary.simplify(0.00001, preserve_topology=True)),
            "properties": {"id": helena["id"], "name": "Helena"},
        }],
    }, separators=(",", ":")))
    (OUT / "matching-top500.json").write_text(json.dumps(
        {"generatedAt": manifest["generatedAt"], "items": matching[:500]},
        separators=(",", ":"),
    ))
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2))

    csv_path = ROOT / "matching-list.csv"
    with csv_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(matching[0].keys()))
        writer.writeheader()
        writer.writerows(matching)
    # Ship the full CSV in chunks for repository push limits; the frontend
    # reassembles it into one download. The unchunked root CSV is gitignored.
    part_count = 4
    part_size = math.ceil(len(matching) / part_count)
    csv_parts = []
    for index in range(part_count):
        part = matching[index * part_size:(index + 1) * part_size]
        if not part:
            continue
        name = f"matching-list-{index + 1:02d}.csv"
        csv_parts.append(name)
        with (OUT / name).open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(matching[0].keys()))
            writer.writeheader()
            writer.writerows(part)
    manifest["matchingCsvParts"] = csv_parts
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2))

    print(json.dumps(manifest["counts"], indent=2))
    print("top mapping priorities:")
    for item in matching[:15]:
        print(item["rank"], item["priorityScore"], item["name"] or item["place"] or item["address"] or item["id"], item["issues"])


if __name__ == "__main__":
    main()
