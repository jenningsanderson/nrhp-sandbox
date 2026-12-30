#!/usr/bin/env python3
"""MANUAL bespoke model: Theodore Eck House (98001298), Anaconda, 1917.
Read Section 7 (.cache-nrhp-text/98001298.txt) + viewed Photos PDF p.1
(view to north: rear + 2 garages foreground, house behind) and p.3 (view to
southwest: north front, 2 dormers, engaged porch, east side). NOT generator.
Evidence: 1-3/4-story side-gabled Craftsman bungalow, concrete foundation
full basement, asphalt shingles, historic clapboard alternating wide/narrow
reveals main level, decorative molding delineating main/upper, exposed rafter
tails/brackets/knee boards/vergeboards/cornerboards, battered wood porch
columns, large wood surrounds; exterior corbeled brick chimney west
elevation north end flanked 1-light fixed; north facade two gabled dormers
each pair 3-over-1, full-width engaged front porch central gabled entry,
rectangular columns, multi-light fixed encloses west porch end, single-light
awning east end sheltered, central 6-light door, west 2-light cottage window
flanked 1-over-1 pair; east gable 3 windows random (2 unequal 1/1 + awning),
main south-end door, awning, pair 1/1, short 1/1, north-end entrance 1-light
3-panel door; west gable band three 2-over-1, main two 1/1 + pair 2/1;
rear central gabled dormer (modern siding, two 1/1), hip-roofed enclosed
porch addition south w/ band 4-over-1, door + 2 sheltered double-hung, east
end south wall 1/1 + two 4-light fixed. Two rear garages excluded separate.
FOOTPRINT MISMATCH (flagged): Overture/OSM parallelogram 10.77 x 18.97m,
long axis N-S - far deeper than a side-gable bungalow; likely merged with
rear structures/yard. House sculpted 10.77 wide in northern ~13.5m (porch
face at footprint north edge, rear porch to v=+4.0); southern ~5.5m of
polygon left empty, garages NOT modeled. Local u=west(-)..east(+),
v=north front(-9.48)..south(+). Heights photo ratio: eave 3.5/ridge 6.9
(ML 4.94, generic total 9.11 rejected).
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
sys.path.insert(0, str((_REPO / 'pipeline/manual'))); sys.path.insert(0, str((_REPO / 'pipeline')))
from manual_common import Builder, footprint, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'5496d719-74a9-40e6-97f0-d9a209bc5174','version':4,
  'outline':[[-112.9703327,46.1298124],[-112.9702837,46.1299804],[-112.9704207,46.1299994],[-112.9704697,46.1298314],[-112.9703327,46.1298124]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture
import build_nrhp_models as bm
REF, GERS = "98001298", "5496d719-74a9-40e6-97f0-d9a209bc5174"
pts, _ = footprint(GERS); B = Builder(pts)
E = (0.981, -0.195); S = (-0.199, -0.980)
def T(u, v): return [u*E[0]+v*S[0], u*E[1]+v*S[1]]
def gl(u, v, h):
    p = T(u, v); return [p[0], h, -p[1]]
def quad(mat, p): B.g.quad(mat, *[gl(*q) for q in p], u=3, v=2)
def tri(mat, p): B.g.triangle(mat, *[gl(*q) for q in p])
EAVE, RIDGE = 3.5, 6.9
class F:
    def __init__(self, a, b, ref_uv):
        self.a, self.b = T(*a), T(*b); self.ref = tuple(T(*ref_uv))
        self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def win(self, s, w=0.9, h0=1.25, h1=2.7, mullions=0):
        B.window(self.a, self.b, s/self.L, w, h0, h1, mullions=mullions, ref=self.ref)
        B.rect(self.a, self.b, s/self.L, w, h1-0.5, h1-0.42, "trim", 0.095, self.ref)  # upper sash division
    def rect(self, s, w, h0, h1, mat="accent", off=0.08): B.rect(self.a, self.b, s/self.L, w, h0, h1, mat, off, self.ref)
    def strip(self, h0, h1, mat="trim", off=0.10): B.strip(self.a, self.b, h0, h1, mat, off, self.ref)
    def door(self, s, w=0.95, h0=0.35, h1=2.55):
        B.door(self.a, self.b, s/self.L, w=w, h0=h0, h1=h1, ref=self.ref)
def box(u0, u1, v0, v1, h1, mat="wall", h0=0.0):
    c = ((u0+u1)/2, (v0+v1)/2); cs = [(u0,v0),(u1,v0),(u1,v1),(u0,v1)]
    for i in range(4): B.wall(T(*cs[i]), T(*cs[(i+1)%4]), h1, mat, h0, 0.0, T(*c))
def dormer(uc, vface, vback, side=-1, modern=False):
    """Gabled dormer; side -1 faces north (front), +1 faces south (rear)."""
    box(uc-1.35, uc+1.35, min(vface,vback), max(vface,vback), 5.55, h0=4.15)
    tri("wall", [(uc-1.35,vface,5.55),(uc+1.35,vface,5.55),(uc,vface,6.45)])
    quad("roof", [(uc-1.6,vface-side*0.25,5.55),(uc,vface-side*0.25,6.5),(uc,vback,6.5),(uc-1.6,vback,5.55)])
    quad("roof", [(uc+1.6,vback,5.55),(uc,vback,6.5),(uc,vface-side*0.25,6.5),(uc+1.6,vface-side*0.25,5.55)])
    f = F((uc-1.35,vface),(uc+1.35,vface),(uc,vface-side*2))
    if modern: f.rect(1.35, 2.7, 4.15, 5.55, "trim", 0.04)
    f.win(0.82, 0.72, 4.45, 5.45); f.win(1.88, 0.72, 4.45, 5.45)
    for du in (-1.15, 1.15):  # knee braces
        p = T(uc+du, vface-side*0.18); B.box_at(p, [0.14,0.85,0.14], 5.15, mat="trim")
def build():
    # main block v -7.6..2.2 (front wall behind porch), gable ends E/W
    box(-5.38, 5.38, -7.6, 2.2, EAVE)
    tri("wall", [(-5.38,-7.6,EAVE),(-5.38,2.2,EAVE),(-5.38,-2.7,RIDGE)])
    tri("wall", [(5.38,2.2,EAVE),(5.38,-7.6,EAVE),(5.38,-2.7,RIDGE)])
    # main roof: north slope continues over engaged porch to v=-10.05
    quad("roof", [(-5.95,-10.05,3.05),(5.95,-10.05,3.05),(5.95,-2.7,RIDGE),(-5.95,-2.7,RIDGE)])
    quad("roof", [(5.95,2.75,EAVE),(-5.95,2.75,EAVE),(-5.95,-2.7,RIDGE),(5.95,-2.7,RIDGE)])
    for u in (-5.62, 5.62):  # vergeboards + brackets at gable eaves
        quad("trim", [(u,-7.9,EAVE-0.12),(u,-2.7,RIDGE+0.05),(u,-2.7,RIDGE-0.22),(u,-7.9,EAVE-0.4)])
        quad("trim", [(u,2.5,EAVE-0.12),(u,-2.7,RIDGE+0.05),(u,-2.7,RIDGE-0.22),(u,2.5,EAVE-0.4)])
    # exposed rafter tails north + south eaves
    for i in range(13):
        u = -5.4+i*0.9
        p = T(u,-9.85); B.box_at(p, [0.13,0.15,0.65], 3.02, mat="trim")
        p = T(u,2.55); B.box_at(p, [0.13,0.15,0.6], EAVE-0.12, mat="trim")
    dormer(-2.75, -7.95, -5.2, side=-1); dormer(2.75, -7.95, -5.2, side=-1)
    dormer(0, 2.55, -0.2, side=1, modern=True)
    # foundation + molding strips
    for a, b, r in [((-5.38,-7.6),(5.38,-7.6),(0,-2.7)), ((5.38,2.2),(-5.38,2.2),(0,-2.7)),
                    ((5.38,-7.6),(5.38,2.2),(0,-2.7)), ((-5.38,2.2),(-5.38,-7.6),(0,-2.7))]:
        f = F(a,b,r); f.strip(0,0.5,"trim",0.06); f.strip(3.28,3.44,"trim",0.09)
        for s in (2.2,5.4,8.6):
            if s < f.L-0.6: f.win(s,0.7,0.12,0.42)  # basement windows
    # NORTH main wall behind porch (s from west)
    north = F((-5.38,-7.6),(5.38,-7.6),(0,-2.7))
    north.door(5.38); north.rect(5.38,0.62,1.85,2.45,"accent",0.10)   # 6-light door
    north.win(3.15,1.15,1.15,2.55,mullions=1)                          # cottage window
    north.win(1.75,0.85); north.win(4.55,0.0+0.001,9,9.01) if False else None
    north.win(8.9,1.25,1.9,2.5)                                        # awning east end
    north.win(7.3,0.9)
    # ENGAGED PORCH v -9.48..-7.6: half-wall west/center, battered columns, central gable entry
    porch = F((-5.38,-9.48),(5.38,-9.48),(0,-7))
    porch.rect(2.15,4.3,0.35,1.35,"wall",0.05); porch.rect(8.6,4.3,0.35,1.35,"wall",0.05); porch.strip(1.35,1.48,"trim",0.12)
    porch.win(1.55,2.3,1.55,2.85,mullions=3)                           # multi-light fixed west end
    
    for u in (-5.15,-1.9,1.9,5.15):                                   # battered columns
        p = T(u,-9.42); B.box_at(p,[0.52,1.15,0.52],0.92,mat="wall")
        B.box_at(p,[0.34,1.75,0.34],2.32,mat="trim")
    tri("wall", [(-1.9,-9.48,3.18),(1.9,-9.48,3.18),(0,-9.48,4.72)])  # central gabled entry
    quad("roof", [(-2.15,-9.75,3.18),(0,-9.75,4.8),(0,-7.4,4.35),(-2.15,-7.4,2.95)])
    quad("roof", [(0,-9.75,4.8),(2.15,-9.75,3.18),(2.15,-7.4,2.95),(0,-7.4,4.35)])
    porch.strip(2.95,3.18,"trim",0.14)
    B.steps(porch.a, porch.b, 0.5, w=2.2, top=0.35, nsteps=2, ref=porch.ref)
    for u0,u1 in [(-5.38,-5.38),(5.38,5.38)]: pass
    pw = F((-5.38,-7.6),(-5.38,-9.48),(0,-8.5)); pw.win(0.94,1.0,1.5,2.8,mullions=2)
    pe = F((5.38,-9.48),(5.38,-7.6),(0,-8.5)); pe.win(0.94,1.0,1.5,2.8,mullions=1)
    # EAST gable end (s from north v=-7.6)
    east = F((5.38,-7.6),(5.38,2.2),(0,-2.7))
    east.win(2.0,0.8,4.35,5.6); east.win(4.9,0.95,4.6,6.05); east.win(7.6,0.75,4.2,5.0)  # 3 random gable
    east.door(0.95); east.door(8.85)                                   # north-end + south-end doors
    east.win(2.6,1.1,1.9,2.5); east.win(4.6,0.85); east.win(5.6,0.85); east.win(7.2,0.8,1.65,2.55)
    # WEST gable end (s from south v=2.2) + corbeled brick chimney north end
    west = F((-5.38,2.2),(-5.38,-7.6),(0,-2.7))
    for s in (3.9,4.9,5.9): west.win(s,0.78,4.7,5.95)                  # band of three 2/1
    west.win(1.6,0.9); west.win(3.4,0.85); west.win(4.45,0.85)         # two 1/1 + pair 2/1 (approx)
    p = T(-5.85,-6.55); B.box_at(p,[0.68,7.15,0.9],3.58,mat="roof")
    B.box_at(p,[0.88,0.5,1.1],6.95,mat="roof"); B.box_at(p,[0.98,0.18,1.2],7.28,mat="trim")  # corbel + cap
    west.win(8.55,0.55,1.5,2.6); west.win(9.55,0.55,1.5,2.6)           # fixed flanking chimney (approx)
    # REAR enclosed hip porch v 2.2..4.0 + south wall east end
    box(-4.6, 2.6, 2.2, 4.0, 2.75)
    quad("roof", [(-4.95,4.3,2.85),(2.95,4.3,2.85),(1.6,2.0,3.75),(-3.6,2.0,3.75)])
    tri("roof", [(-4.95,4.3,2.85),(-4.95,2.0,2.85),(-3.6,2.0,3.75)])
    tri("roof", [(2.95,2.0,2.85),(2.95,4.3,2.85),(1.6,2.0,3.75)])
    rear = F((2.6,4.0),(-4.6,4.0),(-1,2.5))
    for s in (1.5,2.7,3.9,5.1): rear.win(s,1.0,1.35,2.55)              # band 4-over-1
    rear.door(6.55)
    south = F((5.38,2.2),(-5.38,2.2),(0,-2.7))
    south.win(1.15,0.9); south.win(2.45,0.7,1.6,2.5); south.win(3.45,0.7,1.6,2.5)
    return B
def main():
    model = {"slug": REF, "name": "Eck, Theodore, House", "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "", "photoPdfPage": 3,
             "wallColor": [0.80,0.76,0.68,1], "roofColor": [0.38,0.36,0.34,1], "accentColor": [0.22,0.25,0.27,1],
             "eaveHeightM": EAVE, "totalHeightM": 7.37,
             "heightNote": "Manual model from nomination Section 7 + Photos pp.1,3 viewed; eave 3.5m ridge 6.9m chimney 7.37m by photo ratio (ML 4.94, generic 9.11 rejected). FOOTPRINT MISMATCH: Overture polygon 10.77x18.97m far deeper than bungalow - house in northern part, southern strip empty, garages excluded."}
    bm.facade_texture = plain_texture("clapboard"); bm.OUT = ROOT/"public/models/montana"
    r = bm.write_gltf(model, build().g, b""); print(REF, r); return r
if __name__ == "__main__": main()
