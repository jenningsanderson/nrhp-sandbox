#!/usr/bin/env python3
"""MANUAL bespoke model: Dave's Texaco (94000862), Chinook.

Read nomination Section 7 (.cache-nrhp-text/94000862.txt) + viewed Photos
PDF pp.1,3,5,7,9. NOT the generic generator; no photo textures.
Evidence: 1927 domestic/cottage filling station on NW corner, diagonal to
SE intersection; rear small gable-roof cottage; long perpendicular gabled
canopy over front office extending to pump island on two boxed piers, two
identical supports at office front corners, flat-topped caps piercing roof
for all four piers, return eave across gabled end; central door+transom
flanked by large plate-glass wood windows; 2x4 window NE; small brick
chimney rear; white stucco, dark green trim, T-lock asphalt over wood
shingles; late-1940s flat-roof 20x27ft service bay SW side, large wood
overhead door, two large SW windows boarded over. Photos: EXXON sign in
canopy gable (later rebranding; modeled as blank sign panel), pumps under
canopy, round window by service-bay walk door, ladies-room door NE.
Footprint: Microsoft ML polygon, orthogonal in diagonal frame
u=SE (canopy axis), v=NE: canopy/office arm u-0.6..10.15 v-0.47..6.13,
cottage/service arm u-10.39..4.01 v-5.47..2.53. ML union merges roofs at
different heights and steps at u7.23 v-3.3..-0.47 (not built; flagged).
Massing below is hand-zoned inside that union: cottage NW, office under
canopy rear, open canopy SE, service bay SW (8.2x6.1m = 27x20ft text).
Heights: Overture ML 3.36m ~ canopy eave; ridges by photo pitch (labeled).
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
 {'gersId':'b19ee2a5-e721-435b-b817-5170631efb33','version':4,
  'outline':[[-109.232514,48.5931362],[-109.2324891,48.5931159],[-109.2324195,48.5931532],[-109.2325114,48.5932281],[-109.2325486,48.5932082],[-109.2326326,48.5932767],[-109.2327167,48.5932316],[-109.2325934,48.5931309],[-109.2325715,48.5931427],[-109.232544,48.5931202],[-109.232514,48.5931362]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture
import build_nrhp_models as bm

REF, GERS = "94000862", "b19ee2a5-e721-435b-b817-5170631efb33"
U = (math.cos(math.radians(-51)), math.sin(math.radians(-51)))  # SE
V = (math.cos(math.radians(39)), math.sin(math.radians(39)))    # NE
def T(u, v): return [U[0]*u + V[0]*v, U[1]*u + V[1]*v]
def gl(u, v, h):
    p = T(u, v); return [p[0], h, -p[1]]

pts, _ = footprint(GERS)
B = Builder(pts)

class F:
    """A facade segment in local (u,v); s = metres from a along face."""
    def __init__(self, a, b, ref_uv):
        self.a, self.b = T(*a), T(*b); self.ref = tuple(T(*ref_uv))
        self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def win(self, s, w, h0, h1, mullions=0, transom=False):
        # dark-green frame (accent) + grey glass (roof mat); trim is cream
        B.rect(self.a, self.b, s/self.L, w+0.18, h0-0.06, h1+0.06, "accent", 0.055, self.ref)
        B.window(self.a, self.b, s/self.L, w, h0, h1, mat="roof", trim=False,
                 mullions=mullions, transom=transom, ref=self.ref)
    def door(self, s, w=1.05, h0=0.08, h1=2.35, transom_h=0.0):
        B.door(self.a, self.b, s/self.L, w=w, h0=h0, h1=h1, mat="accent",
               ref=self.ref, transom_h=transom_h)
    def rect(self, s, w, h0, h1, mat="accent", off=0.08):
        B.rect(self.a, self.b, s/self.L, w, h0, h1, mat, off, self.ref)
    def strip(self, h0, h1, mat="accent", off=0.09):
        B.strip(self.a, self.b, h0, h1, mat, off, self.ref)
    def disc(self, s, diam, hc, mat="accent"):
        B.disc(self.a, self.b, s/self.L, diam, hc, mat, 0.09, 16, self.ref)
    def poly(self, s, w, outline, mat="wall", off=0.06):
        B.poly_on_face(self.a, self.b, s/self.L, w, outline, mat, off, self.ref)

def box(u0, u1, v0, v1, h1, mat="wall", h0=0.0, top=False):
    c = ((u0+u1)/2, (v0+v1)/2)
    corners = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
    for i in range(4):
        a, b = corners[i], corners[(i+1) % 4]
        B.wall(T(*a), T(*b), h1, mat, h0, 0.0, tuple(T(*c)))
    if top:
        B.g.quad("roof", gl(u0, v0, h1), gl(u1, v0, h1), gl(u1, v1, h1), gl(u0, v1, h1), u=3, v=2)

def quad(mat, p): B.g.quad(mat, *[gl(*q) for q in p], u=3, v=2)
def tri(mat, p): B.g.triangle(mat, *[gl(*q) for q in p])

def gable_u(u0, u1, v0, v1, eave, ridge, over=0.4, ends=(True, True)):
    """Ridge along u at v-mid; gable triangles at u ends."""
    vm = (v0+v1)/2
    quad("roof", [(u0-over, v0-over, eave), (u1+over, v0-over, eave), (u1+over, vm, ridge), (u0-over, vm, ridge)])
    quad("roof", [(u1+over, v1+over, eave), (u0-over, v1+over, eave), (u0-over, vm, ridge), (u1+over, vm, ridge)])
    if ends[0]: tri("wall", [(u0, v0, eave), (u0, v1, eave), (u0, vm, ridge)])
    if ends[1]: tri("wall", [(u1, v1, eave), (u1, v0, eave), (u1, vm, ridge)])

def gable_v(u0, u1, v0, v1, eave, ridge, over=0.4):
    """Ridge along v at u-mid; gable triangles at v ends (cottage)."""
    um = (u0+u1)/2
    quad("roof", [(u0-over, v0-over, eave), (um, v0-over, ridge), (um, v1+over, ridge), (u0-over, v1+over, eave)])
    quad("roof", [(u1+over, v1+over, eave), (um, v1+over, ridge), (um, v0-over, ridge), (u1+over, v0-over, eave)])
    tri("wall", [(u0, v0, eave), (u1, v0, eave), (um, v0, ridge)])
    tri("wall", [(u1, v1, eave), (u0, v1, eave), (um, v1, ridge)])

def build():
    # --- rear cottage: u-10.3..-0.6, v-5.4..2.5, ridge along v ---
    box(-10.3, -0.6, -5.4, 2.5, 3.3)
    gable_v(-10.3, -0.6, -5.4, 2.5, 3.3, 5.35)
    ne_gable = F((-10.3, 2.5), (-0.6, 2.5), (-5.45, -1.45))   # s: NW->SE
    ne_gable.rect(4.85, 0.55, 4.15, 5.0, "accent")            # louver vent (p.3)
    for i in range(4):
        ne_gable.rect(4.85, 0.55, 4.3+i*0.18, 4.36+i*0.18, "trim", 0.10)
    sw_gable = F((-0.6, -5.4), (-10.3, -5.4), (-5.45, -1.45)) # s: SE->NW
    sw_gable.door(3.2, w=0.95, h1=2.2)                        # rear door (p.5)
    sw_gable.win(6.8, 0.9, 1.3, 2.4)
    sw_gable.rect(4.85, 0.5, 4.1, 4.9, "accent")              # gable vent
    nw_wall = F((-10.3, 2.5), (-10.3, -5.4), (-5.45, -1.45))
    nw_wall.win(4.0, 1.1, 1.2, 2.5, mullions=1)
    # small brick chimney on cottage ridge, toward NE (p.3)
    B.box_at(T(-5.45, 0.9), [0.62, 1.5, 0.62], 6.15, mat="roof",
             yaw=math.atan2(-U[1], U[0]))
    B.box_at(T(-5.45, 0.9), [0.78, 0.14, 0.78], 6.92, mat="trim",
             yaw=math.atan2(-U[1], U[0]))

    # --- service bay SW: 27x20ft, flat parapet roof ---
    box(-4.2, 4.0, -5.4, 0.7, 3.75)
    quad("roof", [(-4.05, -5.25, 3.58), (3.85, -5.25, 3.58), (3.85, 0.55, 3.58), (-4.05, 0.55, 3.58)])
    bay_se = F((4.0, -5.4), (4.0, 0.7), (-0.1, -2.35))        # s: SW->NE
    bay_se.rect(2.0, 3.5, 0.05, 2.95, "roof", 0.06)         # overhead door
    for i in range(4):                                        # door panel rails
        bay_se.rect(2.0, 3.5, 0.7+i*0.62, 0.76+i*0.62, "accent", 0.09)
    bay_se.door(5.35, w=0.95, h1=2.25)                        # walk door (p.1)
    bay_se.disc(5.35, 0.42, 2.62)                             # round window (p.1)
    bay_sw = F((4.0, -5.4), (-4.2, -5.4), (-0.1, -2.35))      # s: SE->NW
    for s in (2.6, 6.2):                                      # boarded windows (p.7)
        bay_sw.rect(s, 1.5, 1.15, 2.65, "accent", 0.06)
        for ds in (-0.45, 0.0, 0.45):
            bay_sw.rect(s+ds, 0.16, 1.15, 2.65, "trim", 0.09)
    bay_se.strip(3.62, 3.78, "accent", 0.10)                  # parapet coping
    bay_sw.strip(3.62, 3.78, "accent", 0.10)

    # --- office block under canopy rear ---
    box(-0.6, 3.4, -0.4, 6.0, 3.45)
    office_front = F((3.4, -0.4), (3.4, 6.0), (1.4, 2.8))     # s: SW->NE
    office_front.door(3.2, w=1.1, h1=2.4, transom_h=0.45)     # central door+transom
    office_front.win(1.45, 1.65, 0.65, 2.75, mullions=1)      # plate glass SW
    office_front.win(4.95, 1.65, 0.65, 2.75, mullions=1)      # plate glass NE
    office_ne = F((3.4, 6.0), (-0.6, 6.0), (1.4, 2.8))        # s: SE->NW
    office_ne.win(1.9, 1.8, 0.95, 2.75, mullions=1, transom=True)  # 2x4 window NE
    office_ne.door(3.55, w=0.95, h1=2.3)                      # ladies-room door NE
    office_sw = F((-0.6, -0.4), (3.4, -0.4), (1.4, 2.8))
    office_sw.win(2.2, 1.5, 0.9, 2.6, mullions=1)
    office_sw.door(0.75, w=0.9, h1=2.25)                      # to service bay

    # --- canopy: gabled, ridge along u, open SE of office ---
    gable_u(-0.8, 10.05, -0.47, 6.13, 3.55, 5.75, over=0.35, ends=(False, True))
    front = F((10.05, -0.47), (10.05, 6.13), (4.0, 2.83))     # s: SW->NE
    front.rect(3.3, 2.3, 4.05, 5.0, "accent", 0.10)           # sign panel (EXXON p.1)
    front.rect(3.3, 2.05, 4.18, 4.87, "trim", 0.13)
    front.strip(3.42, 3.62, "accent", 0.16)                   # return eave
    for v in (-0.47, 6.13):                                   # eave fascia
        f = F((-0.8, v), (10.4, v), (4.0, 2.83))
        f.strip(3.38, 3.58, "accent", 0.42)
    # four boxed piers + flat-topped caps piercing roof
    for (u, v) in [(9.55, 0.18), (9.55, 5.48), (3.4, 0.18), (3.4, 5.48)]:
        box(u-0.28, u+0.28, v-0.28, v+0.28, 3.55)
        box(u-0.36, u+0.36, v-0.36, v+0.36, 4.55, h0=3.55)    # cap through roof
        B.box_at(T(u, v), [0.86, 0.13, 0.86], 4.62, mat="accent",
                 yaw=math.atan2(-U[1], U[0]))
    # pump island + two pumps (p.1)
    box(8.15, 9.35, 1.15, 4.5, 0.16, mat="trim", top=True)
    for v in (1.75, 3.9):
        box(8.5, 9.0, v-0.27, v+0.27, 1.55, mat="trim")
        box(8.58, 8.92, v-0.2, v+0.2, 1.85, mat="accent", h0=1.55)
    return B

def main():
    model = {"slug": REF, "name": "Dave's Texaco", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.93, 0.92, 0.88, 1],   # white stucco (text)
             "roofColor": [0.24, 0.23, 0.22, 1],   # T-lock asphalt
             "accentColor": [0.07, 0.24, 0.17, 1], # dark green trim (text)
             "eaveHeightM": 3.55, "totalHeightM": 6.99,
             "heightNote": "Manual model from nomination text+photos; canopy eave 3.55m (Overture ML 3.36m), canopy ridge 5.75m and cottage ridge 5.35m chimney 6.99m by photo pitch, service-bay parapet 3.75m."}
    bm.facade_texture = plain_texture("stucco")
    bm.OUT = ROOT / "public/models/montana"
    result = bm.write_gltf(model, build().g, b"")
    print(REF, result); return result

if __name__ == "__main__":
    main()
