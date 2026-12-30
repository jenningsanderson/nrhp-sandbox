#!/usr/bin/env python3
"""MANUAL bespoke: Lee M. Ford House (90001215), Great Falls, 1908.
Read S7 + Photos pp.1,9 zoomed (all 10 pp. sheet; interiors/garage
pp.3,5,7). Evidence: massive 2.5-story pinkish-grey squared sandstone,
high foundation, pyramidal hip roof wide flared eaves, wide wood frieze
+ sawn corbels, matching hipped dormers (diamond leaded casements),
south gable bay stucco/mock half-timber, tall stone chimney west,
deep wrap porch west+part south, rounded corner, square cut-stone
columns/carved capitals, heavy stone-block railing, concave flared
shingle porch roof enclosing 2nd-floor balcony, east porte-cochere on
two massive stone columns, nearly-flat terneplate roof, oversize 1/1
windows flat stone arches/keystones, south bay windows beveled/leaded
upper sash, main entrance south under porch up stone steps.
Footprint OSM w867120753: L main block + SW porch protrusion; south
porch strip + porte-cochere built proud (photo), garage/pigeon house
are separate resources, not modeled. Overture ML height 6.78m ~ eave.
Plan x=east y=north m; glTF [x,h,-y]. No generator, no photo textures.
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
 {'gersId':'7846f20d-a408-4203-afab-6c702dfd45dd','version':2,
  'outline':[[-111.3005476,47.5098986],[-111.3002826,47.5098966],[-111.3002796,47.5100526],[-111.3002926,47.5100526],[-111.3002926,47.5100916],[-111.3004316,47.5100926],[-111.3004326,47.5100516],[-111.3004996,47.5100526],[-111.3005016,47.5099606],[-111.3005466,47.5099606],[-111.3005476,47.5098986]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "90001215", "7846f20d-a408-4203-afab-6c702dfd45dd"
EAVE, PEAK = 7.1, 10.6

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # main walls: footprint edges except SW porch edges 8,9
    for i in range(len(pts)):
        if i in (8, 9, 0): continue  # 0 south: bay part + recessed wall below
        a, bb = pts[i], pts[(i+1) % len(pts)]
        B.wall(a, bb, 0.9, "roof", 0, 0.04)          # high stone foundation
        B.wall(a, bb, EAVE, "wall", 0.9, 0)
        B.strip(a, bb, EAVE-0.55, EAVE-0.08, "trim", 0.10)   # wide wood frieze
        # sawn corbels under eave
        n, L = B.outward(a, bb)
        for k in range(max(2, int(L/1.15))):
            B.rect(a, bb, (k+0.5)/max(2,int(L/1.15)), 0.16, EAVE-0.95, EAVE-0.5,
                   mat="trim", trim=False, mullions=0)
    # south bay front (edge0 east part) + recessed south/west walls behind porch
    for a, bb in [([2.6, -9.65], [8.53, -9.73]), ([-7.9, -6.7], [2.6, -6.7]),
                  ([-7.94, -9.5], [-7.94, -2.65])]:
        B.wall(a, bb, 0.9, "roof", 0, 0.04); B.wall(a, bb, EAVE, "wall", 0.9, 0)
        B.strip(a, bb, EAVE-0.55, EAVE-0.08, "trim", 0.10)
    sw = ([-7.9, -6.7], [2.6, -6.7])
    # ---- pyramidal hip roof, south main block + lower north wing ----
    B.hip(-7.9, 8.6, -9.6, 7.5, EAVE, PEAK, 6.2, mat="roof", over=0.85)
    B.hip(-2.7, 7.8, 7.5, 11.9, EAVE-0.15, 9.7, 3.4, mat="roof", over=0.7)
    # south gable bay (east end of south face), ridge N-S, half-timber end
    B.gable(3.0, 8.9, -10.75, -2.0, EAVE+0.25, 10.45, axis="y", mat="roof",
            over=0.55, gable_mat="trim")
    sf = ([3.0, -9.62], [8.6, -9.62])
    gf = ([3.55, -10.78], [8.35, -10.78])  # gable face, proud of hip plane
    for t in (0.12, 0.88):  # mock half-timber verticals in gable
        B.rect(gf[0], gf[1], t, 0.18, EAVE+0.3, 8.6, mat="accent", trim=False, mullions=0)
    B.rect(gf[0], gf[1], 0.5, 1.7, 7.9, 9.2, mullions=1)  # attic pair
    # ---- hipped dormers S/W/E/N: box + hip cap + paired casement ----
    def dormer(cx, cy, face):
        # face: segment the dormer front sits on
        a, bb = face
        B.box("wall", cx-0.95, cx+0.95, cy-0.8, cy+0.8, 6.95, 8.75)
        B.hip(cx-0.95, cx+0.95, cy-0.8, cy+0.8, 8.75, 9.4, 0.75, mat="roof", over=0.28)
        B.rect(a, bb, 0.5, 1.25, 7.35, 8.55, mullions=1)
    dormer(-1.2, -8.95, ([-2.15, -9.78], [-0.25, -9.78]))       # south
    dormer(-7.35, 2.2, ([-8.33, 1.25], [-8.33, 3.15]))          # west
    dormer(7.85, 1.6, ([8.83, 0.65], [8.83, 2.55]))             # east
    dormer(2.5, 11.15, ([1.55, 11.98], [3.45, 11.98]))          # north (maid's)
    # ---- tall stone chimney, west elevation ----
    B.box("wall", -8.6, -7.6, -1.95, -0.85, 0, 11.55)
    B.box("trim", -8.75, -7.45, -2.1, -0.7, 11.35, 11.6)
    # ---- wrap porch: SW protrusion + south strip, rounded SW corner ----
    # porch floor / stone railing / columns / flared roof / balcony rail
    per = [(-11.32, -2.65), (-11.32, -8.2), (-10.55, -9.35), (-9.2, -9.72),
           (-7.9, -9.72), (-5.85, -9.72), (-3.65, -9.72), (2.6, -9.72)]  # west+south perimeter, rounded corner
    for i in range(len(per)-1):
        a, bb = list(per[i]), list(per[i+1])
        if i != 5:  # entrance gap in south railing
            B.wall(a, bb, 0.95, "wall", 0, 0.02)
            B.strip(a, bb, 0.95, 1.08, "trim", 0.08)
        B.strip(a, bb, 3.28, 3.52, "trim", 0.22)             # porch eave/fascia
    cols = [(-11.15, -2.9), (-11.15, -5.6), (-10.9, -8.35), (-9.35, -9.45),
            (-6.6, -9.5), (-3.6, -9.5), (-0.6, -9.5), (2.35, -9.5)]
    for (x, y) in cols:
        B.box("wall", x-0.34, x+0.34, y-0.34, y+0.34, 0, 3.3)
        B.box("trim", x-0.44, x+0.44, y-0.44, y+0.44, 2.95, 3.3)  # carved capital
    # concave flared porch roof: two-stage slabs west + south + corner fan
    B.roof_quad("roof", ([-11.65, -2.5], 3.5), ([-11.65, -9.0], 3.5),
                ([-8.0, -8.6], 4.35), ([-8.0, -2.6], 4.35))
    B.roof_quad("roof", ([-11.0, -10.05], 3.5), ([2.85, -10.05], 3.5),
                ([2.7, -6.65], 4.35), ([-8.0, -6.65], 4.35))
    B.roof_quad("roof", ([-11.65, -9.0], 3.5), ([-11.0, -10.05], 3.5),
                ([-8.0, -6.65], 4.35), ([-8.0, -8.6], 4.35))
    # balcony railing above porch roof (2nd floor, terneplate deck)
    for i in range(len(per)-1):
        a, bb = list(per[i]), list(per[i+1])
        B.strip(a, bb, 4.30, 4.58, "wall", 0.06)
    # entrance: south, under porch, stone steps through railing gap approx
    B.door(sw[0], sw[1], 0.30, w=1.25, h0=0.95, h1=3.15, double=True)
    B.steps([-7.9, -9.72], [2.6, -9.72], 0.30, w=2.2, top=0.95, n=4)
    # ---- east porte-cochere on two massive stone columns ----
    for y in (3.4, 7.6):
        B.box("wall", 11.7, 12.5, y-0.4, y+0.4, 0, 3.25)
        B.box("trim", 11.58, 12.62, y-0.52, y+0.52, 2.9, 3.25)
    B.box("roof", 8.4, 12.85, 2.7, 8.3, 3.25, 3.55)          # nearly-flat terneplate
    B.strip([8.6, 2.7], [12.85, 2.7], 3.05, 3.3, "trim", 0.05)
    ef = (pts[1], pts[2])  # east face
    B.door(ef[0], ef[1], 0.78, w=1.1, h0=0.85, h1=3.0, transom=False)
    B.steps(ef[0], ef[1], 0.78, w=1.6, top=0.85, n=2)        # high carriage step
    # ---- windows: oversize 1/1, flat stone arch/keystone (trim head) ----
    def win(a, bb, t, w=1.15, h0=1.55, h1=3.35):
        B.rect(a, bb, t, w, h0, h1, mullions=0)
        B.rect(a, bb, t, 0.24, h1+0.02, h1+0.34, mat="trim", trim=False, mullions=0)
    # south bay: ground bay window (3 lights) + 2nd single (photo p.1/9)
    for t in (0.30, 0.50, 0.70): win(sf[0], sf[1], t, 1.05, 1.35, 3.3)
    win(sf[0], sf[1], 0.5, 1.25, 4.35, 6.35)
    # south wall behind porch + 2nd floor above porch roof
    for t in (0.08, 0.55, 0.82): win(sw[0], sw[1], t)
    for t in (0.12, 0.42, 0.72): win(sw[0], sw[1], t, 1.25, 4.5, 6.4)
    # west face (edge7): ground + 2nd; west porch wall behind columns
    wf = (pts[7], pts[8])
    for t in (0.25, 0.62): win(wf[0], wf[1], t); win(wf[0], wf[1], t, 1.2, 4.4, 6.35)
    for t in (0.3, 0.7): win([-7.94, -2.65], [-7.94, -9.5], t)
    # east face: ground bay + singles, 2nd floor
    for t in (0.18, 0.42): win(ef[0], ef[1], t, 1.2, 1.4, 3.35)
    for t in (0.15, 0.38, 0.62, 0.86): win(ef[0], ef[1], t, 1.2, 4.4, 6.35)
    # north wing + recess faces (unseen, singly placed inference)
    nf = (pts[4], pts[5])
    for t in (0.25, 0.55, 0.85): win(nf[0], nf[1], t); win(nf[0], nf[1], t, 1.15, 4.4, 6.3)
    for i in (3, 5, 6):
        win(pts[i], pts[(i+1) % len(pts)], 0.5, 1.0, 1.6, 3.3)
        win(pts[i], pts[(i+1) % len(pts)], 0.5, 1.0, 4.4, 6.3)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Ford, Lee M., House", GERS, B,
        [0.72, 0.64, 0.58, 1], [0.30, 0.26, 0.23, 1], [0.18, 0.22, 0.26, 1],
        EAVE, 11.6,
        "Manual bespoke from S7+Photos pp.1,9: pinkish-grey sandstone 2.5st, "
        "pyramidal hip wide eaves/frieze/corbels, hipped dormers, south half-"
        "timber gable bay, wrap porch rounded corner stone columns/railing/"
        "flared roof/balcony, east porte-cochere, west stone chimney 11.6m. "
        "Eave 7.1m (Overture ML 6.78m), peak 10.6m photo ratio. No generator, "
        "no photo textures.",
        texture="ashlar")
