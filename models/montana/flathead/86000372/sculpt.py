#!/usr/bin/env python3
"""MANUAL bespoke: Two Medicine General Store (86000372), 1912, Great
Northern Railway Swiss-chalet dining hall, east shore Two Medicine Lake.
Read S7 + Photos pp.1,3,5,7,9,11,13,15 (captions pp.2,4,6,8,10,12,14,16;
interiors pp.17-27 viewed on contact sheet only).
Evidence: rectangular two-story log building, double saddle notching,
cement chinking, gable roof with slightly hipped gable ends, log purlins
and rafters, two shed dormers, two stone chimneys, double covered porches
on the south wall, large stone fireplace/massive stone chimney, skylights
over lobby, multilight windows with decorative wood trim, timber-supported
porches with log railings, low-clipped gable roof, exterior siding over
west logs (1973). Originally dining room/kitchen; only remaining Two
Medicine Chalet building.
Photos: p.13/15 south gable front + east side (double porch: ground +
balcony under deep overhang, sign board, east stone chimney ~2/3 back,
multilight window bands); p.3 east elevation (skylights, clipped north
gable, shed addition); p.5 west elevation (siding, central chimney over
ridge, skylights); p.7 north gable end (massive central stone chimney,
asymmetric windows, door west of chimney, screened shed porch east);
p.9 NE corner; p.11 NW dormer window in west slope.
Footprint Overture 33.6 (NNW-SSE long axis) x 15.9m fits the rectangle;
porch/screened shed inside envelope interpreted. ML height 7.85m sits
between eave and ridge: modelled eave 6.0m, ridge 9.9m, chimneys 10.78m
by photo proportion (person/door at porch) - flagged.
Local: u northward 0 (south porch front) .. 33.6 (north gable),
v eastward -7.95 (west) .. +7.95 (east).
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
 {'gersId':'b7666c7b-dab2-4bf3-86dd-6c76d8b9ef4a','version':2,
  'outline':[[-113.370066,48.4849771],[-113.3698701,48.4847024],[-113.3696806,48.4847704],[-113.3698662,48.4850324],[-113.370066,48.4849771]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000372", "b7666c7b-dab2-4bf3-86dd-6c76d8b9ef4a"
EAVE, RIDGE = 6.0, 9.9

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # pts [NW, S, SE, N-ish]: south edge pts1->2, long axis south->north edge2->3
    S0, S1, N1 = pts[1], pts[2], pts[3]
    def unit(a, c):
        dx, dy = c[0]-a[0], c[1]-a[1]; L = math.hypot(dx, dy); return (dx/L, dy/L), L
    EV, W = unit(S0, S1); EU, D = unit(S1, N1)
    def T(u, v): return [S0[0] + u*EU[0] + (v+W/2)*EV[0], S0[1] + u*EU[1] + (v+W/2)*EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    V = W/2
    def roofquad(a, bb, c, d, mat="roof"):
        B.roof_quad(mat, (a[0], a[1]), (bb[0], bb[1]), (c[0], c[1]), (d[0], d[1]))
    # main log walls: porch recess u0-3.4 south, main u3.4-D
    east = S(3.4, V, D, V); west = S(D, -V, 3.4, -V)
    north = S(D, V, D, -V); southwall = S(3.4, -V, 3.4, V)
    for seg in (east, west, north, southwall):
        B.wall(seg[0], seg[1], EAVE, "wall")
    # horizontal log courses suggested by dark strips on gable ends
    for seg in (north, southwall):
        for h in [0.6*i for i in range(1, 10)]:
            B.strip(seg[0], seg[1], h, h+0.06, "accent", 0.03)
    # log corner posts with saddle-notch ends
    for u, v in [(3.4,-V),(3.4,V),(D,-V),(D,V)]:
        p = T(u, v); B.column(p[0], p[1], 0, EAVE, r=0.24, mat="accent", square=True)
    # west siding panel (1973, text) - plain trim-mat overlay lower west wall
    B.strip(west[0], west[1], 0.2, 3.1, "trim", 0.04)
    # ---- clipped-gable roof: deep eaves, hipped ends, ridge inset ----
    ov, u0r, u1r = 1.25, -1.2, D+1.0     # roof plan extent (porch overhang S)
    ru0, ru1 = 3.4, D-2.6                # ridge ends (clipped hips)
    roofquad((T(u0r,V+ov),EAVE-0.35),(T(u1r,V+ov),EAVE-0.35),(T(ru1,0),RIDGE),(T(ru0,0),RIDGE))
    roofquad((T(u1r,-V-ov),EAVE-0.35),(T(u0r,-V-ov),EAVE-0.35),(T(ru0,0),RIDGE),(T(ru1,0),RIDGE))
    # hip end planes
    g.triangle("roof", P(T(u0r,-V-ov),EAVE-0.35), P(T(u0r,V+ov),EAVE-0.35), P(T(ru0,0),RIDGE))
    g.triangle("roof", P(T(u1r,V+ov),EAVE-0.35), P(T(u1r,-V-ov),EAVE-0.35), P(T(ru1,0),RIDGE))
    # gable wall triangles under hips (south porch gable + north gable)
    g.triangle("wall", P(T(3.4,-V),EAVE), P(T(3.4,V),EAVE), P(T(3.4,0),RIDGE-0.55))
    g.triangle("wall", P(T(D,V),EAVE), P(T(D,-V),EAVE), P(T(D,0),RIDGE-0.55))
    # exposed log purlin ends under south + north eaves
    for u in (0.2, D-0.2):
        for v in (-6.4,-4.3,-2.15,0,2.15,4.3,6.4):
            p = T(u, v); yaw = math.atan2(-EU[1], EU[0])
            g.box("accent", [p[0], EAVE+0.55-abs(v)*0.28, -p[1]], [1.5, 0.22, 0.22], yaw=yaw)
    # skylights on both slopes (text + p.3/p.5): flat accent panels on slope
    def skylight(u, side):
        # slope from eave (v=side*(V+ov),h=EAVE-.35) to ridge (0,RIDGE)
        def sp(vv):
            f = 1-abs(vv)/(V+ov); return (T(u, vv), EAVE-0.35 + f*(RIDGE-EAVE+0.35)+0.06)
        a = sp(side*4.6); bb = sp(side*2.2)
        roofquad((T(u-1.7, side*4.6), a[1]), (T(u+1.7, side*4.6), a[1]),
                 (T(u+1.7, side*2.2), bb[1]), (T(u-1.7, side*2.2), bb[1]), mat="accent")
    skylight(13.5, 1); skylight(24.5, 1); skylight(18.5, -1)
    # two shed dormers (text): east slope north, west slope south (p.11)
    def shed_dormer(u, side):
        seg = S(u-1.5, side*(V-0.4), u+1.5, side*(V-0.4))
        if side < 0: seg = (seg[1], seg[0])
        B.wall(seg[0], seg[1], 7.55, "wall", 5.6, 0)
        B.rect(seg[0], seg[1], 0.5, 2.2, 6.15, 7.3, mullions=3)
        roofquad((T(u-1.8, side*(V+0.5)),7.6),(T(u+1.8, side*(V+0.5)),7.6),
                 (T(u+1.8, side*(V-3.4)),8.55),(T(u-1.8, side*(V-3.4)),8.55))
    shed_dormer(27.5, 1); shed_dormer(10.5, -1)
    # ---- south double porch (ground + balcony, p.13/15) ----
    for v in (-6.9, -2.35, 2.35, 6.9):     # log posts full height
        p = T(0.35, v); B.column(p[0], p[1], 0, 5.9, r=0.17, mat="accent")
    for h, mat in [(0.28,"trim"), (3.15,"trim")]:   # porch + balcony floors
        g.quad(mat, P(T(0,-V),h), P(T(0,V),h), P(T(3.4,V),h), P(T(3.4,-V),h),
               u=4, v=2, normal=[0,1,0])
    for h0 in (0.28, 3.15):                # log railings: rails + balusters
        rail = S(0.35,-6.9,0.35,6.9)
        B.strip(rail[0], rail[1], h0+0.92, h0+1.04, "accent", 0.02)
        B.strip(rail[0], rail[1], h0+0.45, h0+0.54, "accent", 0.02)
        for i in range(34):
            B.rect(rail[0], rail[1], (i+0.5)/34, 0.07, h0+0.05, h0+0.95,
                   mat="accent", trim=False, mullions=0)
    # sign board on balcony (blank, no lettering)
    B.rect(S(0.3,-1.6,0.3,1.6)[0], S(0.3,-1.6,0.3,1.6)[1], 0.5, 2.6, 3.55, 4.3,
           mat="trim", trim=False, mullions=0)
    # doors/windows on south wall behind porch
    def atv(v): return (v+V)/W
    B.door(southwall[0], southwall[1], atv(-2.4), w=1.5, h0=0.3, h1=2.7, double=True, transom=True)
    B.door(southwall[0], southwall[1], atv(3.6), w=1.1, h0=0.3, h1=2.7, transom=False)
    for v in (-5.6, 0.4, 6.0):
        B.rect(southwall[0], southwall[1], atv(v), 2.0, 0.95, 2.75, mullions=3)
    for v in (-4.2, 0, 4.2):               # balcony-level windows/doors
        B.rect(southwall[0], southwall[1], atv(v), 1.5, 3.5, 5.35, mullions=2)
    B.steps(S(0,-3.4,0,-1.4)[0], S(0,-3.4,0,-1.4)[1], 0.5, w=2.0, top=0.28, n=2)
    # ---- east elevation (p.3/p.13): multilight bands, door, small uppers ----
    def atu(u, u_start=3.4): return (u-u_start)/(D-u_start)
    for u in (7.5, 12.5, 26.5, 30.5):
        B.rect(east[0], east[1], atu(u), 3.0, 1.15, 2.85, mullions=4)
    for u in (9.5, 17.0, 29.0):
        B.rect(east[0], east[1], atu(u), 1.15, 4.15, 5.35, mullions=2)
    B.door(east[0], east[1], atu(20.6), w=1.05, h0=0.25, h1=2.6, transom=False)
    # ---- west elevation (p.5): window bands over siding, small uppers ----
    for u in (9.0, 15.0, 24.0, 29.5):
        B.rect(west[0], west[1], 1-atu(u), 2.7, 1.15, 2.8, mullions=4)
    for u in (12.0, 21.0, 27.0):
        B.rect(west[0], west[1], 1-atu(u), 1.1, 4.15, 5.3, mullions=2)
    B.door(west[0], west[1], 1-atu(18.2), w=1.05, h0=0.25, h1=2.6, transom=False)
    # ---- north gable end (p.7): massive central stone chimney ----
    c = T(D+0.35, 0); yaw = math.atan2(-EU[1], EU[0])
    g.box("trim", [c[0], 5.3, -c[1]], [1.7, 10.6, 2.9], yaw=yaw)          # stone stack
    for hh in (2.2,4.4,6.6,8.8):
        g.box("accent", [c[0], hh, -c[1]], [1.76, 0.14, 2.96], yaw=yaw)
    g.box("trim", [c[0], 10.6, -c[1]], [1.75, 0.35, 2.75], yaw=yaw)       # cap
    c2 = T(D+0.55, 0)
    g.box("trim", [c2[0], 0.9, -c2[1]], [1.9, 1.8, 3.1], yaw=yaw)          # battered base
    def atn(v): return (V-v)/W
    B.door(north[0], north[1], atn(-3.4), w=1.05, h0=0.55, h1=2.85, transom=True)
    B.steps(north[0], north[1], atn(-3.4), w=1.7, top=0.55, n=3)
    B.rect(north[0], north[1], atn(-1.9), 1.05, 1.15, 2.8, mullions=2)
    for v, w in [(3.1,1.15),(4.35,1.15)]:
        B.rect(north[0], north[1], atn(v), w, 1.15, 2.8, mullions=2)
    # asymmetric upper windows (p.7)
    for v, w, h0, h1 in [(-5.9,2.2,4.15,5.7),(-2.6,1.1,4.35,5.6),(2.6,1.1,4.35,5.6),(5.6,1.9,4.15,5.7)]:
        B.rect(north[0], north[1], atn(v), w, h0, h1, mullions=2)
    # screened shed porch at NE corner (p.7 right)
    sp_e = S(D-4.6, V+0.0, D, V+0.0)
    B.strip(sp_e[0], sp_e[1], 0.35, 2.9, "accent", 0.55)
    roofquad((T(D-4.9,V+0.85),3.15),(T(D+0.3,V+0.85),3.15),(T(D+0.3,V-0.6),3.95),(T(D-4.9,V-0.6),3.95))
    # ---- east stone chimney ~2/3 back (p.13) with shed skirt ----
    c = T(22.8, V+0.45)
    g.box("trim", [c[0], 5.3, -c[1]], [2.7, 10.6, 1.7], yaw=yaw)
    for hh in (2.2,4.4,6.6,8.8):
        g.box("accent", [c[0], hh, -c[1]], [2.76, 0.14, 1.76], yaw=yaw)
    g.box("trim", [c[0], 10.6, -c[1]], [2.55, 0.35, 1.75], yaw=yaw)
    roofquad((T(21.2,V+1.5),3.6),(T(24.4,V+1.5),3.6),(T(24.4,V-0.2),4.6),(T(21.2,V-0.2),4.6))
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Two Medicine General Store", GERS, B,
        [0.36,0.26,0.18,1], [0.34,0.31,0.28,1], [0.20,0.16,0.12,1], EAVE, 10.78,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9,11,13,15 viewed. Two-story log "
        "Swiss-chalet: clipped gable roof deep eaves/log purlins, south double covered "
        "porch with balcony+log railings, two shed dormers, skylights, massive north-gable "
        "stone chimney + east stone chimney, multilight window bands, west siding. Eave "
        "6.0m ridge 9.9m chimneys 10.78m by photo proportion (Overture ML 7.85m between "
        "eave/ridge, flagged). Footprint 33.6x15.9m fits. No generator/textures.",
        texture="clapboard")
