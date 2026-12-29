#!/usr/bin/env python3
"""MANUAL bespoke model: Fergus County Improvement Corporation
Dormitory / Calvert Hotel, Lewistown (80002413).

Read nomination Section 7 (.cache-nrhp-text/80002413.txt) and viewed
Photos PDF pp.1 (front+NE side, looking west), 3 (front), 5 (original
front/rear elevation drawings), 7 (side elevation drawing, 8 bays),
9 (other side elevation, 4 centre bays). No generic generator, no
photo textures.
Evidence: built 1917-19 in two mirror halves; basically three stories
with first floor half in ground; ~90x90 ft outside with 30x30 ft
central light court; roof pitched to exterior and to light court;
solid very deep red local brick; double course of brick on edge bands
between floors; rough painted plaster panels framed in brick between
third-floor windows; brick-on-edge gentle arches over first/second
floor windows and doors; brick front entry, twin brick steps rising
half story to second-floor lobby entrances; small balcony above entry
on third floor, native sandstone ledge, two wooden flower boxes, two
double doors; very wide eaves, tongue-and-groove soffit, wide cove
moulding; original cedar shingles (asphalt over exterior later);
first/second windows arched at top, counterweighted double-hung;
three brick chimneys at rear; rear fire-escape slide.
MATCH CORRECTION (flagged for coordinator): manifest GERS
a4ea1073-686d-4906-b410-3c8d479a5623 is a 1-floor 'garages' rectangle
37.7x16.7 m, provisional, ~145 m SE -- it cannot be this 90x90 ft
3-story building. The same Overture cache contains
cd920c2e-240e-4eb5-a554-ae4440ce8e0f named 'Calvert Hotel', class
hotel, 3 floors, footprint 28.7x27.0 m (~94x88 ft) rotated 45 deg,
consistent with text+photos. Model is rooted on that footprint;
manifest GERS is recorded in the result JSON for coordinator merge.
Local frame: a = along SE front SW->NE, b = front->rear NW.
Front = SE edge (photo p.1 looking west shows front + NE side).
Heights: manifest 3.95/7.15 m belong to the wrong garage footprint;
eave 8.1 / roof top 11.8 from elevation drawings + 3 stories with
half-basement, flagged in review.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import io, json, math, struct, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
from PIL import Image, ImageDraw

ROOT = _REPO

def footprint(gers):
    """Overture footprint from cache, WKB decoded directly (no shapely).
    Returns plan points (x=east, y=north, metres, centroid origin)."""
    cache = json.loads((ROOT / ".cache-nrhp-match/overture-montana.json").read_text())
    b = [x for x in cache["buildings"] if x["id"] == gers][0]
    data = bytes.fromhex(b["geometry_wkb_hex"])
    endian = "<" if data[0] == 1 else ">"
    pos = 5
    nrings = struct.unpack_from(endian + "I", data, pos)[0]; pos += 4
    rings = []
    for _ in range(nrings):
        n = struct.unpack_from(endian + "I", data, pos)[0]; pos += 4
        ring = []
        for _ in range(n):
            lon, lat = struct.unpack_from(endian + "dd", data, pos); pos += 16
            ring.append((lon, lat))
        rings.append(ring)
    ext = rings[0][:-1]
    lon0 = sum(p[0] for p in ext) / len(ext)
    lat0 = sum(p[1] for p in ext) / len(ext)
    return [[(lon - lon0) * 111320 * math.cos(math.radians(lat0)),
             (lat - lat0) * 110540] for lon, lat in ext]

def masonry_texture(kind):
    def tex(color):
        base = tuple(int(c * 255) for c in color[:3])
        img = Image.new("RGB", (160, 160), base)
        d = ImageDraw.Draw(img)
        dark = tuple(max(0, int(c * 0.72)) for c in base)
        light = tuple(min(255, int(c * 1.13)) for c in base)
        if kind == "brick":
            for y in range(0, 160, 9):
                d.line([(0, y), (160, y)], fill=dark, width=1)
            for row, y in enumerate(range(0, 160, 9)):
                for x in range((row % 2) * 14, 160, 28):
                    d.line([(x, y), (x, y + 9)], fill=dark, width=1)
        elif kind == "ashlar":  # broken-face stone, deterministic pseudo-random joints
            seed = 7
            y = 0
            while y < 160:
                h = 18 + (seed * 13) % 14; seed = seed * 31 + 7
                d.line([(0, y), (160, y)], fill=dark, width=2)
                x = (seed * 17) % 40
                while x < 160:
                    d.line([(x, y), (x + ((seed >> 3) % 9) - 4, y + h)], fill=dark, width=2)
                    d.line([(x + 3, y + 3), (x + 16, y + 3)], fill=light, width=1)
                    seed = seed * 31 + 11; x += 26 + seed % 30
                y += h
        else:  # coursed limestone blocks
            for y in range(0, 160, 20):
                d.line([(0, y), (160, y)], fill=dark, width=1)
            for row, y in enumerate(range(0, 160, 20)):
                for x in range((row % 2) * 32, 160, 64):
                    d.line([(x, y), (x, y + 20)], fill=dark, width=1)
        buf = io.BytesIO(); img.save(buf, "JPEG", quality=74); return buf.getvalue()
    return tex

def P(p, h):
    return [p[0], h, -p[1]]

class Builder:
    """Face-based builder: segments are plan (x east, y north) pairs;
    openings are flat geometry proud of the wall plane (no photo textures)."""
    def __init__(self, pts):
        self.g = bm.Geometry(); self.pts = pts
        self.c = (sum(p[0] for p in pts) / len(pts),
                  sum(p[1] for p in pts) / len(pts))
    def outward(self, a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
        n = [dy / L, -dx / L]; mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
        if (mid[0] - self.c[0]) * n[0] + (mid[1] - self.c[1]) * n[1] < 0:
            n = [-n[0], -n[1]]
        return n, L
    def wall(self, a, b, h, mat="wall", h0=0.0, off=0.0):
        n, L = self.outward(a, b)
        a2 = [a[0] + n[0] * off, a[1] + n[1] * off]
        b2 = [b[0] + n[0] * off, b[1] + n[1] * off]
        self.g.quad(mat, P(a2, h0), P(b2, h0), P(b2, h), P(a2, h),
                    u=max(0.5, L / 2.4), v=max(0.4, (h - h0) / 2.4),
                    normal=[n[0], 0, -n[1]])
    def strip(self, a, b, h0, h1, mat, off):
        self.wall(a, b, h1, mat, h0, off)
    def poly_on_face(self, a, b, t_center, width_m, outline, mat, off=0.07):
        n, L = self.outward(a, b)
        d = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]
        cx = a[0] + (b[0] - a[0]) * t_center + n[0] * off
        cy = a[1] + (b[1] - a[1]) * t_center + n[1] * off
        pts3 = [[cx + d[0] * u * width_m, h, -(cy + d[1] * u * width_m)]
                for u, h in outline]
        cen = [sum(p[i] for p in pts3) / len(pts3) for i in range(3)]
        for i in range(len(pts3)):
            self.g.triangle(mat, cen, pts3[i], pts3[(i + 1) % len(pts3)],
                            normal=[n[0], 0, -n[1]])
    def arch(self, a, b, t, w, h0, h1, mat="accent", trim=True, paired=False,
             pointed=False):
        def outline(wid, hh0, hh1):
            if pointed:
                spring = hh1 - wid * 0.85
                o = [(-0.5, hh0), (0.5, hh0), (0.5, spring)]
                for i in range(1, 7):
                    s = i / 6
                    o.append((0.5 * (1 - s) ** 0.8, spring + (hh1 - spring) * s))
                for i in range(5, -1, -1):
                    s = i / 6
                    o.append((-0.5 * (1 - s) ** 0.8, spring + (hh1 - spring) * s))
                return o
            r = wid / 2; spring = hh1 - r
            o = [(-0.5, hh0), (0.5, hh0), (0.5, spring)]
            for i in range(1, 9):
                ang = math.pi * i / 8
                o.append((0.5 * math.cos(ang), spring + r * math.sin(ang)))
            o.append((-0.5, spring)); return o
        if trim:
            self.poly_on_face(a, b, t, w + 0.30, outline(w + 0.30, h0 - 0.05, h1 + 0.15), "trim", 0.055)
        self.poly_on_face(a, b, t, w, outline(w, h0, h1), mat, 0.075)
        if paired:
            self.poly_on_face(a, b, t, 0.10, [(-0.5, h0), (0.5, h0), (0.5, h1 - w * 0.3), (-0.5, h1 - w * 0.3)], "trim", 0.09)
            self.poly_on_face(a, b, t, w, [(-0.5, (h0 + h1) / 2), (0.5, (h0 + h1) / 2),
                                           (0.5, (h0 + h1) / 2 + 0.08), (-0.5, (h0 + h1) / 2 + 0.08)], "trim", 0.09)
        self.poly_on_face(a, b, t, w + 0.28, [(-0.5, h0 - 0.15), (0.5, h0 - 0.15),
                                               (0.5, h0 - 0.02), (-0.5, h0 - 0.02)], "trim", 0.09)
    def disc(self, a, b, t, diam, h_center, mat="accent", off=0.08, ring=False,
             seg=18, spokes=0):
        if ring:
            self.disc(a, b, t, diam + 0.34, h_center, "trim", off - 0.02, seg=seg)
        o = [(0.5 * math.cos(2 * math.pi * i / seg),
              h_center + diam / 2 * math.sin(2 * math.pi * i / seg)) for i in range(seg)]
        self.poly_on_face(a, b, t, diam, o, mat, off)
        for k in range(spokes):
            ang = k * math.pi / spokes
            self.poly_on_face(a, b, t, diam * 0.94,
                [(-0.5 * math.cos(ang), h_center - diam * 0.47 * math.sin(ang)),
                 (0.5 * math.cos(ang), h_center + diam * 0.47 * math.sin(ang)),
                 (0.5 * math.cos(ang), h_center + diam * 0.47 * math.sin(ang) + 0.09),
                 (-0.5 * math.cos(ang), h_center - diam * 0.47 * math.sin(ang) + 0.09)],
                "trim", off + 0.02)
    def rect_win(self, a, b, t, w, h0, h1, mat="accent", mullion=True):
        self.poly_on_face(a, b, t, w + 0.18, [(-0.5, h0 - 0.05), (0.5, h0 - 0.05),
                                               (0.5, h1 + 0.05), (-0.5, h1 + 0.05)], "trim", 0.055)
        self.poly_on_face(a, b, t, w, [(-0.5, h0), (0.5, h0), (0.5, h1), (-0.5, h1)], mat, 0.075)
        if mullion:
            self.poly_on_face(a, b, t, 0.08, [(-0.5, h0), (0.5, h0), (0.5, h1), (-0.5, h1)], "trim", 0.09)
            hm = (h0 + h1) / 2
            self.poly_on_face(a, b, t, w, [(-0.5, hm), (0.5, hm), (0.5, hm + 0.07), (-0.5, hm + 0.07)], "trim", 0.09)
        self.poly_on_face(a, b, t, w + 0.24, [(-0.5, h0 - 0.14), (0.5, h0 - 0.14),
                                               (0.5, h0 - 0.02), (-0.5, h0 - 0.02)], "trim", 0.09)
    def door(self, a, b, t, w=1.05, h0=0.5, h1=2.75, sidelights=False):
        if sidelights:
            self.rect_win(a, b, t, w + 0.85, h0, h1 + 0.35, "accent", mullion=False)
        self.poly_on_face(a, b, t, w, [(-0.5, h0), (0.5, h0), (0.5, h1), (-0.5, h1)], "accent", 0.085)
        self.poly_on_face(a, b, t, w * 0.62, [(-0.5, h0 + 0.85), (0.5, h0 + 0.85),
                                                (0.5, h1 - 0.18), (-0.5, h1 - 0.18)], "trim", 0.095)
        self.poly_on_face(a, b, t, w * 0.5, [(-0.5, h0 + 0.95), (0.5, h0 + 0.95),
                                               (0.5, h1 - 0.28), (-0.5, h1 - 0.28)], "accent", 0.105)
    def steps(self, a, b, t, w=2.0, top=0.55, nsteps=3):
        n, L = self.outward(a, b)
        cx = a[0] + (b[0] - a[0]) * t; cy = a[1] + (b[1] - a[1]) * t
        yaw = math.atan2(-(b[1] - a[1]) / L, (b[0] - a[0]) / L)
        for i in range(nsteps):
            hh = top * (nsteps - i) / nsteps; off = 0.30 + i * 0.32
            self.g.box("trim", [cx + n[0] * off, hh / 2, -(cy + n[1] * off)],
                       [w, hh, 0.34], yaw=yaw)
    def quad3(self, mat, p1, p2, p3, p4):
        """p = (x, y, h) plan+height; winding gives the outward normal."""
        self.g.quad(mat, P(p1[:2], p1[2]), P(p2[:2], p2[2]),
                    P(p3[:2], p3[2]), P(p4[:2], p4[2]), u=2.5, v=1.6)
    def tri3(self, mat, p1, p2, p3):
        self.g.triangle(mat, P(p1[:2], p1[2]), P(p2[:2], p2[2]), P(p3[:2], p3[2]),
                        (0, 0), (1, 0), (0.5, 1))
    def box_at(self, center, size, h_center, yaw=0.0, mat="wall"):
        self.g.box(mat, [center[0], h_center, -center[1]], size, yaw=yaw)
    def column(self, center, radius, h0, h1, mat="trim", seg=10):
        self.g.cylinder(mat, [center[0], h0, -center[1]], radius, h1 - h0,
                        segments=seg)
    def hip_roof(self, corners, eave_h, ridge_a, ridge_b, ridge_h, mat="roof"):
        """corners CCW in plan; ridge_a/ridge_b plan points."""
        c = corners
        # slopes: each eave edge to nearest ridge end / ridge segment
        self.quad3(mat, (c[0][0], c[0][1], eave_h), (c[1][0], c[1][1], eave_h),
                   (ridge_b[0], ridge_b[1], ridge_h), (ridge_a[0], ridge_a[1], ridge_h))
        self.quad3(mat, (c[2][0], c[2][1], eave_h), (c[3][0], c[3][1], eave_h),
                   (ridge_a[0], ridge_a[1], ridge_h), (ridge_b[0], ridge_b[1], ridge_h))
        self.tri3(mat, (c[1][0], c[1][1], eave_h), (c[2][0], c[2][1], eave_h),
                  (ridge_b[0], ridge_b[1], ridge_h))
        self.tri3(mat, (c[3][0], c[3][1], eave_h), (c[0][0], c[0][1], eave_h),
                  (ridge_a[0], ridge_a[1], ridge_h))
    def gable_roof(self, corners, eave_h, ridge_a, ridge_b, ridge_h, mat="roof"):
        """corners: [eaveA1, eaveA2, eaveB2, eaveB1]; ridge_a above A side."""
        c = corners
        self.quad3(mat, (c[0][0], c[0][1], eave_h), (c[1][0], c[1][1], eave_h),
                   (ridge_b[0], ridge_b[1], ridge_h), (ridge_a[0], ridge_a[1], ridge_h))
        self.quad3(mat, (c[2][0], c[2][1], eave_h), (c[3][0], c[3][1], eave_h),
                   (ridge_a[0], ridge_a[1], ridge_h), (ridge_b[0], ridge_b[1], ridge_h))
    def gable_wall(self, a, b, eave_h, peak_h, mat="wall", peak_t=0.5):
        n, L = self.outward(a, b)
        peak = [a[0] + (b[0] - a[0]) * peak_t, a[1] + (b[1] - a[1]) * peak_t]
        self.g.triangle(mat, P(a, eave_h), P(b, eave_h), P(peak, peak_h),
                        (0, 0), (L / 2.4, 0), (L / 4.8, (peak_h - eave_h) / 2.4),
                        normal=[n[0], 0, -n[1]])

def write_model(model, builder, colors, extras):
    bm.OUT = ROOT / "public/models/montana"
    result = bm.write_gltf(model, builder.g, b"")
    path = ROOT / "public/models/montana" / f"{model['slug']}.gltf"
    gltf = json.loads(path.read_text())
    gltf["extras"]["manualColors"] = colors
    gltf["extras"]["manualModeling"] = extras
    gltf["extras"]["inference"] = ("MANUAL bespoke model from NRHP nomination "
        "Section 7 + Photos PDF viewed; render-vs-photo review loop. "
        "No generic generator, no photo textures.")
    path.write_text(json.dumps(gltf, separators=(",", ":")))
    result["bytes"] = path.stat().st_size
    print(model["slug"], result)
    return result


REF = "80002413"
GERS = "cd920c2e-240e-4eb5-a554-ae4440ce8e0f"          # Calvert Hotel (corrected)
MANIFEST_GERS = "a4ea1073-686d-4906-b410-3c8d479a5623"  # wrong garage match
EAVE, RIDGE = 8.1, 11.8
bm.facade_texture = masonry_texture("brick")  # very deep red brick

A = (0.7071, 0.7071); Bv = (-0.7071, 0.7071)   # a NE along front, b NW to rear
HALF_A, DEPTH = 13.5, 27.0
def T(a, b):
    return [a * A[0] + (b - DEPTH / 2) * Bv[0],
            a * A[1] + (b - DEPTH / 2) * Bv[1]]
YAW_A = math.atan2(-A[1], A[0])

def build():
    pts = footprint(GERS)
    B = Builder(pts); g = B.g
    # ---- main walls ----
    walls = [
        (T(-HALF_A, 0), T(HALF_A, 0)),        # SE front
        (T(HALF_A, 0), T(HALF_A, DEPTH)),     # NE side
        (T(HALF_A, DEPTH), T(-HALF_A, DEPTH)),# NW rear
        (T(-HALF_A, DEPTH), T(-HALF_A, 0)),   # SW side
    ]
    for a, b in walls:
        B.wall(a, b, EAVE)
        # brick-on-edge band courses between floors + wide cove eave
        B.strip(a, b, 4.52, 4.72, "roof", 0.07)
        B.strip(a, b, 1.32, 1.5, "roof", 0.07)
        B.strip(a, b, EAVE - 0.55, EAVE - 0.08, "trim", 0.34)  # cove moulding
        B.strip(a, b, EAVE - 0.12, EAVE + 0.06, "trim", 0.52)  # wide eave soffit
    # ---- roof pitched to exterior and to central light court ----
    # outer eave rectangle (overhang) -> court rectangle at RIDGE
    eo = [T(-HALF_A - 0.75, -0.75), T(HALF_A + 0.75, -0.75),
          T(HALF_A + 0.75, DEPTH + 0.75), T(-HALF_A - 0.75, DEPTH + 0.75)]
    ct = [T(-4.6, 8.9), T(4.6, 8.9), T(4.6, 18.1), T(-4.6, 18.1)]  # 30x30ft court
    for i in range(4):
        j = (i + 1) % 4
        B.quad3("roof", (*eo[i], EAVE + 0.05), (*eo[j], EAVE + 0.05),
                (*ct[j], RIDGE), (*ct[i], RIDGE))
    # court inner walls down to a dark court floor, with court windows
    for i in range(4):
        j = (i + 1) % 4
        B.wall(ct[j], ct[i], RIDGE, "wall", 8.2, 0.0)
        for t in (0.3, 0.7):
            B.rect_win(ct[j], ct[i], t, 0.95, 9.2, 11.1)
    cc = T(0, DEPTH / 2); B.box_at(cc, (9.4, 0.18, 9.4), 8.22, YAW_A, "roof")
    # three rear brick chimneys
    for a in (-8.5, 0.0, 8.5):
        cc = T(a, 24.6); B.box_at(cc, (1.25, 2.7, 1.25), 11.35, YAW_A, "wall")
        cc = T(a, 24.6); B.box_at(cc, (1.48, 0.26, 1.48), 12.82, YAW_A, "trim")

    def facade(face, positions, kind):
        """positions: local coords along face; kind front/side/rear/sw."""
        a, b = face
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        for pos in positions:
            t = pos / L
            # second floor arched, third rectangular + plaster panel, basement
            B.arch(a, b, t, 1.15, 2.15, 4.25, paired=True)
            B.rect_win(a, b, t, 1.15, 5.35, 7.5)
            B.arch(a, b, t, 1.0, 0.32, 1.22)
        # rough plaster panels between third-floor windows
        for p0, p1 in zip(positions[:-1], positions[1:]):
            mid = (p0 + p1) / 2 / L; wdt = (p1 - p0) - 2.25
            if wdt > 0.5:
                B.poly_on_face(a, b, mid, wdt,
                               [(-0.5, 5.45), (0.5, 5.45), (0.5, 7.4), (-0.5, 7.4)],
                               "trim", 0.06)
    # front: 3+3 bays flanking entry (local a -> t from SW corner)
    F = walls[0]
    facade(F, [a + HALF_A for a in (-10.6, -7.1, -3.9, 3.9, 7.1, 10.6)], "front")
    # NE side: 8 bays (drawing p.7)
    facade(walls[1], [2.6 + i * 3.12 for i in range(8)], "side")
    # SW side: 4 centre bays, blank ends (drawing p.9)
    facade(walls[3], [DEPTH - (9.2 + i * 2.9) for i in range(4)], "sw")
    # rear: 4 bays + doors (drawing p.5)
    R = walls[2]
    facade(R, [HALF_A - a for a in (-7.5, -2.6, 2.6, 7.5)], "rear")

    # ---- brick front entry, twin steps, balcony ----
    cc = T(0, -0.65); B.box_at(cc, (5.4, 5.0, 1.35), 2.5, YAW_A, "wall")
    EF = (T(-2.7, -1.35), T(2.7, -1.35))
    for t in (0.27, 0.73):
        B.arch(EF[0], EF[1], t, 1.25, 1.45, 4.35, mat="accent", paired=False)
        # twin brick steps rising half story
        n, L = B.outward(EF[0], EF[1])
        cx = EF[0][0] + (EF[1][0] - EF[0][0]) * t
        cy = EF[0][1] + (EF[1][1] - EF[0][1]) * t
        for i in range(5):
            hh = 1.45 * (5 - i) / 5; off = 0.32 + i * 0.34
            B.box_at((cx + n[0] * off, cy + n[1] * off), (1.25, hh, 0.36),
                     hh / 2, YAW_A, "wall")
    # balcony: sandstone ledge, flower boxes, two double doors
    cc = T(0, -0.75); B.box_at(cc, (5.7, 0.22, 1.6), 5.08, YAW_A, "trim")
    for a in (-1.35, 1.35):
        cc = T(a, -1.15); B.box_at(cc, (1.7, 0.42, 0.5), 5.42, YAW_A, "roof")
    BF = (T(-2.7, 0), T(2.7, 0))
    for t in (0.27, 0.73):
        B.rect_win(BF[0], BF[1], t, 1.35, 5.2, 7.55)
    # entry side cheeks
    for a in (-2.85, 2.85):
        cc = T(a, -0.65); B.box_at(cc, (0.35, 5.0, 1.5), 2.5, YAW_A, "wall")
    # rear fire-escape slide (text: sheet-metal slide, crash door)
    cc = T(-10.5, DEPTH + 1.15)
    B.quad3("accent", (*T(-11.1, DEPTH), 5.6), (*T(-9.9, DEPTH), 5.6),
            (*T(-9.9, DEPTH + 2.6), 0.5), (*T(-11.1, DEPTH + 2.6), 0.5))
    B.door(R[0], R[1], (HALF_A + 10.5) / (2 * HALF_A), w=0.95, h0=3.4, h1=5.6)
    return B

def main():
    B = build()
    model = {"slug": REF, "name": "Fergus County Improvement Corporation Dormitory",
             "nrhpRef": REF, "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.42, 0.18, 0.14, 1],    # very deep red brick
             "roofColor": [0.34, 0.32, 0.30, 1],    # asphalt over cedar
             "accentColor": [0.16, 0.20, 0.24, 1],
             "eaveHeightM": EAVE, "totalHeightM": RIDGE,
             "heightNote": "Manual model from nomination text+photos+drawings; eave 8.1m/roof 11.8m from 3 stories with half-basement (manifest heights belong to a wrong provisional garage match; footprint corrected to named Calvert Hotel GERS in same Overture cache, see REVIEW)."}
    colors = {"wall": [0.42, 0.18, 0.14], "roof": [0.34, 0.32, 0.30],
              "trim": [0.85, 0.80, 0.70], "accent": [0.16, 0.20, 0.24]}
    write_model(model, B, colors,
                {"manual": True, "script": "models/montana/fergus/80002413/sculpt.py",
                 "review": "public/data/nrhp-enrich/manual-review/80002413-REVIEW.md",
                 "gersCorrection": {"manifestGers": MANIFEST_GERS,
                                    "modelGers": GERS}})

if __name__ == "__main__":
    main()
