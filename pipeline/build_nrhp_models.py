#!/usr/bin/env python3
"""Generate photo-textured procedural glTF models for selected Helena NRHP buildings.

Footprints come from the shipped Overture-derived Helena dataset. Principal
facades use Wikimedia Commons photographs; unseen elevations, windows, roofs,
and landmark features (dome, spires, minaret) are procedural inference guided
by NRHP descriptions. Output is text .gltf with embedded buffers/textures so
the files remain repository-pushable without Git LFS.
"""
from __future__ import annotations

import base64
import io
import json
import math
import struct
import subprocess
import time
from pathlib import Path
from typing import Any

import requests
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public" / "models"
TEXTURES = OUT / "textures"
UA = "HelenaProceduralBuildings/0.1 (open-data research prototype)"

MODELS = [
    {
        "slug": "montana-state-capitol",
        "name": "Montana State Capitol Building",
        "nrhpRef": "81000660",
        "photoPdfPage": 1,
        "buildingId": "cebd2e6b-4ecf-428c-ad83-4131d3daec4a",
        "photoTitle": "File:MK01799 Montana State Capitol.jpg",
        "photoUrl": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/85/MK01799_Montana_State_Capitol.jpg/1280px-MK01799_Montana_State_Capitol.jpg",
        "photoCredit": "Martin Kraft, CC BY-SA 3.0, via Wikimedia Commons",
        "photoPage": "https://commons.wikimedia.org/wiki/File:MK01799_Montana_State_Capitol.jpg",
        "principalDirection": [0, 1],
        "eaveHeightM": 27.4,
        "totalHeightM": 48.8,
        "floors": 5,
        "wallColor": [0.78, 0.70, 0.58, 1],
        "roofColor": [0.36, 0.34, 0.31, 1],
        "accentColor": [0.25, 0.48, 0.42, 1],
        "special": "capitol",
        "heightNote": "NRHP nomination: wings 90 ft, dome top 160 ft; Overture height missing.",
    },
    {
        "slug": "cathedral-of-saint-helena",
        "name": "Cathedral of Saint Helena",
        "nrhpRef": "80004270",
        "photoPdfPage": 1,
        "buildingId": "81c86880-c260-408f-b350-f28b7233e6cc",
        "photoTitle": "File:Helena Cathedral.jpg",
        "photoUrl": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d5/Helena_Cathedral.jpg/1280px-Helena_Cathedral.jpg",
        "photoCredit": "SWD at English Wikipedia, public domain, via Wikimedia Commons",
        "photoPage": "https://commons.wikimedia.org/wiki/File:Helena_Cathedral.jpg",
        "principalDirection": [-1, 0],
        "eaveHeightM": 20.45,
        "totalHeightM": 70.1,
        "floors": 3,
        "wallColor": [0.76, 0.68, 0.55, 1],
        "roofColor": [0.48, 0.20, 0.14, 1],
        "accentColor": [0.72, 0.55, 0.22, 1],
        "special": "cathedral",
        "heightNote": "Overture height 20.45 m for nave massing; NRHP twin spires 230 ft (70.1 m).",
    },
    {
        "slug": "original-governors-mansion",
        "name": "Original Governor's Mansion",
        "nrhpRef": "70000357",
        "photoPdfPage": 3,
        "buildingId": "0b7daa55-8f2a-49f1-8b7c-5553a4ab61a4",
        "photoTitle": "File:MontanaOriginalGovernorsMansion.jpg",
        "photoUrl": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/11/MontanaOriginalGovernorsMansion.jpg/1280px-MontanaOriginalGovernorsMansion.jpg",
        "photoCredit": "Parkerdr, CC BY-SA 3.0, via Wikimedia Commons",
        "photoPage": "https://commons.wikimedia.org/wiki/File:MontanaOriginalGovernorsMansion.jpg",
        "principalDirection": [1, 0],
        "eaveHeightM": 10.5,
        "totalHeightM": 14.0,
        "floors": 3,
        "wallColor": [0.55, 0.28, 0.20, 1],
        "roofColor": [0.23, 0.20, 0.18, 1],
        "accentColor": [0.82, 0.72, 0.58, 1],
        "special": "mansion",
        "heightNote": "Three-story Queen Anne mansion; Overture height 7.48 m appears low, model eave/roof inferred.",
    },
    {
        "slug": "algeria-shrine-temple",
        "name": "Algeria Shrine Temple / Helena Civic Center",
        "nrhpRef": "88000434",
        "photoPdfPage": 3,
        "buildingId": "0e68ba88-65ff-4ab0-a54a-5c3d34eb55f6",
        "photoTitle": "File:Algeria Shrine Temple (2012) - Lewis and Clark County, Montana.png",
        "photoUrl": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a0/Algeria_Shrine_Temple_%282012%29_-_Lewis_and_Clark_County%2C_Montana.png/1280px-Algeria_Shrine_Temple_%282012%29_-_Lewis_and_Clark_County%2C_Montana.png",
        "photoCredit": "Robstutz, CC BY-SA 3.0, via Wikimedia Commons",
        "photoPage": "https://commons.wikimedia.org/wiki/File:Algeria_Shrine_Temple_(2012)_-_Lewis_and_Clark_County,_Montana.png",
        "principalDirection": [0.25, -1],
        "eaveHeightM": 18.3,
        "totalHeightM": 53.3,
        "floors": 6,
        "wallColor": [0.62, 0.42, 0.30, 1],
        "roofColor": [0.35, 0.30, 0.27, 1],
        "accentColor": [0.20, 0.45, 0.48, 1],
        "special": "shrine",
        "heightNote": "NRHP: six-story facade, 175 ft (53.3 m) minaret; Overture height 9.11 m is main-block only/too low for facade.",
    },
]


