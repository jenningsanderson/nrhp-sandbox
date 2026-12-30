#!/usr/bin/env python3
"""MANUAL bespoke: Busch House (87001805), 224 N. Church, Bozeman, c.1895.
Read inventory physical description + Photo p.1 (caption p.2, looking E).
Evidence: detached 1.5-story Queen Anne, irregular plan, frame finished in
brick veneer on cut stone foundation; three-bay asymmetrical facade (west):
shed-roofed front porch (north/left in photo) next to large half-hexagonal
bay (south/right) with cottage window + stained-glass transom, offset front
entrance, 2-over-2 double-hung windows, small fixed stained-glass window
between porch and bay; gable-hipped combination roof, asphalt shingles,
dormers, interior rear brick chimney; main roof axis perpendicular to street
(ridge E-W). Photo: steep hipped main roof, bay under its own pyramidal hip,
porch columns/railing/steps, chimney behind ridge.
Footprint (OSM) 15.3 E-W x 11.1 N-S with SW chamfer = bay angled face. West
11m modeled as tall main block; east third as lower rear wing (unseen,
inferred - flagged). Heights: eave 3.55, main ridge 7.9, chimney 8.6 by
photo proportion (Overture ML height 5.28 is a roof-mean, manifest total
9.17 superseded - flagged).
Plan: x east, y north; facade west x=-7.65, porch north, bay south.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'0d028abf-1dc0-48f5-bfea-c018d8b26a82','version':2,
  'outline':[[-111.0298646,45.6822938],[-111.0298616,45.6823911],[-111.0300561,45.682394],[-111.0300586,45.6823124],[-111.0300394,45.6822964],[-111.0298646,45.6822938]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001805", "0d028abf-1dc0-48f5-bfea-c018d8b26a82"
EAVE, RIDGE, TOTAL = 3.55, 7.9, 8.6
MX0, MX1, MY0, MY1 = -7.65, 2.2, -5.45, 5.45   # main block
RX1, RY0, RY1 = 7.55, -4.65, 4.95              # rear wing

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # main block walls (west wall split: porch bay north, stained glass, bay south)
    segs = {
        "west_n": ([MX0, 5.45], [MX0, -0.2]),
        "south": ([MX0, MY0], [MX1, MY0]),
        "north": ([MX1, MY1], [MX0, MY1]),
        "east_main": ([MX1, RY1], [MX1, MY1]),
        "east_main_s": ([MX1, MY0], [MX1, RY0]),
    }
    for seg in segs.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.06)  # cut stone foundation
    # half-hexagonal bay, south end of facade (front + two angled faces)
    bay_front = ([-7.72, -1.1], [-7.72, -3.5])
    bay_n = ([-6.55, -0.2], [-7.72, -1.1])
    bay_s = ([-7.72, -3.5], [-6.21, -5.29])   # footprint SW chamfer
    for seg in (bay_front, bay_n, bay_s):
        B.wall(seg[0], seg[1], 3.35, "wall")
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.06)
    # bay pyramidal hip roof
    apex = [-6.9, -2.3]
    ring = [[-6.55, -0.2], [-7.95, -1.0], [-7.95, -3.6], [-6.21, -5.5], [-6.2, -2.3]]
    for i in range(len(ring)):
        a, c = ring[i], ring[(i + 1) % len(ring)]
        g.triangle("roof", P(a, 3.35), P(c, 3.35), P(apex, 5.05))
    # cottage window + stained transom on bay front; narrow window on angled face
    B.rect(bay_front[0], bay_front[1], 0.5, 1.25, 1.05, 2.55, mullions=1)
    B.rect(bay_front[0], bay_front[1], 0.5, 1.25, 2.62, 3.0, mullions=2)
    B.rect(bay_s[0], bay_s[1], 0.45, 0.8, 1.15, 2.6, mullions=0)
    # main steep hip roof (gable-hipped combination), ridge E-W
    B.hip(MX0 + 0.75, MX1, MY0 + 0.55, MY1, EAVE, RIDGE, inset=3.2, over=0.3)  # set back so bay/porch roofs read separately (photo)
    # dormers: west (over porch), south, north - gabled, on roof slopes
    def dormer(cx, cy, facing):
        # facing: unit outward plan vector; front face 1.5 wide, 3.7..5.5
        fx, fy = facing; px, py = -fy, fx
        a = [cx + px * 0.75, cy + py * 0.75]; c = [cx - px * 0.75, cy - py * 0.75]
        B.wall(a, c, 5.5, "wall", 3.65, 0)
        B.rect(a, c, 0.5, 0.85, 4.05, 5.25, mullions=0)
        peak = [cx - fx * 1.5, cy - fy * 1.5]
        g.triangle("wall", P(a, 5.5), P(c, 5.5), P([cx, cy], 6.15))
        g.quad("roof", P(a, 5.5), P([cx, cy], 6.15), P([peak[0] + px * 0.0, peak[1]], 6.3),
               P([a[0] - fx * 1.5, a[1] - fy * 1.5], 5.65), u=1, v=1)
        g.quad("roof", P([cx, cy], 6.15), P(c, 5.5),
               P([c[0] - fx * 1.5, c[1] - fy * 1.5], 5.65), P(peak, 6.3), u=1, v=1)
    dormer(-7.15, 2.6, (-1, 0))
    dormer(-2.6, -4.95, (0, -1))
    dormer(-2.6, 4.95, (0, 1))
    # rear wing (east third of footprint, lower, inferred)
    rsegs = {"r_south": ([MX1, RY0], [RX1, RY0]), "r_north": ([RX1, RY1], [MX1, RY1]),
             "r_east": ([RX1, RY0], [RX1, RY1])}
    for seg in rsegs.values():
        B.wall(seg[0], seg[1], 3.2, "wall")
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.06)
    B.gable(MX1 - 0.2, RX1, RY0, RY1, 3.2, 6.1, axis="x", over=0.3)
    # shed-roofed front porch, north half of facade
    B.box("trim", -8.05, -6.55, 0.35, 5.3, 0.55, 0.72)          # porch floor
    B.roof_quad("roof", ([-8.25, 0.25], 3.05), ([-8.25, 5.45], 3.05),
                ([-6.5, 5.45], 3.55), ([-6.5, 0.25], 3.55))     # shed roof
    for y in (0.65, 2.85, 5.0):
        B.column(-7.95, y, 0.72, 3.05, r=0.09)
    B.box("trim", -8.05, -7.92, 0.65, 2.0, 0.72, 1.35)          # railing panels
    B.box("trim", -8.05, -7.92, 3.7, 5.0, 0.72, 1.35)
    for i in range(3):                                            # steps west, center
        B.box("trim", -8.75 + i * 0.28, -8.45 + i * 0.28, 2.15, 3.55, 0, 0.24 + i * 0.2)
    # facade openings: door offset, window north, small stained glass south of porch
    wn = segs["west_n"]
    def tw(y): return (5.45 - y) / 5.65
    B.door(wn[0], wn[1], tw(2.85), w=1.05, h0=0.72, h1=2.85, transom=False)
    B.rect(wn[0], wn[1], tw(4.45), 0.95, 1.25, 2.85, mullions=0)
    B.rect(wn[0], wn[1], tw(0.55), 0.62, 1.7, 2.35, mullions=0)  # stained glass
    # side / rear windows (2-over-2)
    s = segs["south"]
    for x in (-4.2, -0.6):
        B.rect(s[0], s[1], (x - MX0) / (MX1 - MX0), 0.95, 1.25, 2.85, mullions=0)
    n = segs["north"]
    for x in (-4.2, -0.6):
        B.rect(n[0], n[1], (MX1 - x) / (MX1 - MX0), 0.95, 1.25, 2.85, mullions=0)
    rs, rn, re_ = rsegs["r_south"], rsegs["r_north"], rsegs["r_east"]
    B.rect(rs[0], rs[1], 0.5, 0.95, 1.2, 2.7, mullions=0)
    B.rect(rn[0], rn[1], 0.5, 0.95, 1.2, 2.7, mullions=0)
    B.rect(re_[0], re_[1], 0.32, 0.9, 1.2, 2.7, mullions=0)
    B.rect(re_[0], re_[1], 0.68, 0.9, 1.2, 2.7, mullions=0)
    # interior rear brick chimney
    B.chimney(1.1, 0.7, 6.4, TOTAL, w=0.75, mat="wall")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Busch House", GERS, B,
        [0.52, 0.30, 0.24, 1], [0.28, 0.25, 0.24, 1], [0.17, 0.20, 0.24, 1],
        EAVE, TOTAL,
        "Manual bespoke from inventory description + Photo p.1 viewed. 1.5-story brick-veneer Queen Anne, west facade: shed-roof porch north, half-hexagonal bay south with cottage window/stained transom and pyramidal hip, small stained-glass window, steep gable-hipped main roof ridge E-W (eave 3.55, ridge 7.9, rear chimney 8.6 by photo proportion; Overture ML height 5.28/manifest total 9.17 superseded), dormers W/S/N, cut-stone foundation. East third of footprint modeled as lower rear wing (unseen, inferred, flagged). No generator, no photo textures.",
        texture="brick")
