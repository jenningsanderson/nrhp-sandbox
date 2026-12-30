#!/usr/bin/env python3
"""MANUAL bespoke model: Scalplock Mountain Fire Lookout (86000363).

Read nomination text (.cache-nrhp-text/86000363.txt: architectural
description + 1993 addendum Section 7) + viewed Photos PDF pp.1,3,5
(p.1 exterior 1982, pp.3/5 interior cupboard/table). NOT generic
generator; no photo textures. Cache-first, no NPS fetch.
Evidence: two-story square 14x14 ft (4.27m) frame building, rolled
asphalt pyramidal hip roof, 1x10 lapboard siding, rubblestone/concrete
pad foundation; lower level solid with single board-and-batten entry;
upper level by 2x8 plank stairway; double-pane windows + catwalk wrap
four sides of upper level; standard 14x14 house on 10-ft tower with
catwalk; large multi-light awning windows dominate all four elevations,
pairs of large two-light windows, 2in boards painted white frame all
windows and three-panel/one-light exterior door; basement board-and-
batten door. Photo p.1: lower story dark weathered horizontal boards,
narrower than cab; cab window band with white framing, light siding
below/above, catwalk deck + railing, external stair with railing on
right (east) side, wide-eaved low pyramidal roof, modern solar panels
+ antenna on roof (later additions - EXCLUDED, flagged).
Footprint FLAGGED MISMATCH: OSM/Overture polygon 8.8x11.8m (provisional,
low confidence) vs text 4.27m square cab; catwalk ~5.9m square + stair
explains one axis only. Sculpted at true text scale, centred on
footprint centroid; do not stretch to polygon.
Heights: pad 0.3, catwalk floor 3.05 (10-ft tower), cab eave 5.65,
pyramid peak 6.95 (photo ratio).
Plan: x=east, y=north metres, footprint centroid origin.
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
sys.path.insert(0, str((_REPO / 'pipeline')))
from manual_common import Builder, footprint, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'ef39890e-42de-4f5b-8978-e93c625e4e2f','version':1,
  'outline':[[-113.5745641,48.3002647],[-113.5745589,48.3001605],[-113.5744454,48.3001631],[-113.5744506,48.3002672],[-113.5745641,48.3002647]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture
import build_nrhp_models as bm

REF, GERS = "86000363", "ef39890e-42de-4f5b-8978-e93c625e4e2f"
pts, _ = footprint(GERS)
B = Builder(pts)
HALF = 2.135            # 14 ft / 2
FLOOR, EAVE, PEAK = 3.05, 5.65, 6.95

def gl(x, y, h): return [x, h, -y]
def quad(mat, p): B.g.quad(mat, *[gl(*q) for q in p], u=3, v=2)
def tri(mat, p): B.g.triangle(mat, *[gl(*q) for q in p])

class F:
    def __init__(self, a, b, ref=(0, 0)):
        self.a, self.b, self.ref = list(a), list(b), tuple(ref)
        self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def rect(self, s, w, h0, h1, mat="accent", off=0.08):
        B.rect(self.a, self.b, s/self.L, w, h0, h1, mat, off, self.ref)
    def strip(self, h0, h1, mat="trim", off=0.09):
        B.strip(self.a, self.b, h0, h1, mat, off, self.ref)

def box(x0, x1, y0, y1, h1, mat="wall", h0=0.0):
    c = ((x0+x1)/2, (y0+y1)/2)
    cs = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for i in range(4):
        B.wall(list(cs[i]), list(cs[(i+1) % 4]), h1, mat, h0, 0.0, c)

def cab_face(a, b, door=False):
    """Window band: pair of large two-light windows, white framing."""
    f = F(a, b)
    f.strip(FLOOR+0.48, FLOOR+0.62, "trim", 0.10)     # white sill board
    f.strip(EAVE-0.30, EAVE-0.16, "trim", 0.10)       # white head board
    centres = [1.12, 3.15] if not door else [1.05]
    for s in centres:
        f.rect(s, 1.72, FLOOR+0.62, EAVE-0.30, "trim", 0.065)
        f.rect(s, 1.56, FLOOR+0.70, EAVE-0.38, "accent", 0.085)
        f.rect(s, 0.09, FLOOR+0.70, EAVE-0.38, "trim", 0.10)   # two-light mullion
        f.rect(s, 1.56, (FLOOR+EAVE)/2+0.28, (FLOOR+EAVE)/2+0.36, "trim", 0.10)
    if door:  # three-panel / one-light exterior door (addendum), east face
        f.rect(3.3, 0.98, FLOOR+0.04, EAVE-0.42, "trim", 0.065)
        f.rect(3.3, 0.84, FLOOR+0.10, EAVE-0.50, "roof", 0.085)
        f.rect(3.3, 0.56, EAVE-1.15, EAVE-0.62, "accent", 0.10)  # one light
        for h in (FLOOR+0.55, FLOOR+1.05):
            f.rect(3.3, 0.6, h, h+0.38, "trim", 0.095)           # panels

def build():
    # rubblestone/concrete pad + solid lower story (dark boards, photo)
    box(-2.05, 2.05, -2.05, 2.05, 0.32, mat="roof")
    box(-1.88, 1.88, -1.88, 1.88, FLOOR, mat="roof", h0=0.25)
    for h in (0.85, 1.45, 2.05, 2.65):                # board courses
        for a, b in [((-1.88, -1.88), (1.88, -1.88)), ((1.88, -1.88), (1.88, 1.88)),
                     ((1.88, 1.88), (-1.88, 1.88)), ((-1.88, 1.88), (-1.88, -1.88))]:
            F(a, b).strip(h, h+0.07, "accent", 0.06)
    # board-and-batten basement entry, south face
    sf = F((-1.88, -1.88), (1.88, -1.88))
    sf.rect(1.35, 0.92, 0.32, 2.25, "trim", 0.06)
    sf.rect(1.35, 0.8, 0.36, 2.18, "accent", 0.08)
    for dx in (-0.24, 0.0, 0.24):
        sf.rect(1.35+dx, 0.09, 0.36, 2.18, "roof", 0.10)

    # catwalk deck wrapping four sides + railing (text + photo)
    D = HALF + 0.82
    B.box_at([0, 0], [2*D, 0.16, 2*D], FLOOR-0.02, mat="roof")
    for sx in (-1, 1):
        for sy in (-1, 1):                            # diagonal braces
            B.box_at([sx*(HALF+0.3), sy*(HALF+0.3)], [0.13, 0.65, 0.13],
                     FLOOR-0.38, mat="accent")
    rail_h = [FLOOR+0.52, FLOOR+1.02]
    for a, b in [((-D, -D), (D, -D)), ((D, -D), (D, D)),
                 ((D, D), (-D, D)), ((-D, D), (-D, -D))]:
        f = F(a, b)
        for h in rail_h:
            f.strip(h, h+0.07, "accent", 0.02)
        s = 0.25
        while s < f.L:
            f.rect(s, 0.09, FLOOR+0.05, FLOOR+1.09, "accent", 0.02)
            s += 0.92

    # cab: light lapboard, window band all elevations, door east
    box(-HALF, HALF, -HALF, HALF, EAVE, mat="wall", h0=FLOOR)
    cab_face((-HALF, -HALF), (HALF, -HALF))           # south
    cab_face((HALF, -HALF), (HALF, HALF), door=True)  # east (stair side)
    cab_face((HALF, HALF), (-HALF, HALF))             # north
    cab_face((-HALF, HALF), (-HALF, -HALF))           # west

    # pyramidal hip roof, rolled asphalt, wide eaves (photo)
    R = HALF + 0.55
    for a, b in [((-R, -R), (R, -R)), ((R, -R), (R, R)),
                 ((R, R), (-R, R)), ((-R, R), (-R, -R))]:
        tri("roof", [(a[0], a[1], EAVE), (b[0], b[1], EAVE), (0, 0, PEAK)])
    B.box_at([0, 0], [0.34, 0.22, 0.34], PEAK+0.05, mat="accent")  # cap/vent

    # external plank stair, east side descending south (photo p.1 right)
    # treads from catwalk (x~D, y=1.2, h=FLOOR) down to ground y=-4.6
    n = 11
    for i in range(n):
        t = i/(n-1)
        y = 1.15 - t*5.3
        h = FLOOR*(1-t) + 0.12
        B.box_at([D+0.28, y], [0.92, 0.09, 0.34], h, mat="roof")
    for sx in (D-0.12, D+0.68):                       # stringers + handrail posts
        for i in range(0, n, 2):
            t = i/(n-1); y = 1.15 - t*5.3; h = FLOOR*(1-t) + 0.12
            B.box_at([sx, y], [0.09, 0.95, 0.09], h+0.48, mat="accent")
    # sloped handrail as stepped segments
    for i in range(n-1):
        t = (i+0.5)/(n-1); y = 1.15 - t*5.3; h = FLOOR*(1-t) + 1.08
        B.box_at([D+0.68, y], [0.08, 0.08, 0.62], h, mat="accent")
        B.box_at([D-0.12, y], [0.08, 0.08, 0.62], h, mat="accent")
    for sx in (D-0.14, D+0.70):                       # sloped stringers
        quad("roof", [(sx, 1.35, FLOOR-0.05), (sx, -4.35, 0.02),
                      (sx, -4.35, 0.34), (sx, 1.35, FLOOR+0.27)])
    # support posts at stair foot / mid (photo: tall posts)
    for y, h in [(-4.15, 0.55), (-2.6, 1.35), (-1.0, 2.2)]:
        B.box_at([D+0.62, y], [0.14, h, 0.14], h/2, mat="accent")
    return B

def main():
    model = {"slug": REF, "name": "Scalplock Mountain Fire Lookout",
             "nrhpRef": REF, "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.88, 0.86, 0.80, 1],    # light lapboard cab
             "roofColor": [0.42, 0.37, 0.31, 1],    # rolled asphalt / dark boards
             "accentColor": [0.18, 0.22, 0.26, 1],  # glass / dark trim
             "eaveHeightM": EAVE, "totalHeightM": PEAK,
             "heightNote": "Manual model from nomination text+photo; 14x14ft cab on 10ft tower, catwalk 3.05m, eave 5.65m, peak 6.95m. OSM footprint 8.8x11.8m mismatches text scale (flagged, provisional match); solar panels/antenna excluded as later additions."}
    bm.facade_texture = plain_texture("clapboard")
    bm.OUT = ROOT / "public/models/montana"
    result = bm.write_gltf(model, build().g, b"")
    print(REF, result); return result

if __name__ == "__main__":
    main()