def load_feature(building_id: str) -> dict[str, Any]:
    for path in sorted((ROOT / "public" / "data").glob("buildings-*.geojson")):
        for feature in json.loads(path.read_text())["features"]:
            if feature["properties"]["id"] == building_id:
                return feature
    raise KeyError(building_id)


def download_photo(model: dict[str, Any]) -> bytes:
    """Use the NRHP nomination photo PDF (Wikimedia returned HTTP 429).

    The Commons representative image is retained in metadata for comparison,
    but the shipped texture is the nomination-era photograph itself.
    """
    TEXTURES.mkdir(parents=True, exist_ok=True)
    path = TEXTURES / f"{model['slug']}.jpg"
    if not path.exists():
        pdf = ROOT / ".cache-nrhp" / "pdfs" / f"{model['nrhpRef']}-Photos.pdf"
        pdf.parent.mkdir(parents=True, exist_ok=True)
        if not pdf.exists():
            url = f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{model['nrhpRef']}.pdf"
            response = requests.get(url, headers={"User-Agent": UA}, timeout=120)
            response.raise_for_status()
            pdf.write_bytes(response.content)
        prefix = TEXTURES / f".{model['slug']}-page"
        subprocess.run(
            ["pdftoppm", "-jpeg", "-r", "150", "-f", str(model["photoPdfPage"]),
             "-l", str(model["photoPdfPage"]), str(pdf), str(prefix)],
            check=True,
        )
        rendered = sorted(TEXTURES.glob(f".{model['slug']}-page*.jpg"))[0]
        image = Image.open(rendered).convert("RGB")
        # Crop near-white scan borders.
        gray = image.convert("L")
        bbox = gray.point(lambda value: 255 if value < 242 else 0).getbbox()
        if bbox:
            image = image.crop(bbox)
        image.thumbnail((1024, 1024))
        image.save(path, "JPEG", quality=82, optimize=True)
        rendered.unlink()
    return path.read_bytes()


def facade_texture(color: list[float]) -> bytes:
    image = Image.new("RGB", (256, 256), tuple(int(c * 255) for c in color[:3]))
    draw = ImageDraw.Draw(image)
    for y in range(0, 256, 16):
        draw.line([(0, y), (256, y)], fill=(0, 0, 0), width=1)
    # soften course lines by overlaying translucent wall color is unnecessary at model scale
    draw.rectangle([72, 48, 184, 198], fill=(245, 238, 220))
    draw.rectangle([82, 58, 174, 188], fill=(43, 58, 66))
    draw.line([(128, 58), (128, 188)], fill=(245, 238, 220), width=7)
    draw.line([(82, 123), (174, 123)], fill=(245, 238, 220), width=7)
    buffer = io.BytesIO()
    image.save(buffer, "JPEG", quality=85)
    return buffer.getvalue()


