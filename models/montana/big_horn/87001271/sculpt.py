#!/usr/bin/env python3
"""MANUAL bespoke: Cammock's Hotel (87001271), Lodge Grass, 1920.
Read physical description (inventory form) + Photos p.1 (caption p.2).
Evidence: 2-story rectangular commercial brick, flat roof, parapet stepped
walls north+south, concrete foundation, east elevation facing Main St:
central door + single concrete step, two large display windows with
four-pane transoms flanking (boarded), central signboard surrounded by
rowlock brick above, 3 recessed 1/1 sash second story, rowlock below +
soldier-course arches above (darker brick), Flemish bond, 2 dentil courses
on east cornice. South: single boarded first-story window, open covered
wood/wire porch-shed addition on concrete foundation, no upper windows.
North: a number of second-story windows (photo p.1 shows 3 on that side,
camera NE). Rear (west): concrete-block addition with wood roof.
Footprint: Overture/OSM rectangle 11.52 (E facade) x 21.36m, long axis
ENE-WSW; east short edge faces Main St. Main brick block modeled 17m deep,
rear concrete-block addition filling remaining 4.36m of footprint; south
porch-shed projects beyond footprint south wall (footprint excludes it -
flagged). Height: parapet 8.35m by photo proportion (2 tall commercial
stories); Overture ML 3.79m rejected as impossible for 2 stories.
Local u=south->north along east facade, v=east->west depth, origin
east-south footprint corner. Signboard left blank (no lettering).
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
 {'gersId':'c4ffcbeb-06e4-4b8f-a5c3-9f0bd40e115e','version':2,
  'outline':[[-107.3639206,45.3149795],[-107.3638856,45.3148782],[-107.3636204,45.3149236],[-107.3636554,45.3150248],[-107.3639206,45.3149795]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001271", "c4ffcbeb-06e4-4b8f-a5c3-9f0bd40e115e"
EU = (-0.238, 0.971); EV = (-0.971, -0.238); ORIGIN = (11.75, -3.09)
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
PARAPET = 8.35
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    W, MD, D = 11.52, 17.0, 21.36
    front = S(0, 0, W, 0); rear_main = S(W, MD, 0, MD)
    B.wall(front[0], front[1], PARAPET, "wall")
    B.strip(front[0], front[1], 0, 0.5, "trim", 0.06)
    # north + south side walls with stepped parapet (3 steps down to rear)
    for u_side, flip in ((W, False), (0, True)):
        for (v0, v1, h) in [(0, 6, PARAPET), (6, 12, 8.0), (12, MD, 7.65)]:
            seg = S(u_side, v1, u_side, v0) if flip else S(u_side, v0, u_side, v1)
            B.wall(seg[0], seg[1], h, "wall")
            B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.06)
            B.strip(seg[0], seg[1], h - 0.28, h, "wall", 0.14)   # parapet cap course
    # flat roof behind parapet
    a, bb, c, d = T(0, 0), T(W, 0), T(W, MD), T(0, MD)
    g.quad("roof", P(a, 7.42), P(bb, 7.42), P(c, 7.42), P(d, 7.42), u=6, v=8, normal=[0, 1, 0])
    # east cornice: two dentil courses + corbel strips
    for h0, h1, off in [(7.55, 7.82, 0.18), (7.95, PARAPET, 0.24)]:
        B.strip(front[0], front[1], h0, h1, "wall", off)
    for row_h in (7.58, 7.98):
        for i in range(26):
            B.rect(front[0], front[1], (i + 0.5) / 26, 0.2, row_h, row_h + 0.2,
                   mat="wall", trim=False, mullions=0)
    def at(u): return u / W
    # rowlock bands (darker brick = accent strips) below/above upper windows + signboard
    B.strip(front[0], front[1], 4.62, 4.8, "accent", 0.07)
    B.strip(front[0], front[1], 7.18, 7.36, "accent", 0.07)
    # 3 recessed upper 1/1 sash with soldier-arch heads
    for u in (2.6, 5.76, 8.9):  # recessed sash, shallow soldier arch (photo: near-flat head)
        B.rect(front[0], front[1], at(u), 1.15, 4.95, 6.88, mullions=0)
        B.rect(front[0], front[1], at(u), 1.45, 6.9, 7.14, mat="accent", trim=False, mullions=0)
    # signboard panel (blank) framed by rowlock course
    B.rect(front[0], front[1], 0.5, 7.6, 3.78, 4.58, mat="trim", trim=False, mullions=0)
    B.strip(front[0], front[1], 3.68, 3.8, "accent", 0.09)
    # storefront: central door + step, display windows w/ 4-pane transoms (boarded)
    B.door(front[0], front[1], 0.5, w=1.15, h0=0.18, h1=2.75, transom=False)
    B.steps(front[0], front[1], 0.5, w=1.6, top=0.18, n=1)
    for u in (2.7, 8.82):
        B.rect(front[0], front[1], at(u), 3.3, 0.55, 2.75, mullions=1)
        B.rect(front[0], front[1], at(u), 3.3, 2.85, 3.55, mullions=3)  # 4-pane transom
        for bh in (0.85, 1.55, 2.25):                                  # horizontal boarding planks
            B.rect(front[0], front[1], at(u) - 0.8 / W, 1.3, bh, bh + 0.42,
                   mat="trim", trim=False, mullions=0)
    # north side: upper windows (photo 3+), two ground windows
    north = S(W, 0, W, MD)
    for v in (3.2, 7.2, 11.2, 15.0):
        B.rect(north[0], north[1], v / MD, 1.05, 4.95, 6.9, mullions=0)
    for v in (4.5, 12.5):
        B.rect(north[0], north[1], v / MD, 1.0, 1.1, 2.7, mullions=0)
    # south side: single boarded first-story window, no upper windows
    south = S(0, MD, 0, 0)
    B.rect(south[0], south[1], 1 - 3.4 / MD, 1.05, 1.1, 2.7, mat="trim", mullions=0)
    # south open porch/shed addition: posts, shed roof, low skirt (projects S of footprint)
    for v in (6.5, 9.5, 12.5):
        c = T(-1.9, v); B.column(c[0], c[1], 0.0, 2.55, r=0.09, square=True)
    B.roof_quad("roof", (T(-2.25, 6.1), 2.5), (T(-2.25, 12.9), 2.5),
                (T(0.1, 12.9), 3.15), (T(0.1, 6.1), 3.15))
    skirt = S(-1.9, 6.5, -1.9, 12.5); B.wall(skirt[0], skirt[1], 0.85, "wall")
    # rear concrete-block addition (trim-grey block) with wood shed roof
    for seg in [S(0, MD, 0, D), S(0, D, W, D), S(W, D, W, MD)]:
        B.wall(seg[0], seg[1], 6.0, "trim")
    B.roof_quad("roof", (T(-0.2, D + 0.2), 6.02), (T(W + 0.2, D + 0.2), 6.02),
                (T(W + 0.2, MD - 0.1), 6.42), (T(-0.2, MD - 0.1), 6.42))
    rear = S(0, D, W, D)
    B.door(rear[0], rear[1], 0.3, w=1.05, h0=0.15, h1=2.4, transom=False)
    B.rect(rear[0], rear[1], 0.68, 1.1, 1.3, 2.6, mullions=0)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Cammock's Hotel", GERS, B,
        [0.46, 0.29, 0.23, 1], [0.30, 0.29, 0.28, 1], [0.15, 0.17, 0.20, 1],
        PARAPET, PARAPET,
        "Manual bespoke from description+Photos p.1 viewed. 2-story Flemish-bond brick, flat roof stepped parapet 8.35m by photo proportion (Overture ML 3.79m rejected), dentil cornice, blank signboard, boarded storefront+transoms, 3 upper sash, north upper windows, south porch-shed, rear concrete-block addition. No generator, no photo textures.",
        texture="brick")
