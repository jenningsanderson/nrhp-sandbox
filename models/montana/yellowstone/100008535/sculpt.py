#!/usr/bin/env python3
"""MANUAL bespoke: James F. Battin Federal Building, Billings (100008535), 1965.
NPS Text+Photos PDFs both returned the 1965-byte not-digitized placeholder
PNG (fetched sequentially 2026-12-17); sculpted from secondary sources viewed:
Wikimedia 2025 south/east facade photo, City of Billings FY23 budget text
(white chipped-quartz precast panels above dark granite, undulating entrance
canopies, New Formalism), JLG Architects project page (215,000 SF, 1963/65).
Photo evidence: 5 stories = recessed dark-glass ground floor on columns +
4 upper floors of white folded/diamond precast panels, one narrow vertical
window per panel bay (~30 bays long facade, ~14 short), flat roof, wavy
canopy on round columns at south entrance, smaller canopy at far east end,
later skybridge at east end NOT modeled (not part of 1965 building).
Footprint Overture/OSM rectangle 83.0x38.5m used as-is; height 19.86m
Overture kept (eave 19.0 + parapet/penthouse to 19.86). Local u=NE (34deg,
38.5m), v=NW (125deg, 83m); east long facade u=+19.25, south short v=-41.5.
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
 {'gersId':'3b40bc70-1521-4836-9622-9dbc1d947583','version':4,
  'outline':[[-108.5052964,45.7850792],[-108.5059066,45.7856959],[-108.5063157,45.7854991],[-108.5057054,45.7848824],[-108.5052964,45.7850792]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100008535", "3b40bc70-1521-4836-9622-9dbc1d947583"
EU = (math.cos(math.radians(34)), math.sin(math.radians(34)))
EV = (math.cos(math.radians(125)), math.sin(math.radians(125)))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U, V, EAVE, TOP = 19.25, 41.5, 19.0, 19.86

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"east": S(U, -V, U, V), "north": S(U, V, -U, V),
             "west": S(-U, V, -U, -V), "south": S(-U, -V, U, -V)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], EAVE, "wall", 4.2, 0)          # upper precast block
        B.strip(seg[0], seg[1], 0, 0.5, "roof", 0.05)          # dark granite base
        B.strip(seg[0], seg[1], 0.5, 4.2, "accent", -0.35)     # recessed dark glass ground
        B.strip(seg[0], seg[1], EAVE-0.35, EAVE, "trim", 0.10) # cornice/parapet cap
        # ground-floor columns + glass mullions
        L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])
        ncol = max(4, round(L/5.5))
        for i in range(ncol+1):
            B.poly(seg[0], seg[1], i/ncol, 0.55,
                   [(-.5, 0.5), (.5, 0.5), (.5, 4.2), (-.5, 4.2)], "trim", 0.02)
        nbay = 30 if L > 60 else 14
        for i in range(nbay):
            t = (i+0.5)/nbay
            B.poly(seg[0], seg[1], t, 0.09,
                   [(-.5, 0.5), (.5, 0.5), (.5, 4.2), (-.5, 4.2)], "trim", -0.30)
            # 4 upper floors: diamond folded panel + narrow vertical window
            for f in range(4):
                h0 = 4.2 + f*3.7; hm = h0+1.85
                B.poly(seg[0], seg[1], t, L/nbay*0.96,
                       [(-.5, hm), (0, h0+3.55), (.5, hm), (0, h0+0.15)], "trim", 0.06)
                B.poly(seg[0], seg[1], t, 0.95,
                       [(-.5, hm-1.32), (.5, hm-1.32), (.5, hm+1.32), (-.5, hm+1.32)],
                       "accent", 0.14)
    # flat roof + parapet + mechanical penthouse (below Overture total)
    a, bb, c, d = T(-U, -V), T(U, -V), T(U, V), T(-U, V)
    g.quad("roof", P(a, EAVE), P(bb, EAVE), P(c, EAVE), P(d, EAVE), u=10, v=6, normal=[0, 1, 0])
    for seg in [S(-6, -10, 6, -10), S(6, -10, 6, 12), S(6, 12, -6, 12), S(-6, 12, -6, -10)]:
        B.wall(seg[0], seg[1], TOP, "wall", EAVE, 0)
    a, bb, c, d = T(-6, -10), T(6, -10), T(6, 12), T(-6, 12)
    g.quad("roof", P(a, TOP), P(bb, TOP), P(c, TOP), P(d, TOP), u=4, v=4, normal=[0, 1, 0])
    def canopy(face, t0, t1, depth=3.2):
        """Undulating entrance canopy: 3 slab segments, alternating tilt, round columns."""
        seg = faces[face]; n, L = B.outward(seg[0], seg[1])
        for k in range(3):
            ta, tb = t0+(t1-t0)*k/3, t0+(t1-t0)*(k+1)/3
            pa = [seg[0][0]+(seg[1][0]-seg[0][0])*ta, seg[0][1]+(seg[1][1]-seg[0][1])*ta]
            pb = [seg[0][0]+(seg[1][0]-seg[0][0])*tb, seg[0][1]+(seg[1][1]-seg[0][1])*tb]
            lift = 0.28 if k % 2 else 0.0
            B.roof_quad("trim", (pa, 4.35+lift), (pb, 4.35+lift),
                        ([pb[0]+n[0]*depth, pb[1]+n[1]*depth], 4.05+lift),
                        ([pa[0]+n[0]*depth, pa[1]+n[1]*depth], 4.05+lift))
            B.roof_quad("trim", ([pa[0]+n[0]*depth, pa[1]+n[1]*depth], 3.85+lift),
                        ([pb[0]+n[0]*depth, pb[1]+n[1]*depth], 3.85+lift),
                        ([pb[0]+n[0]*depth, pb[1]+n[1]*depth], 4.05+lift),
                        ([pa[0]+n[0]*depth, pa[1]+n[1]*depth], 4.05+lift))
        for k in range(4):
            t = t0+(t1-t0)*k/3
            cx = seg[0][0]+(seg[1][0]-seg[0][0])*t + n[0]*(depth-0.4)
            cy = seg[0][1]+(seg[1][1]-seg[0][1])*t + n[1]*(depth-0.4)
            B.column(cx, cy, 0, 4.0, r=0.32)
    canopy("south", 0.08, 0.42)      # photo: south entrance canopy, west portion
    canopy("east", 0.86, 0.99, 2.6)  # photo: far (north) end of east facade
    # entrances: dark double doors under canopies
    B.door(faces["south"][0], faces["south"][1], 0.25, w=3.2, h0=0.1, h1=3.4, double=True, transom=False)
    B.door(faces["east"][0], faces["east"][1], 0.925, w=2.6, h0=0.1, h1=3.4, double=True, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "James F. Battin Federal Building (Courthouse & Federal Office Building)",
      GERS, B, [0.94, 0.92, 0.87, 1], [0.40, 0.40, 0.41, 1], [0.13, 0.17, 0.21, 1],
      EAVE, TOP,
      "Manual bespoke. NPS text/photos PDFs not digitized (placeholder); from 2025 Wikimedia south/east photo + City of Billings/JLG descriptions. 5 stories, white folded precast diamond panels, narrow vertical windows 30/14 bays, recessed dark-glass ground floor on columns, undulating entrance canopies, flat roof/penthouse. Overture footprint 83x38.5m and height 19.86m kept. Skybridge omitted. No generator, no photo textures.",
      texture="stucco")