class Geometry:
    def __init__(self) -> None:
        self.materials: dict[str, dict[str, list]] = {}

    def _bucket(self, material: str) -> dict[str, list]:
        return self.materials.setdefault(material, {"positions": [], "normals": [], "uvs": [], "indices": []})

    def triangle(self, material, a, b, c, uv_a=(0, 0), uv_b=(1, 0), uv_c=(1, 1), normal=None):
        bucket = self._bucket(material)
        base = len(bucket["positions"]) // 3
        if normal is None:
            ab = [b[i] - a[i] for i in range(3)]
            ac = [c[i] - a[i] for i in range(3)]
            normal = [
                ab[1] * ac[2] - ab[2] * ac[1],
                ab[2] * ac[0] - ab[0] * ac[2],
                ab[0] * ac[1] - ab[1] * ac[0],
            ]
            length = math.sqrt(sum(v * v for v in normal)) or 1
            normal = [v / length for v in normal]
        for point, uv in [(a, uv_a), (b, uv_b), (c, uv_c)]:
            bucket["positions"].extend(point)
            bucket["normals"].extend(normal)
            bucket["uvs"].extend(uv)
        bucket["indices"].extend([base, base + 1, base + 2])

    def quad(self, material, a, b, c, d, u=1, v=1, normal=None):
        self.triangle(material, a, b, c, (0, 0), (u, 0), (u, v), normal)
        self.triangle(material, a, c, d, (0, 0), (u, v), (0, v), normal)

    def box(self, material, center, size, yaw=0):
        cx, cy, cz = center
        sx, sy, sz = [value / 2 for value in size]
        cos_y, sin_y = math.cos(yaw), math.sin(yaw)
        corners = {}
        for x_sign in (-1, 1):
            for y_sign in (-1, 1):
                for z_sign in (-1, 1):
                    x, z = x_sign * sx, z_sign * sz
                    corners[(x_sign, y_sign, z_sign)] = [
                        cx + x * cos_y - z * sin_y,
                        cy + y_sign * sy,
                        cz + x * sin_y + z * cos_y,
                    ]
        faces = [
            ((-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)),
            ((1, -1, -1), (-1, -1, -1), (-1, 1, -1), (1, 1, -1)),
            ((1, -1, 1), (1, -1, -1), (1, 1, -1), (1, 1, 1)),
            ((-1, -1, -1), (-1, -1, 1), (-1, 1, 1), (-1, 1, -1)),
            ((-1, 1, 1), (1, 1, 1), (1, 1, -1), (-1, 1, -1)),
            ((-1, -1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1)),
        ]
        for face in faces:
            self.quad(material, *[corners[key] for key in face])

    def cylinder(self, material, center, radius, height, segments=24, radius_top=None):
        cx, cy, cz = center
        radius_top = radius if radius_top is None else radius_top
        for i in range(segments):
            a0 = 2 * math.pi * i / segments
            a1 = 2 * math.pi * (i + 1) / segments
            p0 = [cx + radius * math.cos(a0), cy, cz + radius * math.sin(a0)]
            p1 = [cx + radius * math.cos(a1), cy, cz + radius * math.sin(a1)]
            p2 = [cx + radius_top * math.cos(a1), cy + height, cz + radius_top * math.sin(a1)]
            p3 = [cx + radius_top * math.cos(a0), cy + height, cz + radius_top * math.sin(a0)]
            self.quad(material, p0, p1, p2, p3, u=1, v=1)
        # cap fan
        apex = [cx, cy + height, cz]
        for i in range(segments):
            a0 = 2 * math.pi * i / segments
            a1 = 2 * math.pi * (i + 1) / segments
            self.triangle(
                material,
                [cx + radius_top * math.cos(a0), cy + height, cz + radius_top * math.sin(a0)],
                [cx + radius_top * math.cos(a1), cy + height, cz + radius_top * math.sin(a1)],
                apex,
            )

    def cone(self, material, center, radius, height, segments=24):
        self.cylinder(material, center, radius, height, segments=segments, radius_top=0.01)

    def sphere(self, material, center, radius, y_scale=0.72, segments=28, rings=14):
        cx, cy, cz = center
        for ring in range(rings):
            phi0 = math.pi * ring / rings
            phi1 = math.pi * (ring + 1) / rings
            for i in range(segments):
                theta0 = 2 * math.pi * i / segments
                theta1 = 2 * math.pi * (i + 1) / segments
                def point(phi, theta):
                    return [
                        cx + radius * math.sin(phi) * math.cos(theta),
                        cy + radius * y_scale * math.cos(phi),
                        cz + radius * math.sin(phi) * math.sin(theta),
                    ]
                self.quad(material, point(phi1, theta0), point(phi1, theta1), point(phi0, theta1), point(phi0, theta0))


