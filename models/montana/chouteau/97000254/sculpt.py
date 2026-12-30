#!/usr/bin/env python3
"""MANUAL bespoke model: Geraldine Milwaukee Depot (97000254).

Read nomination Section 7 (.cache-nrhp-text/97000254.txt) + viewed Photos
PDF pp.1,3,5,7,9. NOT the generic generator; no photo textures.
Evidence: 1914, single level ~24x96ft, wood frame, gable roof, California
bungalow/Craftsman, exposed mission rafters, signboards in each gable end,
long axis parallel to track (NW-SE here), largely symmetrical; lapped
horizontal siding, wide below belt rail / narrow above, vertical
board-and-batten gable ends, exposed rafter tips, two brick chimneys +
two metal ventilators on ridge; N+S rectangular bays projecting beneath
small cross-gables in eastern half, heavily windowed, windows largely
3/1 double-hung, entry doors 4-panel wood, sliding freight door under
metal runner near west end of both N+S walls, north bank of three 3/1,
south bank of four; repainted 1995 historic Milwaukee orange/maroon trim.
Photos: east end GERALDINE sign + triple tall windows (p.1), west end
triple small high windows (p.3/p.9), north track side bank/door/bay/
bank/freight door (p.5), south freight door/bank/bay with door+2 small
square windows (rest-room alteration in text)/bank of four (p.7).
Footprint: OSM polygon, long axis NW-SE, ~29.3m long, 9.6m across bay
projections - matches 96ft length and 24ft main width + bays. No
mismatch beyond eaves/bays. Heights by photo end-width ratio; Overture
height is null (manifest area-default 9.8m rejected).
Local frame: u along axis (SE+, east end +14.6), v NE+ (north side +).
Sign lettering not modeled (blank sign panels).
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
 {'gersId':'5b3eda89-ebb6-4920-bc37-9deab419f251','version':2,
  'outline':[[-110.2656173,47.6037966],[-110.2655662,47.6037497],[-110.2654628,47.6038008],[-110.2655098,47.603844],[-110.2654934,47.6038521],[-110.2655505,47.6039046],[-110.265569,47.6038954],[-110.2657115,47.6040265],[-110.2658213,47.6039722],[-110.2656829,47.6038449],[-110.265691,47.6038408],[-110.265634,47.6037883],[-110.2656173,47.6037966]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture
import build_nrhp_models as bm

REF, GERS = "97000254", "5b3eda89-ebb6-4920-bc37-9deab419f251"
U = (math.cos(math.radians(-54)), math.sin(math.radians(-54)))  # SE, to east end
V = (math.cos(math.radians(36)), math.sin(math.radians(36)))    # NE, north side
def T(u, v): return [U[0]*u + V[0]*v, U[1]*u + V[1]*v]
def gl(u, v, h):
    p = T(u, v); return [p[0], h, -p[1]]

pts, _ = footprint(GERS)
B = Builder(pts)
EAVE, RIDGE = 3.55, 5.65

class F:
    def __init__(self, a, b, ref_uv):
        self.a, self.b = T(*a), T(*b); self.ref = tuple(T(*ref_uv))
        self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def win(self, s, w=0.95, h0=1.35, h1=2.85):
        # maroon frame (accent) + dark glass (roof mat), 3/1 transom bar
        B.rect(self.a, self.b, s/self.L, w+0.16, h0-0.05, h1+0.05, "accent", 0.055, self.ref)
        B.window(self.a, self.b, s/self.L, w, h0, h1, mat="roof", trim=False,
                 mullions=0, transom=True, ref=self.ref)
    def door(self, s, w=1.0, h1=2.55):
        B.door(self.a, self.b, s/self.L, w=w, h0=0.35, h1=h1, mat="accent", ref=self.ref)
    def rect(self, s, w, h0, h1, mat="accent", off=0.08):
        B.rect(self.a, self.b, s/self.L, w, h0, h1, mat, off, self.ref)
    def strip(self, h0, h1, mat="accent", off=0.09):
        B.strip(self.a, self.b, h0, h1, mat, off, self.ref)

def box(u0, u1, v0, v1, h1, mat="wall", h0=0.0):
    c = ((u0+u1)/2, (v0+v1)/2)
    corners = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
    for i in range(4):
        a, b = corners[i], corners[(i+1) % 4]
        B.wall(T(*a), T(*b), h1, mat, h0, 0.0, tuple(T(*c)))

def quad(mat, p): B.g.quad(mat, *[gl(*q) for q in p], u=4, v=2)
def tri(mat, p): B.g.triangle(mat, *[gl(*q) for q in p])

def build():
    # --- main block 96x24ft ---
    box(-14.6, 14.6, -3.65, 3.65, 0.42, mat="trim")       # concrete foundation
    box(-14.6, 14.6, -3.65, 3.65, EAVE, h0=0.42)
    # gable roof, wide eaves
    quad("roof", [(-15.25, -4.45, EAVE), (15.25, -4.45, EAVE), (15.25, 0, RIDGE), (-15.25, 0, RIDGE)])
    quad("roof", [(15.25, 4.45, EAVE), (-15.25, 4.45, EAVE), (-15.25, 0, RIDGE), (15.25, 0, RIDGE)])
    for u in (-14.6, 14.6):                               # board-and-batten gables
        tri("wall", [(u, -3.65, EAVE), (u, 3.65, EAVE), (u, 0, RIDGE)])
        end = F((u, -3.65), (u, 3.65), (0, 0))
        for i, dv in enumerate((-2.7, -1.8, -0.9, 0.0, 0.9, 1.8, 2.7)):
            top = RIDGE - 0.25 - abs(dv) * (RIDGE-EAVE)/3.65
            end.rect(3.65+dv, 0.13, EAVE+0.05, top, "accent", 0.06)
        end.strip(EAVE-0.18, EAVE, "accent", 0.10)        # gable belt board
    # belt rail + wide-siding shadow band, all sides
    for a, b in [((-14.6, 3.65), (14.6, 3.65)), ((14.6, -3.65), (-14.6, -3.65)),
                 ((-14.6, -3.65), (-14.6, 3.65)), ((14.6, 3.65), (14.6, -3.65))]:
        f = F(a, b, (0, 0)); f.strip(1.08, 1.24, "accent", 0.09)
    # exposed rafter tips under both eaves
    yaw = math.atan2(-U[1], U[0])
    for side in (-1, 1):
        u = -14.2
        while u < 14.4:
            B.box_at(T(u, side*4.18), [0.10, 0.12, 0.55], EAVE-0.20, mat="accent", yaw=yaw)
            u += 1.18

    # --- projecting cross-gable bays, eastern half, N+S ---
    for side in (1, -1):
        v0, v1 = (3.65, 4.85) if side > 0 else (-4.85, -3.65)
        box(3.5, 9.0, v0, v1, EAVE, h0=0.42)
        box(3.5, 9.0, v0, v1, 0.42, mat="trim")
        vm = side * 4.85; vi = side * 2.6                 # cross-gable ridge along v
        quad("roof", [(3.15, vm+side*0.55, EAVE), (6.25, vm+side*0.55, EAVE+1.35),
                      (6.25, vi, EAVE+1.35), (3.15, vi, EAVE)])
        quad("roof", [(9.35, vm+side*0.55, EAVE), (9.35, vi, EAVE),
                      (6.25, vi, EAVE+1.35), (6.25, vm+side*0.55, EAVE+1.35)])
        tri("wall", [(3.5, vm, EAVE), (9.0, vm, EAVE), (6.25, vm, EAVE+1.35)])
        front = F((3.5, vm), (9.0, vm), (6.25, 0))
        front.strip(1.08, 1.24, "accent", 0.09)
        if side > 0:                                      # north bay: triple (p.5)
            for s in (1.35, 2.75, 4.15):
                front.win(s)
        else:                                             # south bay: door+2 small (p.7)
            front.door(1.25)
            front.win(3.15, w=0.62, h0=1.75, h1=2.4)
            front.win(4.35, w=0.62, h0=1.75, h1=2.4)
        for u in (3.5, 9.0):                              # bay side windows
            sf = F((u, v0), (u, v1), (6.25, 0))
            sf.win(0.6, w=0.7, h0=1.45, h1=2.7)

    # --- north (track) facade v=+3.65, s from west end ---
    north = F((-14.6, 3.65), (14.6, 3.65), (0, 0))
    north.rect(3.1, 2.5, 0.35, 2.95, "accent", 0.07)      # sliding freight door W
    north.rect(3.1, 3.4, 3.02, 3.16, "accent", 0.14)      # metal runner
    north.win(7.6); north.win(12.1); north.win(13.35); north.win(14.6)  # bank of 3
    north.door(16.4)                                      # entry door by bay
    north.win(25.9); north.win(27.15); north.win(28.4)    # east bank of 3
    # --- south facade v=-3.65, s from east end ---
    south = F((14.6, -3.65), (-14.6, -3.65), (0, 0))
    for s in (1.3, 2.45, 3.6, 4.75):
        south.win(s)                                      # bank of four (text/p.7)
    south.win(15.0); south.win(16.25); south.win(17.5)    # centre bank
    south.win(21.6)
    south.rect(26.1, 2.5, 0.35, 2.95, "accent", 0.07)     # sliding freight door W
    south.rect(26.1, 3.4, 3.02, 3.16, "accent", 0.14)
    for f in (north, south):                              # freight-door panel rails
        pass
    # --- ends: sign panels + windows ---
    east = F((14.6, -3.65), (14.6, 3.65), (0, 0))         # s from south corner
    east.rect(3.65, 3.7, 2.92, 3.46, "accent", 0.10)        # GERALDINE signboard
    east.rect(3.65, 3.4, 3.0, 3.38, "trim", 0.13)
    for s in (2.25, 3.65, 5.05):
        east.win(s, w=1.18, h0=1.22, h1=2.88)                               # triple tall (p.1)
    west = F((-14.6, 3.65), (-14.6, -3.65), (0, 0))
    west.rect(3.65, 3.3, 2.98, 3.42, "accent", 0.10)        # signboard (text: each end)
    west.rect(3.65, 3.05, 3.06, 3.34, "trim", 0.13)
    for s in (2.45, 3.65, 4.85):
        west.win(s, w=0.95, h0=1.95, h1=2.72)             # triple small high (p.3)
    # --- ridge: two brick chimneys + two metal ventilators ---
    for u in (-3.5, 2.5):
        B.box_at(T(u, 0), [0.72, 1.5, 0.72], RIDGE+0.45, mat="roof", yaw=yaw)
        B.box_at(T(u, 0), [0.9, 0.14, 0.9], RIDGE+1.22, mat="accent", yaw=yaw)
    for u in (-9.0, 8.5):
        p = T(u, 0)
        B.g.cylinder("accent", [p[0], RIDGE-0.1, -p[1]], 0.27, 0.85, segments=12)
        B.g.cone("accent", [p[0], RIDGE+0.75, -p[1]], 0.42, 0.35, segments=12)
    return B

def main():
    model = {"slug": REF, "name": "Geraldine Milwaukee Depot", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.86, 0.51, 0.23, 1],   # Milwaukee orange (text 1995)
             "roofColor": [0.31, 0.27, 0.24, 1],   # shingle roof
             "accentColor": [0.30, 0.11, 0.11, 1], # maroon trim (text)
             "eaveHeightM": EAVE, "totalHeightM": RIDGE,
             "heightNote": "Manual model from nomination text+photos; 24x96ft text dims, eave 3.55m ridge 5.65m by photo end ratio, chimneys 6.9m; Overture height null, area-default rejected."}
    bm.facade_texture = plain_texture("clapboard")
    bm.OUT = ROOT / "public/models/montana"
    result = bm.write_gltf(model, build().g, b"")
    print(REF, result); return result

if __name__ == "__main__":
    main()
