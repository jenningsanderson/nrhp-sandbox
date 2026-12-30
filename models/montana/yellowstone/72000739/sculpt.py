#!/usr/bin/env python3
"""MANUAL bespoke: Billings Chamber of Commerce Building (72000739), 1910-11,
ex-Elks Lodge 394. Read nomination S7 + Photo p.1 (caption p.2: looking
northeast at southwest end and front). Evidence: Italian Renaissance
Revival, 3 stories, brick bearing wall, sandstone foundation, entry round
stone arch on pedestal with scroll brackets, giant-order columns + roof
cornice/balcony dominating front. Photo: rusticated basement, floors 1-2
recessed loggia behind giant columns with balcony railings on SE front
and SW end, heavy dentilled cornice above floor 2, plainer 3rd floor with
stone-surround windows, top cornice + flat roof, chamfered SW corner with
arched entry + tall window above, lower wing behind SW end to NW.
FOOTPRINT: polygon = main block u-14..14.5 x v-11.4..6.9 (28.5x18.3m) +
NW rear wing (u-15..-6, v6.9..17.9, modeled lower) + NE protrusion
(u14.5..18.3) NOT modeled (merged/adjacent, flagged). Height Overture
12.67m kept as total (fits 3 tall stories + cornices).
Local: u NE along front, v NW (front SE face v=-11.4).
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
 {'gersId':'7632e116-27ea-4eed-ae35-32ca3b6248d6','version':2,
  'outline':[[-108.5058525,45.7849078],[-108.5059048,45.7849662],[-108.5062068,45.7848243],[-108.5062866,45.7849069],[-108.5063807,45.7848627],[-108.5062714,45.784751],[-108.5062937,45.7847404],[-108.5062098,45.7846547],[-108.50618,45.7846688],[-108.5061592,45.7846476],[-108.5060072,45.7847198],[-108.5058553,45.7847921],[-108.505881,45.7848185],[-108.5058395,45.7848382],[-108.5058901,45.7848899],[-108.5058525,45.7849078]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "72000739", "7632e116-27ea-4eed-ae35-32ca3b6248d6"
EU = (0.8290, 0.5592); EV = (-0.5592, 0.8290)
def T(u, v): return [u*EU[0] + v*EV[0], u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U0, U1, VF, VB = -14.0, 14.5, -11.4, 6.9
TOTAL = 12.67; YAW = math.atan2(-EU[1], EU[0])

def box_uv(B, u, v, w, d, h0, h1, mat="accent"):
    c = T(u, v)
    B.g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=YAW)

def build():
    pts, _ = footprint(GERS)
    B = Builder([T(U0, VF), T(U1, VF), T(U1, VB), T(U0, VB)])
    B.c = tuple(T(0, -2)); g = B.g
    front = S(U0, VF, U1, VF); back = S(U1, VB, U0, VB)
    sw = S(U0, VB, U0, VF); ne = S(U1, VF, U1, VB)
    # main walls: loggia back walls recessed on front/SW, solid elsewhere
    B.wall(*S(U0, -9.7, U1, -9.7), TOTAL-0.5, "wall", 0, 0)       # front loggia back
    B.wall(*S(-12.3, VB, -12.3, VF), TOTAL-0.5, "wall", 0, 0)     # SW loggia back
    B.wall(back[0], back[1], TOTAL-0.5, "wall", 0, 0)
    B.wall(ne[0], ne[1], TOTAL-0.5, "wall", 0, 0)
    # solid end/corner bays closing loggia (front ends, SW corners, 3rd floor band)
    for seg in [S(-10.6, VF, -8.8, VF), S(8.8, VF, U1, VF),
                S(U0, 2.5, U0, VB)]:
        B.wall(seg[0], seg[1], 8.6, "wall", 0, 0)
    front_c = S(-10.6, VF, U1, VF); sw_c = S(U0, VB, U0, -8.0)  # trimmed at chamfer
    B.wall(front_c[0], front_c[1], 12.0, "wall", 8.6, 0)          # 3rd floor front
    B.wall(sw_c[0], sw_c[1], 12.0, "wall", 8.6, 0)                # 3rd floor SW
    # chamfered SW corner entry bay
    cham = S(U0, -8.0, -10.6, VF)
    B.wall(cham[0], cham[1], 12.0, "wall", 0, 0)
    B.strip(cham[0], cham[1], 0, 1.6, "trim", 0.10)
    for h0, h1, off in [(8.6, 8.85, 0.22), (8.85, 9.15, 0.34), (12.0, 12.3, 0.24), (12.3, TOTAL, 0.36)]:
        B.strip(cham[0], cham[1], h0, h1, "wall", off)
    # rusticated basement + banding on solid bays
    for seg in (front_c, sw_c, back, ne):
        B.strip(seg[0], seg[1], 0, 1.6, "trim", 0.10)
        for h in (2.6, 3.8, 6.4, 7.6):
            B.strip(seg[0], seg[1], h, h+0.14, "wall", 0.06)
    # cornices: dentilled main cornice 8.6-9.15, top cornice/parapet to 12.67
    for seg in (front_c, sw_c, back, ne):
        for h0, h1, off in [(8.6, 8.85, 0.22), (8.85, 9.15, 0.34),
                            (12.0, 12.3, 0.24), (12.3, TOTAL, 0.36)]:
            B.strip(seg[0], seg[1], h0, h1, "wall", off)
        n = max(8, int(math.dist(seg[0], seg[1]) / 0.55))
        for i in range(n):
            B.rect(seg[0], seg[1], (i+0.5)/n, 0.22, 8.62, 8.84, mat="wall", trim=False, mullions=0)
    # flat roof slab behind parapet + chimney (photo)
    a, b, c, d = T(U0, VF), T(U1, VF), T(U1, VB), T(U0, VB)
    g.quad("roof", P(a, 12.25), P(b, 12.25), P(c, 12.25), P(d, 12.25), u=6, v=4, normal=[0, 1, 0])
    box_uv(B, -10, 3, 1.0, 1.0, 12.2, 13.6, "wall")
    # giant-order columns: front 6, SW 4; pedestals, capitals, balcony rails
    def colonnade(coords, along_front):
        for k in coords:
            u, v = (k, VF+0.55) if along_front else (U0+0.55, k)
            c = T(u, v)
            B.column(c[0], c[1], 1.6, 8.6, r=0.42, mat="trim")
            box_uv(B, u, v, 0.95, 0.95, 1.6, 2.05, "trim")
    colonnade([-8.8, -5.3, -1.8, 1.8, 5.3, 8.8], True)
    colonnade([-8.0, -4.5, -1.0, 2.5], False)
    for h in (2.05, 5.35):  # balcony railings between columns
        box_uv(B, 0, VF+0.55, 19.4, 0.09, h+0.85, h+0.98, "accent")
        box_uv(B, U0+0.55, -3.05, 0.09, 11.5, h+0.85, h+0.98, "accent")
        for u in [x*0.8 for x in range(-12, 13)]:
            box_uv(B, u, VF+0.55, 0.06, 0.06, h, h+0.85, "accent")
    # loggia back-wall windows/doors (front + SW), floors 1-2
    fb = S(U0, -9.7, U1, -9.7); sb = S(-12.3, VB, -12.3, VF)
    for u in (-7.6, -3.8, 0, 3.8, 7.6):
        t = (u-U0)/(U1-U0)
        B.rect(fb[0], fb[1], t, 1.9, 2.2, 5.1, mullions=1)
        B.rect(fb[0], fb[1], t, 1.9, 5.9, 8.3, mullions=1)
    for v in (-6.7, -3.0, 0.7):
        t = (VB-v)/(VB-VF)
        B.rect(sb[0], sb[1], t, 1.9, 2.2, 5.1, mullions=1)
        B.rect(sb[0], sb[1], t, 1.9, 5.9, 8.3, mullions=1)
    # solid bay windows floors 1-2 (front ends, SW north corner)
    for u in (11.8,):
        t = (u-U0)/(U1-U0)
        B.rect(front[0], front[1], t, 1.3, 2.2, 5.1, mullions=0)
        B.rect(front[0], front[1], t, 1.3, 5.9, 8.3, mullions=0)
    t = (VB-4.7)/(VB-VF)
    B.rect(sw[0], sw[1], t, 1.3, 2.2, 5.1, mullions=0)
    B.rect(sw[0], sw[1], t, 1.3, 5.9, 8.3, mullions=0)
    # 3rd floor stone-surround windows
    for u in (-11.8, -7.6, -3.8, 0, 3.8, 7.6, 11.8):
        B.rect(front[0], front[1], (u-U0)/(U1-U0), 1.1, 9.7, 11.5, mullions=0)
    for v in (-6.7, -3.0, 0.7, 4.7):
        B.rect(sw[0], sw[1], (VB-v)/(VB-VF), 1.1, 9.7, 11.5, mullions=0)
    # basement windows
    for u in (-11, -6, -1, 4, 9, 12.5):
        B.rect(front[0], front[1], (u-U0)/(U1-U0), 0.9, 0.45, 1.35, mullions=0)
    # chamfer entry: round stone arch, double door, scroll brackets, tall window
    B.arch(cham[0], cham[1], 0.5, 2.0, 0.35, 3.9, mat="accent", keystone=True)
    B.door(cham[0], cham[1], 0.5, w=1.5, h0=0.35, h1=2.9, double=True, transom=False)
    B.rect(cham[0], cham[1], 0.5, 1.15, 5.6, 8.35, mullions=0)
    B.rect(cham[0], cham[1], 0.5, 1.15, 9.55, 11.75, mullions=0)
    B.steps(cham[0], cham[1], 0.5, w=2.8, top=0.4, n=3)
    for tt in (0.16, 0.84):
        B.rect(cham[0], cham[1], tt, 0.4, 2.5, 3.6, mat="trim", trim=False, mullions=0)
    # rear + NE windows (unseen, regular)
    for u in (-11, -6, -1, 4, 9, 12.5):
        for h0, h1 in [(2.2, 5.1), (5.9, 8.3), (9.55, 11.75)]:
            B.rect(back[0], back[1], (U1-u)/(U1-U0), 1.3, h0, h1, mullions=0)
    for v in (-7, -2, 3):
        for h0, h1 in [(2.2, 5.1), (5.9, 8.3), (9.55, 11.75)]:
            B.rect(ne[0], ne[1], (v-VF)/(VB-VF), 1.3, h0, h1, mullions=0)
    # NW rear wing (footprint + photo background), lower, flat roof
    wu0, wu1, wv1 = -14.0, -6.2, 17.9
    for seg in [S(wu0, VB, wu0, wv1), S(wu0, wv1, wu1, wv1), S(wu1, wv1, wu1, VB)]:
        B.wall(seg[0], seg[1], 8.3, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 1.6, "trim", 0.10)
        B.strip(seg[0], seg[1], 7.95, 8.3, "trim", 0.24)
    a, b, c, d = T(wu0, VB), T(wu1, VB), T(wu1, wv1), T(wu0, wv1)
    g.quad("roof", P(a, 8.15), P(b, 8.15), P(c, 8.15), P(d, 8.15), u=4, v=4, normal=[0, 1, 0])
    nw = S(wu0, wv1, wu1, wv1)
    for u in (-13, -10.5, -8):
        for h0, h1 in [(2.2, 5.1), (5.9, 7.7)]:
            B.rect(nw[0], nw[1], (u-wu0)/(wu1-wu0), 1.3, h0, h1, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Billings Chamber of Commerce Building", GERS, B,
        [0.58, 0.37, 0.29, 1], [0.30, 0.28, 0.26, 1], [0.17, 0.20, 0.23, 1],
        12.3, TOTAL,
        "Manual bespoke from S7+Photo p.1 viewed. Italian Renaissance Revival brick, "
        "rusticated basement, giant-order colonnade loggias SE front + SW end with "
        "balcony rails, dentilled cornice, 3rd floor stone-surround windows, chamfered "
        "corner round-arch entry, flat roof; total 12.67m Overture kept. NW rear wing "
        "modeled lower; NE footprint protrusion not modeled (merged, flagged). "
        "No generator, no photo textures.",
        texture="brick")
