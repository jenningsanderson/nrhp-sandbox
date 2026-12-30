#!/usr/bin/env python3
"""MANUAL bespoke: St. Ignatius Mission (73001053), 1891 brick church.
Read nomination text + Photos PDF p.1 exterior (from southwest facing
northeast, Dec 1971) and p.3 interior facing east; captions pp.2,4.
Evidence: 'exterior dimensions are 120 feet by 60 feet. The belfry is
nearly 100 feet high', exterior brick fired nearby, stained glass (1950s),
interior murals (not modeled). Photo p.1: central square front tower with
flat top, small cupola/cross, arched belfry opening, light buttress/
pilaster strips, steep gable nave roof, tall Gothic side windows with
light tracery, lower transept/annex gable at east with rose window and
shaped parapet. Principal facade = west gable end with tower (photo
viewpoint SW + church convention), not longest edge.
Footprint: Overture polygon 42x27m bbox, long axis WNW-ESE; west edge
17.7m ~= 60ft width, length ~=120ft + transept/annex - used as outline.
Heights: eave 8.8m (Overture ML 9.25m cross-check), nave ridge 15.2m by
photo pitch, tower shaft 24m, cupola/cross to 29.5m per text 'belfry
nearly 100 feet' (30.5m) - text override flagged, photo alone suggests less.
Local coords: u west->east along nave, v south->north across.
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
 {'gersId':'2f0663e1-2feb-45b5-a39f-732701ae6640','version':3,
  'outline':[[-114.1030501,47.3147332],[-114.1032187,47.3147763],[-114.1033008,47.3146286],[-114.1031176,47.3145818],[-114.103131,47.3145576],[-114.1030671,47.3145413],[-114.1030419,47.3145867],[-114.1028176,47.3145294],[-114.1027446,47.3146609],[-114.1029759,47.3147199],[-114.1029641,47.314741],[-114.1030357,47.3147592],[-114.1030501,47.3147332]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "73001053", "2f0663e1-2feb-45b5-a39f-732701ae6640"
EAVE, RIDGE, TOWER, TOTAL = 8.8, 15.2, 24.0, 29.5

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # local frame from footprint: west edge pts[1]->pts[2], east pts[8]->pts[7]
    Wm = [(pts[1][0]+pts[2][0])/2, (pts[1][1]+pts[2][1])/2]
    Em = [(pts[8][0]+pts[7][0])/2, (pts[8][1]+pts[7][1])/2]
    du = [Em[0]-Wm[0], Em[1]-Wm[1]]; LU = math.hypot(*du)
    EU = [du[0]/LU, du[1]/LU]; EV = [-EU[1], EU[0]]  # northward
    if EV[1] < 0: EV = [-EV[0], -EV[1]]
    def T(u, v): return [Wm[0]+EU[0]*u+EV[0]*v, Wm[1]+EU[1]*u+EV[1]*v]
    W2 = 8.6  # half width (17.2m ~ 60ft less wall inset)
    yaw = math.atan2(-EU[1], EU[0])
    # --- nave/annex walls on footprint outline
    n = len(pts)
    for i in range(n):
        a, bb = pts[i], pts[(i+1) % n]
        if math.hypot(bb[0]-a[0], bb[1]-a[1]) < 0.8: continue
        B.wall(a, bb, EAVE, "wall", 0, 0)
        B.strip(a, bb, 0, 0.7, "trim", 0.05)
        B.strip(a, bb, EAVE-0.45, EAVE-0.1, "trim", 0.09)  # corbelled eave band
    # --- steep nave gable roof (west 2/3) + lower east annex roof
    def gable_roof(u0, u1, eave, ridge, half=W2+0.45):
        B.roof_quad("roof", (T(u0, -half), eave), (T(u1, -half), eave),
                    (T(u1, 0), ridge), (T(u0, 0), ridge))
        B.roof_quad("roof", (T(u1, half), eave), (T(u0, half), eave),
                    (T(u0, 0), ridge), (T(u1, 0), ridge))
        # gable triangles (brick) at both ends, inset to wall line
        for u in (u0+0.45, u1-0.45):
            g.triangle("wall", P(T(u, -W2), eave), P(T(u, W2), eave), P(T(u, 0), ridge))
    gable_roof(-0.4, 26.5, EAVE, RIDGE)
    gable_roof(25.5, LU+0.4, EAVE-1.6, RIDGE-3.4)   # lower east annex/apse roof
    # transept cross-gable near u=24, protruding south with rose (photo right)
    for sgn in (-1, 1):
        v0, v1 = sgn*3.0, sgn*(W2+1.1)
        seg = (T(21.5, v1), T(27.5, v1))
        B.wall(seg[0], seg[1], EAVE-0.6, "wall", 0, 0)
        B.roof_quad("roof", (T(21.5, v1), EAVE-0.6), (T(24.5, v1), RIDGE-2.2),
                    (T(24.5, v0), RIDGE-2.2), (T(21.5, v0), EAVE-0.6))
        B.roof_quad("roof", (T(24.5, v1), RIDGE-2.2), (T(27.5, v1), EAVE-0.6),
                    (T(27.5, v0), EAVE-0.6), (T(24.5, v0), RIDGE-2.2))
        g.triangle("wall", P(T(21.5, v1), EAVE-0.6), P(T(27.5, v1), EAVE-0.6),
                   P(T(24.5, v1), RIDGE-2.2))
        B.disc(seg[0], seg[1], 0.5, 1.7, EAVE+1.5, mat="accent", ring=True)
        B.gothic(seg[0], seg[1], 0.5, 1.5, 2.2, 6.8)
    # --- central west tower: square shaft, flat top, cupola + cross
    tu0, tu1, tv = -1.2, 4.6, 3.45
    tower_faces = [(T(tu0, -tv), T(tu1, -tv)), (T(tu1, -tv), T(tu1, tv)),
                   (T(tu1, tv), T(tu0, tv)), (T(tu0, tv), T(tu0, -tv))]
    for a, bb in tower_faces:
        B.wall(a, bb, TOWER, "wall", 0, 0)
        B.strip(a, bb, TOWER-1.0, TOWER-0.45, "trim", 0.16)  # cornice
        B.strip(a, bb, 0, 0.7, "trim", 0.05)
    cap = [T(tu0, -tv), T(tu1, -tv), T(tu1, tv), T(tu0, tv)]
    g.quad("roof", P(cap[0], TOWER), P(cap[1], TOWER), P(cap[2], TOWER), P(cap[3], TOWER),
           u=2, v=2, normal=[0, 1, 0])
    # corner pinnacles + cupola + cross (photo: small white cupola)
    for u, v in [(tu0+0.3, -tv+0.3), (tu0+0.3, tv-0.3), (tu1-0.3, -tv+0.3), (tu1-0.3, tv-0.3)]:
        c = T(u, v); g.box("trim", [c[0], TOWER+0.55, -c[1]], [0.42, 1.1, 0.42], yaw=yaw)
    c = T((tu0+tu1)/2, 0)
    g.box("trim", [c[0], TOWER+1.15, -c[1]], [2.2, 2.3, 2.2], yaw=yaw)
    for a, bb in [(T(0.6, -1.12), T(2.8, -1.12)), (T(2.8, 1.12), T(0.6, 1.12)),
                  (T(0.58, 1.1), T(0.58, -1.1))]:
        B.arch(a, bb, 0.5, 0.95, TOWER+0.45, TOWER+2.05, mat="accent")
    # pyramidal cupola cap via 4 triangles + cross to TOTAL
    apex = [c[0], TOTAL-1.7, -c[1]]
    for u, v in [(0.45, -1.25), (2.95, -1.25), (2.95, 1.25), (0.45, 1.25)]:
        pass
    corners = [T(0.45, -1.25), T(2.95, -1.25), T(2.95, 1.25), T(0.45, 1.25)]
    for i in range(4):
        g.triangle("roof", P(corners[i], TOWER+2.3), P(corners[(i+1) % 4], TOWER+2.3), apex)
    g.box("trim", [c[0], (TOTAL-1.7+TOTAL)/2, -c[1]], [0.14, 1.7, 0.14], yaw=yaw)
    g.box("trim", [c[0], TOTAL-0.55, -c[1]], [0.95, 0.14, 0.14], yaw=yaw)
    for u, v in [(tu0+0.25, -tv+0.25), (tu0+0.25, tv-0.25), (tu1-0.25, -tv+0.25), (tu1-0.25, tv-0.25)]:
        c = T(u, v); g.box("trim", [c[0], 11.0, -c[1]], [0.38, 22.0, 0.38], yaw=yaw)  # light corner pilasters
    # belfry arched openings near tower top, all faces (photo south/west)
    for a, bb in tower_faces:
        B.arch(a, bb, 0.5, 1.35, TOWER-4.6, TOWER-1.5, mat="accent")
    # west facade: main door in tower base, tall Gothic window above,
    # flanking buttresses with light caps (photo)
    west = tower_faces[3]
    B.gothic(west[0], west[1], 0.5, 1.9, 0.25, 4.4, mat="accent")
    B.gothic(west[0], west[1], 0.5, 1.6, 6.2, 13.5)
    B.steps(west[0], west[1], 0.5, w=3.0, top=0.25, n=2)
    for v in (-W2+0.5, -3.6, 3.6, W2-0.5):
        c = T(-0.55, v); g.box("wall", [c[0], 3.4, -c[1]], [1.1, 6.8, 0.85], yaw=yaw)
        c = T(-0.6, v); g.box("trim", [c[0], 6.95, -c[1]], [1.25, 0.35, 1.0], yaw=yaw)
    # west gable windows flanking tower
    wface = (pts[2], pts[1])
    B.gothic(wface[0], wface[1], 0.16, 1.3, 3.0, 7.6)
    B.gothic(wface[0], wface[1], 0.84, 1.3, 3.0, 7.6)
    # --- tall Gothic nave windows: south edges 2->3 and 6->7, north 1->0, 9->8
    for edge, ts in [((pts[2], pts[3]), [0.18, 0.38, 0.58, 0.78, 0.94]),
                     ((pts[6], pts[7]), [0.16, 0.38, 0.6, 0.82]),
                     ((pts[1], pts[0]), [0.2, 0.42, 0.64, 0.86]),
                     ((pts[9], pts[8]), [0.18, 0.4, 0.62, 0.84])]:
        for t in ts:
            B.gothic(edge[0], edge[1], t, 1.45, 2.1, 7.5)
    c = T(LU-0.2, 0); g.box("trim", [c[0], RIDGE-2.6, -c[1]], [0.12, 1.3, 0.12], yaw=yaw)
    g.box("trim", [c[0], RIDGE-2.25, -c[1]], [0.75, 0.12, 0.12], yaw=yaw)
    # east end window + side door south annex
    B.gothic(pts[7], pts[8], 0.5, 1.7, 2.6, 7.8)
    B.door(pts[6], pts[7], 0.94, w=1.2, h0=0.2, h1=2.8, transom=False)
    # buttresses between south nave windows
    for u in (6.5, 11.5, 16.5, 20.5):
        c = T(u, -W2-0.35); g.box("wall", [c[0], 2.9, -c[1]], [0.8, 5.8, 0.9], yaw=yaw)
        c = T(u, W2+0.35); g.box("wall", [c[0], 2.9, -c[1]], [0.8, 5.8, 0.9], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "St. Ignatius Mission", GERS, B,
        [0.58, 0.36, 0.28, 1], [0.40, 0.38, 0.36, 1], [0.22, 0.28, 0.38, 1],
        EAVE, TOTAL,
        "Manual bespoke from nomination text + Photos p.1 exterior/p.3 interior viewed. "
        "1891 brick church 120x60ft on Overture footprint, steep nave gable ridge 15.2m, "
        "central west tower shaft 24m with flat top, cupola and cross to 29.5m per text "
        "'belfry nearly 100 feet high' (override flagged), tall Gothic stained-glass windows, "
        "transept rose gables, lower east annex roof, eave 8.8m (Overture ML 9.25m cross-check). "
        "Log cabin/hospital outbuildings not modeled. No generator, no photo textures.",
        texture="brick")
