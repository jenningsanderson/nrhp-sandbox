#!/usr/bin/env python3
"""Render an untextured isometric contact sheet from the NRHP glTF models."""
from __future__ import annotations

import base64
import json
import struct
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    models = json.loads((ROOT / "public/models/manifest.json").read_text())["models"]
    sheet = Image.new("RGB", (1400, 1000), (238, 234, 222))
    draw = ImageDraw.Draw(sheet)
    for idx, model in enumerate(models):
        data = json.loads((ROOT / model["path"]).read_text())
        buffer = base64.b64decode(data["buffers"][0]["uri"].split(",", 1)[1])
        triangles = []
        for primitive in data["meshes"][0]["primitives"]:
            pos_accessor = data["accessors"][primitive["attributes"]["POSITION"]]
            pos_view = data["bufferViews"][pos_accessor["bufferView"]]
            positions = struct.unpack_from(
                f"<{pos_accessor['count'] * 3}f", buffer, pos_view.get("byteOffset", 0)
            )
            idx_accessor = data["accessors"][primitive["indices"]]
            idx_view = data["bufferViews"][idx_accessor["bufferView"]]
            indices = struct.unpack_from(
                f"<{idx_accessor['count']}I", buffer, idx_view.get("byteOffset", 0)
            )
            material = data["materials"][primitive["material"]]
            color = material["pbrMetallicRoughness"].get(
                "baseColorFactor", [0.75, 0.70, 0.62, 1]
            )
            for i in range(0, len(indices), 3):
                points = [positions[indices[i + j] * 3:indices[i + j] * 3 + 3] for j in range(3)]
                triangles.append((points, color))

        def project(point):
            x, y, z = point
            return ((x - z) * 0.72, y * 0.95 - (x + z) * 0.28, x + z)

        projected = [([project(point) for point in points], color) for points, color in triangles]
        xs = [point[0] for points, _ in projected for point in points]
        ys = [point[1] for points, _ in projected for point in points]
        origin_x = (idx % 2) * 700
        origin_y = (idx // 2) * 500
        scale = min(620 / (max(xs) - min(xs)), 390 / (max(ys) - min(ys)))
        projected.sort(key=lambda item: sum(point[2] for point in item[0]) / 3)
        for points, color in projected:
            xy = [
                (origin_x + 40 + (point[0] - min(xs)) * scale,
                 origin_y + 450 - (point[1] - min(ys)) * scale)
                for point in points
            ]
            fill = tuple(int(channel * 255) for channel in color[:3])
            draw.polygon(xy, fill=fill, outline=(70, 64, 54))
        draw.text(
            (origin_x + 25, origin_y + 18),
            f"{model['name']}  {model['triangles']} tris",
            fill=(25, 35, 31),
        )
    output = ROOT / "public/models/preview-contact-sheet.jpg"
    sheet.save(output, quality=90)
    print(output)


if __name__ == "__main__":
    main()
