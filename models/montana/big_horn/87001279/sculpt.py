#!/usr/bin/env python3
"""MANUAL bespoke model: Jay Sharp's Store (87001279), Lodge Grass.

Read nomination physical description (.cache-nrhp-text/87001279.txt)
+ viewed Photos PDF pp.1,3 (p.1 1981 view showing south-addition
fenestration, p.3 1986 cafe view). NOT generic generator; no photo
textures. Cache-first, no NPS fetch.
Evidence: one-story wood-frame false-front store (1920); main portion
northern section, flat roof, central recessed entry on front (east)
facade; small shed-roofed addition south of original (1940s, barber
shop: barber-pole remains east facade north of its door; south
elevation 3 one-over-one windows + door, windows boarded); horizontal
milled-lumber siding; commercial plate glass on north portion of front
enclosed with vertical siding (incompatible change); shed-roof rear
addition ca.1925 residence; later addition on north (post-1949).
Photos: tall false front with cornice cap over main (north) front,
canvas awning across storefront, recessed dark entry, plate glass
south of entry / enclosed panel north, round signs on false front
(omitted); south addition lower, shed roof, white-trimmed door+windows
on south wall; brick chimney at junction behind false front; rear
(west) lower shed-roofed volumes, rooftop vent/AC boxes (modern,
one small vent kept, flagged); dark weathered siding, light awning.
Footprint: ML polygon ~24.8 x 10.1m rotated ~9.8deg (long axis
west-rear to east-front). Sculpted in local (u=west->east, v=south->
north) frame mapped into footprint coords: main u2..12.3 v0.1..5.0,
south addition u2..12.3 v-5.0..0.1, rear residence/north addition
u-12.3..2 full width lower. Heights by photo ratio (no Overture
height): false front 5.8m, main wall/flat roof 4.35m, south addition
3.5m, rear 3.1m, chimney 6.1m.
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
 {'gersId':'da120811-1781-4a6a-947d-72cfd07ff899','version':4,
  'outline':[[-107.365012,45.314756],[-107.365035,45.314846],[-107.365347,45.314806],[-107.365324,45.314718],[-107.365207,45.314733],[-107.365207,45.314731],[-107.365012,45.314756]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture
import build_nrhp_models as bm

REF, GERS = "87001279", "da120811-1781-4a6a-947d-72cfd07ff899"
pts, _ = footprint(GERS)
B = Builder(pts)
ANG = math.radians(9.8)
EU = (math.cos(ANG), math.sin(ANG))       # west -> east (front)
EV = (-math.sin(ANG), math.cos(ANG))      # south -> north
def T(u, v): return [u*EU[0] + v*EV[0], u*EU[1] + v*EV[1]]
def gl(u, v, h):
    p = T(u, v); return [p[0], h, -p[1]]
def quad(mat, p): B.g.quad(mat, *[gl(*q) for q in p], u=3, v=2)
def tri(mat, p): B.g.triangle(mat, *[gl(*q) for q in p])

class F:
    """Face in (u,v) from a to b; s metres from a; ref interior (u,v)."""
    def __init__(self, a, b, ref):
        self.a, self.b = T(*a), T(*b)
        self.ref = tuple(T(*ref))
        self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def rect(self, s, w, h0, h1, mat="accent", off=0.08):
        B.rect(self.a, self.b, s/self.L, w, h0, h1, mat, off, self.ref)
    def win(self, s, w=0.9, h0=1.0, h1=2.45, boarded=False):
        self.rect(s, w+0.18, h0-0.07, h1+0.07, "trim", 0.055)
        self.rect(s, w, h0, h1, "roof" if boarded else "accent", 0.08)
        if boarded:
            for h in (h0+0.35, h0+0.85, h0+1.2):
                self.rect(s, w, h, h+0.12, "trim", 0.10)
        else:
            self.rect(s, w, (h0+h1)/2-0.04, (h0+h1)/2+0.04, "trim", 0.10)
    def strip(self, h0, h1, mat="trim", off=0.09):
        B.strip(self.a, self.b, h0, h1, mat, off, self.ref)

def box(u0, u1, v0, v1, h1, mat="wall", h0=0.0):
    c = T((u0+u1)/2, (v0+v1)/2)
    cs = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
    for i in range(4):
        B.wall(T(*cs[i]), T(*cs[(i+1) % 4]), h1, mat, h0, 0.0, tuple(c))

def build():
    # --- rear residence (ca.1925) + north later addition: lower, west ---
    box(-12.3, -6.0, -5.0, 5.0, 2.62)
    box(-6.0, 2.0, -5.0, 5.0, 2.95)
    quad("roof", [(-12.55, -5.3, 2.62), (-5.9, -5.3, 2.62),
                  (-5.9, 5.3, 3.18), (-12.55, 5.3, 3.18)])
    quad("roof", [(-6.1, -5.3, 2.95), (2.2, -5.3, 2.95),
                  (2.2, 5.3, 3.55), (-6.1, 5.3, 3.55)])   # shed rising north
    rear_s = F((-12.3, -5.0), (2.0, -5.0), (-5, 0))          # s from west
    rear_s.win(3.2, w=0.8, h0=1.1, h1=2.3)
    rear_s.win(7.0, w=0.8, h0=1.1, h1=2.3, boarded=True)
    rear_s.win(11.0, w=0.8, h0=1.1, h1=2.3)
    rear_n = F((2.0, 5.0), (-12.3, 5.0), (-5, 0))
    rear_n.win(4.0, w=0.85); rear_n.win(9.0, w=0.85)
    rear_w = F((-12.3, 5.0), (-12.3, -5.0), (-5, 0))
    rear_w.win(3.0, w=0.85); rear_w.win(7.0, w=0.85)
    # rooftop vent box (photo; modern, flagged)
    p = T(-6.5, 1.5)
    B.box_at(p, [1.5, 0.75, 1.1], 3.65, mat="trim", yaw=-ANG)

    # --- south addition (1940s barber): shed roof sloping down south ---
    box(2.0, 12.3, -5.0, 0.1, 3.35)
    quad("roof", [(1.8, -5.35, 3.3), (12.55, -5.35, 3.3),
                  (12.55, 0.35, 3.95), (1.8, 0.35, 3.95)])
    add_s = F((2.0, -5.0), (12.3, -5.0), (7, -2.4))          # s from west
    add_s.win(2.2, boarded=True)                             # 3 boarded 1/1
    add_s.win(4.6, boarded=True)                             # (text; photo p.1)
    add_s.win(7.0, boarded=True)
    B.door(T(2.0, -5.0), T(12.3, -5.0), 9.3/10.3, w=0.95, h0=0.1, h1=2.35,
           mat="trim", ref=tuple(T(7, -2.4)))                # south door (text)
    add_s.rect(9.3, 0.6, 1.35, 2.2, "accent", 0.09)
    add_e = F((12.3, -5.0), (12.3, 0.1), (7, -2.4))          # s from south
    add_e.win(1.6, w=1.15, h0=0.95, h1=2.5)                  # east window
    B.door(T(12.3, -5.0), T(12.3, 0.1), 3.9/5.1, w=0.95, h0=0.1, h1=2.4,
           mat="trim", ref=tuple(T(7, -2.4)))                # barber door east
    add_e.rect(3.9, 0.58, 1.3, 2.25, "accent", 0.09)
    # barber-pole remains north of east door (text): small striped pole
    p = T(12.55, -0.55)
    B.column(p, 0.09, 1.15, 2.15, mat="trim", seg=8)
    for h in (1.35, 1.65, 1.95):
        B.box_at(p, [0.22, 0.14, 0.22], h, mat="accent")

    # --- main northern section: flat roof behind tall false front ---
    box(2.0, 12.3, 0.1, 5.0, 4.35)
    quad("roof", [(1.9, 0.0, 4.38), (12.35, 0.0, 4.38),
                  (12.35, 5.1, 4.38), (1.9, 5.1, 4.38)])    # flat roof
    box(12.05, 12.38, 0.1, 5.0, 5.8)                         # false front
    ff = F((12.38, 0.1), (12.38, 5.0), (7, 2.5))             # s from south
    ff.strip(5.56, 5.8, "trim", 0.12)                        # cornice cap
    ff.strip(4.42, 4.62, "trim", 0.10)                       # sign band line
    # storefront: plate glass south, recessed central entry,
    # enclosed vertical-siding panel north (text; photos)
    ff.rect(0.95, 1.55, 0.55, 2.85, "trim", 0.06)
    ff.rect(0.95, 1.4, 0.65, 2.75, "accent", 0.085)          # plate glass
    ff.rect(0.95, 1.55, 0.12, 0.55, "wall", 0.07)            # bulkhead
    ff.rect(2.45, 1.15, 0.08, 2.9, "accent", 0.05)           # recessed entry
    ff.rect(2.45, 0.85, 0.12, 2.55, "roof", 0.09)            # entry door
    ff.rect(2.45, 0.55, 1.5, 2.35, "accent", 0.11)
    ff.rect(3.95, 1.6, 0.5, 2.85, "wall", 0.075)             # enclosed glass,
    for dx in (-0.55, -0.28, 0.0, 0.28, 0.55):               # vertical siding
        ff.rect(3.95+dx, 0.07, 0.5, 2.85, "accent", 0.10)
    ff.rect(3.95, 1.7, 2.85, 2.97, "trim", 0.09)
    # canvas awning across main + south-addition fronts (photos)
    quad("trim", [(13.55, -4.9, 2.45), (13.55, 5.0, 2.45),
                  (12.42, 5.0, 3.12), (12.42, -4.9, 3.12)])
    for v in (-4.6, -0.2, 4.7):                              # awning struts
        p = T(13.4, v)
        B.box_at(p, [0.07, 2.45, 0.07], 1.22, mat="accent")
    main_n = F((12.3, 5.0), (2.0, 5.0), (7, 2.5))            # s from east
    main_n.win(2.6, w=0.9, h0=1.15, h1=2.7)
    main_n.win(6.2, w=0.9, h0=1.15, h1=2.7)
    # brick chimney at junction behind false front (photos)
    p = T(7.5, 0.75)
    B.box_at(p, [0.72, 2.3, 0.72], 4.95, mat="roof", yaw=-ANG)
    B.box_at(p, [0.9, 0.16, 0.9], 6.12, mat="trim", yaw=-ANG)
    return B

def main():
    model = {"slug": REF, "name": "Sharp's, Jay, Store", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.45, 0.39, 0.33, 1],    # dark milled-lumber siding
             "roofColor": [0.30, 0.28, 0.26, 1],    # flat/shed roofs, chimney
             "accentColor": [0.16, 0.19, 0.22, 1],  # glass / dark trim
             "eaveHeightM": 4.35, "totalHeightM": 5.8,
             "heightNote": "Manual model from nomination text+photos; false front 5.8m, main flat roof 4.35m, south addition 3.5m, rear 3.1m, chimney 6.2m, all by photo ratio (no Overture height)."}
    bm.facade_texture = plain_texture("clapboard")
    bm.OUT = ROOT / "public/models/montana"
    result = bm.write_gltf(model, build().g, b"")
    print(REF, result); return result

if __name__ == "__main__":
    main()
