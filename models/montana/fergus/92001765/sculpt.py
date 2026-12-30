#!/usr/bin/env python3
"""MANUAL bespoke: Lewis House (92001765), Lewistown, 1902.
Read Section 7 (+continuation p.11) + Photos p.1 (south+west elevations),
p.3 (east+north elevations), captions pp.2,4.
Evidence: two-story Prairie residence, central mass a cube except re-entrant
corner at right front, uncoursed cut stone / squared sandstone pitched faces,
raised/smeared mortar, nearly full-width one-story stone rear projection
connected to wood-frame one-story gable garage on alley (contributing,
former servant quarters), veranda across front returning along northeast
elevation to re-entrant corner, poured-concrete porch cap, re-entrant corner
built in above veranda in wood frame as sunroom/balcony, essentially
pyramidal composition-shingle roof, hipped dormer centered on front, veranda
+ extension hip-roofed, narrow plumb fascias, boxed bead-board soffits,
sandstone lintels/sills, symmetrical windows, double-hung bed/bath, large
fixed panes with upper horizontal transom (2nd-story middle, living/dining),
veranda 3 bays, left bay open to left-of-center entrance, other bays stone
balcony railing, massive square tapered wood columns in pairs with Prairie
trim capitals, two stone chimneys through roof along east side, third brick
chimney center of one-story projection, garage clapboard/corner boards,
composition gable, shed-roof corner entrance, 2/2 windows, swinging double
doors.
Footprint OSM L: u(NE,45.7deg)-5.73..6.42, v(NW)-11.02..11.89. Interpreted
front veranda v-11..-9.2, main cube u-5.7..4.6 v-9.2..1.9, return veranda +
sunroom u4.6..6.4, rear projection v1.9..7.2, garage v7.2..11.89.
Heights: eave 6.4m, pyramid apex 9.9m (manifest total kept; ML eave 5.41
raised for 2 tall stone stories, flagged).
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
 {'gersId':'f12fe584-bee9-4fab-91e4-725082054027','version':2,
  'outline':[[-109.432928,47.064285],[-109.43305,47.064366],[-109.433067,47.064355],[-109.433161,47.064418],[-109.433256,47.064351],[-109.433039,47.064207],[-109.432928,47.064285]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "92001765", "f12fe584-bee9-4fab-91e4-725082054027"
A = math.radians(45.7); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
YAW = math.atan2(-EU[1], EU[0]); EAVE, TOTAL = 6.4, 9.9

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def W(a, bb, h, mat="wall", h0=0.0, off=0.0): B.wall(T(*a), T(*bb), h, mat, h0, off)
    def R(a, bb, t, w, h0, h1, mat="accent", trim=True, mull=0):
        B.rect(T(*a), T(*bb), t, w, h0, h1, mat=mat, trim=trim, mullions=mull)
    def Q(p4, mat="roof"): g.quad(mat, *[P(T(u, v), h) for u, v, h in p4], u=3, v=2)
    def TRI(p3, mat="roof"): g.triangle(mat, *[P(T(u, v), h) for u, v, h in p3])
    def BOX(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    # main cube u-5.7..4.6, v-9.2..1.9
    faces = {"F": ((-5.7,-9.2),(4.6,-9.2)), "SE": ((4.6,-9.2),(4.6,1.9)),
             "B": ((4.6,1.9),(-5.7,1.9)), "NW": ((-5.7,1.9),(-5.7,-9.2))}
    for a, bb in faces.values():
        W(a, bb, EAVE); W(a, bb, 0.7, "trim", 0, 0.08)
        W(a, bb, EAVE, "trim", EAVE-0.32, 0.16)                 # boxed soffit/fascia
    F, SE, NW = faces["F"], faces["SE"], faces["NW"]
    def tf(u): return (u+5.7)/10.3
    # front: left-of-center entrance, large fixed+transom windows, upper symmetric 3
    B.door(T(*F[0]), T(*F[1]), tf(-3.4), w=1.15, h0=0.65, h1=2.95, transom=True)
    for u in (-0.4, 2.8):
        R(F[0], F[1], tf(u), 1.5, 1.05, 3.15, mull=1)
        R(F[0], F[1], tf(u), 1.5, 3.2, 3.55, trim=False)       # transom light
    R(F[0], F[1], tf(-3.6), 0.95, 4.35, 5.95)
    R(F[0], F[1], tf(-0.4), 1.5, 4.2, 6.0, mull=1)             # 2nd-story middle fixed
    R(F[0], F[1], tf(-0.4), 1.5, 6.02, 6.3, trim=False)
    R(F[0], F[1], tf(2.8), 0.95, 4.35, 5.95)
    # SE side (p.3 east): windows both floors, small bay window ground
    def tse(v): return (v+9.2)/11.1
    for v in (-6.5, -3.0, 0.6):
        R(SE[0], SE[1], tse(v), 0.95, 4.35, 5.95)
        R(SE[0], SE[1], tse(v), 0.95, 1.15, 2.95)
    BOX("wall", 4.6, 5.25, -4.1, -1.9, 0.7, 3.3)               # side bay (p.3)
    Q([(5.4,-4.25,3.3),(5.4,-1.75,3.3),(4.55,-2.2,3.85),(4.55,-3.8,3.85)])
    R((5.25,-4.1),(5.25,-1.9), 0.5, 1.2, 1.15, 2.95, mull=1)
    # NW side windows
    def tnw(v): return (1.9-v)/11.1
    for v in (-6.8, -3.4, 0.2):
        R(NW[0], NW[1], tnw(v), 0.95, 4.35, 5.95)
        R(NW[0], NW[1], tnw(v), 0.95, 1.15, 2.95)
    # pyramidal roof, wide eaves, apex
    apex = (-0.55, -3.65, TOTAL)
    corners = [(-6.05,-9.55,EAVE),(4.95,-9.55,EAVE),(4.95,2.25,EAVE),(-6.05,2.25,EAVE)]
    for i in range(4): TRI([corners[i], corners[(i+1)%4], apex])
    # hipped dormer centered front slope
    BOX("wall", -2.15, 1.05, -9.75, -7.9, 6.55, 8.25)
    Q([(-2.4,-10.0,8.25),(1.3,-10.0,8.25),(0.75,-8.55,8.85),(-1.85,-8.55,8.85)])
    Q([(1.3,-7.7,8.25),(-2.4,-7.7,8.25),(-1.85,-8.55,8.85),(0.75,-8.55,8.85)])
    TRI([(1.3,-10.0,8.25),(1.3,-7.7,8.25),(0.75,-8.55,8.85)])
    TRI([(-2.4,-7.7,8.25),(-2.4,-10.0,8.25),(-1.85,-8.55,8.85)])
    R((-2.15,-9.75),(1.05,-9.75), 0.32, 0.85, 6.95, 8.05)
    R((-2.15,-9.75),(1.05,-9.75), 0.68, 0.85, 6.95, 8.05)
    # two stone chimneys east (SE) side through roof
    for v in (-6.2, 0.4):
        BOX("wall", 3.85, 4.65, v-0.42, v+0.42, 6.2, 9.35)
        BOX("trim", 3.78, 4.72, v-0.5, v+0.5, 9.2, 9.4)
    # ---- veranda front v-11..-9.2 + return u4.6..6.4 v-11..-1; paired tapered columns
    BOX("trim", -5.7, 6.4, -11.0, -9.2, 0.3, 0.65)             # concrete cap/deck
    BOX("wall", -5.7, 6.4, -11.0, -9.2, 0, 0.3)
    BOX("trim", 4.6, 6.4, -9.2, -1.0, 0.3, 0.65); BOX("wall", 4.6, 6.4, -9.2, -1.0, 0, 0.3)
    def paired_column(u, v):
        for du, dv in [(-0.34,0),(0.34,0)] if abs(v+10.65)<0.01 else [(0,-0.34),(0,0.34)]:
            BOX("trim", u+du-0.24, u+du+0.24, v+dv-0.24, v+dv+0.24, 0.65, 1.5)   # tapered: wide base
            BOX("trim", u+du-0.18, u+du+0.18, v+dv-0.18, v+dv+0.18, 1.5, 3.05)
            BOX("trim", u+du-0.28, u+du+0.28, v+dv-0.28, v+dv+0.28, 3.05, 3.42)  # Prairie capital
    for u in (-5.25, -1.75, 1.75, 5.95): paired_column(u, -10.65)
    for v in (-7.0, -3.8, -1.35): paired_column(6.05, v)
    # veranda hip roofs
    Q([(-5.95,-11.25,3.55),(6.65,-11.25,3.55),(5.6,-9.05,4.05),(-4.9,-9.05,4.05)])
    TRI([(-5.95,-11.25,3.55),(-5.95,-9.05,3.55),(-4.9,-9.05,4.05)])
    Q([(6.65,-11.25,3.55),(6.65,-0.75,3.55),(4.45,-1.6,4.05),(4.45,-9.05,4.05)])
    TRI([(6.65,-0.75,3.55),(4.45,-0.75,3.55),(4.45,-1.6,4.05)])
    BOX("trim", -5.95, 6.65, -11.32, -11.18, 3.28, 3.56)
    BOX("trim", 6.58, 6.72, -11.25, -0.75, 3.28, 3.56)
    # stone balcony railing front (gap left bay at entrance) + return side
    BOX("wall", -1.75, 6.35, -11.0, -10.72, 0.65, 1.5); BOX("trim", -1.75, 6.35, -11.05, -10.67, 1.5, 1.62)
    BOX("wall", 6.12, 6.4, -10.7, -1.1, 0.65, 1.5); BOX("trim", 6.07, 6.45, -10.7, -1.1, 1.5, 1.62)
    B.steps(T(*F[0]), T(*F[1]), tf(-3.4), w=1.9, top=0.65, n=3)
    # sunroom built in above return veranda (wood frame, big windows)
    BOX("trim", 4.6, 6.35, -9.2, -4.2, 4.0, 6.35)
    for v in (-8.0, -6.7, -5.4): R((6.35,-9.2),(6.35,-4.2), (v+9.2)/5.0, 0.95, 4.45, 6.0, mull=1)
    R((4.6,-9.2),(6.35,-9.2), 0.5, 1.1, 4.45, 6.0, mull=1)
    # ---- rear one-story stone projection v1.9..7.2, hip roof, brick chimney
    rp = [((4.6,1.9),(4.6,7.2)), ((4.6,7.2),(-5.7,7.2)), ((-5.7,7.2),(-5.7,1.9))]
    for a, bb in rp:
        W(a, bb, 3.45); W(a, bb, 0.6, "trim", 0, 0.07); W(a, bb, 3.45, "trim", 3.18, 0.13)
    Q([(-5.95,1.75,3.45),(4.85,1.75,3.45),(3.4,4.55,4.85),(-4.5,4.55,4.85)])
    Q([(4.85,7.45,3.45),(-5.95,7.45,3.45),(-4.5,4.55,4.85),(3.4,4.55,4.85)])
    TRI([(4.85,1.75,3.45),(4.85,7.45,3.45),(3.4,4.55,4.85)])
    TRI([(-5.95,7.45,3.45),(-5.95,1.75,3.45),(-4.5,4.55,4.85)])
    for v in (3.2, 5.8):
        R((4.6,1.9),(4.6,7.2), (v-1.9)/5.3, 0.9, 1.15, 2.8)
        R((-5.7,7.2),(-5.7,1.9), (7.2-v)/5.3, 0.9, 1.15, 2.8)
    BOX("roof", -0.95, -0.25, 4.2, 4.9, 4.3, 5.9); BOX("trim", -1.02, -0.18, 4.13, 4.97, 5.76, 5.92)
    # ---- garage v7.2..11.89 clapboard (trim mat), gable ridge along v
    gf = [((4.6,7.2),(4.6,11.89)), ((4.6,11.89),(-5.7,11.89)), ((-5.7,11.89),(-5.7,7.2))]
    for a, bb in gf:
        W(a, bb, 3.2, "trim"); W(a, bb, 0.55, "wall", 0, 0.07)
    Q([(4.9,7.0,3.2),(4.9,12.15,3.2),(-0.55,12.15,5.15),(-0.55,7.0,5.15)])
    Q([(-6.0,12.15,3.2),(-6.0,7.0,3.2),(-0.55,7.0,5.15),(-0.55,12.15,5.15)])
    TRI([(4.6,11.89,3.2),(-5.7,11.89,3.2),(-0.55,11.89,5.15)], "trim")
    # swinging double doors + 2/2 windows, shed-roof corner entrance
    R((4.6,11.89),(-5.7,11.89), 0.38, 2.9, 0.1, 2.75, mat="accent", mull=1)
    R((4.6,11.89),(-5.7,11.89), 0.78, 0.85, 1.2, 2.6, mull=1)
    for v in (8.6, 10.8):
        R((4.6,7.2),(4.6,11.89), (v-7.2)/4.69, 0.85, 1.2, 2.6, mull=1)
        R((-5.7,11.89),(-5.7,7.2), (11.89-v)/4.69, 0.85, 1.2, 2.6, mull=1)
    B.door(T(4.6,7.2), T(4.6,11.89), 0.12, w=0.95, h0=0.1, h1=2.35, transom=False)
    Q([(4.55,7.35,2.6),(4.55,8.65,2.6),(5.65,8.65,2.25),(5.65,7.35,2.25)])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Lewis House", GERS, B,
        [0.80,0.69,0.53,1],[0.40,0.35,0.30,1],[0.18,0.22,0.26,1], EAVE, TOTAL,
        "Manual bespoke from S7+Photos pp.1,3 viewed. 2-story Prairie sandstone cube, pyramidal roof, centered hipped front dormer, 3-bay veranda returning SE w/ paired tapered columns + stone railing, sunroom above return, rear 1-story stone projection + clapboard gable garage, 3 chimneys. Eave 6.4m apex 9.9m; ML eave 5.41 raised (flagged). No generator, no photo textures.",
        texture="stone")
