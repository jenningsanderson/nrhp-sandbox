#!/usr/bin/env python3
"""King County tranche A helpers: WA-cache footprint loader + local frame.

Loader is written for the Washington cache (manual_lib.footprint reads the
Montana cache): sculpt origin is the footprint VERTEX-MEAN (closing vertex
excluded); the anchor lon/lat of that origin is returned for the index.
Geometry primitives are manual_lib.Builder; massing/fenestration decisions
live in each pipeline/manual/<ref>.py, not here.
Local frame: u axis azimuth `az` (deg, clockwise from north), v axis
azimuth az-90 (u rotated CCW in plan). Local (x,y) -> plan metres.
"""
import json, math, shutil, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import manual_lib as ml
import build_nrhp_models as bm
import footprints

ROOT = Path(__file__).resolve().parents[2]
WA_CACHE = ROOT / ".cache-nrhp-match/wa-2026-12-16.0/overture-washington-buildings.json"
_cache = None

def footprint_wa(gers):
    global _cache
    if _cache is None:
        footprints.ensure("washington", gers)
        _cache = {x["id"]: x for x in json.loads(WA_CACHE.read_text())}
    b = _cache[gers]
    raw = bytes.fromhex(b["geometry_wkb_hex"])
    e = "<" if raw[0] == 1 else ">"
    assert struct.unpack_from(e + "I", raw, 1)[0] % 1000 == 3, "polygon WKB expected"
    off = 5
    nr = struct.unpack_from(e + "I", raw, off)[0]; off += 4
    rings = []
    for _ in range(nr):
        n = struct.unpack_from(e + "I", raw, off)[0]; off += 4
        rings.append([struct.unpack_from(e + "dd", raw, off + i * 16) for i in range(n)])
        off += n * 16
    ring = rings[0][:-1]  # drop closing vertex
    lon0 = sum(p[0] for p in ring) / len(ring)   # vertex-mean origin
    lat0 = sum(p[1] for p in ring) / len(ring)
    pts = [[(lon - lon0) * 111320 * math.cos(math.radians(lat0)),
            (lat - lat0) * 110540] for lon, lat in ring]
    return pts, b, (lon0, lat0)

