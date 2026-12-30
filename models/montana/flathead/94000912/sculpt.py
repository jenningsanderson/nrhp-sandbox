#!/usr/bin/env python3
"""MANUAL bespoke: Scandinavian Methodist Church (94000912), Kalispell, 1895-96.
Read S7 + Photos pp.1,3,5,7,9 (captions 2,4,6,8,10: views NW,SE,SW,SW,E).
Evidence: one-story T-shaped wood-frame clapboard, Late Gothic Revival,
1/1 double-hung windows with pointed transoms, diamond/fishscale shingles in
gable ends, wide eaves on exposed rafters, concrete foundation, main gabled
roof wood shingles, north wing composition shingles, shed addition NE corner,
steeple at NW corner removed after 1955 (NOT modeled; main entrance now
there), enclosed rear entrance with hipped roof, small rear wing SE.
Photos: cross-gable west end - paired lancets in north gable (p.1), large
tracery lancet in south gable (pp.5,7); main block east with tall paired
lancets in east gable (p.1), side entrance with small hood + narrow lancets
on south wall (pp.1,5), low hip/shed additions on north/rear (pp.3,9),
brick chimney near cross junction. No steeple.
FOOTPRINT: OSM rect 14.35x7.28m = main block only; T cross-wing protrudes
~1.7m N and S beyond it at west end (evidence form sculpted, flagged).
Heights by photo proportion: eave 3.7, main ridge 7.3, cross ridge 6.9,
chimney 8.0. Manifest area-default 5.0/6.84 not used (flagged).
Local: u east along main block, v north; origin SW corner of footprint.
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
 {'gersId':'44d5ef19-ce69-4511-a2a7-1cce606e7575','version':1,
  'outline':[[-114.3199694,48.1954204],[-114.3201585,48.1953932],[-114.3201377,48.1953288],[-114.3199486,48.1953559],[-114.3199694,48.1954204]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000912", "44d5ef19-ce69-4511-a2a7-1cce606e7575"
EAVE, RIDGE, CROSS_RIDGE = 3.7, 7.3, 6.9

def build():
    pts, b = footprint(GERS)
    sw, se, nw = pts[2], pts[3], pts[1]
    eu = [se[0]-sw[0], se[1]-sw[1]]; L = math.hypot(*eu); EU = (eu[0]/L, eu[1]/L)
    ev = [nw[0]-sw[0], nw[1]-sw[1]]; L = math.hypot(*ev); EV = (ev[0]/L, ev[1]/L)
    def T(u, v): return [sw[0]+u*EU[0]+v*EV[0], sw[1]+u*EU[1]+v*EV[1]]
    B = Builder(pts); B.c = T(7.0, 3.64); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    def box(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=yaw)
    def face(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    # --- massing: main block u5.6-14.35 v0-7.28; cross wing u0-5.6 v-1.7-8.98
    walls = [
        face(5.6, 0, 14.35, 0),        # main south
        face(14.35, 0, 14.35, 7.28),   # main east gable end
        face(14.35, 7.28, 5.6, 7.28),  # main north
        face(5.6, 7.28, 5.6, 8.98),    # cross north shoulder E
        face(5.6, 8.98, 0, 8.98),      # cross north gable end
        face(0, 8.98, 0, -1.7),        # cross west wall
        face(0, -1.7, 5.6, -1.7),      # cross south gable end
        face(5.6, -1.7, 5.6, 0),       # cross south shoulder E
    ]
    for a, bb in walls:
        B.wall(a, bb, EAVE, "wall")
        B.strip(a, bb, 0, 0.45, "trim", 0.05)          # concrete foundation
        B.strip(a, bb, EAVE-0.22, EAVE, "trim", 0.06)  # eave frieze
    # --- roofs (wide eaves, exposed rafter tails below)
    def roof_quad(a, bb, c, d):
        g.quad("roof", P(T(*a[:2]), a[2]), P(T(*bb[:2]), bb[2]), P(T(*c[:2]), c[2]), P(T(*d[:2]), d[2]), u=5, v=3)
    # main gable, ridge along u at v=3.64
    roof_quad((5.2, -0.5, EAVE), (14.85, -0.5, EAVE), (14.85, 3.64, RIDGE), (5.2, 3.64, RIDGE))
    roof_quad((14.85, 7.78, EAVE), (5.2, 7.78, EAVE), (5.2, 3.64, RIDGE), (14.85, 3.64, RIDGE))
    # cross gable, ridge along v at u=2.8
    roof_quad((-0.5, -2.2, EAVE), (-0.5, 9.48, EAVE), (2.8, 9.48, CROSS_RIDGE), (2.8, -2.2, CROSS_RIDGE))
    roof_quad((6.1, 9.48, EAVE), (6.1, -2.2, EAVE), (2.8, -2.2, CROSS_RIDGE), (2.8, 9.48, CROSS_RIDGE))
    # gable triangles with fishscale-shingle field (trim inset)
    def gable_tri(p1, p2, apex_uv, apex_h, inset=0.55):
        a, bb, ap = T(*p1), T(*p2), T(*apex_uv)
        g.triangle("wall", P(a, EAVE), P(bb, EAVE), P(ap, apex_h))
        cu, cv = (p1[0]+p2[0]+apex_uv[0])/3, (p1[1]+p2[1]+apex_uv[1])/3
        def shr(p, h):
            return P(T(p[0]+(cu-p[0])*0.16, p[1]+(cv-p[1])*0.16), h+(apex_h-EAVE)*0.10)
        g.triangle("trim", shr(p1, EAVE), shr(p2, EAVE), P(T(apex_uv[0]+(cu-apex_uv[0])*0.16,
                   apex_uv[1]+(cv-apex_uv[1])*0.16), apex_h-(apex_h-EAVE)*0.10))
    gable_tri((14.35, 0), (14.35, 7.28), (14.35, 3.64), RIDGE)       # east
    gable_tri((0, -1.7), (5.6, -1.7), (2.8, -1.7), CROSS_RIDGE)     # cross south
    gable_tri((5.6, 8.98), (0, 8.98), (2.8, 8.98), CROSS_RIDGE)     # cross north
    # exposed rafter tails along main south/north eaves
    for i in range(16):
        u = 6.0 + i*0.55
        box(u, -0.28, 0.09, 0.55, EAVE-0.32, EAVE-0.18, "trim")
        box(u, 7.56, 0.09, 0.55, EAVE-0.32, EAVE-0.18, "trim")
    # --- windows: pointed-transom lancets
    south = face(5.6, 0, 14.35, 0)
    for u in (11.2, 13.0):  # south lancets (pp.1,5)
        B.gothic(south[0], south[1], (u-5.6)/8.75, 0.72, 1.15, 3.35)
    north = face(14.35, 7.28, 5.6, 7.28)
    for u in (9.2, 12.2):
        B.gothic(north[0], north[1], (14.35-u)/8.75, 0.72, 1.15, 3.35)
    east = face(14.35, 0, 14.35, 7.28)
    for v in (2.95, 4.35):  # tall paired lancets, east gable (p.1)
        B.gothic(east[0], east[1], v/7.28, 0.85, 0.95, 5.35)
    csouth = face(0, -1.7, 5.6, -1.7)
    B.gothic(csouth[0], csouth[1], 0.5, 1.9, 0.95, 5.15)  # tracery window pp.5,7
    for du in (-0.6, 0, 0.6):
        B.rect(csouth[0], csouth[1], 0.5+du/5.6, 0.09, 0.95, 4.35, mat="trim", trim=False, mullions=0)
    cnorth = face(5.6, 8.98, 0, 8.98)
    for u in (2.15, 3.45):  # paired lancets, north gable (p.1)
        B.gothic(cnorth[0], cnorth[1], (5.6-u)/5.6, 0.78, 1.15, 4.45)
    west = face(0, 8.98, 0, -1.7)
    for v in (1.2, 6.2):
        B.gothic(west[0], west[1], (8.98-v)/10.68, 0.72, 1.15, 3.35)
    # --- entrances: NW corner (former steeple, now main) + south side hood
    B.door(west[0], west[1], (8.98-7.9)/10.68, w=1.05, h0=0.12, h1=2.35, transom=False)  # NW-corner entrance
    B.steps(west[0], west[1], (8.98-7.9)/10.68, w=1.7, top=0.3, n=2)
    B.door(south[0], south[1], (8.6-5.6)/8.75, w=1.05, h0=0.12, h1=2.35, transom=False)
    B.steps(south[0], south[1], (8.6-5.6)/8.75, w=1.7, top=0.3, n=2)
    # small gabled hood over south entrance (p.1)
    roof_quad((7.75, -1.05, 2.62), (9.45, -1.05, 2.62), (9.45, 0.05, 3.15), (7.75, 0.05, 3.15))
    box(7.9, -0.85, 0.1, 0.1, 0.3, 2.62, "trim"); box(9.3, -0.85, 0.1, 0.1, 0.3, 2.62, "trim")
    # --- enclosed rear entrance, hipped roof, north of main near junction (pp.3,9)
    for a, bb in [face(5.9, 9.0, 8.3, 9.0), face(8.3, 9.0, 8.3, 7.28), face(5.9, 7.28, 5.9, 9.0)]:
        B.wall(a, bb, 2.45, "wall")
    # hip roof over rear entrance
    for a, bb, c, d in [((5.75, 9.15, 2.45), (8.45, 9.15, 2.45), (7.75, 8.15, 3.25), (6.45, 8.15, 3.25)),
                        ((8.45, 7.2, 2.45), (5.75, 7.2, 2.45), (6.45, 8.15, 3.25), (7.75, 8.15, 3.25))]:
        roof_quad(a, bb, c, d)
    g.triangle("roof", P(T(8.45, 9.15), 2.45), P(T(8.45, 7.2), 2.45), P(T(7.75, 8.15), 3.25))
    g.triangle("roof", P(T(5.75, 7.2), 2.45), P(T(5.75, 9.15), 2.45), P(T(6.45, 8.15), 3.25))
    rear = face(5.9, 9.0, 8.3, 9.0)
    B.door(rear[0], rear[1], 0.5, w=0.95, h0=0.1, h1=2.2, transom=False)
    # --- shed-roofed addition, NE corner (S7)
    for a, bb in [face(12.4, 8.85, 14.35, 8.85), face(14.35, 8.85, 14.35, 7.28)]:
        B.wall(a, bb, 2.3, "wall")
    roof_quad((12.25, 9.0, 2.3), (14.5, 9.0, 2.3), (14.5, 7.2, 2.95), (12.25, 7.2, 2.95))
    shed = face(12.4, 8.85, 14.35, 8.85)
    B.rect(shed[0], shed[1], 0.5, 0.8, 1.0, 1.9, mullions=0)
    # --- chimney near cross junction (photos)
    box(5.1, 3.64, 0.62, 0.62, 6.2, 8.0, "roof")
    box(5.1, 3.64, 0.78, 0.78, 7.85, 8.0, "trim")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Scandinavian Methodist Church", GERS, B,
      [0.94, 0.92, 0.87, 1], [0.38, 0.36, 0.34, 1], [0.16, 0.20, 0.24, 1],
      EAVE, 8.0,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. White clapboard T-plan, "
      "cross-gable west end (tracery lancet south gable, paired lancets north), main "
      "gable east (tall paired lancets), fishscale gable fields, wide eaves/rafter "
      "tails, steeple removed (not modeled), hip rear entrance, NE shed addition. "
      "Eave 3.7/ridge 7.3/chimney 8.0 by photo proportion; area-default height not "
      "used. OSM footprint is main rect only, cross-wing protrudes (flagged). "
      "No generator, no photo textures.", texture="clapboard")
