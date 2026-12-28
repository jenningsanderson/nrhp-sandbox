#!/usr/bin/env python3
"""MANUAL bespoke model: Evans, Christmas Gift, House (80004271).
Read Section 7 + Photos pp.1,3,5,7 (front looking west = east facade;
side looking north = south facade; bay close-up; portico). Evidence:
'two-story bell-cast mansard roofed residence... French second empire...
high Victorian'; rectangular plan 'bays on north and south sides'; front
full porch replaced by 'pedimented portico covers only front entrance',
reused columns/brackets/balustrade; front 'two 1-over-1 double-hung sash
windows capped by round arches with keystones... left of main entrance,
typical of all windows on brick walled lower portion'; 'dormered bell-cast
mansard... trim line decorated with paired brackets and panels between
dormers; dormers recessed at center of mansard slope, windows flush with
wall line; capped by wood trim, topped with cast-iron cresting intact
around perimeter'; south 'one story half octagonal bay... southeast side
entrance covered porch... three windows southwest... single dormer in
mansard on bay vs two dormers front'; rear kitchen+breakfast wing, single
centered rear dormer; north 'two story bay, window main floor, dormer
above', 1930s stucco stair enclosure NW, single window NE recess;
restoration colors 'light olive green walls, blue panels, yellow-gold trim'.
Photo p.5: bay upper story large paired windows, decorative relief panels
below, arched openings ground, bell-cast cap over bay. p.3: cresting,
dormer pediments. Heights: Overture 4.71m = brick eave; bell mansard to
8.05, cresting to 8.38 (photo ratio). No photo textures.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_lib import Builder, footprint, write_model, P

REF, GERS = "80004271", "a0b57902-2ef9-4687-a2ae-ddc6125c5e8b"
EAVE, MANS_TOP, TOTAL = 4.71, 8.05, 8.38

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    # brick lower walls following footprint; stone foundation band
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        B.wall(a, b, 0.65, "roof", 0.0, 0.04)
        B.wall(a, b, EAVE, "wall", 0.65, 0.0)
    # paired brackets + panels trim band below eaves (all around footprint)
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        B.strip(a, b, EAVE - 0.42, EAVE - 0.05, "trim", 0.13)
        n, L = B.outward(a, b)
        for k in range(max(1, int(L / 1.15))):
            t = (k + 0.5) / max(1, int(L / 1.15))
            B.poly(a, b, t, 0.3, [(-.5, EAVE - .78), (.5, EAVE - .78), (.5, EAVE - .42), (-.5, EAVE - .42)], "trim", 0.16)
    # bell-cast mansard over footprint (2-stage curve) + wood cap trim
    cap = B.mansard_poly(pts, EAVE, MANS_TOP, 2.05, bell=True)
    for i in range(len(cap)):
        a, b = cap[i], cap[(i + 1) % len(cap)]
        B.strip(a, b, MANS_TOP - 0.3, MANS_TOP, "trim", 0.1)
    # cast-iron cresting: posts + finials around cap perimeter
    for i in range(len(cap)):
        a, b = cap[i], cap[(i + 1) % len(cap)]
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        for k in range(max(1, int(L / 0.85))):
            t = (k + 0.5) / max(1, int(L / 0.85))
            cx, cy = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            g.box("accent", [cx, MANS_TOP + 0.16, -cy], [0.045, 0.33, 0.045])
            g.cone("accent", [cx, MANS_TOP + 0.3, -cy], 0.07, 0.16, segments=6)
    B.chimney(-4.5, 2.5, 7.4, 9.0, 0.8)

    # dormer: recessed in mansard slope, window flush with wall line, pediment
    def dormer(a, b, t, w=1.05):
        n, L = B.outward(a, b)
        cx = a[0] + (b[0] - a[0]) * t; cy = a[1] + (b[1] - a[1]) * t
        # cheeks + face at wall line rising through slope
        B.rect(a, b, t, w, EAVE + 0.55, EAVE + 2.45)
        # pediment cap
        d = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]
        for s in (-1, 1):
            p0 = [cx + d[0] * s * (w / 2 + 0.22) + n[0] * 0.32, cy + d[1] * s * (w / 2 + 0.22) + n[1] * 0.32]
            p1 = [cx + n[0] * 0.32, cy + n[1] * 0.32]
            g.triangle("roof", P(p0, EAVE + 2.55), P(p1, EAVE + 3.05),
                       P([cx - d[0] * s * 0.0 - n[0] * 0.9, cy - n[1] * 0.9], EAVE + 3.05))
        B.poly(a, b, t, w + 0.44, [(-.5, EAVE + 2.5), (.5, EAVE + 2.5), (0, EAVE + 3.02)], "trim", 0.3)
        g.cone("accent", [cx + n[0] * 0.3, EAVE + 3.0, -(cy + n[1] * 0.3)], 0.07, 0.3, segments=6)

    # principal east facade: edge pts[11]->pts[12]; entrance north part, 2 arched windows south (left looking west)
    E = (pts[11], pts[12])
    B.arch(E[0], E[1], 0.22, 1.05, 1.15, 3.65, keystone=True)
    B.arch(E[0], E[1], 0.45, 1.05, 1.15, 3.65, keystone=True)
    B.door(E[0], E[1], 0.78, w=1.25, h0=0.85, h1=3.3, double=True)
    dormer(E[0], E[1], 0.30); dormer(E[0], E[1], 0.68)   # two front dormers
    # pedimented portico over entrance only (photo p.7: paired ornate columns, balustrade, stairs)
    ey = E[0][1] + (E[1][1] - E[0][1]) * 0.78; ex = E[0][0]
    B.box("trim", ex, ex + 2.1, ey - 1.35, ey + 1.35, 0, 0.85)
    for yy in (ey - 1.15, ey - 0.85, ey + 0.85, ey + 1.15):
        B.column(ex + 1.85, yy, 0.85, 3.85, 0.09)
    B.gable(ex - 0.1, ex + 2.25, ey - 1.5, ey + 1.5, 3.95, 4.85, axis="x", over=0.12)
    B.poly([ex + 2.2, ey - 1.5], [ex + 2.2, ey + 1.5], 0.5, 3.0,
           [(-.5, 3.95), (.5, 3.95), (0, 4.82)], "trim", 0.05)
    for yy in (ey - 1.28, ey + 1.28):  # balustrade sides
        B.box("trim", ex + 0.2, ex + 1.95, yy - 0.05, yy + 0.05, 0.85, 1.65)
    B.steps(E[0], E[1], 0.78, w=1.9, top=0.85, n=4)

    # south facade + half-octagonal bay (center, protruding) with bell cap (p.3/p.5)
    bay_cx, bay_cy = -1.0, -6.4
    # bay volume: half-octagon prism both stories (upper large windows per p.5)
    angs = [math.radians(a) for a in (180, 225, 270, 315, 0)]
    ring = [[bay_cx + 2.05 * math.cos(a), bay_cy + 1.55 * math.sin(a) + 0.55] for a in angs]
    for i in range(len(ring) - 1):
        B.wall(ring[i], ring[i + 1], EAVE, "wall", 0.65, 0.02)
        a, b = ring[i], ring[i + 1]
        B.arch(a, b, 0.5, 0.95, 1.05, 3.45, keystone=True)          # arched ground openings
        B.rect(a, b, 0.5, 1.15, EAVE + 0.35, EAVE + 2.5)           # large upper windows
        B.poly(a, b, 0.5, 1.25, [(-.5, EAVE - .75), (.5, EAVE - .75), (.5, EAVE - .15), (-.5, EAVE - .15)], "trim", 0.1)  # relief panel
    # bell-cast cap over bay
    top_ring = [[bay_cx + 2.05 * 0.35 * math.cos(a), bay_cy + 0.55 + 1.55 * 0.35 * math.sin(a)] for a in angs]
    mid_ring = [[bay_cx + 2.05 * 0.82 * math.cos(a), bay_cy + 0.55 + 1.55 * 0.82 * math.sin(a)] for a in angs]
    base_ring = [[bay_cx + 2.35 * math.cos(a), bay_cy + 0.55 + 1.85 * math.sin(a)] for a in angs]
    for r_lo, h_lo, r_hi, h_hi in [(base_ring, EAVE + 2.45, mid_ring, EAVE + 3.3), (mid_ring, EAVE + 3.3, top_ring, TOTAL + 0.3)]:
        for i in range(len(angs) - 1):
            B.roof_quad("roof", (r_lo[i], h_lo), (r_lo[i + 1], h_lo), (r_hi[i + 1], h_hi), (r_hi[i], h_hi))
    B.box("trim", bay_cx - 0.5, bay_cx + 0.5, bay_cy + 0.1, bay_cy + 0.95, TOTAL + 0.28, TOTAL + 0.42)
    B.arch(pts[9], pts[10], 0.5, 1.0, 1.15, 3.6, keystone=True)  # south-east window
    # SE side entrance porch + south windows (3 SW)
    S1 = (pts[8], pts[9]); S2 = (pts[4], pts[3])
    B.door(S1[0], S1[1], 0.55, w=1.1, h0=0.8, h1=3.15)
    B.box("trim", 2.6, 5.7, -7.65, -5.6, 0, 0.8)
    for xx in (2.85, 5.45): B.column(xx, -7.4, 0.8, 3.5, 0.09)
    B.hip(2.45, 5.85, -7.8, -5.45, 3.55, 4.35, 1.1, over=0.1)
    B.steps(S1[0], S1[1], 0.55, w=1.7, top=0.8, n=3)
    for t in (0.2, 0.5, 0.8):
        B.arch(S2[0], S2[1], t, 1.0, 1.15, 3.6, keystone=True)
    # north two-story bay + dormer; NE recess single window; NW stucco stair enclosure
    N = (pts[1], pts[0])
    B.arch(N[0], N[1], 0.38, 1.05, 1.15, 3.65, keystone=True)
    B.arch(N[0], N[1], 0.72, 1.0, 1.15, 3.6, keystone=True)
    dormer(N[0], N[1], 0.38)
    NE = (pts[14], pts[15])
    B.rect(NE[0], NE[1], 0.5, 0.9, 1.3, 3.2)
    NW = (pts[2], pts[1])
    B.arch(NW[0], NW[1], 0.5, 1.0, 1.15, 3.6, keystone=True)
    B.door(NW[0], NW[1], 0.85, w=1.0, h0=0.7, h1=2.9, transom=False)  # arts&crafts stair entry (approx)
    # rear (west) kitchen/breakfast wing: arched windows + single centered dormer
    Wd = (pts[3], pts[2])
    B.arch(Wd[0], Wd[1], 0.5, 1.0, 1.15, 3.5, keystone=True)
    dormer(N[0], N[1], 0.85, w=0.95)
    return B

if __name__ == "__main__":
    write_model(REF, "Evans, Christmas Gift, House", GERS, build(),
                [0.45, 0.48, 0.32, 1], [0.24, 0.23, 0.22, 1], [0.15, 0.18, 0.22, 1],
                EAVE, TOTAL,
                "Manual model: Overture brick eave 4.71m, bell-cast mansard to 8.05m, cast-iron cresting 8.38m, bay bell cap ~8.63m (photo ratio). Olive-green restoration walls per Section 7.",
                texture="brick")
