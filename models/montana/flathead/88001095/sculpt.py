#!/usr/bin/env python3
"""MANUAL bespoke: McCarthy, Margaret, Homestead (88001095), 1908 log cabin,
Glacier NP. Read nomination text (site form) + Photos pp.1,3,5,7 (captions
2,4,6,8). Evidence: 17x21ft one-story log house, lap-notch corner timbering,
gable roof with log purlins, log work in gable end, hand-hewn exposed logs,
quarter-pole inserts, rechinked cement; 1951 new roof + front porch rolled
asphalt; 1952 frame kitchen/bedroom/sun-porch addition wraps eastern and
southern facades (kitchen E 10x20ft, sun porch SE 10x14ft, bedroom S 14x17ft),
concrete sill, replacement windows/door; 1953 brick fireplace in cabin.
Photo p.1 ca.1930 southeast view: original cabin only, south gable end with
door, east long log side, wood-shingle roof, wide gable overhang.
Photo p.7 (later): south gable front window + door at SE corner of log block,
east log side with small window, brick chimney through east slope, lower
shed-roofed frame addition behind/left with band windows and porch post.
Photos pp.3,5 are distant site views (water tower/privy/guest cabins excluded).
FOOTPRINT: Overture/OSM rectangle 8.0x12.2m, long axis N-S. Described parts
(5.2x6.4m cabin + E/S additions) do not sum to that rectangle; it is a merged
simplified outline of cabin+additions. Model sculpted to evidence inside it:
log block NW (ridge E-W, gable W front: road west, addition wraps secondary E+S facades), lower frame
addition strip along east + SE sun porch. Flagged in result.
Heights by photo proportion: log eave 2.65m, ridge 4.7m (manifest area-default
5.0/6.78m rejected as too tall for 1-story cabin, flagged).
Local: u east, v north, origin SW corner of footprint approx (-3.74,-6.28);
axes from footprint edges (slight rotation)."""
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
 {'gersId':'8bf06a1a-ab6f-4276-aaa5-2ddd6e53c663','version':1,
  'outline':[[-114.3235453,48.8074868],[-114.323538,48.8073763],[-114.3234287,48.8073794],[-114.323436,48.80749],[-114.3235453,48.8074868]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "88001095", "8bf06a1a-ab6f-4276-aaa5-2ddd6e53c663"
# footprint pts: NW(-4.27,5.93) SW(-3.74,-6.28) SE(4.27,-5.94) NE(3.74,6.29)
EU = (0.998, 0.042); EV = (-0.042, 0.999); ORIGIN = (-3.74, -6.28)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

EAVE, RIDGE = 2.65, 4.7
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def box_uv(u0, u1, v0, v1, h0, h1, mat="wall"):
        for seg in [S(u0,v0,u1,v0), S(u1,v0,u1,v1), S(u1,v1,u0,v1), S(u0,v1,u0,v0)]:
            B.wall(seg[0], seg[1], h1, mat, h0, 0)
        a,bb,c,d = T(u0,v0),T(u1,v0),T(u1,v1),T(u0,v1)
        g.quad(mat, P(a,h1), P(bb,h1), P(c,h1), P(d,h1), u=2, v=2, normal=[0,1,0])
    def gable_uv(u0,u1,v0,v1,eave,top,axis="v",over=0.55,gmat="wall"):
        # axis v: ridge along v (N-S), gables at v0/v1
        if axis == "v":
            ru = (u0+u1)/2
            B.roof_quad("roof", (T(u0-over,v0-over),eave),(T(u0-over,v1+over),eave),(T(ru,v1+over),top),(T(ru,v0-over),top))
            B.roof_quad("roof", (T(u1+over,v1+over),eave),(T(u1+over,v0-over),eave),(T(ru,v0-over),top),(T(ru,v1+over),top))
            for v in (v0, v1):
                g.triangle(gmat, P(T(u0,v),eave), P(T(u1,v),eave), P(T(ru,v),top))
        else:
            rv = (v0+v1)/2
            B.roof_quad("roof", (T(u0-over,v0-over),eave),(T(u1+over,v0-over),eave),(T(u1+over,rv),top),(T(u0-over,rv),top))
            B.roof_quad("roof", (T(u1+over,v1+over),eave),(T(u0-over,v1+over),eave),(T(u0-over,rv),top),(T(u1+over,rv),top))
            for u in (u0, u1):
                g.triangle(gmat, P(T(u,v0),eave), P(T(u,v1),eave), P(T(u,rv),top))
    # --- original log block: NW portion; front = west gable (road west; text:
    #     addition wraps two SECONDARY facades E+S, porch on front facade)
    LU0, LU1, LV0, LV1 = 0.0, 5.6, 5.2, 12.2
    faces = {"west": S(LU0,LV1,LU0,LV0), "north": S(LU0,LV1,LU1,LV1),
             "east": S(LU1,LV0,LU1,LV1), "south": S(LU1,LV0,LU0,LV0)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        h = 0.32
        while h < EAVE - 0.1:
            B.strip(seg[0], seg[1], h, h+0.07, "trim", 0.045)
            h += 0.33
    for (cu, cv) in [(LU0,LV0),(LU1,LV0),(LU1,LV1),(LU0,LV1)]:
        for i in range(8):
            h = 0.18 + i*0.33
            du = 0.34 if i % 2 == 0 else 0.16
            dv = 0.16 if i % 2 == 0 else 0.34
            box_uv(cu-du/2, cu+du/2, cv-dv/2, cv+dv/2, h, h+0.24, "trim")
    gable_uv(LU0, LU1, LV0, LV1, EAVE, RIDGE, axis="u", over=0.6)
    # log purlin ends under west gable overhang + gable log courses
    for v in (6.0, 7.4, 8.7, 10.0, 11.4):
        ph = RIDGE - abs(v-8.7)/3.5*(RIDGE-EAVE) - 0.18
        box_uv(LU0-0.62, LU0+0.05, v-0.09, v+0.09, ph-0.09, ph+0.09, "trim")
    wf = faces["west"]
    for h, wdt in [(3.05, 4.6), (3.45, 3.5), (3.85, 2.3), (4.25, 1.2)]:
        B.rect(wf[0], wf[1], 0.5, wdt, h, h+0.08, mat="trim", trim=False, mullions=0)
    # west gable front (p.7): wide window north-of-centre, door at south corner
    B.rect(wf[0], wf[1], 0.62, 1.25, 1.05, 2.15, mullions=1)
    B.door(wf[0], wf[1], 0.14, w=0.92, h0=0.12, h1=2.12, transom=False)
    B.steps(wf[0], wf[1], 0.14, w=1.3, top=0.24, n=2)
    # north log side (p.7 right): one small window; south side partly covered
    nf = faces["north"]
    B.rect(nf[0], nf[1], 0.55, 0.85, 1.15, 2.0, mullions=0)
    # brick fireplace chimney through north slope near east end (p.7, 1953)
    c = T(4.4, 10.3); yaw = math.atan2(-EU[1], EU[0])
    g.box("wall", [c[0], 4.35, -c[1]], [0.62, 1.7, 0.62], yaw=yaw)
    g.box("trim", [c[0], 5.22, -c[1]], [0.78, 0.14, 0.78], yaw=yaw)
    # --- 1952 frame addition: east kitchen strip + south bedroom/sun porch
    box_uv(5.6, 8.0, 5.2, 12.2, 0, 2.45, "trim")
    B.roof_quad("roof", (T(5.45,5.05),2.95),(T(5.45,12.35),2.95),(T(8.25,12.35),2.4),(T(8.25,5.05),2.4))
    east_add = S(8.0, 5.2, 8.0, 12.2)
    for t in (0.25, 0.55, 0.85):
        B.rect(east_add[0], east_add[1], t, 1.0, 1.05, 2.0, mullions=0)
    B.strip(east_add[0], east_add[1], 0, 0.28, "accent", 0.05)
    box_uv(0.0, 8.0, 0.0, 5.2, 0, 2.2, "trim")
    B.roof_quad("roof", (T(-0.2,5.35),2.65),(T(8.2,5.35),2.65),(T(8.2,-0.25),2.15),(T(-0.2,-0.25),2.15))
    south_add = S(0.0, 0.0, 8.0, 0.0)
    for t in (0.16, 0.38, 0.62, 0.86):
        B.rect(south_add[0], south_add[1], t, 1.25, 0.95, 2.0, mullions=1)
    B.strip(south_add[0], south_add[1], 0, 0.28, "accent", 0.05)
    se_add = S(8.0, 0.0, 8.0, 5.2)
    B.rect(se_add[0], se_add[1], 0.5, 1.4, 0.95, 2.0, mullions=1)
    west_add = S(0.0, 5.2, 0.0, 0.0)
    for t in (0.3, 0.7):
        B.rect(west_add[0], west_add[1], t, 1.1, 0.95, 2.0, mullions=1)
    p = T(-0.15, 5.0); B.column(p[0], p[1], 0, 2.3, r=0.07, mat="trim", square=True)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "McCarthy, Margaret, Homestead", GERS, B,
        [0.42,0.30,0.20,1], [0.36,0.33,0.30,1], [0.16,0.20,0.24,1], EAVE, 5.3,
        "Manual bespoke from nomination site-form text + Photos pp.1,3,5,7 viewed. "
        "1908 hand-hewn log cabin (log courses, lap-notch corners, purlin ends, log gable), "
        "gable ridge E-W, west gable front window+door, brick chimney; 1952 lower frame "
        "addition east strip + south sun porch with band windows, shed roofs. Eave 2.65m "
        "ridge 4.7m chimney 5.3m by photo proportion (area-default 5.0/6.78 rejected). "
        "Footprint 8.0x12.2m merged rectangle vs described parts flagged. No generator, no photo textures.",
        texture="clapboard")
