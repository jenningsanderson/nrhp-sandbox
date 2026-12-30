#!/usr/bin/env python3
"""MANUAL bespoke model: Ant Flat Ranger Station (94001021), Fortine.

Read Section 7 from cache .cache-nrhp-text/94001021.txt and viewed all
20 Photos PDF pages (contact sheet; pp.1,3,7,11,17,19 zoomed).
FOOTPRINT MISMATCH (flagged): the nomination is a 4-building complex
(office #2216 2-story gambrel droplap, warehouse #2300 1.5-story
board-and-batten gable, log barn #2400 gambrel, flammable storage
#2517), but the matched Overture footprint (Microsoft ML only,
provisional, 8.4 x 16.1 m, long axis N-S) matches only the WAREHOUSE
(Building #2300, 1934 garage/shop): its east elevation carries the two
sliding board-and-batten garage doors + pedestrian door (text; photo
p.1 looking NW to south+east elevations), ridge N-S. The office/barn
ridge E-W and cannot be this footprint. So this model sculpts the
warehouse on its footprint and flags that the other three contributing
buildings are NOT in this GERS footprint. Heights: no Overture height;
eave 3.5 m / ridge 5.7 m from 1.5-story massing + photo proportions
(labeled inference). Board-and-batten walls (weathered brown-grey,
hue inferred from B/W), metal gable roof, exposed rafter ends,
4x4-lite sliding + 9-lite fixed windows (some missing/boarded),
X-braced sliding garage doors east. No photo textures.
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
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'b5b558b2-3265-40ae-80fd-a2d329a1dc88','version':4,
  'outline':[[-114.8773591,48.7237863],[-114.877469,48.7237877],[-114.8774734,48.7236435],[-114.8773635,48.7236421],[-114.8773591,48.7237863]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "94001021", "b5b558b2-3265-40ae-80fd-a2d329a1dc88"
EAVE, RIDGE = 3.5, 5.7

class B(Builder):
    def gable_end(self, a, b, peak_x, mat="wall"):
        # triangle a-b at eave to ridge point above peak_x (plan), at b's y
        y = b[1]
        self.g.triangle(mat, P(a, EAVE), P(b, EAVE), P([peak_x, y], RIDGE))
    def batten_wall(self, a, b, ref):
        n, L = self.outward(a, b, ref)
        count = int(L / 0.55)
        for i in range(count + 1):
            t = i / max(count, 1)
            self.rect(a, b, t, 0.07, 0.05, EAVE - 0.05, "accent", 0.03, ref)
    def x_door(self, a, b, t, w, h0, h1, ref):
        # sliding board-and-batten garage door with X brace (photo p.1)
        self.rect(a, b, t, w + 0.16, h0 - 0.04, h1 + 0.08, "trim", 0.05, ref)
        self.rect(a, b, t, w, h0, h1, "wall", 0.07, ref)
        n, L = self.outward(a, b, ref)
        for s in (-0.25, 0.25):  # vertical battens
            self.rect(a, b, t + s * w / L, 0.08, h0, h1, "accent", 0.085, ref)
        self.rect(a, b, t, w, (h0 + h1) / 2 - 0.05, (h0 + h1) / 2 + 0.05, "accent", 0.085, ref)
        for sgn in (1, -1):  # X braces as diagonal quads
            o = [(-0.46, h0 + 0.08), (-0.41, h0 + 0.08), (0.46, h1 - 0.08), (0.41, h1 - 0.08)]
            if sgn < 0:
                o = [(u, h0 + h1 - h) for u, h in o]
            self.poly_on_face(a, b, t, w, o, "accent", 0.09, ref)

def build():
    pts, _ = footprint(GERS)
    # pts order from cache: NE, NW, SW, SE approx
    b = B(pts); ref = (0.0, 0.0)
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    # concrete slab plinth
    b.box_at(((x0 + x1) / 2, (y0 + y1) / 2), [x1 - x0 + 0.3, 0.25, y1 - y0 + 0.3], 0.12, "trim")
    # walls on exact footprint edges
    for i in range(len(pts)):
        a, c = pts[i], pts[(i + 1) % len(pts)]
        b.wall(a, c, EAVE, "wall", 0.0, 0.0, ref)
    # gable ends north (pts0-pts1) and south (pts2-pts3), ridge N-S
    cx = (x0 + x1) / 2
    b.gable_end(pts[1], pts[0], cx)
    b.gable_end(pts[3], pts[2], cx)
    # metal roof, overhang, exposed rafter ends
    ov = 0.45
    for sx in (x0 - ov, x1 + ov):
        b.g.quad("roof", P([sx, y0 - 0.35], EAVE - 0.05), P([sx, y1 + 0.35], EAVE - 0.05),
                 P([cx, y1 + 0.35], RIDGE), P([cx, y0 - 0.35], RIDGE), u=6, v=2)
    for sx, sgn in ((x0, -1), (x1, 1)):
        for i in range(14):
            y = y0 + 0.6 + i * (y1 - y0 - 1.2) / 13
            b.box_at((sx + sgn * 0.18, y), [0.4, 0.1, 0.1], EAVE - 0.16, "roof")
    # east elevation (SE->NE): two sliding garage doors + pedestrian door north (p.1)
    east = (pts[3], pts[0])
    b.batten_wall(east[0], east[1], ref)
    b.x_door(east[0], east[1], 0.34, 3.1, 0.1, 3.0, ref)
    b.x_door(east[0], east[1], 0.58, 3.1, 0.1, 3.0, ref)
    b.door(east[0], east[1], 0.90, w=0.95, h0=0.1, h1=2.25, mat="wall", ref=ref)
    # south gable (SW->SE): horizontal sliding/fixed window band (p.1)
    south = (pts[2], pts[3])
    b.batten_wall(south[0], south[1], ref)
    b.window(south[0], south[1], 0.38, 2.6, 1.35, 2.25, mullions=3, ref=ref)
    # west elevation (NW->SW): plain, two small windows (p.19)
    west = (pts[1], pts[2])
    b.batten_wall(west[0], west[1], ref)
    b.window(west[0], west[1], 0.35, 1.2, 1.5, 2.4, mullions=1, ref=ref)
    b.window(west[0], west[1], 0.72, 1.2, 1.5, 2.4, mullions=1, ref=ref)
    # north gable (NE->NW): small fixed window (p.19)
    north = (pts[0], pts[1])
    b.batten_wall(north[0], north[1], ref)
    b.window(north[0], north[1], 0.5, 1.0, 1.5, 2.4, mullions=1, ref=ref)
    return b

def main():
    b = build()
    write_model(REF, "Ant Flat Ranger Station (warehouse #2300)", GERS, b,
                [0.45, 0.38, 0.30, 1], [0.62, 0.62, 0.60, 1], [0.16, 0.18, 0.20, 1],
                EAVE, RIDGE,
                "Manual model from nomination Section 7 + photos; footprint is warehouse #2300 only "
                "(complex mismatch flagged), eave 3.5m/ridge 5.7m inferred from 1.5-story massing+photo proportions, no Overture height.",
                texture="board")

if __name__ == "__main__":
    main()