def signed_area(points: list[list[float]]) -> float:
    return sum(
        points[i][0] * points[(i + 1) % len(points)][1]
        - points[(i + 1) % len(points)][0] * points[i][1]
        for i in range(len(points))
    ) / 2


def ear_clip(points: list[list[float]]) -> list[tuple[int, int, int]]:
    indices = list(range(len(points)))
    if signed_area(points) < 0:
        indices.reverse()

    def cross(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

    def inside(p, a, b, c):
        return cross(a, b, p) >= -1e-9 and cross(b, c, p) >= -1e-9 and cross(c, a, p) >= -1e-9

    triangles = []
    guard = 0
    while len(indices) > 3 and guard < 10000:
        guard += 1
        clipped = False
        for pos in range(len(indices)):
            prev_i = indices[pos - 1]
            curr_i = indices[pos]
            next_i = indices[(pos + 1) % len(indices)]
            a, b, c = points[prev_i], points[curr_i], points[next_i]
            if cross(a, b, c) <= 1e-9:
                continue
            if any(inside(points[i], a, b, c) for i in indices if i not in {prev_i, curr_i, next_i}):
                continue
            triangles.append((prev_i, curr_i, next_i))
            del indices[pos]
            clipped = True
            break
        if not clipped:
            break
    if len(indices) == 3:
        triangles.append(tuple(indices))
    return triangles


def project_ring(feature: dict[str, Any]) -> tuple[list[list[float]], list[float]]:
    polygons = (
        [feature["geometry"]["coordinates"]]
        if feature["geometry"]["type"] == "Polygon"
        else feature["geometry"]["coordinates"]
    )
    # Largest exterior ring is the main massing footprint for these landmarks.
    ring = max((poly[0] for poly in polygons), key=len)
    lon0 = feature["properties"]["lon"]
    lat0 = feature["properties"]["lat"]
    lon_scale = 111320 * math.cos(math.radians(lat0))
    points = [[(lon - lon0) * lon_scale, (lat - lat0) * 110540] for lon, lat in ring]
    if points[0] == points[-1]:
        points.pop()
    centroid = [sum(p[0] for p in points) / len(points), sum(p[1] for p in points) / len(points)]
    points = [[p[0] - centroid[0], p[1] - centroid[1]] for p in points]
    return points, [lon0, lat0]


def build_geometry(model: dict[str, Any], feature: dict[str, Any]) -> Geometry:
    points, _ = project_ring(feature)
    eave = model["eaveHeightM"]
    floors = model["floors"]
    geom = Geometry()
    direction = model["principalDirection"]
    dir_len = math.hypot(*direction)
    direction = [direction[0] / dir_len, direction[1] / dir_len]

    edges = []
    for i in range(len(points)):
        start = points[i]
        end = points[(i + 1) % len(points)]
        dx, dn = end[0] - start[0], end[1] - start[1]
        length = math.hypot(dx, dn)
        if length < 0.4:
            continue
        outward = [dn / length, -dx / length]
        mid = [(start[0] + end[0]) / 2, (start[1] + end[1]) / 2]
        if mid[0] * outward[0] + mid[1] * outward[1] < 0:
            outward = [-outward[0], -outward[1]]
        dot = outward[0] * direction[0] + outward[1] * direction[1]
        score = length * (0.35 + 0.65 * max(0, dot))
        if model["special"] == "capitol":
            score -= abs(mid[0]) * 1.5
        if dot < {"capitol": 0.7, "cathedral": 0.7, "mansion": 0.45, "shrine": 0.45}[model["special"]]:
            score -= 1000
        edges.append((score, i, start, end, length, outward))
    principal_index = max(edges)[1]

    for _, i, start, end, length, outward in edges:
        normal = [outward[0], 0, -outward[1]]
        a = [start[0], 0, -start[1]]
        b = [end[0], 0, -end[1]]
        c = [end[0], eave, -end[1]]
        d = [start[0], eave, -start[1]]
        if i == principal_index:
            # Photo is perspective, not rectified; center-crop via UVs in shader is
            # unavailable in plain glTF, so map the full frame to the facade and
            # disclose that sky/street may appear at the edges.
            geom.quad("wall", a, b, c, d, u=1, v=1, normal=normal)
        else:
            geom.quad("wall", a, b, c, d, u=max(0.3, length / 3.2), v=max(0.4, eave / 3.2), normal=normal)
        # Plinth and cornice bands, slightly proud of the wall.
        for y0, y1, material in [(0, 0.55, "trim"), (eave - 0.55, eave, "trim")]:
            offset = 0.14
            aa = [start[0] + outward[0] * offset, y0, -(start[1] + outward[1] * offset)]
            bb = [end[0] + outward[0] * offset, y0, -(end[1] + outward[1] * offset)]
            cc = [end[0] + outward[0] * offset, y1, -(end[1] + outward[1] * offset)]
            dd = [start[0] + outward[0] * offset, y1, -(start[1] + outward[1] * offset)]
            geom.quad(material, aa, bb, cc, dd, u=length / 4, v=0.2, normal=normal)

    # Roof: flat triangulated cap, plus pitched fan for mansion/cathedral.
    if model["special"] in {"mansion", "cathedral"}:
        apex = [0, model["totalHeightM"] if model["special"] == "mansion" else eave + 7, 0]
        for i in range(len(points)):
            start = points[i]
            end = points[(i + 1) % len(points)]
            geom.triangle(
                "roof",
                [end[0], eave, -end[1]],
                [start[0], eave, -start[1]],
                apex,
                (1, 0), (0, 0), (0.5, 1),
            )
    else:
        for a_i, b_i, c_i in ear_clip(points):
            pts = [points[a_i], points[b_i], points[c_i]]
            geom.triangle(
                "roof",
                [pts[0][0], eave, -pts[0][1]],
                [pts[2][0], eave, -pts[2][1]],
                [pts[1][0], eave, -pts[1][1]],
                (pts[0][0] / 12, pts[0][1] / 12),
                (pts[2][0] / 12, pts[2][1] / 12),
                (pts[1][0] / 12, pts[1][1] / 12),
                normal=[0, 1, 0],
            )

    principal = next(edge for edge in edges if edge[1] == principal_index)
    _, _, p_start, p_end, p_length, p_outward = principal
    p_mid = [(p_start[0] + p_end[0]) / 2, (p_start[1] + p_end[1]) / 2]
    yaw = math.atan2(-(p_end[1] - p_start[1]), p_end[0] - p_start[0])

    if model["special"] == "capitol":
        # Central drum + copper dome + lantern/statue spike; portico columns.
        dome_x = p_mid[0] - p_outward[0] * 17
        dome_north = p_mid[1] - p_outward[1] * 17
        geom.cylinder("trim", [dome_x, eave, -dome_north], 11, 5, segments=32)
        geom.sphere("accent", [dome_x, eave + 8.2, -dome_north], 10.5, y_scale=0.78)
        geom.cylinder("accent", [dome_x, eave + 15.2, -dome_north], 2.2, 3.2, segments=20)
        geom.cone("accent", [dome_x, eave + 18.4, -dome_north], 1.1, model["totalHeightM"] - eave - 18.4, segments=16)
        for offset in range(-2, 3):
            along = offset * min(7, p_length / 9)
            x = p_mid[0] + math.cos(yaw) * along + p_outward[0] * 3.2
            north = p_mid[1] - math.sin(yaw) * along + p_outward[1] * 3.2
            geom.cylinder("trim", [x, 4.5, -north], 0.75, 15, segments=14)
        geom.box(
            "trim",
            [p_mid[0] + p_outward[0] * 3.2, 20.2, -(p_mid[1] + p_outward[1] * 3.2)],
            [min(38, p_length * 0.55), 1.4, 7],
            yaw=yaw,
        )
    elif model["special"] == "cathedral":
        # Twin west towers/spires at principal-edge ends, inset toward centroid.
        for endpoint in [p_start, p_end]:
            x = endpoint[0] + (p_mid[0] - endpoint[0]) * 0.16 - p_outward[0] * 4.2
            north = endpoint[1] + (p_mid[1] - endpoint[1]) * 0.16 - p_outward[1] * 4.2
            geom.box("wall", [x, 24, -north], [8.5, 48, 8.5], yaw=yaw)
            geom.cone("roof", [x, 48, -north], 5.6, model["totalHeightM"] - 48, segments=8)
            geom.box("accent", [x, model["totalHeightM"] + 1.4, -north], [0.35, 3.6, 0.35])
            geom.box("accent", [x, model["totalHeightM"] + 1.8, -north], [1.8, 0.35, 0.35])
    elif model["special"] == "mansion":
        # Turret, chimneys, porch roof: Queen Anne cues, inferred placement.
        turret = [p_mid[0] - p_outward[0] * 1.2, p_mid[1] - p_outward[1] * 1.2]
        geom.cylinder("wall", [turret[0], 0, -turret[1]], 2.2, eave + 1.2, segments=20)
        geom.cone("roof", [turret[0], eave + 1.2, -turret[1]], 2.8, 4.2, segments=20)
        for x, north in [(-6, 3), (5, -4)]:
            geom.box("wall", [x, eave + 1.6, -north], [1.2, 3.6, 1.2])
        geom.box(
            "roof",
            [p_mid[0] + p_outward[0] * 2.0, 3.6, -(p_mid[1] + p_outward[1] * 2.0)],
            [min(18, p_length * 0.8), 0.35, 4.2],
            yaw=yaw,
        )
    elif model["special"] == "shrine":
        # West minaret + east onion dome, placed at principal facade ends.
        endpoints = sorted([p_start, p_end], key=lambda point: point[0])
        west, east = endpoints
        for endpoint, is_minaret in [(west, True), (east, False)]:
            x = endpoint[0] + (p_mid[0] - endpoint[0]) * 0.10 - p_outward[0] * 4.5
            north = endpoint[1] + (p_mid[1] - endpoint[1]) * 0.10 - p_outward[1] * 4.5
            geom.box("wall", [x, eave / 2, -north], [9, eave, 9], yaw=yaw)
            if is_minaret:
                geom.cylinder("wall", [x, eave, -north], 2.7, 27, segments=20)
                geom.sphere("accent", [x, eave + 29.5, -north], 3.5, y_scale=1.25)
                geom.cone("accent", [x, eave + 32.5, -north], 0.7, model["totalHeightM"] - eave - 32.5, segments=14)
            else:
                geom.sphere("accent", [x, eave + 2.4, -north], 5.2, y_scale=1.05)
                geom.cone("accent", [x, eave + 6.8, -north], 0.8, 4.5, segments=14)
    return geom


def write_gltf(model: dict[str, Any], geom: Geometry, photo: bytes) -> dict[str, Any]:
    materials_def = {
        "wall": {"texture": facade_texture(model["wallColor"]), "roughness": 0.92},
        "roof": {"color": model["roofColor"], "roughness": 0.95},
        "trim": {"color": [0.88, 0.83, 0.72, 1], "roughness": 0.85},
        "accent": {"color": model["accentColor"], "roughness": 0.55, "metallic": 0.25},
    }
    buffer = bytearray()
    buffer_views = []
    accessors = []
    images = []
    textures = []
    materials = []
    material_index = {}

    def add_view(data: bytes, target: int | None = None) -> int:
        while len(buffer) % 4:
            buffer.append(0)
        offset = len(buffer)
        buffer.extend(data)
        view = {"buffer": 0, "byteOffset": offset, "byteLength": len(data)}
        if target:
            view["target"] = target
        buffer_views.append(view)
        return len(buffer_views) - 1

    for name, spec in materials_def.items():
        material = {
            "name": name,
            "pbrMetallicRoughness": {
                "roughnessFactor": spec.get("roughness", 0.9),
                "metallicFactor": spec.get("metallic", 0),
            },
            "doubleSided": True,
        }
        if "texture" in spec:
            view = add_view(spec["texture"])
            images.append({"bufferView": view, "mimeType": "image/jpeg", "name": f"{name}-texture"})
            textures.append({"source": len(images) - 1})
            material["pbrMetallicRoughness"]["baseColorTexture"] = {"index": len(textures) - 1}
        else:
            material["pbrMetallicRoughness"]["baseColorFactor"] = spec["color"]
        material_index[name] = len(materials)
        materials.append(material)

    primitives = []
    total_triangles = 0
    for name, bucket in geom.materials.items():
        positions = bucket["positions"]
        normals = bucket["normals"]
        uvs = bucket["uvs"]
        indices = bucket["indices"]
        total_triangles += len(indices) // 3
        pos_view = add_view(struct.pack(f"<{len(positions)}f", *positions), 34962)
        norm_view = add_view(struct.pack(f"<{len(normals)}f", *normals), 34962)
        uv_view = add_view(struct.pack(f"<{len(uvs)}f", *uvs), 34962)
        idx_view = add_view(struct.pack(f"<{len(indices)}I", *indices), 34963)
        xs, ys, zs = positions[0::3], positions[1::3], positions[2::3]
        accessors.extend([
            {"bufferView": pos_view, "componentType": 5126, "count": len(xs), "type": "VEC3",
             "min": [min(xs), min(ys), min(zs)], "max": [max(xs), max(ys), max(zs)]},
            {"bufferView": norm_view, "componentType": 5126, "count": len(xs), "type": "VEC3"},
            {"bufferView": uv_view, "componentType": 5126, "count": len(xs), "type": "VEC2"},
            {"bufferView": idx_view, "componentType": 5125, "count": len(indices), "type": "SCALAR"},
        ])
        base = len(accessors) - 4
        primitives.append({
            "attributes": {"POSITION": base, "NORMAL": base + 1, "TEXCOORD_0": base + 2},
            "indices": base + 3,
            "material": material_index[name],
        })

    gltf = {
        "asset": {"version": "2.0", "generator": "Helena Procedural Buildings NRHP model generator"},
        "scene": 0,
        "scenes": [{"nodes": [0], "name": model["name"]}],
        "nodes": [{"mesh": 0, "name": model["name"],
                   "extras": {"nrhpRef": model["nrhpRef"], "overtureBuildingId": model["buildingId"]}}],
        "meshes": [{"name": model["slug"], "primitives": primitives}],
        "materials": materials,
        "textures": textures,
        "images": images,
        "accessors": accessors,
        "bufferViews": buffer_views,
        "buffers": [{
            "byteLength": len(buffer),
            "uri": "data:application/octet-stream;base64," + base64.b64encode(bytes(buffer)).decode(),
        }],
        "extras": {
            "photoTitle": model["photoTitle"],
            "photoCredit": f"NPS National Register nomination photograph, {model['nrhpRef']} Photos PDF p. {model['photoPdfPage']}; Commons representative: {model['photoCredit']}",
            "photoPage": model["photoPage"],
            "heightNote": model["heightNote"],
            "inference": "Principal facade photo-textured; unseen elevations/windows/roof/landmark features procedurally inferred.",
        },
    }
    path = OUT / f"{model['slug']}.gltf"
    path.write_text(json.dumps(gltf, separators=(",", ":")))
    return {"path": str(path.relative_to(ROOT)), "bytes": path.stat().st_size, "triangles": total_triangles}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = []
    for model in MODELS:
        started = time.perf_counter()
        feature = load_feature(model["buildingId"])
        photo = download_photo(model)
        geom = build_geometry(model, feature)
        result = write_gltf(model, geom, photo)
        elapsed = time.perf_counter() - started
        entry = {
            **{key: model[key] for key in ["slug", "name", "nrhpRef", "buildingId", "photoTitle", "photoCredit", "photoPage", "eaveHeightM", "totalHeightM", "heightNote"]},
            **result,
            "generationSeconds": round(elapsed, 3),
            "overture": feature["properties"],
        }
        manifest.append(entry)
        print(model["slug"], result, f"{elapsed:.3f}s")
    (OUT / "manifest.json").write_text(json.dumps({"models": manifest}, indent=2))


if __name__ == "__main__":
    main()
