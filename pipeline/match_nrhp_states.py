#!/usr/bin/env python3
"""Match NRHP building/structure records to Overture footprints by state.

Test-case scope: Oregon and Montana. The question is which Overture buildings
-- specifically those whose sources include OpenStreetMap -- correspond to
National Register records. Districts are counted and reported separately;
they are memberships, not individual building matches.
"""
from __future__ import annotations

import csv
import json
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import pyarrow.parquet as pq
import requests
from pyproj import Transformer
from shapely.geometry import Point, shape
from shapely.ops import transform as shapely_transform
from shapely.strtree import STRtree

sys.path.insert(0, str(Path(__file__).resolve().parent))
import overture_reader as ov  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".cache-nrhp-match"
OUT = ROOT / "public" / "data" / "nrhp-match"
RELEASE = "2026-11-18.0"
STATES = {
    "oregon": {"nrhp": "OREGON", "utm": "EPSG:32610"},
    "montana": {"nrhp": "MONTANA", "utm": "EPSG:32612"},
    "florida": {"nrhp": "FLORIDA", "utm": "EPSG:32617"},
}
MATCH_TYPES = {"building", "structure", ""}
CELL = 0.2  # degrees; extraction super-cell around NRHP records


def fetch_nrhp(state: str) -> list[dict]:
    CACHE.mkdir(parents=True, exist_ok=True)
    cache = CACHE / f"nrhp-{state.lower()}.json"
    if cache.exists():
        return json.loads(cache.read_text())
    records: dict[str, dict] = {}
    for layer in (0, 1):
        offset = 0
        while True:
            params = {
                "where": f"State='{state}'",
                "outFields": "*",
                "returnGeometry": "true",
                "resultOffset": offset,
                "resultRecordCount": 1000,
                "orderByFields": "OBJECTID",
                "f": "geojson",
            }
            response = requests.get(f"{ov.NR_SERVICE}/{layer}/query", params=params, timeout=120)
            response.raise_for_status()
            features = response.json().get("features", [])
            if not features:
                break
            for feature in features:
                props = feature.get("properties") or {}
                ref = str(props.get("NRIS_Refnum") or "").strip()
                if not ref:
                    continue
                record = records.setdefault(ref, {"ref": ref, "point": None, "polygon": None})
                record.update({
                    "name": props.get("RESNAME"),
                    "resourceType": (props.get("ResType") or "").strip().lower(),
                    "address": props.get("Address"),
                    "city": props.get("City"),
                    "county": props.get("County"),
                    "state": props.get("State"),
                    "certDate": props.get("CertDate"),
                    "status": props.get("STATUS"),
                    "extant": props.get("IS_EXTANT"),
                    "boundaryType": props.get("BND_TYPE"),
                    "contributingBuildings": props.get("NumCBldg"),
                    "isNationalHistoricLandmark": bool(props.get("Is_NHL")),
                })
                geometry = feature.get("geometry")
                if geometry:
                    if geometry["type"] == "Point":
                        record["point"] = geometry["coordinates"]
                    else:
                        record["polygon"] = geometry
            offset += len(features)
            if len(features) < 1000:
                break
    result = sorted(records.values(), key=lambda r: (r["name"] or "", r["ref"]))
    cache.write_text(json.dumps(result))
    return result


def representative(record: dict) -> tuple[float, float] | None:
    if record.get("point"):
        return tuple(record["point"])
    if record.get("polygon"):
        point = shape(record["polygon"]).representative_point()
        return (point.x, point.y)
    return None


