#!/usr/bin/env python3
"""MANUAL bespoke: Swanson Boathouse (95001577), Two Medicine Lake, Glacier NP, 1933.
Read S7 + Photos pp.1,3,5 (p.5 interior: exposed trusses, central boat launch).
Evidence: one-storey log-frame, long rectangular footprint perpendicular to shore;
exposed log framing infilled 8in vertical planks; composition sheeting front-gable
roof; stone piers; log members bracket openings; rear (east) pedestrian door of
8in vertical planks; gable end exposed log king truss; north side single six-light
casement flanked either side by pair of six-light casements; south W->E: vertical-
board pedestrian door, pair casements, single window, pair windows; large plywood
double doors beach to mid-point of gable dominate front (west); metal-rail boat
launch extends front into lake; painted brown, white window frames.
Photos p.1 south-west three-quarter (log bays, windows, gable truss, door),
p.3 west front from lake (big double doors, launch rails, piers).
Footprint rotated rectangle 14.5x8.9m bbox, long axis ~E-W (west gable to lake):
fits text. Heights: manifest area-default eave 5.0/total 6.82 has no source;
photo proportion (door ~2.1m, eave ~1.55x door) gives eave 3.3 / ridge 5.35 -
override flagged. Local u=west(-7.1)->east(+7.1) along long axis, v=north(+).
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
 {'gersId':'65117029-c6f4-4107-8a88-ea6cadff0eb6','version':1,
  'outline':[[-113.3696048,48.4832119],[-113.3697957,48.4831964],[-113.3697911,48.4831318],[-113.3695986,48.4831472],[-113.3696048,48.4832119]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "95001577", "65117029-c6f4-4107-8a88-ea6cadff0eb6"
EAVE, TOTAL = 3.3, 5.35
# long-axis unit (east, slightly south) and north unit, from footprint corners
EU = (0.993, -0.119); EV = (0.119, 0.993)   # EV = north
U0, U1, V0, V1 = -7.1, 7.1, -3.55, 3.55
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
YAW = math.atan2(-EU[1], EU[0])

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # faces in (u,v): west front, east rear, north side, south side
    faces = {"west": (T(U0, V0), T(U0, V1)), "east": (T(U1, V1), T(U1, V0)),
             "north": (T(U0, V1), T(U1, V1)), "south": (T(U1, V0), T(U0, V0))}
    for a, bb in faces.values():
        B.wall(a, bb, EAVE, "wall", 0.28, 0)        # brown vertical-plank infill
        B.strip(a, bb, 0.28, 0.55, "accent", 0.07)  # log sill rail
        B.strip(a, bb, EAVE - 0.3, EAVE, "accent", 0.07)  # log top plate
        B.strip(a, bb, 1.72, 1.92, "accent", 0.06)  # mid log rail (photo bays)
    # exposed log posts dividing sides into bays (p.1: ~6 bays)
    for name in ("north", "south"):
        a, bb = faces[name]
        for i in range(7):
            B.rect(a, bb, i / 6, 0.24, 0.28, EAVE, mat="accent", trim=False, mullions=0)
    for name in ("west", "east"):
        a, bb = faces[name]
        for t in (0.0, 0.5, 1.0):
            B.rect(a, bb, t, 0.24, 0.28, EAVE, mat="accent", trim=False, mullions=0)
    # stone piers under sill (text + p.3)
    for u in (-6.6, -4.0, -1.3, 1.3, 4.0, 6.6):
        for v in (V0 + 0.25, V1 - 0.25):
            c = T(u, v)
            g.box("trim", [c[0], 0.16, -c[1]], [0.62, 0.34, 0.62], yaw=YAW)
    # front-gable roof, ridge along u, composition sheeting, overhangs
    # roof planes as quads in local coords (overhang 0.45 eaves, 0.5 gables)
    def rq(p1, p2, p3, p4):
        g.quad("roof", P(T(*p1[0]), p1[1]), P(T(*p2[0]), p2[1]),
               P(T(*p3[0]), p3[1]), P(T(*p4[0]), p4[1]), u=5, v=2)
    rq(((U0 - .5, V0 - .45), EAVE), ((U1 + .5, V0 - .45), EAVE),
       ((U1 + .5, 0), TOTAL), ((U0 - .5, 0), TOTAL))          # south slope
    rq(((U1 + .5, V1 + .45), EAVE), ((U0 - .5, V1 + .45), EAVE),
       ((U0 - .5, 0), TOTAL), ((U1 + .5, 0), TOTAL))          # north slope
    # gable triangles (plank) west + east, king truss on west
    for u, flip in [(U0, False), (U1, True)]:
        a, bb, c = T(u, V0), T(u, V1), T(u, 0)
        if flip: a, bb = bb, a
        g.triangle("wall", P(a, EAVE), P(bb, EAVE), P(c, TOTAL))
    # exposed log king truss, west gable: tie beam, king post, diagonals
    wf = faces["west"]
    B.rect(wf[0], wf[1], 0.5, 6.9, EAVE - 0.05, EAVE + 0.22, mat="accent", trim=False, mullions=0)
    B.rect(wf[0], wf[1], 0.5, 0.26, EAVE, TOTAL - 0.1, mat="accent", trim=False, mullions=0)
    # diagonal struts as rotated thin boxes in west plane
    for sgn in (-1, 1):
        c = T(U0 - 0.14, sgn * 1.55)
        # box yaw in plan + roll approximated by stepped segments
        for i in range(6):
            t = i / 5
            cc = T(U0 - 0.2, sgn * (2.45 - 2.3 * t))
            g.box("accent", [cc[0], EAVE + 0.25 + t * (TOTAL - EAVE - 0.55), -cc[1]],
                  [0.18, 0.32, 0.55], yaw=YAW)
    # --- large plywood double doors, west front, beach to mid-gable
    B.rect(wf[0], wf[1], 0.5, 4.3, 0.1, 2.95, mat="accent", trim=True, mullions=0)
    B.rect(wf[0], wf[1], 0.5, 0.12, 0.1, 2.95, mat="trim", trim=False, mullions=0)  # centre seam
    for hh in (0.85, 1.75, 2.6):  # horizontal ledges/braces
        B.rect(wf[0], wf[1], 0.5, 4.15, hh, hh + 0.16, mat="accent", trim=False, mullions=0)
    # boat launch: twin metal rails west from doors, sleepers (p.3)
    for v in (-0.85, 0.85):
        c = T(U0 - 1.65, v)
        g.box("accent", [c[0], 0.22, -c[1]], [3.5, 0.14, 0.14], yaw=YAW)
    for i in range(5):
        c = T(U0 - 0.5 - i * 0.72, 0)
        g.box("wall", [c[0], 0.1, -c[1]], [0.3, 0.12, 2.3], yaw=YAW)
    # --- north side: pair, single, pair six-light casements (white frames)
    nf = faces["north"]
    def casement(face, t, w=0.95):
        B.rect(face[0], face[1], t, w, 1.25, 2.55, mullions=2)   # white trim via rect trim
        B.rect(face[0], face[1], t, w, 1.87, 1.94, mat="trim", trim=False, mullions=0)
    def tu(u): return (u - U0) / (U1 - U0)          # north face W->E
    def tus(u): return (U1 - u) / (U1 - U0)         # south face E->W
    for u in (-4.6, -3.55, 0.0, 3.55, 4.6):         # pair - single - pair
        casement(nf, tu(u))
    # --- south side W->E: pedestrian door, pair, single, pair
    sf = faces["south"]
    B.door(sf[0], sf[1], tus(-5.4), w=1.0, h0=0.28, h1=2.35, transom=False)
    for u in (-2.9, -1.85, 1.15, 3.9, 4.95):
        casement(sf, tus(u))
    # --- east rear pedestrian door, vertical planks, centred-ish
    ef = faces["east"]
    B.door(ef[0], ef[1], 0.5, w=1.05, h0=0.28, h1=2.4, transom=False)
    for t in (0.38, 0.5, 0.62):  # plank seams
        B.rect(ef[0], ef[1], t, 0.05, 0.3, 2.38, mat="accent", trim=False, mullions=0)
    # small gable vent east
    B.rect(ef[0], ef[1], 0.5, 0.45, 4.15, 4.6, mat="accent", trim=False, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Swanson Boathouse", GERS, B,
        [0.37, 0.26, 0.19, 1], [0.40, 0.38, 0.35, 1], [0.20, 0.14, 0.10, 1],
        EAVE, TOTAL,
        "Manual bespoke from S7+Photos pp.1,3,5 viewed. Brown vertical-plank infill, "
        "exposed dark log posts/rails, front-gable composition roof, west king truss, "
        "large plywood double doors to mid-gable, boat-launch rails west, stone piers, "
        "white-framed six-light casements in text-specified north/south patterns, east "
        "plank pedestrian door. Height override flagged: manifest area-default "
        "5.0/6.82m unsourced; eave 3.3/ridge 5.35m by photo proportion. Footprint "
        "rotated rectangle fits. No generator, no photo textures.", texture="clapboard")
