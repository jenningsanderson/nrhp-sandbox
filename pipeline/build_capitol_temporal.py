#!/usr/bin/env python3
"""Generate temporal Capitol variants: 1896 design, 1902, 1912, 1980, 2025."""
from __future__ import annotations

import io
import json
import time
from pathlib import Path

from PIL import Image, ImageDraw
from shapely.geometry import Polygon, box

import build_nrhp_models as base

ROOT = base.ROOT
OUT = ROOT / "public" / "models" / "capitol-temporal"

EPOCHS = [
    {
        "slug": "capitol-1896-design",
        "label": "1896 design (unbuilt)",
        "year": 1896,
        "clipX": [-52, 52],
        "eaveHeightM": 29,
        "totalHeightM": 56,
        "wallColor": [0.72, 0.64, 0.52, 1],
        "accentColor": [0.30, 0.36, 0.34, 1],
        "note": "George R. Mann winning competition design was not built as drawn; variant is an interpretive massing model, not a reconstruction of a standing building.",
        "photo": "generated",
    },
    {
        "slug": "capitol-1902-original",
        "label": "1902 original block",
        "year": 1902,
        "clipX": [-40, 40],
        "eaveHeightM": 27.4,
        "totalHeightM": 48.8,
        "wallColor": [0.78, 0.70, 0.58, 1],
        "accentColor": [0.25, 0.48, 0.42, 1],
        "note": "Original 260 ft block before east/west wings; footprint clipped from current Overture polygon to approximate the pre-wing extent.",
        "photo": "generated",
    },
    {
        "slug": "capitol-1912-wings",
        "label": "1912 with wings",
        "year": 1912,
        "clipX": None,
        "eaveHeightM": 27.4,
        "totalHeightM": 48.8,
        "wallColor": [0.74, 0.68, 0.58, 1],
        "accentColor": [0.25, 0.48, 0.42, 1],
        "note": "East and west granite wings added 1909-1912, expanding the building to about 461 ft.",
        "photo": "generated",
    },
    {
        "slug": "capitol-1980-nomination",
        "label": "1980 NRHP nomination",
        "year": 1980,
        "clipX": None,
        "eaveHeightM": 27.4,
        "totalHeightM": 48.8,
        "wallColor": [0.78, 0.70, 0.58, 1],
        "accentColor": [0.25, 0.48, 0.42, 1],
        "note": "Principal facade textured with the NRHP nomination photograph (Photos PDF p.1).",
        "photo": "nrhp",
    },
    {
        "slug": "capitol-2025-modern",
        "label": "2025 modern",
        "year": 2025,
        "clipX": None,
        "eaveHeightM": 27.4,
        "totalHeightM": 48.8,
        "wallColor": [0.80, 0.73, 0.61, 1],
        "accentColor": [0.22, 0.45, 0.40, 1],
        "note": "Modern massing/material variant. A 2025 Commons photograph exists, but Wikimedia rate-limited texture download during generation, so this epoch uses generated facade texture.",
        "photo": "generated",
    },
]


def generated_facade(epoch: dict) -> bytes:
    image = Image.new("RGB", (1024, 512), tuple(int(c * 255) for c in epoch["wallColor"][:3]))
    draw = ImageDraw.Draw(image)
    # Sky/ground bands make the epoch texture read as a facade panel in glTF viewers.
    draw.rectangle([0, 0, 1024, 70], fill=(176, 196, 205))
    draw.rectangle([0, 450, 1024, 512], fill=(112, 128, 92))
    for floor in range(4):
        y = 105 + floor * 82
        draw.line([(0, y + 62), (1024, y + 62)], fill=(120, 105, 82), width=5)
        for bay in range(15):
            x = 28 + bay * 66
            draw.rectangle([x, y, x + 34, y + 52], fill=(245, 238, 220))
            draw.rectangle([x + 5, y + 5, x + 29, y + 47], fill=(43, 58, 66))
    # Central portico suggestion.
    for i in range(5):
        x = 420 + i * 46
        draw.rectangle([x, 150, x + 18, 430], fill=(238, 230, 210))
    draw.polygon([(390, 150), (634, 150), (512, 92)], fill=(238, 230, 210))
    draw.text((24, 24), epoch["label"], fill=(35, 42, 38))
    buffer = io.BytesIO()
    image.save(buffer, "JPEG", quality=85)
    return buffer.getvalue()


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    capitol = next(model for model in base.MODELS if model["slug"] == "montana-state-capitol")
    feature = base.load_feature(capitol["buildingId"])
    full_points, _ = base.project_ring(feature)
    manifest = []
    original_project_ring = base.project_ring
    original_out = base.OUT
    base.OUT = OUT
    try:
        for epoch in EPOCHS:
            started = time.perf_counter()
            points = full_points
            if epoch["clipX"]:
                polygon = Polygon(full_points).intersection(
                    box(epoch["clipX"][0], -100, epoch["clipX"][1], 100)
                )
                if polygon.geom_type == "MultiPolygon":
                    polygon = max(polygon.geoms, key=lambda geom: geom.area)
                points = [list(point) for point in polygon.exterior.coords[:-1]]
            base.project_ring = lambda feature_, points=points: (points, [feature_["properties"]["lon"], feature_["properties"]["lat"]])
            model = {
                **capitol,
                "slug": epoch["slug"],
                "name": f"Montana State Capitol — {epoch['label']}",
                "eaveHeightM": epoch["eaveHeightM"],
                "totalHeightM": epoch["totalHeightM"],
                "wallColor": epoch["wallColor"],
                "accentColor": epoch["accentColor"],
                "heightNote": epoch["note"],
            }
            photo = base.download_photo(capitol) if epoch["photo"] == "nrhp" else generated_facade(epoch)
            geometry = base.build_geometry(model, feature)
            result = base.write_gltf(model, geometry, photo)
            # write_gltf writes under base.OUT, already redirected.
            entry = {
                "slug": epoch["slug"],
                "label": epoch["label"],
                "year": epoch["year"],
                "note": epoch["note"],
                "path": f"public/models/capitol-temporal/{epoch['slug']}.gltf",
                "bytes": result["bytes"],
                "triangles": result["triangles"],
                "generationSeconds": round(time.perf_counter() - started, 3),
            }
            manifest.append(entry)
            print(entry)
    finally:
        base.project_ring = original_project_ring
        base.OUT = original_out
    (OUT / "manifest.json").write_text(json.dumps({"epochs": manifest}, indent=2))


if __name__ == "__main__":
    main()