def extract_state(state_key: str, records: list[dict]) -> dict[str, list[dict]]:
    """Range-read only Overture row groups overlapping NRHP record buffers."""
    CACHE.mkdir(parents=True, exist_ok=True)
    cache = CACHE / f"overture-{state_key}.json"
    if cache.exists():
        return json.loads(cache.read_text())
    buffers = []
    for record in records:
        if record["resourceType"] not in MATCH_TYPES or record.get("status") != "Listed":
            continue
        rep = representative(record)
        if not rep:
            continue
        x, y = rep
        if record.get("polygon"):
            minx, miny, maxx, maxy = shape(record["polygon"]).bounds
            buffers.append((minx - 0.003, miny - 0.003, maxx + 0.003, maxy + 0.003))
        else:
            buffers.append((x - 0.003, y - 0.003, x + 0.003, y + 0.003))
    state_bbox = (min(b[0] for b in buffers), min(b[1] for b in buffers),
                  max(b[2] for b in buffers), max(b[3] for b in buffers))
    # Grid index over buffers for row filtering.
    grid: dict[tuple[int, int], list[tuple]] = defaultdict(list)
    for buffer in buffers:
        for gx in range(math.floor(buffer[0] / 0.01), math.floor(buffer[2] / 0.01) + 1):
            for gy in range(math.floor(buffer[1] / 0.01), math.floor(buffer[3] / 0.01) + 1):
                grid[(gx, gy)].append(buffer)

    def near_buffer(bbox) -> bool:
        candidates = set()
        for gx in range(math.floor(bbox[0] / 0.01), math.floor(bbox[2] / 0.01) + 1):
            for gy in range(math.floor(bbox[1] / 0.01), math.floor(bbox[3] / 0.01) + 1):
                candidates.update(grid.get((gx, gy), []))
        return any(ov.bbox_intersects(bbox, buffer) for buffer in candidates)

    columns = {
        "buildings": ["id", "names", "sources", "height", "num_floors", "is_underground",
                      "subtype", "class", "roof_shape", "facade_material", "facade_color",
                      "has_parts", "bbox", "geometry"],
        "addresses": ["id", "number", "street", "unit", "postcode", "sources", "bbox", "geometry"],
        "places": ["id", "names", "confidence", "addresses", "sources", "bbox", "geometry"],
    }
    themes = {"buildings": ("buildings", "building"), "addresses": ("addresses", "address"),
              "places": ("places", "place")}
    result: dict[str, list[dict]] = {}
    print(f"{state_key}: {len(buffers)} NRHP buffers, state bbox {state_bbox}", flush=True)
    for key, (theme, type_) in themes.items():
        theme_cache = CACHE / f"overture-{state_key}-{key}.json"
        if theme_cache.exists():
            result[key] = json.loads(theme_cache.read_text())
            print(f"  {key}: {len(result[key])} rows (cache)", flush=True)
            continue
        urls = ov.overture_part_urls(RELEASE, theme, type_, state_bbox)
        merged: dict[str, dict] = {}
        groups_read = groups_total = transferred = 0
        for url in urls:
            reader = ov.RangeReader(url)
            parquet = pq.ParquetFile(reader)
            available = set(parquet.schema_arrow.names)
            wanted = [column for column in columns[key] if column in available]
            groups_total += parquet.metadata.num_row_groups
            for index in range(parquet.metadata.num_row_groups):
                # Row-group bbox statistics first, then exact buffer test.
                row_group = parquet.metadata.row_group(index)
                stats = {}
                for column_index in range(row_group.num_columns):
                    column = row_group.column(column_index)
                    if column.path_in_schema.startswith("bbox."):
                        stats[column.path_in_schema] = column.statistics
                if len(stats) == 4:
                    group_bbox = (stats["bbox.xmin"].min, stats["bbox.ymin"].min,
                                  stats["bbox.xmax"].max, stats["bbox.ymax"].max)
                    if not near_buffer(group_bbox):
                        continue
                groups_read += 1
                table = parquet.read_row_group(index, columns=wanted)
                for row in table.to_pylist():
                    row_bbox = row.get("bbox") or {}
                    bbox = (row_bbox.get("xmin", -180), row_bbox.get("ymin", -90),
                            row_bbox.get("xmax", 180), row_bbox.get("ymax", 90))
                    if not near_buffer(bbox):
                        continue
                    geometry = row.pop("geometry", None)
                    if isinstance(geometry, (bytes, bytearray)):
                        row["geometry_wkb_hex"] = bytes(geometry).hex()
                    merged[row["id"]] = row
            transferred += reader.bytes_transferred
        result[key] = list(merged.values())
        theme_cache.write_text(json.dumps(result[key]))
        print(f"  {key}: {len(result[key])} rows, row groups {groups_read}/{groups_total}, "
              f"{transferred / 1e6:.1f} MB transferred, {len(urls)} part files", flush=True)
    cache.write_text(json.dumps(result))
    return result