class Frame:
    """Bespoke-script local coordinates over a manual_lib Builder."""
    def __init__(self, gers, az):
        self.pts, self.src, self.anchor = footprint_wa(gers)
        self.B = ml.Builder(self.pts)
        self.az = az
        self.u = (math.sin(math.radians(az)), math.cos(math.radians(az)))
        self.v = (math.sin(math.radians(az - 90)), math.cos(math.radians(az - 90)))
        self.local = [self.to_local(p) for p in self.pts]
    def to_local(self, p):
        return [p[0] * self.u[0] + p[1] * self.u[1], p[0] * self.v[0] + p[1] * self.v[1]]
    def P(self, x, y):
        return [x * self.u[0] + y * self.v[0], x * self.u[1] + y * self.v[1]]
    # walls / openings on a local edge a->b (each [x,y])
    def wall(self, a, b, h, mat="wall", h0=0.0, off=0.0):
        self.B.wall(self.P(*a), self.P(*b), h, mat, h0, off)
    def strip(self, a, b, h0, h1, mat, off):
        self.B.strip(self.P(*a), self.P(*b), h0, h1, mat, off)
    def rect(self, a, b, t, w, h0, h1, mat="accent", trim=True, mullions=1):
        self.B.rect(self.P(*a), self.P(*b), t, w, h0, h1, mat, trim, mullions)
    def arch(self, a, b, t, w, h0, h1, mat="accent", keystone=False, rosette=False):
        self.B.arch(self.P(*a), self.P(*b), t, w, h0, h1, mat, keystone, rosette)
    def disc(self, a, b, t, diam, hc, mat="accent", off=0.08, ring=False):
        self.B.disc(self.P(*a), self.P(*b), t, diam, hc, mat, off, ring)
    def door(self, a, b, t, w=1.1, h0=0.0, h1=2.4, double=False, transom=True):
        self.B.door(self.P(*a), self.P(*b), t, w, h0, h1, double, transom)
    def steps(self, a, b, t, w=2.0, top=0.6, n=3):
        self.B.steps(self.P(*a), self.P(*b), t, w, top, n)
    def column(self, x, y, h0, h1, r=0.11, mat="trim", square=False):
        px, py = self.P(x, y); self.B.column(px, py, h0, h1, r, mat, square)
    def box(self, mat, x0, x1, y0, y1, h0, h1):
        cx, cy = self.P((x0 + x1) / 2, (y0 + y1) / 2)
        self.B.g.box(mat, [cx, (h0 + h1) / 2, -cy], [x1 - x0, h1 - h0, y1 - y0],
                     yaw=self._box_yaw())
    def _box_yaw(self):
        # glTF box local +x must map to plan u direction (ux,uy)->glTF (ux,-uy):
        # box yaw rotates (x,z): x' = x cosY - z sinY, z' = x sinY + z cosY.
        # Want (1,0)->(ux,-uy): cosY=ux, sinY=-uy.
        return math.atan2(-self.u[1], self.u[0])
    def roof_quad(self, mat, a, b, c, d):
        # a,b,c,d are (x,y,h) local
        self.B.roof_quad(mat, (self.P(a[0], a[1]), a[2]), (self.P(b[0], b[1]), b[2]),
                         (self.P(c[0], c[1]), c[2]), (self.P(d[0], d[1]), d[2]))
    def tri(self, mat, a, b, c):
        self.B.g.triangle(mat, ml.P(self.P(a[0], a[1]), a[2]),
                          ml.P(self.P(b[0], b[1]), b[2]), ml.P(self.P(c[0], c[1]), c[2]))
    def flat_roof(self, x0, x1, y0, y1, h, mat="roof"):
        self.box(mat, x0, x1, y0, y1, h - 0.12, h)
    def gable_roof(self, x0, x1, y0, y1, eave, top, axis="x", over=0.3, mat="roof", gable_mat="wall"):
        if axis == "x":  # ridge along x
            ry = (y0 + y1) / 2
            self.roof_quad(mat, (x0-over, y0-over, eave), (x1+over, y0-over, eave), (x1+over, ry, top), (x0-over, ry, top))
            self.roof_quad(mat, (x1+over, y1+over, eave), (x0-over, y1+over, eave), (x0-over, ry, top), (x1+over, ry, top))
            self.tri(gable_mat, (x0, y0, eave), (x0, y1, eave), (x0, ry, top))
            self.tri(gable_mat, (x1, y1, eave), (x1, y0, eave), (x1, ry, top))
        else:  # ridge along y
            rx = (x0 + x1) / 2
            self.roof_quad(mat, (x1+over, y0-over, eave), (x1+over, y1+over, eave), (rx, y1+over, top), (rx, y0-over, top))
            self.roof_quad(mat, (x0-over, y1+over, eave), (x0-over, y0-over, eave), (rx, y0-over, top), (rx, y1+over, top))
            self.tri(gable_mat, (x0, y0, eave), (x1, y0, eave), (rx, y0, top))
            self.tri(gable_mat, (x1, y1, eave), (x0, y1, eave), (rx, y1, top))
    def hip_roof(self, x0, x1, y0, y1, eave, top, inset, over=0.3, mat="roof"):
        x0 -= over; x1 += over; y0 -= over; y1 += over
        if (x1 - x0) >= (y1 - y0):
            ry = (y0 + y1) / 2; rx0, rx1 = x0 + inset, x1 - inset
            self.roof_quad(mat, (x0, y0, eave), (x1, y0, eave), (rx1, ry, top), (rx0, ry, top))
            self.roof_quad(mat, (x1, y1, eave), (x0, y1, eave), (rx0, ry, top), (rx1, ry, top))
            self.tri(mat, (x1, y0, eave), (x1, y1, eave), (rx1, ry, top))
            self.tri(mat, (x0, y1, eave), (x0, y0, eave), (rx0, ry, top))
        else:
            rx = (x0 + x1) / 2; ry0, ry1 = y0 + inset, y1 - inset
            self.roof_quad(mat, (x1, y0, eave), (x1, y1, eave), (rx, ry1, top), (rx, ry0, top))
            self.roof_quad(mat, (x0, y1, eave), (x0, y0, eave), (rx, ry0, top), (rx, ry1, top))
            self.tri(mat, (x0, y1, eave), (x1, y1, eave), (rx, ry1, top))
            self.tri(mat, (x1, y0, eave), (x0, y0, eave), (rx, ry0, top))
    def shed_roof(self, x0, x1, y0, y1, h_low, h_high, low_side="y0", over=0.25, mat="roof"):
        if low_side == "y0":
            self.roof_quad(mat, (x0-over, y0-over, h_low), (x1+over, y0-over, h_low),
                           (x1+over, y1, h_high), (x0-over, y1, h_high))
        elif low_side == "y1":
            self.roof_quad(mat, (x1+over, y1+over, h_low), (x0-over, y1+over, h_low),
                           (x0-over, y0, h_high), (x1+over, y0, h_high))
        elif low_side == "x0":
            self.roof_quad(mat, (x0-over, y1+over, h_low), (x0-over, y0-over, h_low),
                           (x1, y0-over, h_high), (x1, y1+over, h_high))
        else:
            self.roof_quad(mat, (x1+over, y0-over, h_low), (x1+over, y1+over, h_low),
                           (x0, y1+over, h_high), (x0, y0-over, h_high))
    def chimney(self, x, y, h0, h1, w=0.7, d=None, mat="wall"):
        d = d or w
        self.box(mat, x-w/2, x+w/2, y-d/2, y+d/2, h0, h1)
        self.box("trim", x-w/2-0.08, x+w/2+0.08, y-d/2-0.08, y+d/2+0.08, h1-0.14, h1)
    def cylinder(self, x, y, h0, h1, r, mat="wall", seg=14, r_top=None):
        px, py = self.P(x, y)
        self.B.g.cylinder(mat, [px, h0, -py], r, h1 - h0, segments=seg, radius_top=r_top)
    def walls_rect(self, x0, x1, y0, y1, h, mat="wall", h0=0.0, sides=("s", "e", "n", "w")):
        if "s" in sides: self.wall([x0, y0], [x1, y0], h, mat, h0)
        if "e" in sides: self.wall([x1, y0], [x1, y1], h, mat, h0)
        if "n" in sides: self.wall([x1, y1], [x0, y1], h, mat, h0)
        if "w" in sides: self.wall([x0, y1], [x0, y0], h, mat, h0)
    def finish(self, ref, name, gers, wall, roof, accent, eave, total, note, texture="brick"):
        outdir = ROOT / "models/washington/king/models-by-gers"
        outdir.mkdir(parents=True, exist_ok=True)
        bm.OUT = ROOT / "public/models/montana"; bm.OUT.mkdir(parents=True, exist_ok=True)
        result = ml.write_model(ref, name, gers, self.B, wall, roof, accent, eave, total, note, texture)
        src = ROOT / result["path"]; dest = outdir / f"{gers}.gltf"
        data = json.loads(src.read_text())
        data["asset"]["generator"] = "Manual bespoke NRHP sculpt (pipeline/manual/%s.py); no photo textures" % ref
        data["extras"] = {"nrhpRef": ref, "overtureBuildingId": gers,
                          "anchorLonLat": [round(self.anchor[0], 7), round(self.anchor[1], 7)],
                          "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                          "heightNote": note,
                          "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in county index."}
        dest.write_text(json.dumps(data, separators=(",", ":")))
        src.unlink()
        print(ref, "->", dest.relative_to(ROOT), dest.stat().st_size, "bytes",
              result["triangles"], "tris anchor", [round(a, 7) for a in self.anchor],
              "local", [[round(a, 1), round(b, 1)] for a, b in self.local])
        return dest
