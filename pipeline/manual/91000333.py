#!/usr/bin/env python3
"""MANUAL bespoke model: Olsen House, Helena (91000333).

Read nomination Section 7 (.cache-nrhp-text/91000333.txt) and viewed
Photos PDF pp.1 (east front), 3 (west rear/deck/laundry), 5 (south),
7 (north). No generic generator, no photo textures.
Evidence: two distinct bluestone sections -- front (east) 1908-09
two-story Italianate, low-pitched hip roof levelling at gutter, deep
single-bracketed eaves, uncoursed broken-face ashlar, full-width east
porch on Tuscan columns in groups of two/three on stone piers, low
balustrade, entrance offset north under low porch pediment, door with
sidelights, south cottage window flanked by narrow 1-over-1, second
story two paired windows with oval window between, Palladian dormer
(arched centre, diamond side lights) on east roof slope; rear (west)
1884-85 2.5-story gabled vernacular stone wing, coursed rubble, raised
mortar, 2-over-2 windows with arched brick lintels/stone lug sills,
four symmetrically placed north and south (lower taller), south door
with transom between lower windows, west gable attic window + upper
window/door, random-ashlar chimneys north+south from ground; 1959
one-story concrete laundry at west end, flat roof, window each open
side, south door, 1989 deck+railing on its roof and wooden stair down
the south side. Footprint/GERS from Overture cache; manifest heights
eave 5.85 / total 9.58 -- total kept as front ridge, eave raised to
6.8 by photo proportion (two full stories + porch roof below upper
sills cannot fit 5.85 m; ML height appears to be a mean roof height).
Plan: x=east, y=north (m, footprint centroid origin); glTF [x,h,-y].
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


REF, GERS = "91000333", "47ba322d-a181-4887-b4e3-c09b0ec0b99a"
EAVE, RIDGE = 6.8, 9.58          # front block; ridge = manifest total
W_EAVE, W_RIDGE = 6.1, 9.0       # rear wing (photo proportion)
bm.facade_texture = masonry_texture("ashlar")  # broken-face bluestone

def build():
    pts = footprint(GERS)
    B = Builder(pts); g = B.g
    # ---- front (east) Italianate block, footprint polygon ----
    front = [(6.75, -6.4), (6.75, 3.3), (5.15, 3.3), (5.15, 4.05),
             (-1.8, 4.05), (-1.8, -6.45)]
    for i in range(len(front)):
        B.wall(front[i], front[(i + 1) % len(front)], EAVE)
    # deep eaves: white frieze + bracket row on east/south/north
    for a, b in [((6.75, -6.4), (6.75, 3.3)), ((-1.8, -6.45), (6.75, -6.4)),
                 ((5.15, 4.05), (-1.8, 4.05))]:
        B.strip(a, b, EAVE - 0.55, EAVE - 0.05, "trim", 0.16)
        n, L = B.outward(a, b)
        for k in range(int(L / 0.85)):
            t = (k + 0.5) / int(L / 0.85)
            cx = a[0] + (b[0] - a[0]) * t + n[0] * 0.22
            cy = a[1] + (b[1] - a[1]) * t + n[1] * 0.22
            yaw = math.atan2(-(b[1] - a[1]) / L, (b[0] - a[0]) / L)
            B.box_at((cx, cy), (0.12, 0.38, 0.26), EAVE - 0.36, yaw, "trim")
    # hip roof, ridge N-S (photo p.1), deep overhang
    B.hip_roof([(7.2, -6.9), (7.2, 4.5), (-2.25, 4.5), (-2.25, -6.9)],
               EAVE, (2.45, -3.4), (2.45, 1.6), RIDGE)
    # ---- rear (west) vernacular wing ----
    wing = [(-1.8, -4.15), (-1.8, 3.25), (-9.05, 3.25), (-9.05, -4.15)]
    for i in range(len(wing)):
        B.wall(wing[i], wing[(i + 1) % len(wing)], W_EAVE)
    B.gable_wall((-9.05, -4.15), (-9.05, 3.25), W_EAVE, W_RIDGE)
    B.gable_roof([(-1.55, -4.6), (-9.5, -4.6), (-9.5, 3.7), (-1.55, 3.7)],
                 W_EAVE, (-1.55, -0.45), (-9.5, -0.45), W_RIDGE)
    # white eave trim on wing (photo pp.3/5)
    B.strip((-1.8, -4.15), (-9.05, -4.15), W_EAVE - 0.3, W_EAVE, "trim", 0.14)
    B.strip((-9.05, 3.25), (-1.8, 3.25), W_EAVE - 0.3, W_EAVE, "trim", 0.14)

    # ---- east facade (principal) ----
    E = ((6.75, -6.4), (6.75, 3.3))          # t: 0=south .. 1=north, L=9.7
    def et(y): return (y + 6.4) / 9.7
    B.door(E[0], E[1], et(1.25), w=1.05, h0=0.55, h1=2.85, sidelights=True)
    B.rect_win(E[0], E[1], et(-3.7), 1.7, 1.05, 2.95)      # cottage window
    B.rect_win(E[0], E[1], et(-5.35), 0.65, 1.05, 2.95)    # narrow flankers
    B.rect_win(E[0], E[1], et(-2.05), 0.65, 1.05, 2.95)
    for yc in (-3.7, 1.55):                                 # paired upper
        for dy in (-0.60, 0.60):
            B.rect_win(E[0], E[1], et(yc + dy), 0.74, 4.35, 6.15)
    B.disc(E[0], E[1], et(-1.05), 0.9, 5.35, "accent", 0.09, ring=True)  # oval
    # Palladian dormer on east slope, centred on oval
    dy = -1.05
    B.box_at((6.15, dy), (1.5, 1.9, 2.3), 7.55, 0.0, "wall")
    D = ((6.92, dy - 1.15), (6.92, dy + 1.15))
    B.wall(D[0], D[1], 8.75, "wall", 6.6, 0.0)
    B.arch(D[0], D[1], 0.5, 0.85, 6.95, 8.55)               # arched centre
    for t in (0.16, 0.84):                                  # diamond lights
        B.poly_on_face(D[0], D[1], t, 0.55,
                       [(0, 6.95), (0.5, 7.75), (0, 8.55), (-0.5, 7.75)],
                       "accent", 0.08)
    B.tri3("trim", (6.95, dy - 1.3, 8.7), (6.95, dy + 1.3, 8.7), (6.95, dy, 9.25))
    B.quad3("roof", (6.95, dy - 1.3, 8.7), (5.35, dy - 1.3, 8.95),
            (5.35, dy, 9.35), (6.95, dy, 9.25))
    B.quad3("roof", (5.35, dy + 1.3, 8.95), (6.95, dy + 1.3, 8.7),
            (6.95, dy, 9.25), (5.35, dy, 9.35))

    # ---- full-width east porch ----
    B.box_at((7.95, -1.55), (2.5, 0.55, 9.7), 0.28, 0.0, "trim")  # deck
    for py in (-6.05, -5.55, -2.9, 0.15, 0.65, 1.95, 2.85):       # grouped columns
        B.column((8.95, py), 0.14, 0.55, 3.45)
        B.box_at((8.95, py), (0.55, 0.55, 0.55), 0.28, 0.0, "wall")  # stone pier
    # lattice apron + balustrade (gap at entry y 0.8..1.8)
    for y0, y1 in [(-6.3, 0.75), (1.85, 3.15)]:
        B.box_at((9.08, (y0 + y1) / 2), (0.08, 0.5, y1 - y0), 0.3, 0.0, "accent")
        B.box_at((9.02, (y0 + y1) / 2), (0.1, 0.09, y1 - y0), 1.42, 0.0, "trim")
        B.box_at((9.02, (y0 + y1) / 2), (0.08, 0.07, y1 - y0), 0.68, 0.0, "trim")
        nb = int((y1 - y0) / 0.22)
        for k in range(nb + 1):
            B.box_at((9.02, y0 + k * 0.22), (0.05, 0.72, 0.05), 1.05, 0.0, "trim")
    B.box_at((7.95, -6.32), (2.3, 0.09, 0.1), 1.42, 0.0, "trim")   # south rail
    # porch roof: shallow slope + entry pediment (offset north, photo p.1)
    B.quad3("roof", (6.55, -6.65, 3.95), (6.55, 3.55, 3.95),
            (9.35, 3.55, 3.42), (9.35, -6.65, 3.42))
    B.strip((9.2, -6.65), (9.2, 3.55), 3.16, 3.45, "trim", 0.0)
    B.tri3("trim", (9.32, -0.35, 3.42), (9.32, 2.95, 3.42), (9.32, 1.3, 4.38))
    B.quad3("roof", (9.32, -0.35, 3.45), (6.7, -0.35, 3.98),
            (6.7, 1.3, 4.72), (9.32, 1.3, 4.41))
    B.quad3("roof", (6.7, 2.95, 3.98), (9.32, 2.95, 3.45),
            (9.32, 1.3, 4.58), (6.7, 1.3, 5.0))
    B.steps(E[0], E[1], et(1.25), w=2.0, top=0.55, nsteps=3)
    # shift steps out to porch edge: extra flight east of deck
    for i in range(3):
        hh = 0.55 * (3 - i) / 3
        B.box_at((9.45 + i * 0.34, 1.25), (0.36, hh, 2.0), hh / 2, 0.0, "trim")
    B.box_at((9.0, 0.15), (2.2, 0.75, 0.28), 0.38, 0.0, "wall")   # step cheek walls
    B.box_at((9.0, 2.35), (2.2, 0.75, 0.28), 0.38, 0.0, "wall")

    # ---- front block north / south walls ----
    N = ((5.15, 4.05), (-1.8, 4.05))
    def nt(x): return (5.15 - x) / 6.95
    B.rect_win(N[0], N[1], nt(3.9), 0.95, 1.1, 3.0)
    B.rect_win(N[0], N[1], nt(3.9), 0.95, 4.35, 6.15)
    B.rect_win(N[0], N[1], nt(0.2), 0.95, 1.1, 3.0)
    B.arch(N[0], N[1], nt(2.6), 0.9, 0.25, 0.95)            # basement, seg. arch
    B.arch(N[0], N[1], nt(-0.9), 0.9, 0.25, 0.95)
    S = ((-1.8, -6.45), (6.75, -6.45))
    def st(x): return (x + 1.8) / 8.55
    B.rect_win(S[0], S[1], st(4.6), 1.25, 2.15, 3.05)       # photo p.5 small windows
    B.rect_win(S[0], S[1], st(1.4), 0.8, 1.9, 3.9)

    # ---- rear wing fenestration: 2-over-2, arched lintels ----
    WN = ((-9.05, 3.25), (-1.8, 3.25)); WS = ((-1.8, -4.15), (-9.05, -4.15))
    for face, xs in [(WN, (-7.6, -3.4)), (WS, (-7.6, -3.4))]:
        L = 7.25
        for x in xs:
            t = abs(x - face[0][0]) / L
            B.arch(face[0], face[1], t, 0.95, 1.0, 3.15, paired=True)
            B.arch(face[0], face[1], t, 0.95, 4.15, 5.75, paired=True)
    B.arch(WS[0], WS[1], abs(-5.5 + 1.8) / 7.25, 1.0, 0.55, 3.0)  # south door+transom
    # west gable: attic + upper window/door (photo p.3)
    W = ((-9.05, -4.15), (-9.05, 3.25))
    def wt(y): return (y + 4.15) / 7.4
    B.arch(W[0], W[1], wt(-0.45), 0.8, 6.9, 8.35, paired=True)
    B.arch(W[0], W[1], wt(-2.2), 0.95, 3.6, 5.5, paired=True)
    B.arch(W[0], W[1], wt(1.3), 1.0, 3.35, 5.5)             # rear door to deck
    # chimneys: random ashlar, north+south wing (from ground) + front north slope
    B.box_at((-5.5, 3.55), (1.15, 7.6, 0.75), 3.8, 0.0, "wall")
    B.box_at((-5.5, -4.45), (1.15, 7.6, 0.75), 3.8, 0.0, "wall")
    B.box_at((-5.5, 3.55), (1.35, 0.3, 0.95), 7.75, 0.0, "trim")
    B.box_at((-5.5, -4.45), (1.35, 0.3, 0.95), 7.75, 0.0, "trim")
    B.box_at((1.7, 3.1), (1.0, 2.6, 1.0), 8.35, 0.0, "wall")
    B.box_at((1.7, 3.1), (1.2, 0.28, 1.2), 9.78, 0.0, "trim")

    # ---- 1959 laundry + 1989 deck/stair (west) ----
    B.box_at((-10.05, -0.45), (2.0, 2.65, 7.0), 1.33, 0.0, "trim")
    B.box_at((-10.05, -0.45), (2.2, 0.14, 7.2), 2.72, 0.0, "roof")
    LW = ((-11.05, -3.95), (-11.05, 3.05))
    B.rect_win(LW[0], LW[1], 0.5, 1.1, 0.95, 2.05)
    LS = ((-11.05, -3.95), (-9.05, -3.95))
    B.door(LS[0], LS[1], 0.72, w=0.9, h0=0.1, h1=2.15)
    LN = ((-9.05, 3.05), (-11.05, 3.05))
    B.rect_win(LN[0], LN[1], 0.5, 1.1, 0.95, 2.05)
    # deck railing on laundry roof
    for (cx, cy, sx, sz) in [(-11.1, -0.45, 0.08, 7.1), (-10.05, -4.0, 2.2, 0.08),
                             (-10.05, 3.1, 2.2, 0.08)]:
        B.box_at((cx, cy), (sx, 0.08, sz), 3.75, 0.0, "trim")
        B.box_at((cx, cy), (sx, 0.06, sz), 3.25, 0.0, "trim")
    for k in range(15):
        B.box_at((-11.1, -3.9 + k * 0.5), (0.05, 0.95, 0.05), 3.28, 0.0, "trim")
    # wooden stair down south side of laundry (photo p.3)
    for i in range(8):
        hh = 2.75 * (8 - i) / 8
        B.box_at((-10.6 + i * 0.42, -4.55), (0.44, hh, 1.0), hh / 2, 0.0, "roof")
    return B

def main():
    B = build()
    model = {"slug": REF, "name": "Olsen House", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.62, 0.65, 0.68, 1],    # bluestone
             "roofColor": [0.30, 0.29, 0.28, 1],    # asphalt shingles
             "accentColor": [0.16, 0.20, 0.24, 1],  # glass / door
             "eaveHeightM": EAVE, "totalHeightM": RIDGE,
             "heightNote": "Manual model from nomination text+photos; ridge 9.58m = manifest total, eave 6.8m by photo proportion (manifest eave 5.85m is ML mean height, too low for two stories + porch)."}
    colors = {"wall": [0.62, 0.65, 0.68], "roof": [0.30, 0.29, 0.28],
              "trim": [0.92, 0.90, 0.85], "accent": [0.16, 0.20, 0.24]}
    write_model(model, B, colors,
                {"manual": True, "script": "pipeline/manual/91000333.py",
                 "review": "public/data/nrhp-enrich/manual-review/91000333-REVIEW.md"})

if __name__ == "__main__":
    main()