SUFFIXES = {"street", "st", "avenue", "ave", "road", "rd", "drive", "dr", "lane", "ln",
            "boulevard", "blvd", "court", "ct", "place", "pl", "way", "highway", "hwy",
            "terrace", "ter", "circle", "cir", "parkway", "pkwy", "trail", "trl"}
DIRECTIONS = {"north": "n", "south": "s", "east": "e", "west": "w", "northeast": "ne",
              "northwest": "nw", "southeast": "se", "southwest": "sw"}
ORDINALS = {"first": "1", "second": "2", "third": "3", "fourth": "4", "fifth": "5",
            "sixth": "6", "seventh": "7", "eighth": "8", "ninth": "9", "tenth": "10",
            "eleventh": "11", "twelfth": "12", "thirteenth": "13", "fourteenth": "14",
            "fifteenth": "15", "sixteenth": "16", "seventeenth": "17", "eighteenth": "18",
            "nineteenth": "19", "twentieth": "20", "twenty-first": "21", "twenty-second": "22",
            "twenty-third": "23", "twenty-fourth": "24", "twenty-fifth": "25",
            "twenty-sixth": "26", "twenty-seventh": "27", "twenty-eighth": "28",
            "twenty-ninth": "29", "thirtieth": "30", "thirty-first": "31"}


def words(text: str | None) -> list[str]:
    if not text:
        return []
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    text = re.sub(r"\b([nsew])\.?\s*([ew])\.", r"\1\2", text)
    tokens = re.findall(r"[a-z0-9]+(?:-[a-z]+)?", text)
    result = []
    for token in tokens:
        token = ORDINALS.get(token, token)
        token = DIRECTIONS.get(token, token)
        token = re.sub(r"(\d+)(st|nd|rd|th)$", r"\1", token)
        if token not in SUFFIXES:
            result.append(token)
    return result


def address_keys(address: str | None) -> set[str]:
    if not address:
        return set()
    keys = set()
    # Split multiple addresses; expand ranges and comma number lists.
    for part in re.split(r"\s+and\s+|;", address, flags=re.I):
        tokens = words(part)
        numbers = []
        street = []
        for token in tokens:
            if token.isdigit() and not street:
                numbers.append(token)
            elif numbers:
                street.append(token)
        if numbers and street:
            for number in numbers:
                keys.add(f"{number} {' '.join(street)}")
        # Range like 723--37: words() drops dashes, giving two leading numbers
        # where the second is an abbreviated end; expand it.
        match = re.search(r"(\d+)\s*--\s*(\d+)", part)
        if match and street:
            start, end = match.group(1), match.group(2)
            if len(end) < len(start):
                end = start[: len(start) - len(end)] + end
            keys.add(f"{start} {' '.join(street)}")
            keys.add(f"{end} {' '.join(street)}")
    return keys


def name_similarity(a: str | None, b: str | None) -> float:
    stop = {"the", "of", "and", "house", "building", "historic", "district"}
    A, B = set(words(a)) - stop, set(words(b)) - stop
    if not A or not B:
        return 0.0
    return len(A & B) / len(A | B)


