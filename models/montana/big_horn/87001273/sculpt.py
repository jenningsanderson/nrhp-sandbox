#!/usr/bin/env python3
"""MANUAL bespoke: Simmonsen's House (87001273), c.1920, 4 S. George St.
Read inventory physical description + Photos pp.1,3 (captions 2,4; 1986).
Evidence: long narrow rectangular single-story frame bungalow, gable roof,
brick chimney at centre of ridge, front facade east facing George St with
enclosed entry (gable roof, brackets under eaves), three adjacent windows
north of door under cloth awning with bracketed window box, three brick
steps with metal railing, east elevation wood shingles upper / horizontal
planking lower with single window south of entry, concrete foundation
(probably basement), eight windows on north elevation.
Photo p.3 (east front): main gable faces east, shingled gable with small
vent, entry projects on north half with own cross gable, door at south end
of entry, 3 windows under striped awning + window box north of door,
single tall window in south half, raised dark foundation.
Photo p.1 (north side): long elevation, paired windows near east end,
singles mid, triple group at west end, chimney near centre of ridge,
wide eaves with exposed rafter tails/brackets.
Footprint (Microsoft ML) 9.9 x 7.9 m, long axis E-W - fits main block;
projecting enclosed entry is NOT in the straight east footprint edge, so
entry projects ~1.2 m east of footprint (evidence form, flagged).
Heights by photo proportion (no text height): eave 3.1 m incl. raised
foundation, ridge 5.35 m, chimney 5.95 m. Overture area-default rejected.
Local: u east, v north along footprint axes (~1.3 deg rotation).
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
 {'gersId':'94741101-56e2-401f-b2b5-be04963ee77d','version':4,
  'outline':[[-107.368574,45.3136573],[-107.3685763,45.313729],[-107.3687023,45.313727],[-107.3687,45.3136553],[-107.368574,45.3136573]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "87001273", "94741101-56e2-401f-b2b5-be04963ee77d"
EU = (0.9997, 0.0227); EV = (-0.0227, 0.9997)   # footprint axes
EAVE, RIDGE = 3.1, 5.35
U0, U1, V0, V1 = -4.95, 4.95, -3.96, 3.96       # main block

def T(u, v): return [u*EU[0] + v*EV[0], u*EU[1] + v*EV[1]]
def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def gable_uv(B, u0, u1, v0, v1, eave, top, over=0.45):
    """Gable roof, ridge along u (E-W), gable faces east/west, local coords."""
    g = B.g; vm = (v0 + v1) / 2
    B.roof_quad("roof", (T(u0-over, v0-over), eave), (T(u1+over, v0-over), eave),
                (T(u1+over, vm), top), (T(u0-over, vm), top))
    B.roof_quad("roof", (T(u1+over, v1+over), eave), (T(u0-over, v1+over), eave),
                (T(u0-over, vm), top), (T(u1+over, vm), top))
    for u in (u0, u1):
        g.triangle("wall", P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), top))

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); B.c = (0.0, 0.0); g = B.g
    faces = {"east": seg(U1, V0, U1, V1), "north": seg(U1, V1, U0, V1),
             "west": seg(U0, V1, U0, V0), "south": seg(U0, V0, U1, V0)}
    for name, (a, bb) in faces.items():
        B.wall(a, bb, EAVE, "wall", 0, 0)
        B.strip(a, bb, 0, 0.72, "accent", 0.06)          # raised concrete foundation (dark in photo)
        B.strip(a, bb, EAVE-0.16, EAVE, "trim", 0.10)    # eave frieze
    gable_uv(B, U0, U1, V0, V1, EAVE, RIDGE)
    # rafter-tail brackets under north/south eaves (photo p.1)
    for name in ("north", "south"):
        a, bb = faces[name]
        for i in range(13):
            B.rect(a, bb, (i+0.5)/13, 0.12, EAVE-0.34, EAVE-0.10, mat="trim", trim=False, mullions=0)
    # east front: shingle band upper, single window south of entry, gable vent
    e = faces["east"]
    B.strip(e[0], e[1], 2.55, EAVE, "wall", 0.05)
    B.rect(e[0], e[1], 0.26, 1.05, 1.25, 2.65, mullions=1)          # south window (v~-1.9)
    B.rect(e[0], e[1], 0.50, 0.42, 4.35, 4.75, mat="accent", trim=True, mullions=0)  # gable vent
    # enclosed entry projecting east, north half (v 0.35..3.75)
    EU0, EU1, EV0, EV1, EE, ER = U1, U1+1.25, 0.35, 3.75, 2.95, 4.05
    B.c = T((EU0+EU1)/2, (EV0+EV1)/2)
    efaces = {"east": seg(EU1, EV0, EU1, EV1), "north": seg(EU1, EV1, EU0, EV1),
              "south": seg(EU0, EV0, EU1, EV0)}
    for name, (a, bb) in efaces.items():
        B.wall(a, bb, EE, "wall", 0, 0)
        B.strip(a, bb, 0, 0.72, "accent", 0.06)
    gable_uv(B, EU0-0.1, EU1, EV0, EV1, EE, ER, over=0.38)
    # brackets under entry eaves
    for name in ("north", "south"):
        a, bb = efaces[name]
        for i in range(3):
            B.rect(a, bb, (i+0.5)/3, 0.12, EE-0.36, EE-0.08, mat="trim", trim=False, mullions=0)
    ee = efaces["east"]
    def et(v): return (v - EV0) / (EV1 - EV0)
    B.door(ee[0], ee[1], et(1.05), w=0.95, h0=0.78, h1=2.85, transom=False)
    B.steps(ee[0], ee[1], et(1.05), w=1.5, top=0.78, n=3)           # three brick steps
    for v in (2.05, 2.75, 3.45):                                    # three adjacent windows
        B.rect(ee[0], ee[1], et(v), 0.58, 1.55, 2.55, mullions=0)
    # cloth awning over the three windows: sloped slab + side cheeks
    g.quad("accent", P(T(EU1+0.62, 1.62), 2.42), P(T(EU1+0.62, 3.88), 2.42),
           P(T(EU1+0.04, 3.88), 2.92), P(T(EU1+0.04, 1.62), 2.92), u=4, v=1)
    for v in (1.62, 3.88):
        g.triangle("accent", P(T(EU1+0.04, v), 2.92), P(T(EU1+0.62, v), 2.42), P(T(EU1+0.04, v), 2.42))
    for v in (2.18, 2.75, 3.32):  # awning stripes (photo p.3 striped cloth)
        g.quad("trim", P(T(EU1+0.63, v-0.13), 2.43), P(T(EU1+0.63, v+0.13), 2.43),
               P(T(EU1+0.05, v+0.13), 2.93), P(T(EU1+0.05, v-0.13), 2.93), u=1, v=1)
    # window box on brackets under awning windows
    c = T(EU1+0.22, 2.75); yaw = math.atan2(-EU[1], EU[0])
    g.box("trim", [c[0], 1.38, -c[1]], [0.34, 0.30, 2.15], yaw=yaw)
    for v in (1.95, 2.75, 3.55):
        cc = T(EU1+0.16, v); g.box("trim", [cc[0], 1.12, -cc[1]], [0.30, 0.24, 0.10], yaw=yaw)
    # entry side windows
    B.rect(efaces["north"][0], efaces["north"][1], 0.5, 0.7, 1.4, 2.5, mullions=0)
    B.rect(efaces["south"][0], efaces["south"][1], 0.5, 0.7, 1.4, 2.5, mullions=0)
    B.c = (0.0, 0.0)
    # north elevation: eight windows (text) - pair east, singles, triple west (photo p.1)
    n = faces["north"]
    for u in (4.25, 3.45, 2.65, 1.0, -0.8, -2.65, -3.4, -4.15):
        B.rect(n[0], n[1], (U1-u)/(U1-U0), 0.72, 1.30, 2.60, mullions=1)
    # south elevation inferred (unseen): four windows
    s = faces["south"]
    for u in (-3.6, -1.2, 1.2, 3.6):
        B.rect(s[0], s[1], (u-U0)/(U1-U0), 0.85, 1.30, 2.60, mullions=1)
    # west gable end inferred: two windows + vent
    w = faces["west"]
    for v in (-1.9, 1.9):
        B.rect(w[0], w[1], (v-V0)/(V1-V0), 0.85, 1.30, 2.60, mullions=1)
    B.rect(w[0], w[1], 0.5, 0.42, 4.35, 4.75, mat="accent", trim=True, mullions=0)
    # brick chimney centre of ridge
    cc = T(0.4, 0); yaw = math.atan2(-EU[1], EU[0])
    g.box("accent", [cc[0], (RIDGE+5.95)/2 - 0.4, -cc[1]], [0.62, 1.7, 0.62], yaw=yaw)
    g.box("trim", [cc[0], 5.90, -cc[1]], [0.78, 0.12, 0.78], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Simmonsen's House", GERS, B,
        [0.72, 0.70, 0.62, 1], [0.32, 0.30, 0.28, 1], [0.16, 0.18, 0.20, 1],
        EAVE, 5.95,
        "Manual bespoke from inventory description+Photos pp.1,3 viewed. Single-story "
        "frame bungalow 9.9x7.9m ML footprint, gable ridge E-W, eave 3.1m/ridge 5.35m "
        "by photo proportion, projecting enclosed east entry with awning+window box "
        "(entry not in footprint edge, flagged), 8 north windows, centre-ridge brick "
        "chimney. No generator, no photo textures.",
        texture="clapboard")
