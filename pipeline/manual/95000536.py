#!/usr/bin/env python3
"""MANUAL bespoke model: D. H. Cuthbert House, Helena (95000536).

Read nomination Section 7 (.cache-nrhp-text/95000536.txt) and viewed
Photos PDF pp.1 (east front), 3 (south/bay/porch wrap), 5 (north-east
angled corner), 7 (west rear), 9 (east front in streetscape). No
generic generator, no photo textures.
Evidence: 2.5-story Queen Anne, red brick common bond, coursed native
slate foundation, wood-shingle roof; irregular massing, angled front
corners, full two-story octagonal bay on south, wing projecting rear
(west); hipped main roof, gable rear wing; east porch fully spans
front and wraps southeast corner to bay, pedimented porch gable with
scroll/swag over entrance on carved-spindle columns, chamfered square
columns elsewhere, staggered-rail baluster; flat brick lintels, square
stone sills, bay continuous heavy rusticated lintel; wide doorway,
Craftsman door between sidelights under original transom; oval window
with keystones at angled NE corner first floor, fixed square window
with scrolled pediment above; projecting shingled gable dormer/
balconet near roof crest, balconet fronted by low brick wall with
round-arched openings; south bay focal, rear porch replaced by brick
walls with west entrance + concrete steps; west gable, offset windows,
basement-stair enclosure; north single plane, large round-arched
window, paired double-hung with rusticated stone lintel/heavy sill,
rear-wing gable shading two windows each floor.
Footprint/GERS from Overture cache (rotated street grid: local a =
front->rear WNW, b = north->south SSW; main block a0..11.8 b0..11.1,
rear wing a11.8..18.85 b0..9.25, derived from footprint edges).
Manifest heights eave 6.48/total 8.99 are ML means; photo roof is
steep (ridge ~0.55x facade width above eave) and ceilings are 10 ft,
so eave 7.0 / ridge 11.0 by photo proportion, flagged in review.
Porch and south bay project beyond the Overture footprint (footprint
is the main rectangle); labelled inference.
"""
import io, json, math, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_nrhp_models as bm
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]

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


REF, GERS = "95000536", "301834de-2657-4572-9031-9a15a055e085"
EAVE, RIDGE = 7.0, 11.0
W_EAVE, W_RIDGE = 6.4, 9.6
bm.facade_texture = masonry_texture("brick")  # red brick, common bond

# local frame: origin at NE footprint corner, a=rearward, b=southward
ORIGIN = (12.44, 0.67)
A = (-0.866, 0.5); Bv = (-0.5, -0.866)
def T(a, b):
    return [ORIGIN[0] + a * A[0] + b * Bv[0], ORIGIN[1] + a * A[1] + b * Bv[1]]
YAW_A = math.atan2(-A[1], A[0])    # box x-axis along a
YAW_B = math.atan2(-Bv[1], Bv[0])  # box x-axis along b