def match_state(state_key: str) -> dict:
    config = STATES[state_key]
    records = fetch_nrhp(config["nrhp"])
    overture = extract_state(state_key, records)
    to_utm = Transformer.from_crs("EPSG:4326", config["utm"], always_xy=True)

    def proj(geom):
        return shapely_transform(to_utm.transform, geom)

    buildings = []
    for row in overture["buildings"]:
        if row.get("is_underground"):
            continue
        geom = ov.geom_from_row(row)
        if geom is None or geom.geom_type not in {"Polygon", "MultiPolygon"} or geom.is_empty:
            continue
        utm = proj(geom)
        if utm.area < 4:
            continue
        sources = [s.get("dataset") for s in row.get("sources") or [] if isinstance(s, dict)]
        buildings.append({
            "id": row["id"], "name": ov.primary_name(row), "geom": utm, "area": utm.area,
            "height": row.get("height"), "floors": row.get("num_floors"),
            "subtype": row.get("subtype"), "class": row.get("class"),
            "sources": sources, "osm": "OpenStreetMap" in sources,
            "osmRecordIds": [s.get("record_id") for s in row.get("sources") or []
                             if isinstance(s, dict) and s.get("dataset") == "OpenStreetMap"],
            "point": geom.representative_point(),
        })
    tree = STRtree([b["geom"] for b in buildings])

    address_points: dict[str, list] = defaultdict(list)
    for row in overture["addresses"]:
        geom = ov.geom_from_row(row)
        if geom is None:
            continue
        for key in address_keys(f"{row.get('number') or ''} {row.get('street') or ''}"):
            address_points[key].append(proj(geom))

    place_by_building: dict[int, list[str]] = defaultdict(list)
    for row in overture["places"]:
        geom = ov.geom_from_row(row)
        name = ov.primary_name(row)
        if geom is None or not name:
            continue
        point = proj(geom)
        for index in tree.query(point):
            if buildings[index]["geom"].contains(point):
                place_by_building[index].append(name)

    rows = []
    for record in records:
        base = {key: record.get(key) for key in
                ("ref", "name", "resourceType", "address", "city", "county", "certDate",
                 "status", "extant", "boundaryType", "contributingBuildings",
                 "isNationalHistoricLandmark")}
        if record.get("status") != "Listed":
            rows.append({**base, "matchStatus": "not-listed", "buildingId": None})
            continue
        if record["resourceType"] not in MATCH_TYPES:
            rows.append({**base, "matchStatus": "district-or-nonbuilding", "buildingId": None})
            continue
        rep = representative(record)
        if not rep:
            rows.append({**base, "matchStatus": "no-geometry", "buildingId": None})
            continue
        point = proj(Point(rep))
        polygon = proj(shape(record["polygon"])) if record.get("polygon") else None
        keys = address_keys(record.get("address"))
        address_pts = [pt for key in keys for pt in address_points.get(key, []) if pt.distance(point) <= 2000]
        candidate_indexes = set(tree.query(point.buffer(180)))
        if polygon is not None:
            candidate_indexes.update(tree.query(polygon.buffer(30)))
        for pt in address_pts:
            candidate_indexes.update(tree.query(pt.buffer(60)))

        scored = []
        for index in candidate_indexes:
            building = buildings[index]
            geom = building["geom"]
            distance = geom.distance(point)
            if distance > 250 and not (polygon is not None and geom.intersects(polygon)):
                if not any(geom.distance(pt) <= 60 for pt in address_pts):
                    continue
            evidence = []
            score = 0.0
            if geom.contains(point):
                score += 55
                evidence.append("NRHP point inside footprint")
            elif distance <= 60:
                score += 35 - distance * 0.35
                evidence.append(f"NRHP point {distance:.1f} m from footprint")
            overlap = 0.0
            if polygon is not None and polygon.area > 0:
                overlap = geom.intersection(polygon).area / min(geom.area, polygon.area)
                if overlap > 0.5:
                    score += 45
                    evidence.append(f"NRHP polygon overlap {overlap:.2f}")
                elif overlap > 0.1:
                    score += 20
                    evidence.append(f"NRHP polygon overlap {overlap:.2f}")
            address_distance = min((geom.distance(pt) for pt in address_pts), default=None)
            if address_distance is not None and address_distance <= 2:
                score += 45
                evidence.append("exact Overture address inside/on footprint")
            elif address_distance is not None and address_distance <= 25:
                score += 25 - address_distance * 0.5
                evidence.append(f"exact address {address_distance:.1f} m from footprint")
            names = [building["name"], *place_by_building.get(index, [])]
            similarity = max((name_similarity(record["name"], n) for n in names), default=0.0)
            if similarity >= 0.5:
                score += similarity * 40
                evidence.append(f"name similarity {similarity:.2f}")
            elif similarity >= 0.25:
                score += similarity * 20
                evidence.append(f"name similarity {similarity:.2f}")
            if building["area"] > 8000 and not evidence:
                score -= 10
            scored.append((score, index, distance, address_distance, similarity, overlap, evidence))
        scored.sort(key=lambda item: -item[0])
        if not scored or scored[0][0] < 34:
            best = scored[0] if scored else None
            rows.append({**base, "matchStatus": "unmatched", "buildingId": None,
                         "score": round(best[0], 1) if best else None,
                         "bestDistanceM": round(best[2], 1) if best else None,
                         "addressKeys": sorted(keys)})
            continue
        score, index, distance, address_distance, similarity, overlap, evidence = scored[0]
        runner = scored[1][0] if len(scored) > 1 else 0.0
        building = buildings[index]
        confidence = "high" if score >= 80 else "medium" if score >= 50 else "low"
        provisional_reasons = []
        if score - runner <= 2:
            provisional_reasons.append("close runner-up")
        if confidence == "low":
            provisional_reasons.append("low confidence")
        if distance > 50 and address_distance is not None and address_distance <= 2:
            provisional_reasons.append("NRHP point >50 m despite exact address")
        rows.append({
            **base, "matchStatus": "matched", "buildingId": building["id"],
            "buildingName": building["name"], "placeNames": place_by_building.get(index, []),
            "score": round(score, 1), "runnerUpScore": round(runner, 1),
            "confidence": confidence, "provisional": bool(provisional_reasons),
            "provisionalReasons": provisional_reasons, "distanceM": round(distance, 1),
            "addressDistanceM": round(address_distance, 1) if address_distance is not None else None,
            "nameSimilarity": round(similarity, 2), "polygonOverlap": round(overlap, 3),
            "evidence": evidence, "sources": building["sources"], "osmSourced": building["osm"],
            "osmRecordIds": building["osmRecordIds"], "areaM2": round(building["area"]),
            "heightM": building["height"], "floors": building["floors"],
            "subtype": building["subtype"], "class": building["class"],
            "lon": round(building["point"].x, 7), "lat": round(building["point"].y, 7),
            "addressKeys": sorted(keys),
        })

    matchable = [r for r in rows if r["resourceType"] in MATCH_TYPES and r.get("status") == "Listed"]
    matched = [r for r in matchable if r["matchStatus"] == "matched"]
    summary = {
        "state": state_key, "overtureRelease": RELEASE,
        "nrhpRecords": len(rows),
        "byType": dict(Counter(r["resourceType"] or "blank" for r in rows)),
        "matchableBuildingStructure": len(matchable),
        "matched": len(matched),
        "matchedOsmSourced": sum(1 for r in matched if r["osmSourced"]),
        "matchedNonOsm": sum(1 for r in matched if not r["osmSourced"]),
        "unmatched": sum(1 for r in matchable if r["matchStatus"] == "unmatched"),
        "noGeometry": sum(1 for r in matchable if r["matchStatus"] == "no-geometry"),
        "confidence": dict(Counter(r.get("confidence") for r in matched)),
        "provisional": sum(1 for r in matched if r.get("provisional")),
        "sourceCombinations": dict(Counter("+".join(sorted(r["sources"])) for r in matched)),
        "uniqueMatchedBuildings": len({r["buildingId"] for r in matched}),
        "overtureBuildingsExtracted": len(buildings),
        "overtureOsmBuildingsExtracted": sum(1 for b in buildings if b["osm"]),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{state_key}-matches.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=2))
    fields = ["ref", "name", "resourceType", "address", "city", "county", "matchStatus",
              "buildingId", "buildingName", "score", "runnerUpScore", "confidence",
              "provisional", "provisionalReasons", "distanceM", "addressDistanceM",
              "nameSimilarity", "sources", "osmSourced", "osmRecordIds", "areaM2",
              "heightM", "subtype", "class", "evidence", "lon", "lat"]
    with (OUT / f"{state_key}-matches.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({key: "; ".join(map(str, row[key])) if isinstance(row.get(key), list)
                             else row.get(key) for key in fields})
    print(json.dumps(summary, indent=2), flush=True)
    return summary


if __name__ == "__main__":
    states = sys.argv[1:] or list(STATES)
    for state in states:
        match_state(state)
