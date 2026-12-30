#!/usr/bin/env python3
"""MANUAL bespoke: Charles E. Conrad Mansion (75001083), Kalispell, 1895.
Read nomination S7 + Photos pp.1,3 (p.1 north front through trees/stone gate
piers, broad shingled porch roof, dormers, stone chimney; p.3 side/gable
view, big native-stone chimneys, projecting gabled bay; white trailer at
right of p.1 is separate, NOT modeled). Evidence: early Norman, wood-shingled
frame, 3 stories + basement, native stone foundation, cedar shingle siding
with brown stain traces + shingle roof, steep gable roof forming third floor,
4 dormers (2 east, 2 north), diamond leaded lights on ~half the windows,
2 bay windows east + 1 west, 4 large native stone chimneys (SE, SW, east,
north), 3 arched-entrance hardwood doors (NE, SE, SW), balcony from each of
2 north dormers over large formal front porch along entire north side.
Footprint (OSM) rotated rectangle 16.3x29.5m, long axis NNW-SSE: north short
side = porch frontage, east/west long sides. Used as outer extent (porch
inside north edge). Eave 7.2m (Overture ML 6.90m ~eave), ridge 13.8m,
chimneys 14.3m by photo proportion. Local: u east-ish across, v north-ish
along long axis; T() maps to footprint plan metres.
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
 {'gersId':'0ba8c52a-5b02-49bf-a805-0a1777b49666','version':2,
  'outline':[[-114.3030604,48.1968436],[-114.3031557,48.1971031],[-114.3033695,48.1970683],[-114.3032838,48.1968347],[-114.3031903,48.19685],[-114.3031808,48.196824],[-114.3030604,48.1968436]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "75001083", "0ba8c52a-5b02-49bf-a805-0a1777b49666"
EU = (0.970, 0.242); EV = (-0.242, 0.970)   # across / along, from footprint edges
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
U, VS, VN = 8.0, -14.2, 14.2                # half-width, south/north ends
EAVE, RIDGE, TOTAL = 7.2, 13.8, 14.3
def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = T(0, 0); g = B.g
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def box(mat, uc, vc, du, dv, h0, h1):
        c = T(uc, vc); yaw = math.atan2(-EU[1], EU[0])
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [du, h1-h0, dv], yaw=yaw)
    # main block walls (north wall set back for porch: v=10.6), stone foundation
    faces = {"E": seg(U, VS, U, 10.6), "W": seg(-U, 10.6, -U, VS),
             "S": seg(-U, VS, U, VS), "N": seg(U, 10.6, -U, 10.6)}
    for a, bb in faces.values():
        B.wall(a, bb, EAVE, "wall", 0, 0)
        B.strip(a, bb, 0, 1.25, "trim", 0.12)          # native stone foundation
        B.strip(a, bb, 3.95, 4.15, "trim", 0.07)       # floor band
        B.strip(a, bb, EAVE-0.35, EAVE, "trim", 0.16)  # eave trim
    # steep gable roof, ridge along v, overhang; gable ends N/S in shingle wall
    ov = 0.45
    for s in (1, -1):
        a, bb = T(s*(U+ov), VS-ov), T(s*(U+ov), VN-ov+0.4)
        # roof plane from eave edge to ridge (ridge stops at north gable v=10.6+ov)
        g.quad("roof", P(T(s*(U+ov), VS-ov), EAVE), P(T(s*(U+ov), 11.05), EAVE),
               P(T(0, 11.05), RIDGE), P(T(0, VS-ov), RIDGE), u=8, v=3)
    for v, sgn in [(VS, -1), (10.6, 1)]:               # gable triangles
        g.triangle("wall", P(T(-U, v), EAVE), P(T(U, v), EAVE), P(T(0, v), RIDGE))
    box("roof", 0, (VS+11.05)/2, 0.5, 11.05-VS+0.9, RIDGE-0.12, RIDGE+0.08)  # ridge cap
    # north porch across entire north side (text): stone piers, shingled shed/hip roof
    box("wall", 0, 12.4, 16.4, 3.7, 0, 0.4)            # porch floor
    for u in (-7.6, -4.6, -1.6, 1.6, 4.6, 7.6):
        box("trim", u, 13.95, 0.7, 0.7, 0.4, 1.1); box("wall", u, 13.95, 0.42, 0.42, 1.1, 3.55)
    # porch roof: broad sloping shingle plane + hip ends
    g.quad("roof", P(T(-U-0.5, VN+0.3), 3.75), P(T(U+0.5, VN+0.3), 3.75),
           P(T(U+0.5, 10.4), 5.6), P(T(-U-0.5, 10.4), 5.6), u=6, v=2)
    for s in (1, -1):
        g.triangle("roof", P(T(s*(U+0.5), VN+0.3), 3.75), P(T(s*(U+0.5), 10.4), 5.6),
                   P(T(s*(U+0.5), 10.4), 3.75))
        a, bb = seg(s*(U+0.02), VN, s*(U+0.02), 10.6)  # porch side wall return
        B.wall(a, bb, 3.75, "wall", 0.4, 0)
    # porte-cochere hint west end of porch (photo p.1 broad roof at left)
    box("trim", -7.6, 12.4, 0.7, 0.7, 0.4, 3.55)
    # north gable dormers x2 with balconies over porch (text)
    a, bb = seg(U, 10.6, -U, 10.6)
    for u in (-3.4, 3.4):
        t = (U-u)/(2*U)
        B.rect(a, bb, t, 1.5, 8.1, 10.7, mullions=1)   # dormer window in gable
        B.arch(a, bb, t, 1.1, 10.85, 12.1)             # arched light above
        box("trim", u, 11.55, 2.5, 1.9, 7.85, 8.05)    # balcony slab
        for du in (-1.1, -0.55, 0, 0.55, 1.1):
            p = T(u+du, 12.42); B.column(p[0], p[1], 8.05, 8.95, r=0.05, mat="trim", square=True)
        box("trim", u, 12.42, 2.5, 0.12, 8.95, 9.08)   # balcony rail
    # east dormers x2 in east roof slope (text): gabled, diamond lights
    def dormer_east(v):
        # front face on east slope, facing east (+u)
        uc = 6.0
        box("wall", uc, v, 2.6, 2.1, 7.6, 10.6)
        for s in (1, -1):  # gable cap slabs, ridge along u
            g.quad("roof", P(T(uc+1.55, v+s*1.2), 10.6), P(T(uc-1.55, v+s*1.2), 10.6),
                   P(T(uc-1.55, v), 11.8), P(T(uc+1.55, v), 11.8), u=2, v=1)
        g.triangle("wall", P(T(uc+1.32, v-1.05), 10.6), P(T(uc+1.32, v+1.05), 10.6),
                   P(T(uc+1.32, v), 11.8))
        a, bb = seg(uc+1.32, v-0.95, uc+1.32, v+0.95)
        B.c = T(0, v); B.rect(a, bb, 0.5, 1.3, 8.15, 10.35, mullions=1); B.c = T(0, 0)
    dormer_east(-6.5); dormer_east(4.5)
    # bay windows: 2 east, 1 west (text) - 2-story projecting, hip caps
    def bay(side, v):
        uc = side*(U+0.55)
        box("wall", uc, v, 1.15, 3.6, 0.4, 6.55)
        box("trim", uc, v, 1.3, 3.8, 0.4, 1.25)
        # hip cap
        lo = [T(uc-0.75, v-2.0), T(uc+0.75, v-2.0), T(uc+0.75, v+2.0), T(uc-0.75, v+2.0)]
        hi = [T(uc, v-1.1), T(uc, v+1.1)]
        g.quad("roof", P(lo[1], 6.55), P(lo[2], 6.55), P(hi[1], 7.45), P(hi[0], 7.45), u=2, v=1)
        g.quad("roof", P(lo[3], 6.55), P(lo[0], 6.55), P(hi[0], 7.45), P(hi[1], 7.45), u=2, v=1)
        g.triangle("roof", P(lo[2], 6.55), P(lo[3], 6.55), P(hi[1], 7.45))
        g.triangle("roof", P(lo[0], 6.55), P(lo[1], 6.55), P(hi[0], 7.45))
        a, bb = seg(side*(U+1.13), v-1.8, side*(U+1.13), v+1.8)
        if side < 0: a, bb = bb, a
        for h0, h1 in [(1.7, 3.7), (4.6, 6.3)]:
            B.rect(a, bb, 0.5, 2.3, h0, h1, mullions=2)
    bay(1, -7.5); bay(1, 5.5); bay(-1, -1.0)
    # 4 large native stone chimneys: SE, SW, east, north (text)
    def chimney(uc, vc, w=1.8, top=TOTAL):
        box("roof", uc, vc, w, w, 0, top)
        box("trim", uc, vc, w+0.35, w+0.35, top-0.35, top-0.05)
        box("accent", uc, vc, w-0.5, w-0.5, top-0.05, top)
    chimney(U-0.4, VS+1.2)          # SE
    chimney(-U+0.4, VS+1.2)         # SW
    chimney(U+0.35, -0.8, w=2.0)    # east external stack (photo p.3)
    chimney(0, 9.6, w=1.6)          # north, at ridge near gable
    # fenestration: east/west long sides, diamond-light mullions
    def side_windows(side, vs):
        a, bb = seg(side*U, VS, side*U, 10.6)
        if side < 0: a, bb = seg(-U, 10.6, -U, VS)
        for v in vs:
            t = (v-VS)/(10.6-VS) if side > 0 else (10.6-v)/(10.6-VS)
            B.rect(a, bb, t, 1.25, 1.75, 3.75, mullions=1)
            B.rect(a, bb, t, 1.25, 4.65, 6.65, mullions=1)
    side_windows(1, [-12.3, -3.6, 0.9, 8.6])
    side_windows(-1, [-11.5, -6.0, 3.8, 8.4])
    # south gable windows + SE/SW arched doors; north wall windows + NE door
    a, bb = seg(-U, VS, U, VS)
    for u in (-3.6, 0, 3.6):
        t = (u+U)/(2*U)
        B.rect(a, bb, t, 1.3, 4.65, 6.65, mullions=1)
        B.rect(a, bb, t, 1.15, 8.3, 10.5, mullions=1)
    B.arch(a, bb, 0.5, 1.2, 11.0, 12.6)
    for u in (-6.3, 6.3):  # SW / SE doors under arched entrances (text)
        t = (u+U)/(2*U)
        B.arch(a, bb, t, 1.9, 0.4, 3.9, mat="trim")
        B.door(a, bb, t, w=1.25, h0=0.4, h1=3.15, double=False, transom=True)
        B.steps(a, bb, t, w=2.2, top=0.4, n=2)
    a, bb = seg(U, 10.6, -U, 10.6)
    for u in (-5.8, -1.2, 1.2):
        B.rect(a, bb, (U-u)/(2*U), 1.35, 1.8, 3.8, mullions=1)
        B.rect(a, bb, (U-u)/(2*U), 1.35, 4.65, 6.65, mullions=1)
    B.arch(a, bb, (U-6.2)/(2*U), 1.9, 0.4, 3.9, mat="trim")   # NE door
    B.door(a, bb, (U-6.2)/(2*U), w=1.25, h0=0.4, h1=3.15, double=False, transom=True)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Conrad, Charles E., Mansion", GERS, B,
      [0.56, 0.45, 0.34, 1], [0.37, 0.31, 0.25, 1], [0.16, 0.20, 0.24, 1],
      EAVE, TOTAL,
      "Manual bespoke from S7+Photos pp.1,3 viewed. Early Norman wood-shingle "
      "mansion, brown-stained cedar, steep gable third floor, 2 east + 2 north "
      "dormers with balconies over full-width north porch, 2 east + 1 west bays, "
      "4 native stone chimneys (SE/SW/east/north), arched NE/SE/SW doors, stone "
      "foundation. Eave 7.2m (ML 6.90), ridge 13.8m, chimneys 14.3m. Trailer in "
      "photo not modeled. No generator, no photo textures.", texture="clapboard")