def build():
    pts = footprint(GERS)
    B = Builder(pts); g = B.g
    # ---- main block walls with angled front corners ----
    # front (east, a=0) between chamfers; angled NE / SE corner faces
    faces = [
        (T(0, 9.9), T(0, 1.2)),          # east front
        (T(0, 1.2), T(1.2, 0)),          # angled NE corner
        (T(1.2, 0), T(18.85, 0)),        # north (main + rear wing)
        (T(18.85, 0), T(18.85, 9.25)),   # west rear
        (T(18.85, 9.25), T(11.8, 9.25)), # rear wing south
        (T(11.8, 9.25), T(11.8, 11.1)),  # step to main south
        (T(11.8, 11.1), T(1.2, 11.1)),   # south main
        (T(1.2, 11.1), T(0, 9.9)),       # angled SE corner
    ]
    for i, (a, b) in enumerate(faces):
        h = W_EAVE if i in (3, 4) else EAVE
        B.wall(a, b, h)
        B.strip(a, b, 0.0, 0.62, "roof", 0.05)       # slate foundation
        B.strip(a, b, h - 0.42, h - 0.04, "trim", 0.13)  # eave frieze
    # main hip roof (ridge along b), rear wing gable (ridge along a)
    B.hip_roof([T(-0.45, -0.45), T(12.25, -0.45), T(12.25, 11.55), T(-0.45, 11.55)],
               EAVE, T(5.9, 2.6), T(5.9, 8.5), RIDGE)
    B.gable_wall(T(18.85, 9.25), T(18.85, 0), W_EAVE, W_RIDGE)
    B.gable_roof([T(11.4, -0.4), T(19.3, -0.4), T(19.3, 9.65), T(11.4, 9.65)],
                 W_EAVE, T(11.4, 4.62), T(19.3, 4.62), W_RIDGE)

    # ---- east front ----
    F = (T(0, 9.9), T(0, 1.2))           # t along b 9.9->1.2
    def ft(b): return (9.9 - b) / 8.7
    B.door(F[0], F[1], ft(3.2), w=1.1, h0=0.62, h1=3.05, sidelights=True)
    B.rect_win(F[0], F[1], ft(3.2), 1.95, 3.25, 3.62, mullion=False)  # transom
    for b in (5.6, 8.6):
        B.rect_win(F[0], F[1], ft(b), 1.35, 1.15, 3.35)
    B.rect_win(F[0], F[1], ft(2.1), 0.95, 4.5, 6.45)   # upper north single
    B.rect_win(F[0], F[1], ft(5.05), 0.85, 4.5, 6.45)  # upper paired centre
    B.rect_win(F[0], F[1], ft(6.15), 0.85, 4.5, 6.45)
    B.rect_win(F[0], F[1], ft(8.6), 0.95, 4.5, 6.45)   # upper south single
    # angled NE corner: oval 1st floor, square w/ scrolled pediment 2nd
    NE = (T(0, 1.2), T(1.2, 0))
    B.disc(NE[0], NE[1], 0.5, 0.78, 2.35, "accent", 0.09, ring=True)
    B.rect_win(NE[0], NE[1], 0.5, 0.72, 4.85, 5.95)
    B.poly_on_face(NE[0], NE[1], 0.5, 1.05,
                   [(-0.5, 6.02), (0.5, 6.02), (0, 6.42)], "trim", 0.09)
    # angled SE corner window
    SE = (T(1.2, 11.1), T(0, 9.9))
    B.rect_win(SE[0], SE[1], 0.5, 0.72, 4.5, 6.45)
    B.rect_win(SE[0], SE[1], 0.5, 0.72, 1.3, 3.3)

    # ---- dormer / balconet on east roof slope (photo p.1) ----
    # low brick balconet wall with three round arches at the eave
    BAL = (T(-0.15, 6.9), T(-0.15, 4.2))
    B.wall(BAL[0], BAL[1], 7.85, "wall", EAVE - 0.1, 0.0)
    B.strip(BAL[0], BAL[1], 7.78, 7.95, "trim", 0.08)
    for t in (0.22, 0.5, 0.78):
        B.arch(BAL[0], BAL[1], t, 0.42, 7.12, 7.72, trim=False)
    # shingled gable dormer behind balconet
    for b in (4.35, 6.75):
        B.quad3("roof", (*T(0.1, b), 7.0), (*T(3.4, b), 7.0),
                (*T(3.4, b), 9.3), (*T(0.1, b), 9.3))
    D = (T(0.1, 6.75), T(0.1, 4.35))
    B.wall(D[0], D[1], 9.3, "roof", 7.0, 0.0)
    B.rect_win(D[0], D[1], 0.5, 1.5, 7.95, 9.0)
    B.tri3("trim", (*T(-0.05, 6.95), 9.28), (*T(-0.05, 4.15), 9.28),
           (*T(-0.05, 5.55), 10.35))
    B.quad3("roof", (*T(-0.05, 6.95), 9.3), (*T(3.6, 6.95), 9.3),
            (*T(3.6, 5.55), 10.42), (*T(-0.05, 5.55), 10.38))
    B.quad3("roof", (*T(3.6, 4.15), 9.3), (*T(-0.05, 4.15), 9.3),
            (*T(-0.05, 5.55), 10.38), (*T(3.6, 5.55), 10.42))

    # ---- wrapping porch: east front + southeast wrap to bay ----
    # deck
    c = T(-1.15, 5.55); B.box_at(c, (2.3, 0.62, 10.6), 0.31, YAW_A, "trim")
    c = T(0.85, 12.05); B.box_at(c, (2.1, 0.62, 1.9), 0.31, YAW_A, "trim")
    # chamfered square columns (trim boxes), entry pair at b=2.2/4.2
    for b in (0.7, 2.2, 4.2, 6.4, 8.6, 10.55):
        cc = T(-2.05, b); B.box_at(cc, (0.22, 2.85, 0.22), 2.05, YAW_A, "trim")
    for a in (0.4, 1.75):
        cc = T(a, 12.75); B.box_at(cc, (0.22, 2.85, 0.22), 2.05, YAW_A, "trim")
    # railings (gap at entry b 2.5..3.9)
    for b0, b1 in [(0.7, 2.45), (3.95, 10.55)]:
        cc = T(-2.05, (b0 + b1) / 2)
        B.box_at(cc, (0.09, 0.09, b1 - b0), 1.48, YAW_A, "trim")
        B.box_at(cc, (0.07, 0.07, b1 - b0), 0.78, YAW_A, "trim")
        for k in range(int((b1 - b0) / 0.24) + 1):
            cc2 = T(-2.05, b0 + k * 0.24)
            B.box_at(cc2, (0.05, 0.7, 0.05), 1.13, YAW_A, "trim")
    cc = T(1.05, 12.75); B.box_at(cc, (1.6, 0.09, 0.09), 1.48, YAW_A, "trim")
    for k in range(7):
        cc2 = T(0.4 + k * 0.24, 12.75)
        B.box_at(cc2, (0.05, 0.7, 0.05), 1.13, YAW_A, "trim")
    # porch roofs: sloped shed east + south, entry pediment gable
    B.quad3("roof", (*T(0.25, -0.1), 4.15), (*T(0.25, 11.2), 4.15),
            (*T(-2.45, 11.2), 3.5), (*T(-2.45, -0.1), 3.5))
    B.quad3("roof", (*T(-0.2, 10.9), 4.15), (*T(2.0, 10.9), 4.15),
            (*T(2.0, 13.15), 3.5), (*T(-0.2, 13.15), 3.5))
    B.tri3("trim", (*T(-2.42, 4.55), 3.5), (*T(-2.42, 1.85), 3.5),
           (*T(-2.42, 3.2), 4.72))
    B.disc((T(-2.45, 4.55)), (T(-2.45, 1.85)), 0.5, 0.34, 4.02, "trim", 0.06)
    B.quad3("roof", (*T(-2.42, 4.55), 3.53), (*T(0.3, 4.55), 4.18),
            (*T(0.3, 3.2), 5.05), (*T(-2.42, 3.2), 4.75))
    B.quad3("roof", (*T(0.3, 1.85), 4.18), (*T(-2.42, 1.85), 3.53),
            (*T(-2.42, 3.2), 4.75), (*T(0.3, 3.2), 5.05))
    # entry steps east
    for i in range(3):
        hh = 0.62 * (3 - i) / 3
        cc = T(-2.55 - i * 0.34, 3.2)
        B.box_at(cc, (0.36, hh, 1.9), hh / 2, YAW_A, "trim")

    # ---- south octagonal bay (two-story) ----
    bay_c = (3.2, 11.1)
    bay_pts = []
    for ang in (-90, -45, 0, 45, 90):   # half-octagon facets, b outward
        # local offsets: da along a, db along b (south)
        da = 2.05 * math.sin(math.radians(ang)); db = 2.05 * math.cos(math.radians(ang))
        bay_pts.append((bay_c[0] + da, bay_c[1] + db * 0.92))
    # order west->east along south face: a decreasing? keep as generated
    for i in range(len(bay_pts) - 1):
        a1, b1 = bay_pts[i], bay_pts[i + 1]
        B.wall(T(*a1), T(*b1), EAVE)
        B.strip(T(*a1), T(*b1), 3.52, 3.82, "trim", 0.1)   # rusticated lintel band
        B.strip(T(*a1), T(*b1), 6.55, 6.85, "trim", 0.1)
        B.strip(T(*a1), T(*b1), 0.0, 0.62, "roof", 0.05)
        mid = ((a1[0] + b1[0]) / 2, (a1[1] + b1[1]) / 2)
        if i in (1, 2):  # principal bay facets get windows both floors
            B.rect_win(T(*a1), T(*b1), 0.5, 0.95, 1.2, 3.35)
            B.rect_win(T(*a1), T(*b1), 0.5, 0.95, 4.5, 6.4)
    # bay hip cap
    apex = T(3.2, 10.15)
    for i in range(len(bay_pts) - 1):
        B.tri3("roof", (*T(*bay_pts[i]), EAVE), (*T(*bay_pts[i + 1]), EAVE),
               (*apex, 8.55))
    # south wall windows east/west of bay
    S = (T(11.8, 11.1), T(1.2, 11.1))
    def st(a): return (11.8 - a) / 10.6
    for a in (7.2, 9.8):
        B.rect_win(S[0], S[1], st(a), 1.05, 1.2, 3.35)
        B.rect_win(S[0], S[1], st(a), 1.05, 4.5, 6.45)

    # ---- north wall ----
    N = (T(1.2, 0), T(18.85, 0))
    def nt(a): return (a - 1.2) / 17.65
    B.arch(N[0], N[1], nt(3.4), 1.35, 3.9, 6.35, paired=True)   # large round-arch
    B.rect_win(N[0], N[1], nt(3.4), 1.35, 1.15, 3.35)
    for a in (6.1, 7.2):                                        # paired double-hung
        B.rect_win(N[0], N[1], nt(a), 0.85, 4.5, 6.45)
        B.rect_win(N[0], N[1], nt(a), 0.85, 1.15, 3.35)
    for a in (13.6, 16.6):                                      # rear wing north
        B.rect_win(N[0], N[1], nt(a), 1.0, 4.3, 6.05)
        B.rect_win(N[0], N[1], nt(a), 1.0, 1.15, 3.3)
    # north dormer on rear-wing roof with round window (photo p.5)
    ND = (T(14.2, -0.25), T(16.0, -0.25))
    B.wall(ND[0], ND[1], 8.35, "wall", 6.2, 0.0)
    B.disc(ND[0], ND[1], 0.5, 0.72, 7.55, "accent", 0.09, ring=True)
    B.tri3("trim", (*T(14.05, -0.3), 8.35), (*T(16.15, -0.3), 8.35),
           (*T(15.1, -0.3), 9.25))
    B.quad3("roof", (*T(14.05, -0.3), 8.38), (*T(14.05, 2.6), 8.38),
            (*T(15.1, 2.6), 9.3), (*T(15.1, -0.3), 9.28))
    B.quad3("roof", (*T(16.15, 2.6), 8.38), (*T(16.15, -0.3), 8.38),
            (*T(15.1, -0.3), 9.28), (*T(15.1, 2.6), 9.3))

    # ---- rear wing south brick porch enclosure + west rear ----
    RS = (T(18.85, 9.25), T(11.8, 9.25))
    # enclosure box south of rear wing
    cc = T(14.9, 10.15); B.box_at(cc, (5.2, 3.15, 1.8), 1.58, YAW_A, "wall")
    cc = T(14.9, 10.15); B.box_at(cc, (5.5, 0.16, 2.1), 3.24, YAW_A, "roof")
    ENC = (T(17.5, 11.05), T(12.3, 11.05))
    for t in (0.25, 0.55, 0.85):
        B.rect_win(ENC[0], ENC[1], t, 0.95, 1.1, 2.7)
    ENW = (T(17.5, 11.05), T(17.5, 9.25))
    B.door(ENW[0], ENW[1], 0.5, w=0.92, h0=0.35, h1=2.5)
    for i in range(2):
        hh = 0.35 * (2 - i) / 2
        cc = T(17.85 + i * 0.34, 10.15)
        B.box_at(cc, (0.36, hh, 1.4), hh / 2, YAW_A, "trim")
    for a in (13.6, 16.6):   # rear wing south upper windows above enclosure
        B.rect_win(RS[0], RS[1], (18.85 - a) / 7.05, 1.0, 4.3, 6.05)
    W = (T(18.85, 0), T(18.85, 9.25))
    def wt(b): return b / 9.25
    B.rect_win(W[0], W[1], wt(3.2), 1.0, 4.6, 6.8)    # offset beneath gable
    B.rect_win(W[0], W[1], wt(3.2), 1.0, 1.3, 3.4)
    B.door(W[0], W[1], wt(7.4), w=0.95, h0=0.35, h1=2.55)
    cc = T(19.35, 5.4); B.box_at(cc, (1.0, 1.5, 1.6), 0.75, YAW_A, "roof")  # basement stair enclosure
    # chimney
    cc = T(9.2, 5.2); B.box_at(cc, (1.05, 2.4, 1.05), 9.9, YAW_A, "wall")
    cc = T(9.2, 5.2); B.box_at(cc, (1.28, 0.26, 1.28), 11.22, YAW_A, "trim")
    return B

def main():
    B = build()
    model = {"slug": REF, "name": "Cuthbert, D. H., House", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.55, 0.27, 0.20, 1],    # red brick
             "roofColor": [0.32, 0.27, 0.23, 1],    # wood shingles
             "accentColor": [0.16, 0.20, 0.24, 1],
             "eaveHeightM": EAVE, "totalHeightM": RIDGE,
             "heightNote": "Manual model from nomination text+photos; eave 7.0m/ridge 11.0m by photo proportion + 10ft ceilings (manifest 6.48/8.99m are ML mean heights, too low for steep hip roof in photos)."}
    colors = {"wall": [0.55, 0.27, 0.20], "roof": [0.32, 0.27, 0.23],
              "trim": [0.92, 0.90, 0.85], "accent": [0.16, 0.20, 0.24]}
    write_model(model, B, colors,
                {"manual": True, "script": "pipeline/manual/95000536.py",
                 "review": "public/data/nrhp-enrich/manual-review/95000536-REVIEW.md"})

if __name__ == "__main__":
    main()
