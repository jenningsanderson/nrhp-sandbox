#!/usr/bin/env python3
"""MANUAL bespoke: Peoples' Congregational Church (82003179), Sidney, 1910.
Read Section 7 + Photos pp.1,3,5,7 (captions 2,4,6,8; p.9 interior pew).
Evidence: 'Basically rectangular in plan with an engaged square Norman
tower, approximate overall dimensions 40'x70''; poured concrete base,
preformed concrete blocks resembling ashlar above ground, full daylight
basement; 'wood frame, sided with white clapboard'; 'return gable ends and
covered corners'; 'paired stain glass windows with stain glass arched
transoms'; fanlight over entry; 1951 'gable roofed enclosure over stairway
of main entrance... classical portico frames the double doorway'.
Photo p.1 (front from 2nd Ave NW looking SW): NW gable front, entry
enclosure projecting NW, tower engaged at NE front corner, NE side with
paired arched windows, small shed appendage SE side. P.5 tower detail:
paired louvered window under arched transom, open arcaded parapet screen
(4 arches) with pyramidal corner pinnacles, cross on entry gable, portico
pediment on paired pilasters/brackets, fanlight. P.3 distant: crenellated
Norman tower top. P.7 side: 3 paired stained-glass arched windows.
FOOTPRINT FLAG (major): ML polygon rotated rectangle 23.0x8.6m, long axis
NW-SE, vs text 40x70ft = 12.2x21.3m. Anchored to NE edge + NW front corner;
width widened SW to 12.2m per text (extends beyond ML polygon), nave
19.5m + entry projection 3.2m NW. Heights: daylight basement + sanctuary,
eave 6.6 ridge 9.7, tower parapet 12.6 pinnacles 13.6 by photo proportion;
Overture ML height 3.16 / manifest total 7.88 rejected as far too low.
Local: u SE along NE edge, v SW across width, origin NW/NE corner.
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
 {'gersId':'2c7b816a-7c99-41ed-8655-fcec58b25c17','version':4,
  'outline':[[-104.159591,47.714585],[-104.159545,47.714656],[-104.159826,47.714739],[-104.159872,47.714668],[-104.159591,47.714585]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "82003179", "2c7b816a-7c99-41ed-8655-fcec58b25c17"
EU = (0.917, -0.400); EV = (-0.400, -0.917); ORIGIN = (-8.8, 8.51)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 6.6, 9.7

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    U1, V1 = 19.5, 12.2
    faces = {"ne": S(0, 0, U1, 0), "rear": S(U1, 0, U1, V1),
             "sw": S(U1, V1, 0, V1), "front": S(0, V1, 0, 0)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 1.15, "trim", 0.07)        # ashlar concrete base
        B.strip(seg[0], seg[1], EAVE - 0.25, EAVE, "trim", 0.10)  # eave trim
    # basement daylight windows
    for name in ("ne", "sw"):
        seg = faces[name]
        for t in (0.25, 0.5, 0.75):
            B.rect(seg[0], seg[1], t, 0.9, 0.35, 1.0, mullions=1)
    # nave gable roof, ridge along u, return gables front/rear
    vm = V1 / 2
    B.roof_quad("roof", (T(-0.35, -0.4), EAVE), (T(U1 + 0.35, -0.4), EAVE),
                (T(U1 + 0.35, vm), RIDGE), (T(-0.35, vm), RIDGE))
    B.roof_quad("roof", (T(U1 + 0.35, V1 + 0.4), EAVE), (T(-0.35, V1 + 0.4), EAVE),
                (T(-0.35, vm), RIDGE), (T(U1 + 0.35, vm), RIDGE))
    for u in (0, U1):
        g.triangle("wall", P(T(u, 0), EAVE), P(T(u, V1), EAVE), P(T(u, vm), RIDGE))
        # return-eave strips at gable base corners
        seg = S(u, 0, u, V1)
        B.strip(seg[0], seg[1], EAVE - 0.55, EAVE - 0.3, "trim", 0.16)
    # covered corners: corner boards
    for (u, v) in [(0, 0), (0, V1), (U1, 0), (U1, V1)]:
        c = T(u, v); yaw = math.atan2(-EU[1], EU[0])
        g.box("trim", [c[0], EAVE/2, -c[1]], [0.28, EAVE, 0.28], yaw=yaw)
    # paired stained-glass arched windows, NE (photo p.7: 3) + SW inferred
    for name in ("ne", "sw"):
        seg = faces[name]
        for t in (0.38, 0.60, 0.82):
            B.arch(seg[0], seg[1], t, 1.7, 2.7, 5.9)
    # front gable SW portion paired window (entry/tower cover rest)
    fr = faces["front"]
    B.arch(fr[0], fr[1], 0.16, 1.5, 2.7, 5.6)   # t from SW corner
    B.rect(fr[0], fr[1], 0.5, 0.8, 7.3, 8.4, mullions=1)  # gable window
    # rear gable windows + door
    re = faces["rear"]
    for t in (0.3, 0.7):
        B.arch(re[0], re[1], t, 1.4, 2.7, 5.6)
    B.door(re[0], re[1], 0.5, w=1.1, h0=0.2, h1=2.5, transom=False)
    # small shed appendage on NE side near rear (photo p.1 right)
    def uv_box(u0, u1, v0, v1, h0, h1, mat):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1),
                    S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], h1, mat, h0, 0)
    uv_box(16.8, 19.2, -1.5, 0, 0, 2.5, "wall")
    B.roof_quad("roof", (T(16.6, -1.7), 2.5), (T(19.4, -1.7), 2.5),
                (T(19.4, 0.1), 3.15), (T(16.6, 0.1), 3.15))
    # --- 1951 entry enclosure projecting NW, gable front, portico ---
    eu0, ev0, ev1 = -3.2, 3.8, 9.2
    efaces = {"front": S(eu0, ev1, eu0, ev0), "ne": S(eu0, ev0, 0.2, ev0),
              "sw": S(0.2, ev1, eu0, ev1)}
    for seg in efaces.values():
        B.wall(seg[0], seg[1], 3.7, "wall")
        B.strip(seg[0], seg[1], 0, 0.8, "trim", 0.06)
    evm = (ev0 + ev1) / 2
    B.roof_quad("roof", (T(eu0 - 0.3, ev0 - 0.35), 3.7), (T(0.5, ev0 - 0.35), 3.7),
                (T(0.5, evm), 5.5), (T(eu0 - 0.3, evm), 5.5))
    B.roof_quad("roof", (T(0.5, ev1 + 0.35), 3.7), (T(eu0 - 0.3, ev1 + 0.35), 3.7),
                (T(eu0 - 0.3, evm), 5.5), (T(0.5, evm), 5.5))
    g.triangle("wall", P(T(eu0, ev0), 3.7), P(T(eu0, ev1), 3.7), P(T(eu0, evm), 5.5))
    ef = efaces["front"]
    B.door(ef[0], ef[1], 0.5, w=1.7, h0=0.15, h1=2.6, double=True, transom=False)
    B.arch(ef[0], ef[1], 0.5, 1.9, 2.65, 3.55)          # stained-glass fanlight
    B.steps(ef[0], ef[1], 0.5, w=2.2, top=0.15, n=1)
    # classical portico: pediment + paired pilasters with brackets
    for t in (0.22, 0.78):
        B.rect(ef[0], ef[1], t, 0.34, 0.15, 3.15, mat="trim", trim=False, mullions=0)
        B.rect(ef[0], ef[1], t, 0.55, 2.85, 3.2, mat="trim", trim=False, mullions=0)
    # pediment triangle proud of front face
    nvec = (-EU[0], -EU[1])  # NW outward
    def TF(v, h, off=0.28):
        p = T(eu0, v); return [p[0] + nvec[0]*off, h, -(p[1] + nvec[1]*off)]
    g.triangle("trim", TF(ev0 + 0.7, 3.68), TF(ev1 - 0.7, 3.68), TF(evm, 4.68))
    g.triangle("wall", TF(ev0 + 0.95, 3.76, 0.32), TF(ev1 - 0.95, 3.76, 0.32),
               TF(evm, 4.45, 0.32))
    # cross on entry gable ridge (photo p.5)
    c = T(eu0 + 0.15, evm); yaw = math.atan2(-EU[1], EU[0])
    g.box("trim", [c[0], 6.05, -c[1]], [0.09, 1.15, 0.09], yaw=yaw)
    g.box("trim", [c[0], 6.2, -c[1]], [0.09, 0.09, 0.72], yaw=yaw)
    # --- engaged square Norman tower, NE front corner ---
    tu0, tu1, tv0, tv1 = -0.25, 4.3, -0.25, 4.3
    tfaces = {"front": S(tu0, tv1, tu0, tv0), "ne": S(tu0, tv0, tu1, tv0),
              "se": S(tu1, tv0, tu1, tv1), "sw": S(tu1, tv1, tu0, tv1)}
    for seg in tfaces.values():
        B.wall(seg[0], seg[1], 11.15, "wall")
        B.strip(seg[0], seg[1], 0, 1.15, "trim", 0.07)
        B.strip(seg[0], seg[1], 10.85, 11.15, "trim", 0.13)
    # paired louvered window w/ arched transom, front + NE (photo p.5)
    for name in ("front", "ne"):
        seg = tfaces[name]
        B.arch(seg[0], seg[1], 0.5, 1.75, 7.6, 10.55, mat="accent")
    B.rect(tfaces["front"][0], tfaces["front"][1], 0.5, 1.1, 3.2, 5.2, mullions=1)
    # arcaded parapet screen 11.15-12.6: rails + piers, dark recess, flat cap
    uv_box(tu0 + 0.35, tu1 - 0.35, tv0 + 0.35, tv1 - 0.35, 11.15, 12.45, "accent")
    for seg in tfaces.values():
        B.strip(seg[0], seg[1], 11.15, 11.5, "wall", 0.05)
        B.strip(seg[0], seg[1], 12.3, 12.62, "trim", 0.10)
        for i in range(5):  # piers between 4 arches
            B.rect(seg[0], seg[1], 0.06 + i * 0.22, 0.34, 11.5, 12.3,
                   mat="wall", trim=False, mullions=0)
    # corner pinnacles: posts + pyramidal caps
    for (u, v) in [(tu0, tv0), (tu0, tv1), (tu1, tv0), (tu1, tv1)]:
        c = T(u, v)
        g.box("trim", [c[0], 12.35, -c[1]], [0.42, 2.5, 0.42], yaw=yaw)
        g.cone("trim", [c[0], 13.6, -c[1]], 0.34, 0.85, segments=4)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Peoples' Congregational Church", GERS, B,
                [0.98, 0.97, 0.94, 1], [0.38, 0.36, 0.34, 1],
                [0.22, 0.26, 0.30, 1], EAVE, 14.0,
                "Manual bespoke from Section 7 + Photos pp.1,3,5,7 viewed. White "
                "clapboard nave 40x70ft per text, eave 6.6m ridge 9.7m, return "
                "gables, paired stained-glass arched windows, 1951 NW entry "
                "enclosure with classical portico/fanlight/cross, engaged square "
                "Norman tower with arcaded parapet + corner pinnacles to 14.0m. "
                "ML footprint 23x8.6m too narrow vs text - widened SW, flagged. "
                "No generator, no photo textures.", texture="clapboard")
