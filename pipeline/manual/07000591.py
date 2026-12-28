#!/usr/bin/env python3
"""MANUAL bespoke model: Francis and Hannah Pope House (07000591), Helena.

TEXT-ONLY MODEL - NO PHOTO: cached Photos PDF is the NPS placeholder
('not yet digitized', 1 page, verified), so sculpted from nomination
Section 7 (.cache-nrhp-text/07000591.txt) + OSM footprint only, and
labeled as such. NOT generic generator; no photo textures.
Cache-first, no NPS fetch.
Evidence (Section 7, brief): Late Victorian Queen Anne/Eastlake,
327 N. Rodney, NE corner lot Seventh Ave/N. Rodney; multi-gabled
steeply pitched roof, multiple dormers of varied sizes/shapes,
rubblestone foundation, granite window sills, painted brick walls,
cedar shake roof, slight overhanging eaves, belt course separates
first/second stories, cornice a simple wide band, Eastlake details
(unspecified); core pre-1872, remodelled 1887, architect T.W. Welter.
Footprint (OSM w756769241): rotated ~-25.9deg; local frame u=WNW->ESE
(long axis), v=SW->NE. Main block u-9.6..8.2, v-4.5..5.7; angled bay
projecting SW u-3.7..4.5 to v-7.0; SE wing u8.2..10.0, v-5.3..0.5;
small NE projection near u4.3, v6.3. Massing follows footprint;
fenestration, entry position, dormer shapes, chimneys and paint
colour are INFERRED Queen Anne rhythm (no photo) - flagged in review.
Heights: foundation 0.8, belt 3.5, eave 5.9 (2 stories; Overture ML
height 5.23m is below a 2-story eave, treated as ML median, flagged),
main ridge 9.0 steep pitch, cross-gable ridges 8.6.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from manual_common import Builder, footprint, ROOT
from manual_lib import plain_texture
import build_nrhp_models as bm

REF, GERS = "07000591", "7d5dab0b-326a-4594-986f-fa0395f36867"
pts, _ = footprint(GERS)
B = Builder(pts)
ANG = math.radians(-25.9)
EU = (math.cos(ANG), math.sin(ANG))
EV = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u*EU[0] + v*EV[0], u*EU[1] + v*EV[1]]
def gl(u, v, h):
    p = T(u, v); return [p[0], h, -p[1]]
def quad(mat, p): B.g.quad(mat, *[gl(*q) for q in p], u=3, v=2)
def tri(mat, p): B.g.triangle(mat, *[gl(*q) for q in p])
EAVE, RIDGE, BELT = 5.9, 9.0, 3.5

class F:
    def __init__(self, a, b, ref):
        self.a, self.b = T(*a), T(*b)
        self.ref = tuple(T(*ref))
        self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def rect(self, s, w, h0, h1, mat="accent", off=0.08):
        B.rect(self.a, self.b, s/self.L, w, h0, h1, mat, off, self.ref)
    def win(self, s, w=0.95, h0=1.25, h1=2.95):
        # tall Queen Anne sash, granite sill (text), Eastlake lintel band
        self.rect(s, w+0.2, h0-0.06, h1+0.16, "trim", 0.055)
        self.rect(s, w, h0, h1, "accent", 0.08)
        self.rect(s, w, h1-0.5, h1-0.42, "trim", 0.10)
        self.rect(s, w+0.34, h0-0.2, h0-0.06, "trim", 0.10)   # granite sill
    def strip(self, h0, h1, mat="trim", off=0.10):
        B.strip(self.a, self.b, h0, h1, mat, off, self.ref)

def box(u0, u1, v0, v1, h1, mat="wall", h0=0.0):
    c = T((u0+u1)/2, (v0+v1)/2)
    cs = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
    for i in range(4):
        B.wall(T(*cs[i]), T(*cs[(i+1) % 4]), h1, mat, h0, 0.0, tuple(c))

def bands(u0, u1, v0, v1):
    """Rubblestone foundation, belt course, wide cornice band (text)."""
    box(u0-0.07, u1+0.07, v0-0.07, v1+0.07, 0.8, mat="roof")
    for a, b in [((u0, v0), (u1, v0)), ((u1, v0), (u1, v1)),
                 ((u1, v1), (u0, v1)), ((u0, v1), (u0, v0))]:
        f = F(a, b, ((u0+u1)/2, (v0+v1)/2))
        f.strip(BELT-0.14, BELT+0.14, "trim", 0.11)          # belt course
        f.strip(EAVE-0.42, EAVE-0.05, "trim", 0.13)          # wide cornice

def gable_roof_u(u0, u1, v0, v1, eave, ridge, over=0.35):
    """Ridge along u at v mid; gable triangles at u ends."""
    vm = (v0+v1)/2
    quad("roof", [(u0-over, v0-over, eave), (u1+over, v0-over, eave),
                  (u1+over, vm, ridge), (u0-over, vm, ridge)])
    quad("roof", [(u1+over, v1+over, eave), (u0-over, v1+over, eave),
                  (u0-over, vm, ridge), (u1+over, vm, ridge)])
    tri("wall", [(u0, v0, eave), (u0, v1, eave), (u0, vm, ridge)])
    tri("wall", [(u1, v1, eave), (u1, v0, eave), (u1, vm, ridge)])

def gable_roof_v(u0, u1, v0, v1, eave, ridge, over=0.35):
    """Ridge along v at u mid; gable triangles at v ends."""
    um = (u0+u1)/2
    quad("roof", [(u1+over, v0-over, eave), (u1+over, v1+over, eave),
                  (um, v1+over, ridge), (um, v0-over, ridge)])
    quad("roof", [(u0-over, v1+over, eave), (u0-over, v0-over, eave),
                  (um, v0-over, ridge), (um, v1+over, ridge)])
    tri("wall", [(u0, v1, eave), (u1, v1, eave), (um, v1, ridge)])
    tri("wall", [(u1, v0, eave), (u0, v0, eave), (um, v0, ridge)])

def dormer_gabled(u, vface, side):
    """Small gabled dormer on a u-ridge slope; side=+1 NE, -1 SW."""
    box(u-0.85, u+0.85, vface-1.7*side, vface, 7.15)
    quad("roof", [(u-1.05, vface+0.25*side, 7.15), (u, vface+0.25*side, 7.95),
                  (u, vface-1.9*side, 7.95), (u-1.05, vface-1.9*side, 7.15)])
    quad("roof", [(u, vface+0.25*side, 7.95), (u+1.05, vface+0.25*side, 7.15),
                  (u+1.05, vface-1.9*side, 7.15), (u, vface-1.9*side, 7.95)])
    tri("wall", [(u-0.85, vface, 7.15), (u+0.85, vface, 7.15), (u, vface, 7.9)])
    f = F((u-0.85, vface), (u+0.85, vface), (u, vface-2*side)) if side > 0 else \
        F((u+0.85, vface), (u-0.85, vface), (u, vface-2*side))
    f.win(0.85, w=0.75, h0=6.05, h1=7.0)

def build():
    # main block + SE wing + NE projection (footprint massing)
    box(-9.6, 8.2, -4.5, 5.7, EAVE)
    bands(-9.6, 8.2, -4.5, 5.7)
    box(5.6, 9.95, -5.25, 2.55, EAVE)          # SE/east wing volume
    bands(5.6, 9.95, -5.25, 2.55)
    box(2.2, 6.2, 5.7, 6.35, EAVE)             # NE projection (footprint)
    # angled SW bay, two stories (footprint v to -7.0)
    bay = [(-3.7, -4.5), (-2.6, -6.55), (0.3, -7.0), (3.2, -6.35), (4.5, -4.5)]
    c = T(0.4, -2.0)
    for i in range(len(bay)-1):
        B.wall(T(*bay[i]), T(*bay[i+1]), EAVE, "wall", 0.0, 0.0, tuple(c))
        f = F(bay[i], bay[i+1], (0.4, -2.0))
        f.strip(BELT-0.14, BELT+0.14, "trim", 0.11)
        f.strip(EAVE-0.42, EAVE-0.05, "trim", 0.13)
        f.win(f.L/2, w=0.9)
        f.win(f.L/2, w=0.9, h0=4.15, h1=5.45)
    box(-3.2, 3.9, -6.2, -4.4, 0.8, mat="roof")  # bay foundation approx
    # bay cap: shallow hip fan to centre point
    for i in range(len(bay)-1):
        a, b = bay[i], bay[i+1]
        tri("roof", [(a[0], a[1]-0.25, EAVE), (b[0], b[1]-0.25, EAVE),
                     (0.4, -4.6, EAVE+1.15)])

    # multi-gabled steep cedar-shake roof (text)
    gable_roof_u(-9.6, 8.2, -4.5, 5.7, EAVE, RIDGE)
    gable_roof_v(5.6, 9.95, -5.25, 2.55, EAVE, 8.65)      # east cross gable
    gable_roof_v(2.2, 6.2, 3.4, 6.35, EAVE, 8.45)         # NE cross gable
    gable_roof_v(-9.6, -5.4, -4.5, 5.7, EAVE, 8.55)       # west cross gable
    # dormers of varied sizes/shapes (text; shapes inferred)
    dormer_gabled(-3.2, 5.55, +1)                          # NE gabled
    dormer_gabled(-4.6, -4.35, -1)                         # SW gabled, smaller
    # chimneys (inferred, painted brick)
    for u, v in [(-7.4, 0.6), (3.9, 0.6)]:
        p = T(u, v)
        B.box_at(p, [0.85, 2.6, 0.85], 9.15, mat="wall", yaw=-ANG)
        B.box_at(p, [0.98, 0.16, 0.98], 10.48, mat="trim", yaw=-ANG)

    # fenestration: inferred Queen Anne rhythm, granite sills
    ne = F((-9.6, 5.7), (8.2, 5.7), (0, 0.6))              # s from WNW
    for s in (1.8, 4.2, 6.6, 9.0):                   # ground (entry gap)
        ne.win(s)
    for s in (1.8, 4.2, 6.6, 9.0, 11.4):       # second story
        ne.win(s, h0=4.15, h1=5.45)
    proj = F((2.2, 6.35), (6.2, 6.35), (4.2, 3.0))
    proj.win(1.15); proj.win(2.85)
    proj.win(1.15, h0=4.15, h1=5.45); proj.win(2.85, h0=4.15, h1=5.45)
    proj.win(2.0, w=0.7, h0=6.5, h1=7.6)                   # NE gable window
    sw = F((8.2, -4.5), (-9.6, -4.5), (0, 0.6))            # s from ESE
    for s in (1.6, 14.6, 16.6):
        sw.win(s); sw.win(s, h0=4.15, h1=5.45)
    west = F((-9.6, 5.7), (-9.6, -4.5), (-5, 0.6))
    for s in (2.6, 5.1, 7.6):
        west.win(s); west.win(s, h0=4.15, h1=5.45)
    west.win(5.1, w=0.7, h0=6.6, h1=7.7)                   # west gable
    east = F((9.95, -5.25), (9.95, 2.55), (6, -1))
    for s in (1.9, 3.9, 5.9):
        east.win(s); east.win(s, h0=4.15, h1=5.45)
    east.win(3.9, w=0.7, h0=6.6, h1=7.7)                   # east gable
    wing_s = F((9.95, -5.25), (5.6, -5.25), (7.5, -1))
    wing_s.win(1.4); wing_s.win(3.1)
    wing_s.win(1.4, h0=4.15, h1=5.45); wing_s.win(3.1, h0=4.15, h1=5.45)

    # entry on NE face (inferred; Rodney St side): door, hood, stoop
    B.door(T(-9.6, 5.7), T(8.2, 5.7), 11.4/17.8, w=1.15, h0=0.8, h1=3.05,
           mat="accent", ref=tuple(T(0, 0.6)), transom_h=0.45)
    ne.rect(11.4, 2.3, 3.62, 3.78, "trim", 0.55)           # Eastlake hood band
    for du in (-0.95, 0.95):                               # hood brackets
        p = T(1.8+du, 6.05)
        B.box_at(p, [0.14, 0.85, 0.14], 3.15, mat="trim", yaw=-ANG)
    B.steps(T(-9.6, 5.7), T(8.2, 5.7), 11.4/17.8, w=2.2, top=0.8,
            nsteps=4, ref=tuple(T(0, 0.6)))
    return B

def main():
    model = {"slug": REF, "name": "Pope, Francis and Hannah, House",
             "nrhpRef": REF, "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF (placeholder, not digitized)",
             "photoPage": "", "photoPdfPage": 1,
             "wallColor": [0.80, 0.72, 0.59, 1],    # painted brick, colour inferred
             "roofColor": [0.42, 0.35, 0.29, 1],    # cedar shake
             "accentColor": [0.18, 0.21, 0.25, 1],  # sash/glass
             "eaveHeightM": EAVE, "totalHeightM": RIDGE,
             "heightNote": "TEXT-ONLY manual model (Photos PDF is NPS placeholder): Section 7 + OSM footprint massing; eave 5.9m/ridge 9.0m inferred for 2-story steep multi-gable (Overture ML 5.23m flagged low); fenestration/entry/dormer shapes/chimneys/paint inferred."}
    bm.facade_texture = plain_texture("brick")
    bm.OUT = ROOT / "public/models/montana"
    result = bm.write_gltf(model, build().g, b"")
    print(REF, result); return result

if __name__ == "__main__":
    main()
