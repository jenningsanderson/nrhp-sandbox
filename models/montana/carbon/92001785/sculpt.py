#!/usr/bin/env python3
"""MANUAL bespoke model: John Gibson House (92001785), Fromberg.

Read nomination Section 7 (.cache-nrhp-text/92001785.txt) + viewed Photos
PDF pp.1,3,5,7,9. NOT the generic generator; no photo textures.
Evidence: one-story L-shaped Craftsman, faces south to W. River St.,
concrete foundation, intersecting gable roof: front-facing gable south
on original (c.1909 concrete-block) wing, side-facing gable west on rear
(1920s wood-frame) addition; walls uniformly stucco with exposed
aggregate of small cobbles/bright glass; asphalt shingles, wide eaves,
exposed rafter tails, fascia extended tails, knee braces at gables;
brick chimney concrete cap on primary ridge toward north; windows mostly
1/1 double-hung wood, recessed front wing, concrete lug sills; large
fixed window flanked by 1/1 on west rear wall; enclosed front porch
south near full-width, shed roof wide eaves/rafter tips, central gabled
peak, stucco aggregate incl. peak end, entry under peak paneled door
4 horizontal lights + storm door, 4/1 windows flank entry + one each
east/west porch side walls; shed-roofed rear vestibule north toward
east, 8-light paneled door north, fixed window west. Garage behind
(pp.7,9) excluded - separate, not in footprint.
Photos: porch reads flush with main front width, large gridded windows,
dark trim/sills, gable knee-brace/vertical trim (p.1); long west wall
window rhythm + chimney (p.3); rear vestibule + east windows (p.5).
Footprint: Microsoft ML polygon x-5.52..4.82, y-9.06..8.39, west step at
y~0 (front wing narrower) - matches L plan. Vestibule projection north
of y8.39 is beyond ML edge (flagged, small). Heights by photo front
ratio; Overture ML 3.88m ~ eave+porch, generic total 7.75m rejected.
Local frame: u=x east, v=y north (footprint centroid origin).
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
 {'gersId':'030f5b0c-df11-4f2c-9668-6caf6e9e93f0','version':4,
  'outline':[[-108.9101693,45.3919294],[-108.910174,45.3920857],[-108.9103016,45.3920838],[-108.9102994,45.3920104],[-108.9102806,45.3920106],[-108.9102782,45.3919278],[-108.9101693,45.3919294]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture
import build_nrhp_models as bm

REF, GERS = "92001785", "030f5b0c-df11-4f2c-9668-6caf6e9e93f0"
def T(u, v): return [u, v]
def gl(u, v, h): return [u, h, -v]

pts, _ = footprint(GERS)
B = Builder(pts)
EAVE = 3.35

class F:
    def __init__(self, a, b, ref_uv):
        self.a, self.b = T(*a), T(*b); self.ref = tuple(T(*ref_uv))
        self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def win(self, s, w=0.95, h0=1.15, h1=2.6, mullions=0, transom=False):
        # dark frame/sill (accent, photo) + grey glass (roof mat)
        B.rect(self.a, self.b, s/self.L, w+0.18, h0-0.06, h1+0.06, "accent", 0.055, self.ref)
        B.window(self.a, self.b, s/self.L, w, h0, h1, mat="roof", trim=False,
                 mullions=mullions, transom=transom, ref=self.ref)
        B.rect(self.a, self.b, s/self.L, w+0.3, h0-0.18, h0-0.05, "accent", 0.09, self.ref)
    def door(self, s, w=1.0, h0=0.15, h1=2.4):
        B.door(self.a, self.b, s/self.L, w=w, h0=h0, h1=h1, mat="trim", ref=self.ref)
        B.rect(self.a, self.b, s/self.L, w*0.72, h0+0.45, h1-0.15, "roof", 0.09, self.ref)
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

def quad(mat, p): B.g.quad(mat, *[gl(*q) for q in p], u=3, v=2)
def tri(mat, p): B.g.triangle(mat, *[gl(*q) for q in p])

def rafter_tails(u0, u1, v, side=1):
    u = u0
    while u < u1:
        B.box_at([u, v + side*0.32], [0.13, 0.16, 0.7], EAVE-0.14, mat="accent")
        u += 0.85

def build():
    # --- original front wing: x-3.7..4.8, y-7.2..0.1, front gable S ---
    box(-3.7, 4.8, -7.2, 0.1, EAVE)
    quad("roof", [(-4.3, -7.75, EAVE), (0.55, -7.75, 5.55), (0.55, 0.7, 5.55), (-4.3, 0.7, EAVE)])
    quad("roof", [(5.4, 0.7, EAVE), (0.55, 0.7, 5.55), (0.55, -7.75, 5.55), (5.4, -7.75, EAVE)])
    tri("wall", [(-3.7, -7.2, EAVE), (4.8, -7.2, EAVE), (0.55, -7.2, 5.55)])
    gable = F((-3.7, -7.2), (4.8, -7.2), (0.55, -3.5))
    for s, top in [(2.0, 4.35), (4.25, 5.15), (6.5, 4.35)]:  # gable vertical trim
        gable.rect(s, 0.17, EAVE+0.05, top, "accent", 0.07)
    gable.strip(EAVE-0.16, EAVE, "accent", 0.10)
    east1 = F((4.8, -7.2), (4.8, 0.1), (0.55, -3.5))
    east1.win(2.0); east1.win(5.0)
    west1 = F((-3.7, 0.1), (-3.7, -7.2), (0.55, -3.5))
    west1.win(2.2); west1.win(5.2)
    rafter_tails(-3.9, 5.1, -7.2, side=-1)

    # --- rear addition: x-5.45..4.55, y0.1..8.35, gable W (ridge E-W) ---
    box(-5.45, 4.55, 0.1, 8.35, EAVE)
    quad("roof", [(-6.05, -0.35, EAVE), (5.15, -0.35, EAVE), (5.15, 4.22, 5.0), (-6.05, 4.22, 5.0)])
    quad("roof", [(5.15, 8.9, EAVE), (-6.05, 8.9, EAVE), (-6.05, 4.22, 5.0), (5.15, 4.22, 5.0)])
    tri("wall", [(-5.45, 0.1, EAVE), (-5.45, 8.35, EAVE), (-5.45, 4.22, 5.0)])
    tri("wall", [(4.55, 8.35, EAVE), (4.55, 0.1, EAVE), (4.55, 4.22, 5.0)])
    west2 = F((-5.45, 0.1), (-5.45, 8.35), (-0.45, 4.2))   # s from south
    west2.win(1.6)
    west2.win(3.9, w=0.9)                                   # flanking 1/1
    west2.win(5.5, w=1.85, h0=1.05, h1=2.7, mullions=1)     # large fixed (text)
    west2.win(7.15, w=0.9)                                  # flanking 1/1
    north = F((-5.45, 8.35), (4.55, 8.35), (-0.45, 4.2))
    north.win(1.9); north.win(4.9)
    east2 = F((4.55, 8.35), (4.55, 0.1), (-0.45, 4.2))
    east2.win(2.2); east2.win(5.6)
    rafter_tails(-5.6, 4.8, 8.35, side=1)
    # brick chimney, concrete cap, primary ridge toward north
    B.box_at([0.55, 1.3], [0.65, 1.35, 0.65], 5.75, mat="roof")
    B.box_at([0.55, 1.3], [0.82, 0.15, 0.82], 6.48, mat="trim")

    # --- enclosed front porch, near full-width, shed + central peak ---
    box(-3.7, 4.8, -9.06, -7.2, 2.72)
    quad("roof", [(-4.05, -9.4, 2.78), (5.15, -9.4, 2.78), (5.15, -7.05, 3.22), (-4.05, -7.05, 3.22)])
    tri("wall", [(-1.25, -9.06, 2.72), (2.35, -9.06, 2.72), (0.55, -9.06, 3.88)])
    quad("roof", [(-1.45, -9.45, 2.82), (0.55, -9.45, 3.78), (0.55, -7.05, 3.35), (-1.45, -7.05, 3.05)])
    quad("roof", [(0.55, -9.45, 3.78), (2.55, -9.45, 2.82), (2.55, -7.05, 3.05), (0.55, -7.05, 3.35)])
    porch = F((-3.7, -9.06), (4.8, -9.06), (0.55, -3.5))    # s from west
    porch.door(4.25, w=1.02, h1=2.42)                       # entry under peak
    porch.win(1.55, w=1.7, h0=0.95, h1=2.55, mullions=1, transom=True)  # 4/1
    porch.win(6.95, w=1.7, h0=0.95, h1=2.55, mullions=1, transom=True)
    porch.strip(2.58, 2.74, "accent", 0.12)                 # fascia band
    pw = F((-3.7, -7.2), (-3.7, -9.06), (0.55, -3.5))
    pw.win(0.95, w=0.95, h0=1.05, h1=2.5)
    pe = F((4.8, -9.06), (4.8, -7.2), (0.55, -3.5))
    pe.win(0.95, w=0.95, h0=1.05, h1=2.5)
    B.steps(T(-3.7, -9.06), T(4.8, -9.06), 0.5, w=1.7, top=0.22, nsteps=2,
            ref=(0.55, -3.5))

    # --- rear vestibule N toward east (projects past ML edge, flagged) ---
    box(2.35, 4.45, 8.35, 9.2, 2.55)
    quad("roof", [(2.15, 9.45, 2.62), (4.65, 9.45, 2.62), (4.65, 8.25, 3.0), (2.15, 8.25, 3.0)])
    vest_n = F((2.35, 9.2), (4.45, 9.2), (3.4, 7.0))
    vest_n.door(1.05, w=0.95, h1=2.3)                       # 8-light door N
    vest_w = F((2.35, 9.2), (2.35, 8.35), (3.4, 7.0))
    vest_w.win(0.45, w=0.6, h0=1.25, h1=2.35)               # fixed window W
    return B

def main():
    model = {"slug": REF, "name": "Gibson, John, House", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.81, 0.75, 0.66, 1],   # aggregate stucco (text/photos)
             "roofColor": [0.29, 0.27, 0.25, 1],   # asphalt shingle
             "accentColor": [0.15, 0.12, 0.10, 1], # dark trim/sills (photos)
             "eaveHeightM": EAVE, "totalHeightM": 5.55,
             "heightNote": "Manual model from nomination text+photos; eave 3.35m, front ridge 5.55m rear ridge 5.0m by photo ratio, chimney 6.55m; Overture ML 3.88m, generic total rejected."}
    bm.facade_texture = plain_texture("stucco")
    bm.OUT = ROOT / "public/models/montana"
    result = bm.write_gltf(model, build().g, b"")
    print(REF, result); return result

if __name__ == "__main__":
    main()
