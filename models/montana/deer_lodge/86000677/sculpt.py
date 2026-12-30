#!/usr/bin/env python3
"""MANUAL bespoke: US Post Office--Anaconda Main (86000677), 218 Main St.
Read S7 + Photos pp.1,3 (captions 2,4). Evidence: 2-story central salient
(7 bays) flanked by single-story wings, raised sandstone basement, red brick,
sandstone trim, 4 fluted Ionic columns of colossal order fronting recessed
5-bay entry portico (3 double doors w/ transoms+grilles, paired 4/4 sash in
flanking bays), full sandstone entablature w/ dentils + molded cornice,
copper-clad hipped roof behind cornice, flat tar wing roofs w/ solid
parapets, granite steps full portico width flanked by sandstone buttresses
w/ globe light standards, side facades 3 bays, rear loading vestibule +
platform w/ 3 double doors under metal marquee, rear 2nd story recessed
5 bays (center bricked-in).
Footprint (Overture/OSM) in local uv (u along front S->N, v inward W):
33.7 x 18.9m rectangle + rear loading projection u11.1-21.6, v18.9-27.9.
Front faces ESE (text 'east'). Heights: Overture ML 5.74m = wing parapet
level only; central entablature 10.0m / hip top 11.4m by photo proportion
(wing parapet ~0.59x central cornice in p.1) - flagged override.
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
 {'gersId':'dec4f9cc-1949-40e2-926a-000f5904da84','version':2,
  'outline':[[-112.9534009,46.1287671],[-112.9536391,46.1288073],[-112.9536758,46.1287026],[-112.9537887,46.1287216],[-112.9538212,46.1286289],[-112.9537011,46.1286086],[-112.9537356,46.1285102],[-112.9535046,46.1284713],[-112.9534009,46.1287671]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000677", "dec4f9cc-1949-40e2-926a-000f5904da84"
EU = (0.2374, 0.9714); EV = (-0.9714, 0.2374); ORIGIN = (6.9, -19.0)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U, V = 33.7, 18.9
CU0, CU1 = 5.2, 28.5          # central salient
WING_H, ENT_H, HIP_H = 5.9, 10.0, 11.4

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # ---- massing walls
    # front: wings + corner bays at v=0; portico back wall recessed v=2.4
    B.c = T(16.85, 9)
    for seg, h in [(S(0,0,CU0,0), WING_H), (S(CU1,0,U,0), WING_H),
                   (S(CU0,0,8.5,0), ENT_H), (S(25.2,0,CU1,0), ENT_H)]:
        B.wall(seg[0], seg[1], h, "wall", 0, 0)
    B.c = T(16.85, 6)  # behind portico back wall
    seg = S(8.5, 2.4, 25.2, 2.4); B.wall(seg[0], seg[1], ENT_H, "trim", 0, 0)
    for seg in [S(8.5,0,8.5,2.4), S(25.2,2.4,25.2,0)]:  # portico cheeks
        B.c = T(16.85, 1.2); B.wall(seg[0], seg[1], ENT_H, "trim", 0, 0)
    B.c = T(16.85, 9)
    # sides (wing slabs) + rear
    for seg in [S(0,V,0,0), S(U,0,U,V)]:
        B.wall(seg[0], seg[1], WING_H, "wall", 0, 0)
    for seg in [S(U,V,21.6,V), S(11.1,V,0,V)]:
        B.wall(seg[0], seg[1], WING_H, "wall", 0, 0)
    # central upper side/rear walls above wing roofs
    for seg in [S(CU0,0,CU0,V), S(CU1,V,CU1,0), S(CU1,V,CU0,V)]:
        B.wall(seg[0], seg[1], ENT_H, "wall", WING_H-0.4, 0)
    # rear loading projection
    for seg in [S(11.1,V,11.1,27.9), S(21.6,27.9,21.6,V), S(21.6,27.9,11.1,27.9)]:
        B.c = T(16.35, 23); B.wall(seg[0], seg[1], 4.6, "wall", 0, 0)
    B.c = T(16.85, 9)
    # roofs: flat wing slabs + central hip (copper)
    for (u0,u1) in [(0,CU0),(CU1,U)]:
        a,bb,c,d = T(u0,0),T(u1,0),T(u1,V),T(u0,V)
        g.quad("roof", P(a,WING_H-0.15),P(bb,WING_H-0.15),P(c,WING_H-0.15),P(d,WING_H-0.15),u=2,v=4,normal=[0,1,0])
    a,bb,c,d = T(11.1,V),T(21.6,V),T(21.6,27.9),T(11.1,27.9)
    g.quad("roof", P(a,4.6),P(bb,4.6),P(c,4.6),P(d,4.6),u=2,v=2,normal=[0,1,0])
    # hip over central block, ridge along u
    e, ins = ENT_H-0.25, 5.5
    ry, ru0, ru1 = V/2, CU0+ins, CU1-ins
    B.roof_quad("roof", (T(CU0,0),e),(T(CU1,0),e),(T(ru1,ry),HIP_H),(T(ru0,ry),HIP_H))
    B.roof_quad("roof", (T(CU1,V),e),(T(CU0,V),e),(T(ru0,ry),HIP_H),(T(ru1,ry),HIP_H))
    g.triangle("roof", P(T(CU1,0),e),P(T(CU1,V),e),P(T(ru1,ry),HIP_H))
    g.triangle("roof", P(T(CU0,V),e),P(T(CU0,0),e),P(T(ru0,ry),HIP_H))
    # ---- basement sandstone + water table, all outer faces
    outer = [S(0,0,U,0), S(U,0,U,V), S(U,V,21.6,V), S(11.1,V,0,V), S(0,V,0,0),
             S(11.1,V,11.1,27.9), S(21.6,27.9,21.6,V), S(21.6,27.9,11.1,27.9)]
    for seg in outer:
        B.strip(seg[0], seg[1], 0, 1.05, "trim", 0.07)
        B.strip(seg[0], seg[1], 1.05, 1.28, "trim", 0.14)
    # ---- entablature: front + returns, dentils, cornice
    ent = [S(CU0,-0.15,CU1,-0.15), S(CU1,-0.15,CU1,V), S(CU1,V,CU0,V), S(CU0,V,CU0,-0.15)]
    for seg in ent:
        B.strip(seg[0], seg[1], 8.55, 8.85, "trim", 0.10)   # architrave
        B.strip(seg[0], seg[1], 8.85, 9.45, "trim", 0.04)   # frieze (lettering omitted)
        B.strip(seg[0], seg[1], 9.45, ENT_H, "trim", 0.30)  # projecting cornice
    f = S(CU0,-0.15,CU1,-0.15)
    for i in range(46):
        B.rect(f[0], f[1], (i+0.5)/46, 0.20, 9.18, 9.45, mat="trim", trim=False, mullions=0)
    # wing parapets: cornice + solid parapet panels front/sides/rear
    for seg in [S(0,0,CU0,0), S(CU1,0,U,0), S(U,0,U,V), S(0,V,0,0)]:
        B.strip(seg[0], seg[1], 5.05, 5.32, "trim", 0.16)
        B.strip(seg[0], seg[1], 5.32, WING_H, "wall", 0.05)
        n = max(2, int(5.2/1.3)) if seg[0][0] != seg[1][0] else 12
        for i in range(n):
            B.rect(seg[0], seg[1], (i+0.5)/n, 0.75, 5.38, 5.84, mat="trim", trim=False, mullions=0)
    # ---- portico: 4 Ionic columns, steps, buttresses, globe lamps
    for u in (11.84, 15.18, 18.52, 21.86):
        x, y = T(u, 0.55); B.column(x, y, 1.28, 8.55, r=0.55)
        # Ionic volute hint: wider capital slab
        g.box("trim", [x, 8.42, -y], [1.25, 0.30, 1.05], yaw=math.atan2(-EU[1], EU[0]))
    back = S(8.5, 2.4, 25.2, 2.4); B.c = T(16.85, 6)
    def bt(u): return (u-8.5)/16.7
    for u in (13.5, 16.85, 20.2):  # 3 double doors + transom grille
        B.door(back[0], back[1], bt(u), w=1.9, h0=1.28, h1=4.15, double=True, transom=True)
    for u in (10.17, 23.53):       # paired sash + transom, panel below sill
        B.rect(back[0], back[1], bt(u), 1.7, 2.0, 4.55, mullions=1)
        B.rect(back[0], back[1], bt(u), 1.7, 4.62, 5.25, mullions=1)
        B.rect(back[0], back[1], bt(u), 1.5, 1.35, 1.85, mat="trim", trim=False, mullions=0)
    for u in (10.17, 13.5, 16.85, 20.2, 23.53):  # 2nd-story portico windows
        B.rect(back[0], back[1], bt(u), 1.7, 5.85, 8.15, mullions=1)
    B.strip(back[0], back[1], 5.55, 5.8, "trim", 0.12)  # sill course
    B.c = T(16.85, 9)
    front = S(0, 0, U, 0)
    B.steps(front[0], front[1], 16.85/U, w=16.7, top=1.28, n=6)
    for u in (7.9, 25.8):  # buttresses + globe standards
        x, y = T(u, -0.9)
        g.box("trim", [x, 0.75, -y], [1.1, 1.5, 1.6], yaw=math.atan2(-EU[1], EU[0]))
        B.column(x, y, 1.5, 2.9, r=0.07, mat="accent")
        g.cylinder("trim", [x, 2.9, -y], 0.24, 0.45, segments=10)
    # corner bays: pilasters + single sash each floor; wing front window
    for (u0, u1) in [(CU0, 8.5), (25.2, CU1)]:
        seg = S(u0, 0, u1, 0)
        for t in (0.08, 0.92):
            B.rect(seg[0], seg[1], t, 0.65, 1.28, 8.55, mat="trim", trim=False, mullions=0)
        B.rect(seg[0], seg[1], 0.5, 1.15, 2.0, 4.55, mullions=0)
        B.rect(seg[0], seg[1], 0.5, 1.15, 5.85, 8.15, mullions=0)
    for (u0, u1) in [(0, CU0), (CU1, U)]:
        seg = S(u0, 0, u1, 0)
        B.rect(seg[0], seg[1], 0.5, 1.7, 2.0, 4.55, mullions=1)
        B.rect(seg[0], seg[1], 0.5, 1.7, 4.62, 5.0, mullions=1)
        for t in (0.07, 0.93):  # rusticated sandstone corners
            B.rect(seg[0], seg[1], t, 0.55, 1.28, 5.05, mat="trim", trim=False, mullions=0)
    # ---- sides: wing 3 bays below, central 3 bays above wing roof
    for u_side, flip in [(0, False), (U, True)]:
        seg = S(u_side, 0, u_side, V) if not flip else S(u_side, V, u_side, 0)
        for v in (4.0, 9.45, 14.9):
            t = v/V if not flip else 1-v/V
            B.rect(seg[0], seg[1], t, 1.7, 2.0, 4.55, mullions=1)
    for u_side, flip in [(CU0, False), (CU1, True)]:
        seg = S(u_side, 0, u_side, V) if not flip else S(u_side, V, u_side, 0)
        for v in (4.0, 9.45, 14.9):
            t = v/V if not flip else 1-v/V
            B.rect(seg[0], seg[1], t, 1.5, 6.1, 8.15, mullions=1)
    # ---- rear: lower windows flanking loading proj, upper 5 bays, marquee
    rear = S(U, V, 0, V)
    for u in (3.2, 6.4, 9.4, 24.3, 27.3, 30.5):
        B.rect(rear[0], rear[1], 1-u/U, 1.5, 2.0, 4.55, mullions=1)
    for i, u in enumerate((9.8, 13.3, 16.85, 20.4, 23.9)):
        if i == 2:
            B.rect(rear[0], rear[1], 1-u/U, 1.5, 6.1, 8.15, mat="wall", trim=True, mullions=0)
        else:
            B.rect(rear[0], rear[1], 1-u/U, 1.5, 6.1, 8.15, mullions=1)
    B.strip(rear[0], rear[1], 5.32, WING_H, "wall", 0.05)
    load = S(21.6, 27.9, 11.1, 27.9); B.c = T(16.35, 23)
    for u in (13.2, 16.35, 19.5):
        B.door(load[0], load[1], (21.6-u)/10.5, w=2.0, h0=0.55, h1=3.4, double=True, transom=False)
    B.c = T(16.85, 9)
    for seg in [S(11.1,V,11.1,27.9), S(21.6,27.9,21.6,V)]:
        B.c = T(16.35, 23); B.rect(seg[0], seg[1], 0.5, 1.2, 2.0, 4.1, mullions=0)
    B.c = T(16.85, 9)
    # marquee slab over loading doors + platform
    a,bb,c,d = T(10.9,27.9),T(21.8,27.9),T(21.8,29.6),T(10.9,29.6)
    g.quad("accent", P(a,3.75),P(bb,3.75),P(c,3.55),P(d,3.55),u=3,v=1)
    a,bb,c,d = T(10.9,27.9),T(21.8,27.9),T(21.8,29.8),T(10.9,29.8)
    g.quad("trim", P(a,0.55),P(bb,0.55),P(c,0.55),P(d,0.55),u=3,v=1,normal=[0,1,0])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "US Post Office--Anaconda Main", GERS, B,
        [0.52,0.26,0.20,1], [0.27,0.34,0.31,1], [0.16,0.19,0.22,1], ENT_H, HIP_H,
        "Manual bespoke from S7+Photos pp.1,3 viewed. Red brick, sandstone basement/entablature, 4 colossal Ionic columns, recessed 5-bay portico, single-story wings w/ parapets, copper hip roof, rear loading vestibule+marquee. Overture ML height 5.74m is wing level; entablature 10.0m/hip 11.4m by photo proportion (flagged). No generator, no photo textures, no lettering.",
        texture="brick")
