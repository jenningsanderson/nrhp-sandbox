#!/usr/bin/env python3
"""MANUAL bespoke: Hearst Free Library (73001051), Anaconda, Main & 4th.
Read S7 (1898 Anaconda Standard description quoted in nomination) + Photo p.1.
Evidence: building 72x75ft on 150x140 lot corner Main/Fourth, facing Fourth,
two-story + basement, trussed roof, selected pressed brick, foundations/
trimmings gray Gregson granite, facade pure classical/Grecian, eight granite
steps 38ft long to deep portico, entablature on two massive granite columns
27ft high w/ Corinthian capitals, portico takes half facade, pilasters w/
Corinthian caps supporting heavy copper architrave, plain frieze, heavy
copper cornice, spreading arches of large plate-glass first-floor windows
(ten 7.5x10ft + seven smaller), square second-story windows, double oak
doors under arched marble tablet (no lettering modeled). Photo p.1: corner
view, recessed portico front-left w/ tall columns + wide steps, long side
right w/ 5 upper square bays over arched windows + pedimented side entry,
heavy projecting cornice, very low hip/flat roof behind cornice, granite base.
FOOTPRINT FLAG (minor): Overture polygon 24.5x25.1m vs text 21.9x22.9m
(72x75ft) - polygon ~2m larger each dimension (steps/portico/lawn edge?).
Sculpted text dimensions 22x22.9m aligned to polygon rotation, front on
north edge (facing Fourth), east side to Main. Heights: Overture 9.93m kept
as cornice/eave (27ft columns=8.23m + entablature/cornice fits), low roof
10.6m total.
Local: u east along front, v north; front v=+11.45.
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
 {'gersId':'f0ad56e4-13b9-4443-a8db-981ac54afbee','version':2,
  'outline':[[-112.953212,46.1270418],[-112.9535213,46.1270931],[-112.9535975,46.1268725],[-112.9532882,46.1268212],[-112.953212,46.1270418]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "73001051", "f0ad56e4-13b9-4443-a8db-981ac54afbee"
EAVE, TOTAL = 9.93, 10.35
EU = (0.973, -0.228); EN = (0.228, 0.973)   # from footprint north edge
def T(u, v): return [u*EU[0]+v*EN[0], u*EU[1]+v*EN[1]]
U, V = 11.0, 11.45

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"front": (T(-U,V), T(U,V)), "east": (T(U,V), T(U,-V)),
             "rear": (T(U,-V), T(-U,-V)), "west": (T(-U,-V), T(-U,V))}
    # main walls; front center recessed for portico (u -5.5..5.5 at v=8.4)
    B.wall(T(-U,V), T(-5.5,V), EAVE, "wall", 0, 0)
    B.wall(T(5.5,V), T(U,V), EAVE, "wall", 0, 0)
    B.wall(T(-5.5,8.4), T(5.5,8.4), EAVE, "wall", 0, 0)          # portico back wall
    B.wall(T(-5.5,V), T(-5.5,8.4), EAVE, "wall", 0, 0)           # portico cheeks
    B.wall(T(5.5,8.4), T(5.5,V), EAVE, "wall", 0, 0)
    for name in ("east", "rear", "west"):
        B.wall(faces[name][0], faces[name][1], EAVE, "wall", 0, 0)
    # granite basement/base, string courses, copper architrave+frieze+cornice
    for name, seg in faces.items():
        B.strip(seg[0], seg[1], 0, 1.05, "trim", 0.1)
        B.strip(seg[0], seg[1], 4.85, 5.1, "trim", 0.09)         # floor band
        B.strip(seg[0], seg[1], 8.25, 8.62, "roof", 0.2)         # copper architrave
        B.strip(seg[0], seg[1], 8.62, 9.25, "wall", 0.12)        # plain frieze
        B.strip(seg[0], seg[1], 9.25, EAVE, "roof", 0.42)        # heavy copper cornice
    # low hip roof behind cornice (trussed roof, photo barely visible)
    # hip() is axis-aligned; build in local uv then transform corners manually
    def roof_quad(a, bb, c, d):
        g.quad("roof", P(T(*a[0]),a[1]), P(T(*bb[0]),bb[1]), P(T(*c[0]),c[1]), P(T(*d[0]),d[1]), u=4, v=2)
    iu, iv = U-4.5, V-4.5
    roof_quad(((-U,V),9.7), ((U,V),9.7), ((iu,iv),TOTAL), ((-iu,iv),TOTAL))
    roof_quad(((U,-V),9.7), ((-U,-V),9.7), ((-iu,-iv),TOTAL), ((iu,-iv),TOTAL))
    roof_quad(((U,V),9.7), ((U,-V),9.7), ((iu,-iv),TOTAL), ((iu,iv),TOTAL))
    roof_quad(((-U,-V),9.7), ((-U,V),9.7), ((-iu,iv),TOTAL), ((-iu,-iv),TOTAL))
    roof_quad(((-iu,iv),TOTAL), ((iu,iv),TOTAL), ((iu,-iv),TOTAL), ((-iu,-iv),TOTAL))
    # portico: two massive granite columns 27ft (8.23m) + entablature
    for u in (-3.7, 3.7):
        c = T(u, 10.9); B.column(c[0], c[1], 1.05, 9.28, r=0.56)
    for u in (-5.5, 5.5):                                        # anta pilasters
        B.rect(faces["front"][0], faces["front"][1], (u+U)/(2*U), 0.85, 1.05, 8.25, mat="wall", trim=False, mullions=0)
        B.rect(faces["front"][0], faces["front"][1], (u+U)/(2*U), 1.05, 7.75, 8.25, mat="trim", trim=False, mullions=0)
    # portico entablature beam across columns + ceiling slab
    B.wall(T(-5.5,11.3), T(5.5,11.3), 9.28, "wall", 8.25, 0)
    B.strip(T(-5.5,11.3), T(5.5,11.3), 9.25, EAVE, "roof", 0.35)
    g.quad("trim", P(T(-5.5,11.3),8.25), P(T(5.5,11.3),8.25), P(T(5.5,8.4),8.25), P(T(-5.5,8.4),8.25), u=3, v=1, normal=[0,-1,0])
    # wide granite steps 38ft (11.6m), eight steps, to portico floor 1.05
    B.steps(faces["front"][0], faces["front"][1], 0.5, w=11.6, top=1.05, n=6)
    # portico back: double oak doors, arched tablet above (no lettering),
    # arched windows flanking
    pb = (T(-5.5,8.4), T(5.5,8.4))
    B.door(pb[0], pb[1], 0.5, w=1.9, h0=1.05, h1=3.9, double=True, transom=False)
    B.arch(pb[0], pb[1], 0.5, 1.9, 4.1, 5.0, mat="trim")
    for t in (0.16, 0.84):
        B.arch(pb[0], pb[1], t, 1.7, 1.35, 4.45)
    for t in (0.22, 0.5, 0.78):                                  # hall windows over portico
        B.rect(pb[0], pb[1], t, 1.35, 6.1, 7.9, mullions=1)
    # front wings: pilasters, arched 1st floor, square 2nd (photo p.1 left)
    f = faces["front"]
    for u in (-9.6, -7.4, 7.4, 9.6):
        t = (u+U)/(2*U)
        B.rect(f[0], f[1], t, 0.62, 1.05, 8.25, mat="wall", trim=False, mullions=0)
        B.rect(f[0], f[1], t, 0.85, 7.8, 8.25, mat="trim", trim=False, mullions=0)
    for u in (-8.5, 8.5):
        t = (u+U)/(2*U)
        B.arch(f[0], f[1], t, 1.8, 1.35, 4.45)
        B.rect(f[0], f[1], t, 1.4, 6.05, 7.95, mullions=1)
    # side facades: 5 bays, pilasters, arches below, square above (photo right)
    for name in ("east", "west"):
        seg = faces[name]
        for i in range(6):
            t = 0.06 + i*0.176
            B.rect(seg[0], seg[1], t, 0.62, 1.05, 8.25, mat="wall", trim=False, mullions=0)
            B.rect(seg[0], seg[1], t, 0.85, 7.8, 8.25, mat="trim", trim=False, mullions=0)
        for i in range(5):
            t = 0.148 + i*0.176
            if name == "east" and i == 3:
                continue  # side entry bay below
            B.arch(seg[0], seg[1], t, 1.85, 1.35, 4.45)
            B.rect(seg[0], seg[1], t, 1.4, 6.05, 7.95, mullions=1)
    # pedimented side entry on east (photo p.1 right)
    seg = faces["east"]; t = 0.148 + 3*0.176
    B.door(seg[0], seg[1], t, w=1.5, h0=0.55, h1=3.15, double=True, transom=True)
    B.steps(seg[0], seg[1], t, w=2.4, top=0.55, n=3)
    B.poly(seg[0], seg[1], t, 2.9, [(-.5,3.75),(.5,3.75),(0,4.55)], "trim", 0.32)
    B.rect(seg[0], seg[1], t, 1.4, 6.05, 7.95, mullions=1)
    # rear: plainer 5 bays (inferred, labeled)
    seg = faces["rear"]
    for i in range(5):
        t = 0.14 + i*0.18
        B.arch(seg[0], seg[1], t, 1.7, 1.35, 4.3)
        B.rect(seg[0], seg[1], t, 1.3, 6.05, 7.85, mullions=1)
    B.door(seg[0], seg[1], 0.5, w=1.3, h0=0.4, h1=2.9, double=True, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Hearst Free Library", GERS, B,
        [0.55,0.36,0.28,1],[0.30,0.36,0.33,1],[0.20,0.24,0.28,1], EAVE, TOTAL,
        "Manual bespoke from S7 (1898 description)+Photo p.1 viewed. Pressed brick classical block 72x75ft text dims aligned to Overture rotation, granite base/trim, recessed portico half facade w/ two 27ft granite columns, 38ft steps, pilasters w/ Corinthian caps, copper architrave/cornice, arched plate-glass 1st floor, square 2nd windows, pedimented east side entry, low hip roof. Cornice 9.93m Overture kept, total 10.6m. FOOTPRINT FLAG minor: polygon 24.5x25.1m ~2m larger than text dims. No generator, no photo textures, no tablet lettering.",
        texture="brick")
