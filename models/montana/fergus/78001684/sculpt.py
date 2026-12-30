#!/usr/bin/env python3
"""MANUAL bespoke: St. Joseph's Hospital, Lewistown (78001684).
Read S7 + Photos pp.1,3,5,7,9,11,13 (captions even pp.; p.1 chapel
interior, p.3 1933 addition chapel windows+statuary niche, p.5 niche/statue
of St Joseph, p.7 upper floors/parapet/chapel/niche, p.9 1933 addition
basement, pp.11,13 interiors).
Evidence: complex on hill, started 1906, additions 1913-1953. Central
rough-faced native sandstone unit 2.5 stories above grade + lower floor half
below grade, stone balustrade around second-floor roof deck over entry
porch, original entry door in large semicircular head with keystone/
voussoirs + semicircular transom, upper door onto porch roof deck, tall
narrow 1/1 double-hung windows (upper semicircular heads w/ keystone,
lower horizontal lintels + rectangular transoms), stone parapet with blind
arcading of rectangular spaces, central portion rises above parapet with
name plaque (no lettering modeled) + distinctive botonee stone cross.
1913 L wing SSE sandstone w/ projecting entry vestibule; 1926 wing ENE
40x66ft; NNW extension with sculptural niche, semicircular compound arch,
statue of St Joseph, false-fronted gable breaking parapet, chapel with
2-story semicircular-head stained windows on SW facade; 1935 NW sandstone
wing 3 floors+basement; 1936 nursing school farther NW, skyway-connected,
39x84ft, concrete foundation to first-floor sills, brick upper walls, dressed
stone trim/quoins, low gable pediment above roofline with arched statue
niche, decorative brick/stone parapet. Boiler house (1945, separate south)
+ laundry (1933, skyway to NE wing) are separate buildings.
FOOTPRINT: Overture/OSM polygon is the whole merged complex ~82m NW-SE
(local u NE / v NW: u -13.1..22.6, v -46.5..35.1). Decomposition follows
polygon steps: SE stone wing, central original, NW chapel stone wing, and
NE-offset NW nursing-school block. Separate boiler/laundry not in polygon,
not modeled (flagged). Principal facade SW (chapel/entry, S7+photos).
Heights: Overture ML 7.68m rejected - 2.5-3 tall stories + half-basement +
parapet in photos pp.7,9 is ~11.2m parapet, central cross 14.7m. Flagged.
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
 {'gersId':'34cdf339-eb0a-41ee-8c75-d4facae5335c','version':2,
  'outline':[[-109.4193948,47.0689249],[-109.4197278,47.068706],[-109.419623,47.068632],[-109.419549,47.068607],[-109.419367,47.068481],[-109.41938,47.068463],[-109.419258,47.0683785],[-109.419209,47.0684113],[-109.419057,47.068306],[-109.419091,47.068261],[-109.418994,47.068193],[-109.41897,47.068185],[-109.4188052,47.068295],[-109.419077,47.068484],[-109.419054,47.068516],[-109.419133,47.0685717],[-109.419169,47.068548],[-109.4194141,47.068721],[-109.4192545,47.0688259],[-109.4193948,47.0689249]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "78001684", "34cdf339-eb0a-41ee-8c75-d4facae5335c"
EU = (math.cos(math.radians(45)), math.sin(math.radians(45)))
EV = (-math.sin(math.radians(45)), math.cos(math.radians(45)))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
PARAPET = 11.2

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def center(u0, u1, v0, v1): B.c = tuple(T((u0+u1)/2, (v0+v1)/2))
    def block(u0, u1, v0, v1, h, mat="wall"):
        center(u0, u1, v0, v1)
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], h, mat, 0, 0)
            B.strip(seg[0], seg[1], 0, 1.15, "trim", 0.06)          # half-basement/concrete base
            B.strip(seg[0], seg[1], h-0.32, h, "trim", 0.14)        # parapet coping
            # blind arcading: small recessed rectangles below coping (S7, photos)
            n = max(3, int(math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1]) / 2.45))
            for i in range(n):
                B.rect(seg[0], seg[1], (i+0.5)/n, 0.62, h-1.25, h-0.45, mat="accent", trim=False, mullions=0)
        a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        g.quad("roof", P(a, h-0.55), P(bb, h-0.55), P(c, h-0.55), P(d, h-0.55), u=6, v=6, normal=[0, 1, 0])
    def windows(seg, positions, floors=((1.55, 3.1, "rect"), (4.1, 6.9, "rect"), (7.5, 10.15, "arch"))):
        L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])
        for p in positions:
            t = p / L
            if not (0.02 < t < 0.98): continue
            for h0, h1, kind in floors:
                if kind == "arch":
                    B.arch(seg[0], seg[1], t, 0.95, h0, h1, mat="accent", keystone=True)
                elif h0 < 2:
                    B.rect(seg[0], seg[1], t, 0.85, h0, h1, mullions=0)
                else:
                    B.rect(seg[0], seg[1], t, 0.95, h0, h1, mullions=0)
                    B.rect(seg[0], seg[1], t, 0.95, h1+0.08, h1+0.42, mat="accent", trim=False, mullions=0)  # transom
    def cross(u, v, h, s=1.3):
        c = T(u, v); yaw = math.atan2(-EU[1], EU[0])
        g.box("accent", [c[0], h+0.55*s, -c[1]], [0.16*s, 1.25*s, 0.16*s], yaw=yaw)
        g.box("accent", [c[0], h+0.78*s, -c[1]], [0.72*s, 0.16*s, 0.16*s], yaw=yaw)
        for du in (-0.36*s, 0.36*s):  # botonee knob ends
            cc = T(u+du, v); g.box("accent", [cc[0], h+0.78*s, -cc[1]], [0.24*s, 0.24*s, 0.2*s], yaw=yaw)

    # massing blocks following footprint steps
    block(-12.7, 5.2, -46.2, -16.0, PARAPET)        # SE 1913/1926 stone wings
    block(-12.7, 5.3, -16.0, 1.0, PARAPET)          # central original 1906
    block(-10.5, 5.7, 1.0, 19.5, PARAPET)           # NNW chapel extension / 1935 wing
    block(5.7, 22.4, 19.5, 34.6, 10.6)              # 1936 nursing school (brick, see note)
    # skyway central->nursing
    center(3.0, 8.0, 17.5, 20.5)
    for seg in [S(3.0, 18.2, 8.5, 18.2), S(8.5, 20.2, 3.0, 20.2)]:
        B.wall(seg[0], seg[1], 8.4, "wall", 6.2, 0)
        for t in (0.25, 0.5, 0.75): B.rect(seg[0], seg[1], t, 0.9, 6.7, 8.0, mullions=0)
    a, bb, c, d = T(3.0, 18.2), T(8.5, 18.2), T(8.5, 20.2), T(3.0, 20.2)
    g.quad("roof", P(a, 8.4), P(bb, 8.4), P(c, 8.4), P(d, 8.4), u=2, v=1, normal=[0, 1, 0])

    # SW principal facade windows (u = SW face), bays along v
    center(-12.7, 5.3, -46.2, 1.0)
    seg = S(-12.7, -45.0, -12.7, -17.0); windows(seg, [2.5+i*3.1 for i in range(9)])
    seg = S(-12.7, -16.0, -12.7, 0.0); windows(seg, [1.8, 4.9, 11.2, 14.3])  # gap at entry porch centre
    # NE rear facade
    seg = S(5.2, -16.0, 5.2, -45.0); windows(seg, [2.5+i*3.1 for i in range(9)])
    seg = S(5.3, 0.0, 5.3, -16.0); windows(seg, [2.2+i*3.1 for i in range(5)])
    # SE end + NW chapel-block NE side
    center(-12.7, 5.2, -46.2, -16.0)
    seg = S(5.2, -46.2, -12.7, -46.2); windows(seg, [3.0, 6.2, 9.4, 12.6, 15.8])
    center(-10.5, 5.7, 1.0, 19.5)
    seg = S(5.7, 19.5, 5.7, 1.0); windows(seg, [2.5+i*3.1 for i in range(6)])
    seg = S(5.7, 19.5, -10.5, 19.5); windows(seg, [3.0, 6.4, 9.8, 13.2])
    # chapel SW: 3 two-story stained arch windows + statue niche + false gable (photos pp.3,5,7)
    seg = S(-10.5, 2.0, -10.5, 19.0)
    for p in (4.2, 7.6, 11.0):
        B.arch(seg[0], seg[1], p/17.0, 1.15, 3.4, 10.2, mat="accent")
    for p in (1.6, 14.6):
        B.arch(seg[0], seg[1], p/17.0, 0.95, 7.5, 10.15, mat="accent", keystone=True)
        B.rect(seg[0], seg[1], p/17.0, 0.95, 4.1, 6.9, mullions=0)
    # niche at v~15.8 on SW face: arched recess, abstract statue, plaque panel below
    B.arch(seg[0], seg[1], 13.8/17.0, 1.25, 6.4, 10.3, mat="accent")
    nc = T(-10.85, 15.8)
    g.cylinder("trim", [nc[0], 6.6, -nc[1]], 0.34, 2.5, segments=10)
    g.sphere("trim", [nc[0], 9.35, -nc[1]], 0.34, y_scale=1.15, segments=12, rings=8)
    B.rect(seg[0], seg[1], 13.8/17.0, 1.25, 3.6, 6.3, mat="trim", trim=False, mullions=0)
    # false-fronted gable above parapet over niche
    g.triangle("wall", P(T(-10.65, 13.6), PARAPET-0.1), P(T(-10.65, 18.0), PARAPET-0.1), P(T(-10.65, 15.8), PARAPET+1.35))
    B.wall(T(-10.65, 13.6), T(-9.9, 13.6), PARAPET+0.55, "wall", PARAPET-0.1, 0)
    B.wall(T(-9.9, 18.0), T(-10.65, 18.0), PARAPET+0.55, "wall", PARAPET-0.1, 0)
    # central raised portion + plaque (blank) + botonee cross, SW face
    center(-12.7, 5.3, -16.0, 1.0)
    seg = S(-12.7, -11.5, -12.7, -4.5)
    B.wall(seg[0], seg[1], PARAPET+1.15, "wall", PARAPET-0.2, 0.12)
    B.rect(seg[0], seg[1], 0.5, 3.6, PARAPET-0.15, PARAPET+0.75, mat="trim", trim=False, mullions=0)
    cross(-13.0, -8.0, PARAPET+1.15, 2.0)
    # entry porch projection SW centre: arched door, upper door, roof-deck balustrade
    block(-14.6, -12.7, -10.6, -5.4, 5.6)
    center(-14.6, -12.7, -10.6, -5.4)
    seg = S(-14.6, -10.6, -14.6, -5.4)
    B.arch(seg[0], seg[1], 0.5, 1.9, 0.5, 4.4, mat="accent", keystone=True)
    B.rect(seg[0], seg[1], 0.5, 0.08, 0.5, 3.9, mat="trim", trim=False, mullions=0)
    B.steps(seg[0], seg[1], 0.5, w=2.8, top=0.5, n=3)
    for seg2 in [S(-14.6, -10.6, -14.6, -5.4), S(-14.6, -5.4, -12.7, -5.4), S(-12.7, -10.6, -14.6, -10.6)]:
        n = 9
        for i in range(n):  # balusters
            B.rect(seg2[0], seg2[1], (i+0.5)/n, 0.13, 5.6, 6.45, mat="trim", trim=False, mullions=0)
        B.strip(seg2[0], seg2[1], 6.45, 6.62, "trim", 0.05)
    seg = S(-12.7, -10.6, -12.7, -5.4)  # upper door onto deck (behind porch, visible above)
    B.arch(seg[0], seg[1], 0.5, 1.5, 6.7, 10.1, mat="accent", keystone=True)
    # 1913 projecting entry vestibule, SW face SE wing
    block(-14.2, -12.7, -38.5, -34.5, 5.2)
    center(-14.2, -12.7, -38.5, -34.5)
    seg = S(-14.2, -38.5, -14.2, -34.5)
    B.arch(seg[0], seg[1], 0.5, 1.6, 0.5, 4.0, mat="accent", keystone=True)
    B.steps(seg[0], seg[1], 0.5, w=2.4, top=0.5, n=3)
    # nursing school: quoins, pediment+niche on SW long face, regular windows
    center(5.7, 22.4, 19.5, 34.6)
    seg = S(5.7, 20.5, 5.7, 33.6); windows(seg, [1.8+i*2.9 for i in range(5)],
          floors=((1.55, 3.1, "rect"), (4.1, 6.6, "rect"), (7.4, 9.7, "rect")))
    seg = S(22.4, 33.6, 22.4, 20.5); windows(seg, [1.8+i*2.9 for i in range(5)],
          floors=((1.55, 3.1, "rect"), (4.1, 6.6, "rect"), (7.4, 9.7, "rect")))
    seg = S(6.7, 34.6, 21.4, 34.6); windows(seg, [2.2+i*3.0 for i in range(5)],
          floors=((1.55, 3.1, "rect"), (4.1, 6.6, "rect"), (7.4, 9.7, "rect")))
    seg = S(21.4, 19.5, 6.7, 19.5); windows(seg, [2.2, 5.2, 11.2, 14.2],
          floors=((1.55, 3.1, "rect"), (4.1, 6.6, "rect"), (7.4, 9.7, "rect")))
    # dressed-stone quoins at nursing corners + central pediment/niche (SE face)
    for (qu, qv) in [(5.7, 19.5), (22.4, 19.5), (22.4, 34.6), (5.7, 34.6)]:
        c = T(qu, qv); yaw = math.atan2(-EU[1], EU[0])
        g.box("trim", [c[0], 5.3, -c[1]], [0.65, 10.6, 0.65], yaw=yaw)
    seg = S(21.4, 19.5, 6.7, 19.5)
    B.arch(seg[0], seg[1], 0.5, 1.2, 7.6, 10.0, mat="accent")
    nc = T(14.05, 19.15)
    g.cylinder("trim", [nc[0], 7.7, -nc[1]], 0.3, 1.7, segments=10)
    g.triangle("wall", P(T(11.4, 19.35), 10.5), P(T(16.7, 19.35), 10.5), P(T(14.05, 19.35), 11.9))
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "St. Joseph's Hospital", GERS, B,
        [0.80, 0.72, 0.60, 1], [0.40, 0.38, 0.36, 1], [0.20, 0.24, 0.28, 1], PARAPET, 14.7,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9,11,13 viewed. Rough-faced sandstone complex, blind-arcade parapet, semicircular-head upper windows w/ keystones, entry porch roof deck w/ balustrade, central plaque (blank) + botonee cross, chapel 2-story stained windows, St Joseph statue niche under false gable, nursing-school block w/ quoins/pediment/niche + skyway. Parapet 11.2m/cross 14.7m by story count+photos (Overture ML 7.68m rejected, flagged). Footprint is whole merged complex; separate boiler/laundry not modeled. No generator, no photo textures.",
        texture="stone")
