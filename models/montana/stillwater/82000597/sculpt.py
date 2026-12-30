#!/usr/bin/env python3
"""MANUAL bespoke: Norton, W. H., House, Columbus (82000597), 1899.
Read Section 7 + Photos PDF pp.1,3 (captions 2,4; pp.5-10 interior/detail).
Evidence: 2-story brick bearing-wall residence on native stone foundation,
south/front facade w/ centrally located 2-story wooden porch (shaped posts,
railings+turned spindles both levels, 2nd-story door to balcony, decorative
bracketing), wood-shingled roof = gabled form set in modified Mansard,
2 gable dormers at eave line on east AND west sides w/ delicate cut-outs in
dormer gables, tall 2/2 windows in low arched heads (double brick headers),
corbelled brick chimneys centrally on east+west walls projecting above roof
between dormers, third smaller chimney on east wall of projecting wing,
rectangular main block + rectangular 1-story hip-roof wing on north end
(kitchen/pantry/bath/enclosed porch). Photo p.1 looking NW: front gable,
porch ~half front width, mansard sides, wing rear-right lower.
FOOTPRINT FLAG (MAJOR): matched Overture polygon is the Stillwater County
Courthouse itself (named so in Overture, 31x26 m, provisional/low) - the
house stands on the courthouse grounds at the NW corner of the block.
Model is the HOUSE ONLY (main 9.0 x 11.5 m + north wing 7.0 x 4.5 m by
photo proportion), placed at NW portion of footprint, front SSW aligned
to courthouse grid; courthouse mass NOT modeled. Heights: eave/mansard
spring 6.0, front gable peak 9.7, chimneys 10.3 (manifest 6.22/12.32 are
courthouse ML values, rejected).
Local: u east(+), v north(+); origin at house main-block center, offset
to NW of footprint centroid.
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
 {'gersId':'fa0c2d6d-f0c9-4a25-b19a-8b9430468138','version':2,
  'outline':[[-109.2536889,45.6410768],[-109.2537795,45.6410986],[-109.2538524,45.6409437],[-109.2537098,45.6409109],[-109.2537178,45.640894],[-109.2536197,45.6408714],[-109.2536125,45.6408868],[-109.2535245,45.6408665],[-109.2534509,45.6410231],[-109.2534558,45.6410248],[-109.2536889,45.6410768]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "82000597", "fa0c2d6d-f0c9-4a25-b19a-8b9430468138"
EU = (0.949, -0.314)   # house east (ESE, courthouse grid)
EV = (0.314, 0.949)    # house north (NNE)
ORG = (-8.0, 6.5)      # NW portion of courthouse footprint
def T(u, v): return [ORG[0]+u*EU[0]+v*EV[0], ORG[1]+u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
W, D = 4.5, 5.75       # main half width/depth
EAVE, PEAK = 6.0, 9.7

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = T(0, 0)  # outward reference = house center, not courthouse centroid
    yaw = math.atan2(-EU[1], EU[0])
    def box(mat, u, v, w, d, h0, h1):
        c = T(u, v); g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=yaw)
    def quad_uv(mat, pts_uv_h):
        p = [P(T(u, v), h) for u, v, h in pts_uv_h]
        g.quad(mat, p[0], p[1], p[2], p[3], u=3, v=2)
    # --- main block walls, stone foundation ---
    faces = {"front": S(-W, -D, W, -D), "east": S(W, -D, W, D),
             "rear": S(W, D, -W, D), "west": S(-W, D, -W, -D)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.7, "trim", 0.08)       # native stone foundation
        B.strip(seg[0], seg[1], EAVE-0.32, EAVE, "trim", 0.14)  # eave cornice
    # --- modified mansard: steep frustum inset 1.7 to 8.3, shallow cap to ridge ---
    ins, mh = 1.7, 8.3
    lo = [(-W-0.25, -D-0.25), (W+0.25, -D-0.25), (W+0.25, D+0.25), (-W-0.25, D+0.25)]
    hi = [(-W+ins, -D+ins), (W-ins, -D+ins), (W-ins, D-ins), (-W+ins, D-ins)]
    for k in range(4):
        a, bb = lo[k], lo[(k+1) % 4]; c, d = hi[(k+1) % 4], hi[k]
        quad_uv("roof", [(a[0], a[1], EAVE), (bb[0], bb[1], EAVE), (c[0], c[1], mh), (d[0], d[1], mh)])
    # shallow upper roof: ridge along v at PEAK-0.5
    quad_uv("roof", [(W-ins, -D+ins, mh), (W-ins, D-ins, mh), (0, D-ins-0.6, PEAK-0.5), (0, -D+ins+0.6, PEAK-0.5)])
    quad_uv("roof", [(-W+ins, D-ins, mh), (-W+ins, -D+ins, mh), (0, -D+ins+0.6, PEAK-0.5), (0, D-ins-0.6, PEAK-0.5)])
    # --- front gable set in mansard (south): brick gable wall + roof cheeks ---
    g.triangle("wall", P(T(-3.1, -D), EAVE), P(T(3.1, -D), EAVE), P(T(0, -D), PEAK))
    B.strip(faces["front"][0], faces["front"][1], EAVE-0.05, EAVE+0.18, "trim", 0.10)
    for s in (-1, 1):  # gable roof planes running back to upper ridge
        quad_uv("roof", [(s*3.35, -D-0.3, EAVE+0.1), (0, -D-0.3, PEAK+0.12),
                         (0, -0.5, PEAK-0.35), (s*2.6, -0.5, mh+0.15)])
    # gable window (balcony door below is on porch axis; small attic window)
    f = faces["front"]
    B.rect(f[0], f[1], 0.5, 0.85, 7.0, 8.6, mullions=0)
    B.disc(f[0], f[1], 0.5, 0.5, 9.05, mat="trim", off=0.09, ring=False)
    # --- dormers: 2 east + 2 west at eave line, gable roofs, cut-out trim ---
    def dormer(side, vpos):
        uface = side*(W+0.18)
        seg = S(uface, vpos-0.75, uface, vpos+0.75) if side > 0 else S(uface, vpos+0.75, uface, vpos-0.75)
        B.wall(seg[0], seg[1], 7.85, "trim", EAVE-0.15, 0)
        B.rect(seg[0], seg[1], 0.5, 0.85, EAVE+0.15, 7.55, mullions=0)
        # triangular gablet + cut-out disc
        g.triangle("trim", P(T(uface, vpos-0.85), 7.85), P(T(uface, vpos+0.85), 7.85),
                   P(T(uface, vpos), 8.65))
        B.disc(seg[0], seg[1], 0.5, 0.34, 8.12, mat="accent", off=0.08)
        for s in (-1, 1):  # dormer roof cheeks back into mansard
            quad_uv("roof", [(uface, vpos+s*0.95, 7.8), (uface, vpos, 8.72),
                             (side*(W-1.5), vpos, 8.55), (side*(W-1.5), vpos+s*0.95, 7.65)])
        for s in (-1, 1):  # cheeks
            seg2 = S(uface, vpos+s*0.75, side*(W-1.4), vpos+s*0.75)
            B.wall(seg2[0], seg2[1], 7.7, "trim", EAVE-0.1, 0)
    for side in (-1, 1):
        for vpos in (-3.1, 3.1):
            dormer(side, vpos)
    # --- chimneys: corbelled, central east+west between dormers; wing chimney ---
    for side in (-1, 1):
        box("wall", side*(W-0.15), 0, 0.95, 1.15, EAVE, 10.3)
        box("wall", side*(W-0.15), 0, 1.12, 1.32, 9.55, 9.8)
        box("trim", side*(W-0.15), 0, 1.08, 1.28, 10.05, 10.3)
    # --- north 1-story wing, hip roof ---
    wu, wv0, wv1, wh = 3.5, D-0.2, D+4.3, 3.5
    for seg in [S(wu, wv0, wu, wv1), S(wu, wv1, -wu, wv1), S(-wu, wv1, -wu, wv0)]:
        B.wall(seg[0], seg[1], wh, "wall")
        B.strip(seg[0], seg[1], 0, 0.6, "trim", 0.07)
    # hip roof over wing (uv version)
    lo2 = [(-wu-0.3, wv0), (wu+0.3, wv0), (wu+0.3, wv1+0.3), (-wu-0.3, wv1+0.3)]
    ridge = [(-1.6, (wv0+wv1)/2), (1.6, (wv0+wv1)/2)]
    quad_uv("roof", [(lo2[3][0], lo2[3][1], wh), (lo2[2][0], lo2[2][1], wh),
                     (ridge[1][0], ridge[1][1], 5.3), (ridge[0][0], ridge[0][1], 5.3)])
    quad_uv("roof", [(lo2[1][0], lo2[1][1], wh), (lo2[0][0], lo2[0][1], wh),
                     (ridge[0][0], ridge[0][1], 5.3), (ridge[1][0], ridge[1][1], 5.3)])
    for k, r in ((2, ridge[1]), (3, ridge[0])):
        pass
    g.triangle("roof", P(T(*lo2[2]), wh), P(T(*lo2[1]), wh), P(T(*ridge[1]), 5.3))
    g.triangle("roof", P(T(*lo2[0]), wh), P(T(*lo2[3]), wh), P(T(*ridge[0]), 5.3))
    box("wall", wu-0.1, wv1-1.2, 0.75, 0.85, wh, 6.1)   # smaller wing chimney, east wall
    box("trim", wu-0.1, wv1-1.2, 0.92, 1.02, 5.85, 6.1)
    # wing windows + enclosed porch hint on east
    eseg = S(wu, wv0, wu, wv1)
    B.arch(eseg[0], eseg[1], 0.35, 0.95, 1.1, 2.9)
    B.door(eseg[0], eseg[1], 0.78, w=0.95, h0=0.15, h1=2.5, transom=False)
    nseg = S(wu, wv1, -wu, wv1)
    for t in (0.3, 0.7):
        B.arch(nseg[0], nseg[1], t, 0.95, 1.1, 2.9)
    # --- fenestration main block: tall arched 2/2 windows ---
    for u in (-3.3, 3.3):
        B.arch(f[0], f[1], (u+W)/(2*W), 1.05, 1.15, 3.55)
        B.arch(f[0], f[1], (u+W)/(2*W), 1.0, 4.15, 5.95)
    B.door(f[0], f[1], 0.5, w=1.15, h0=0.7, h1=3.15, transom=True)       # front entry
    B.door(f[0], f[1], 0.5, w=1.0, h0=3.85, h1=6.0, transom=False)       # balcony door
    for name in ("east", "west"):
        seg = faces[name]
        for vpos in (-3.6, 0, 3.6):
            t = (vpos+D)/(2*D) if name == "east" else (D-vpos)/(2*D)
            B.arch(seg[0], seg[1], t, 1.0, 1.15, 3.5)
            if vpos != 0:
                B.arch(seg[0], seg[1], t, 0.95, 4.15, 5.9)
    r = faces["rear"]
    for u in (-2.8, 2.8):
        B.arch(r[0], r[1], (W-u)/(2*W), 1.0, 4.15, 5.9)
    # --- 2-story wooden front porch, central, turned posts/spindles/brackets ---
    pu, pv = 2.75, -D-1.85
    box("trim", 0, (pv-D)/2, 2*pu+0.3, 2.0, 0.45, 0.68)         # porch deck
    box("trim", 0, (pv-D)/2, 2*pu+0.3, 2.0, 3.55, 3.78)         # balcony floor
    # porch hip roof
    lo3 = [(-pu-0.35, pv-0.3), (pu+0.35, pv-0.3), (pu+0.35, -D+0.15), (-pu-0.35, -D+0.15)]
    box("trim", 0, (pv-D)/2, 2*pu+0.55, 2.15, 6.28, 6.48)  # porch entablature slab
    post_us = (-pu+0.15, -0.95, 0.95, pu-0.15)
    for u in post_us:
        c = T(u, pv+0.12); B.column(c[0], c[1], 0.68, 3.55, r=0.10, mat="trim")
        B.column(c[0], c[1], 3.78, 6.35, r=0.09, mat="trim")
        box("trim", u, pv+0.12, 0.5, 0.12, 3.05, 3.55)   # bracket block
        box("trim", u, pv+0.12, 0.46, 0.12, 5.9, 6.35)
    for u in (-pu+0.15, pu-0.15):  # side posts at wall
        c = T(u, -D-0.25); B.column(c[0], c[1], 0.68, 3.55, r=0.10, mat="trim")
        B.column(c[0], c[1], 3.78, 6.35, r=0.09, mat="trim")
    # railings both levels: rails + spindles, front + sides (gap at center steps)
    for hbase in (0.68, 3.78):
        for u0, u1 in ((-pu+0.15, -0.65), (0.65, pu-0.15)) if hbase < 2 else ((-pu+0.15, pu-0.15),):
            box("trim", (u0+u1)/2, pv+0.12, u1-u0, 0.07, hbase+0.78, hbase+0.88)
            box("trim", (u0+u1)/2, pv+0.12, u1-u0, 0.06, hbase+0.10, hbase+0.18)
            n = max(3, int((u1-u0)/0.22))
            for i in range(n+1):
                box("trim", u0+i*(u1-u0)/n, pv+0.12, 0.045, 0.045, hbase+0.14, hbase+0.82)
        for s in (-1, 1):
            box("trim", s*(pu-0.15), (pv-D)/2, 0.07, 1.7, hbase+0.78, hbase+0.88)
            for i in range(8):
                box("trim", s*(pu-0.15), pv+0.3+i*0.2, 0.045, 0.045, hbase+0.14, hbase+0.82)
    B.steps(f[0], f[1], 0.5, w=1.7, top=0.68, n=3)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Norton, W. H., House", GERS, B,
        [0.55, 0.34, 0.27, 1], [0.32, 0.29, 0.27, 1], [0.17, 0.20, 0.24, 1],
        EAVE, PEAK,
        "Manual bespoke from S7+Photos pp.1,3 viewed. Brick 2-story, front gable "
        "in modified mansard (eave 6.0m, peak 9.7m, chimneys 10.3m), 2 dormers "
        "each E/W w/ cut-outs, corbelled E/W chimneys, 2-story wooden porch w/ "
        "spindle railings, 1-story hip wing north. FOOTPRINT MISMATCH MAJOR: "
        "Overture polygon is Stillwater County Courthouse; house modeled at NW "
        "of footprint only. No generator, no photo textures.",
        texture="brick")
