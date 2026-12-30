#!/usr/bin/env python3
"""MANUAL bespoke: Cascade County Courthouse (80002401), Great Falls, 1901-03.
Read nomination S7 + Photos pp.1,3,5,7,9,13,17 (south/west/north/east
elevations, portico detail). Evidence: grey sandstone, 150ft E-W x 110ft N-S
(footprint 44.9x32.6m matches), main entrance south with stairs to marble
columned portico, large entrances each side, copper-domed tower surmounted
by Statue of Justice 135ft (41.1m) above grade, French Renaissance.
Photos: 3 stories (rusticated ground, tall piano nobile, arched top floor),
projecting corner + central pavilions, heavy cornice, balustraded flat roof
(NOT mansard), 4 Ionic portico columns with curved balcony, square tower
base, colonnaded drum, ribbed dome, statue. Cornice height OCR-illegible in
text ('k$ feet 6 inches'); 19.2m by photo proportion vs 41.1m statue top.
Overture ML height 10.34m rejected (below top-floor windows in photos).
Local: u east, v north, origin footprint centroid. Accent=copper verdigris;
windows/doors use dark 'roof' material so dome/statue can be copper.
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
 {'gersId':'88d4d0ef-0481-419f-a1db-1403fa2f2cd7','version':2,
  'outline':[[-111.2996225,47.5082436],[-111.3002193,47.5082481],[-111.3002242,47.5079529],[-111.2996274,47.5079484],[-111.2996225,47.5082436]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "80002401", "88d4d0ef-0481-419f-a1db-1403fa2f2cd7"
EU = (0.9998, -0.011); EV = (0.011, 0.9998)  # south edge pts2->pts3 direction
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
W, D = 22.44, 16.3          # half width/depth (44.9 x 32.6 m)
CORNICE, TOTAL = 19.2, 41.1
def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = (0, 0); g = B.g
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def box(mat, uc, vc, du, dv, h0, h1):
        c = T(uc, vc); yaw = math.atan2(-EU[1], EU[0])
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [du, h1-h0, dv], yaw=yaw)
    # main walls + projecting pavilions (corners + centres, 0.55m)
    faces = {"S": seg(-W, -D, W, -D), "N": seg(W, D, -W, D),
             "E": seg(W, -D, W, D), "W": seg(-W, D, -W, -D)}
    for a, bb in faces.values():
        B.wall(a, bb, CORNICE, "wall", 0, 0)
        B.strip(a, bb, 0, 1.1, "trim", 0.10)          # plinth
        B.strip(a, bb, 5.0, 5.45, "trim", 0.14)       # floor bands
        B.strip(a, bb, 11.6, 12.05, "trim", 0.14)
        B.strip(a, bb, 17.0, 17.5, "wall", 0.22)      # entablature
        B.strip(a, bb, 17.5, 18.1, "trim", 0.38)      # cornice steps
        B.strip(a, bb, 18.1, CORNICE, "wall", 0.55)
    pav = []  # (face, centre along face, width)
    for fc, centres, wid in [("S", (-18.4, 18.4), 8.0), ("N", (-18.4, 18.4), 8.0),
                             ("S", (0,), 13.0), ("N", (0,), 11.0),
                             ("E", (-12.6, 0, 12.6), 7.4), ("W", (-12.6, 0, 12.6), 7.4)]:
        for c in centres: pav.append((fc, c, wid))
    for fc, c, wid in pav:
        if fc == "S": box("wall", c, -D-0.28, wid, 0.56, 0, 17.0)
        if fc == "N": box("wall", c, D+0.28, wid, 0.56, 0, 17.0)
        if fc == "E": box("wall", W+0.28, c, 0.56, wid, 0, 17.0)
        if fc == "W": box("wall", -W-0.28, c, 0.56, wid, 0, 17.0)
    # window helper on a face at given offset, positions along face axis
    def face_seg(fc, off):
        if fc == "S": return seg(-W, -D-off, W, -D-off)
        if fc == "N": return seg(W, D+off, -W, D+off)
        if fc == "E": return seg(W+off, -D, W+off, D)
        return seg(-W-off, D, -W-off, -D)
    def at(fc, pos):  # pos along u (S/N) or v (E/W) -> t on face_seg
        if fc == "S": return (pos+W)/(2*W)
        if fc == "N": return (W-pos)/(2*W)
        if fc == "E": return (pos+D)/(2*D)
        return (D-pos)/(2*D)
    def windows(fc, positions, off=0.56):
        a, bb = face_seg(fc, off)
        for p in positions:
            B.arch(a, bb, at(fc, p), 1.25, 12.9, 16.3, mat="roof", keystone=True)
            B.rect(a, bb, at(fc, p), 1.3, 6.4, 10.9, mat="roof", mullions=1)
            B.rect(a, bb, at(fc, p), 1.15, 1.7, 4.3, mat="roof", mullions=0)
    # pavilion groups of 3 (photos pp.3,13) + recessed pairs between
    for fc in ("S", "N"):
        for c in (-18.4, 18.4): windows(fc, [c-2.4, c, c+2.4])
        for c in (-10.6, 10.6): windows(fc, [c-1.5, c+1.5], off=0.0)
    windows("S", [-4.2, 4.2])            # behind portico
    windows("N", [-3.4, 3.4])
    for fc in ("E", "W"):
        for c in (-12.6, 0, 12.6): windows(fc, [c-2.2, c, c+2.2])
        for c in (-6.3, 6.3): windows(fc, [c], off=0.0)
    # north central tall stair arch (photo p.9)
    a, bb = face_seg("N", 0.56); B.arch(a, bb, 0.5, 2.4, 6.2, 16.2, mat="roof")
    # entrances each side (text) + steps; south is main, under portico
    for fc in ("E", "W", "N"):
        a, bb = face_seg(fc, 0.56)
        B.door(a, bb, 0.5, w=2.2, h0=0.55, h1=4.4, double=True, transom=True)
        B.poly(a, bb, 0.5, 2.22, [(-.5,0.6),(.5,0.6),(.5,4.35),(-.5,4.35)], "roof", 0.11)
        B.steps(a, bb, 0.5, w=3.4, top=0.55, n=3)
    a, bb = face_seg("S", 0.56)
    B.door(a, bb, 0.5, w=2.6, h0=0.55, h1=4.6, double=True, transom=True)
    B.poly(a, bb, 0.5, 2.62, [(-.5,0.6),(.5,0.6),(.5,4.55),(-.5,4.55)], "roof", 0.11)
    # south portico: podium, curved-approx balcony, 4 marble columns, entablature
    box("trim", 0, -D-1.5, 11.5, 3.0, 0, 0.55)
    B.steps(a, bb, 0.5, w=5.0, top=0.55, n=3)
    box("trim", 0, -D-1.35, 11.0, 2.7, 4.95, 5.35)          # balcony slab
    for u in (-4.6, -1.55, 1.55, 4.6):
        p = T(u, -D-2.25); B.column(p[0], p[1], 5.35, 11.55, r=0.42, mat="trim")
    box("trim", 0, -D-1.35, 11.4, 3.0, 11.55, 12.35)        # entablature
    for i in range(17):                                       # balcony balusters
        p = T(-5.0+i*0.625, -D-2.62); B.column(p[0], p[1], 5.35, 6.15, r=0.07, mat="trim", square=True)
    box("trim", 0, -D-2.62, 10.6, 0.16, 6.15, 6.32)
    # flat roof + balustrade parapet + corner urns
    g.quad("roof", P(T(-W, -D), 18.9), P(T(W, -D), 18.9), P(T(W, D), 18.9),
           P(T(-W, D), 18.9), u=8, v=6, normal=[0, 1, 0])
    for fc in ("S", "N", "E", "W"):
        a, bb = face_seg(fc, 0.30)
        B.strip(a, bb, 19.95, 20.15, "trim", 0.05)
        L = 2*W if fc in "SN" else 2*D; n = int(L/1.6)
        for i in range(n+1):
            t = i/n; x = a[0]+(bb[0]-a[0])*t; y = a[1]+(bb[1]-a[1])*t
            B.column(x, y, CORNICE, 19.95, r=0.09, mat="trim", square=True)
    for u, v in [(-W, -D), (W, -D), (W, D), (-W, D)]:
        p = T(u, v); B.column(p[0], p[1], CORNICE, 20.7, r=0.34, mat="trim")
        g.cone("accent", [p[0], 20.7, -p[1]], 0.42, 0.8, segments=10)
    # shallow roof slope rising behind balustrade to tower platform (photo p.13)
    lo=[T(-W+1.6,-D+1.6),T(W-1.6,-D+1.6),T(W-1.6,D-1.6),T(-W+1.6,D-1.6)]
    hi=[T(-8.6,-8.6),T(8.6,-8.6),T(8.6,8.6),T(-8.6,8.6)]
    for k in range(4):
        g.quad("roof",P(lo[k],19.25),P(lo[(k+1)%4],19.25),P(hi[(k+1)%4],20.5),P(hi[k],20.5),u=6,v=2)
    # central tower: square base, arched openings, corner piers
    box("wall", 0, 0, 11.5, 11.5, 18.9, 23.6)
    box("trim", 0, 0, 12.3, 12.3, 23.2, 23.75)
    for fc, off in [("S", -5.76), ("N", 5.76)]:
        a, bb = seg(-5.75, off, 5.75, off) if fc == "S" else seg(5.75, off, -5.75, off)
        for t in (0.28, 0.5, 0.72): B.arch(a, bb, t, 1.5, 20.0, 22.9, mat="roof")
    for fc, off in [("E", 5.76), ("W", -5.76)]:
        a, bb = seg(off, -5.75, off, 5.75) if fc == "E" else seg(off, 5.75, off, -5.75)
        for t in (0.28, 0.5, 0.72): B.arch(a, bb, t, 1.5, 20.0, 22.9, mat="roof")
    for u, v in [(-5.4, -5.4), (5.4, -5.4), (5.4, 5.4), (-5.4, 5.4)]:
        box("trim", u, v, 1.1, 1.1, 18.9, 24.6)
        p = T(u, v); g.cone("accent", [p[0], 24.6, -p[1]], 0.55, 1.1, segments=8)
    # colonnaded drum + ribbed copper dome + lantern + Statue of Justice
    g.cylinder("trim", [0, 23.75, 0], 4.85, 0.55, segments=24)
    g.cylinder("roof", [0, 24.3, 0], 4.35, 4.1, segments=24)     # dark openings core
    for i in range(12):
        ang = 2*math.pi*i/12; x, y = 4.62*math.cos(ang), 4.62*math.sin(ang)
        B.column(x, y, 24.3, 28.4, r=0.24, mat="trim", square=True)
    g.cylinder("trim", [0, 28.4, 0], 5.0, 0.6, segments=24)
    g.sphere("accent", [0, 29.0, 0], 4.95, y_scale=1.42, segments=20, rings=10)
    for h, r in [(30.6, 4.78), (32.6, 4.05), (34.4, 2.95)]:       # dome ribs/rings
        g.cylinder("accent", [0, h, 0], r, 0.22, segments=28)
    g.cylinder("accent", [0, 35.6, 0], 1.05, 1.5, segments=14)   # lantern
    g.cone("accent", [0, 37.1, 0], 1.25, 1.0, segments=14)
    # statue: robed figure, raised arm with scales (abstract, to 41.1m text height)
    g.cylinder("accent", [0, 38.0, 0], 0.62, 0.35, segments=10)
    g.cylinder("accent", [0, 38.35, 0], 0.42, 2.15, segments=10, radius_top=0.24)
    g.sphere("accent", [0, 40.75, 0], 0.30, y_scale=1.15, segments=12, rings=8)
    g.box("accent", [0.62, 40.35, 0], [1.15, 0.13, 0.13], yaw=0.5)  # raised arm/scales bar
    g.box("accent", [-0.55, 39.7, 0], [0.13, 1.1, 0.13], yaw=0)    # sword
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Cascade County Courthouse", GERS, B,
      [0.82, 0.80, 0.74, 1], [0.30, 0.31, 0.32, 1], [0.34, 0.54, 0.47, 1],
      CORNICE, TOTAL,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9,13,17 viewed. Grey sandstone "
      "150x110ft (footprint matches), 3 stories, pavilions, 4-column marble south "
      "portico, balustraded flat roof, copper dome+Statue of Justice to 135ft/41.1m "
      "(text); cornice 19.2m by photo proportion (text OCR illegible), Overture ML "
      "10.34m rejected. No generator, no photo textures.", texture="ashlar")
