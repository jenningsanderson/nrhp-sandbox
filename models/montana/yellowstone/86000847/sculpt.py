#!/usr/bin/env python3
"""MANUAL bespoke: Masonic Temple (86000847), Billings, 1909, Link & Haire.
Read S7 + Photos pp.1,3 (exteriors looking SE/SW),5,7 interiors,9 cornerstone.
Evidence: 3.5-story Second Renaissance Revival, rectangular, primary north
facade on 3rd Ave seven bays divided in thirds by slightly projecting
pedimented central entrance; east facade on N Broadway similar to central
third with 3 engaged fluted terra-cotta Ionic columns dividing 4 windows;
buff brick north+east over red brick, west red brick simple 2+2 windows,
south party wall; stone beltcourses, 8-light 2nd / 10-light 3rd windows
with keystones+hoods, attic twin-light windows, 4 stone modillions with
Masonic symbols central, galvanized cornice on block modillions/dentils,
brick parapet with sheet-metal inserts, central pediment + acanthus finial,
arched stone main entrance 4 concentric arches, compass-square keystone,
ground storefronts west + arched openings NE/east (4).
Footprint: Overture rectangle 42.9x15.6m rotated 34.4deg (Billings grid),
fits text/photos; tiny SE-corner notch ignored (flagged). No Overture
height (manifest 5.0 area-default rejected): heights by story/photo
proportion, parapet 14.9m, pediment 16.3m.
Local: u NE along north facade, v NW. North face v=+7.78, east u=+21.45.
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
 {'gersId':'2d4c9247-fd13-4670-ada7-f4b681409c76','version':1,
  'outline':[[-108.507394,45.7835614],[-108.5073795,45.7835684],[-108.5074577,45.7836475],[-108.5074935,45.7836838],[-108.5079486,45.7834652],[-108.5078346,45.7833498],[-108.507394,45.7835614]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000847", "2d4c9247-fd13-4670-ada7-f4b681409c76"
EU = (0.825, 0.565); EV = (-0.565, 0.825)
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
U0, U1, V0, V1 = -21.45, 21.45, -7.78, 7.78
PARAPET = 14.9
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"north": (T(U0,V1), T(U1,V1)), "east": (T(U1,V0), T(U1,V1)),
             "south": (T(U1,V0), T(U0,V0)), "west": (T(U0,V1), T(U0,V0))}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], PARAPET, "wall")
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.06)          # stone base
        B.strip(seg[0], seg[1], 4.45, 4.72, "trim", 0.12)      # beltcourse 1
        B.strip(seg[0], seg[1], 11.95, 12.22, "trim", 0.12)    # beltcourse 2
    # flat roof behind parapet
    g.quad("roof", P(T(U0+0.3,V0+0.3),14.2), P(T(U1-0.3,V0+0.3),14.2),
           P(T(U1-0.3,V1-0.3),14.2), P(T(U0+0.3,V1-0.3),14.2), u=8, v=3, normal=[0,1,0])
    # cornice + dentils + parapet panels, north & east (galvanized, trim)
    for name in ("north", "east"):
        seg = faces[name]; L = math.dist(seg[0], seg[1])
        for h0,h1,off in [(13.45,13.75,0.22),(13.75,14.1,0.38),(14.1,14.35,0.18)]:
            B.strip(seg[0], seg[1], h0, h1, "trim", off)
        n = int(L/1.7)
        for i in range(n):
            B.rect(seg[0], seg[1], (i+0.5)/n, 0.34, 13.5, 13.78, mat="trim", trim=False, mullions=0)
        m = int(L/3.4)
        for i in range(m):  # sheet-metal parapet inserts
            B.rect(seg[0], seg[1], (i+0.5)/m, 2.2, 14.42, 14.78, mat="trim", trim=False, mullions=0)
    for name in ("south", "west"):
        seg = faces[name]; B.strip(seg[0], seg[1], 13.7, 14.1, "trim", 0.2)
    def tn(u): return (u-U0)/(U1-U0)      # north face param
    def te(v): return (v-V0)/(V1-V0)      # east face param
    nf, ef, wf, sf = faces["north"], faces["east"], faces["west"], faces["south"]
    # engaged Ionic columns (terra cotta = trim), 2nd+3rd floors
    def column(u, v):
        c = T(u, v); B.column(c[0], c[1], 4.72, 11.95, r=0.44, mat="trim")
    for u in (-2.4, 2.4): column(u, V1+0.18)
    for v in (-3.8, 0.0, 3.8): column(U1+0.18, v)
    # corner pilasters north/east
    for u in (-20.9, 20.9):
        B.rect(nf[0], nf[1], tn(u), 0.9, 4.72, 11.95, mat="wall", trim=False, mullions=0)
    for v in (-7.2, 7.2):
        B.rect(ef[0], ef[1], te(v), 0.9, 4.72, 11.95, mat="wall", trim=False, mullions=0)
    # upper windows: north 7 bays, east 4 bays; 8-light 2nd, 10-light 3rd
    north_bays = [-17.6, -11.6, -4.8, 0.0, 4.8, 11.6, 17.6]
    for u in north_bays:
        B.rect(nf[0], nf[1], tn(u), 2.1, 5.5, 8.7, mullions=1)
        B.rect(nf[0], nf[1], tn(u), 0.5, 8.78, 9.15, mat="trim", trim=False, mullions=0)  # keystone/hood
        B.rect(nf[0], nf[1], tn(u), 1.9, 9.25, 11.75, mullions=1)
        B.rect(nf[0], nf[1], tn(u), 1.5, 12.45, 13.15, mullions=1)   # attic twin-light
    for u in (-4.8,0.0,4.8):  # terra-cotta spandrels between central windows
        B.rect(nf[0], nf[1], tn(u), 2.0, 8.75, 9.2, mat="trim", trim=False, mullions=0)
    for i, u in enumerate([-7.2, -2.4, 2.4, 7.2]):  # 4 modillions w/ symbols (discs)
        B.disc(nf[0], nf[1], tn(u), 0.55, 12.8, mat="trim", off=0.14, seg=10)
    for v in (-5.7, -1.9, 1.9, 5.7):
        B.rect(ef[0], ef[1], te(v), 2.0, 5.5, 8.7, mullions=1)
        B.rect(ef[0], ef[1], te(v), 1.8, 9.25, 11.75, mullions=1)
        B.rect(ef[0], ef[1], te(v), 1.4, 12.45, 13.15, mullions=1)
    # central pediment (north), emblem disc, acanthus finial
    for v, mat in [(V1+0.42, "wall"), (V1-1.6, "wall")]:
        g.triangle(mat, P(T(-7.4,v),14.1), P(T(7.4,v),14.1), P(T(0,v),16.4))
    B.roof_quad("roof", (T(-7.4,V1+0.42),14.1), (T(0,V1+0.42),16.4), (T(0,V1-1.6),16.4), (T(-7.4,V1-1.6),14.1))
    B.roof_quad("roof", (T(0,V1+0.42),16.4), (T(7.4,V1+0.42),14.1), (T(7.4,V1-1.6),14.1), (T(0,V1-1.6),16.4))
    B.strip(nf[0], nf[1], 13.95, 14.25, "trim", 0.45)
    for s in (-1,1):  # raking cornice trim on pediment
        B.roof_quad("trim",(T(s*7.4,V1+0.5),14.05),(T(0,V1+0.5),16.45),(T(0,V1+0.28),16.45),(T(s*7.4,V1+0.28),14.05))
    B.disc(nf[0], nf[1], tn(0), 1.1, 14.95, mat="trim", off=0.5, seg=14)
    c = T(0, V1+0.2); g.box("trim", [c[0], 16.55, -c[1]], [0.35, 0.55, 0.35])
    # ground north: arched main entrance, compass-square keystone (disc+cross, no lettering)
    B.arch(nf[0], nf[1], tn(0), 3.0, 0.1, 4.25, keystone=True)
    B.door(nf[0], nf[1], tn(0), w=1.9, h0=0.1, h1=3.0, double=True, transom=False)
    B.disc(nf[0], nf[1], tn(0), 0.6, 4.35, mat="trim", off=0.16, seg=12)
    # storefronts west of entrance; enclosed former storefront east
    for u, w in [(-5.2, 2.6), (-11.0, 4.6), (-17.4, 4.8)]:
        B.rect(nf[0], nf[1], tn(u), w, 0.65, 3.5, mullions=2)
        B.rect(nf[0], nf[1], tn(u), w, 3.6, 4.25, mat="trim", trim=False, mullions=2)
    B.door(nf[0], nf[1], tn(-17.4), w=1.2, h0=0.1, h1=2.9, transom=False)
    B.rect(nf[0], nf[1], tn(6.2), 3.6, 0.5, 3.9, mat="trim", trim=False, mullions=0)  # plywood-enclosed
    for u in (12.4, 18.6):  # NE arched openings, one glazed one brick-infilled
        B.arch(nf[0], nf[1], tn(u), 2.4, 0.1, 4.1, mat="accent" if u < 15 else "wall")
    for u in (-8.2, -14.2, 9.6, 15.5):  # brick pilasters between storefronts
        B.rect(nf[0], nf[1], tn(u), 0.8, 0.5, 4.45, mat="wall", trim=False, mullions=0)
    # ground east: four arched openings
    for v in (-5.7, -1.9, 1.9, 5.7):
        B.arch(ef[0], ef[1], te(v), 2.3, 0.1, 4.1)
    B.rect(ef[0], ef[1], te(7.35), 0.8, 0.1, 1.5, mat="trim", trim=False, mullions=0)  # cornerstone
    # west (red brick in text; single wall material - gap) 2+2+attic pair
    def tw(v): return (V1-v)/(V1-V0)
    for v in (-3.2, 3.2):
        B.arch(wf[0], wf[1], tw(v), 1.8, 5.5, 8.7)
        B.rect(wf[0], wf[1], tw(v), 1.7, 9.25, 11.75, mullions=1)
        B.rect(wf[0], wf[1], tw(v), 1.3, 12.45, 13.15, mullions=1)
    B.door(wf[0], wf[1], tw(0), w=1.2, h0=0.1, h1=2.9, transom=False)
    B.rect(wf[0], wf[1], tw(-5.8), 1.6, 0.9, 3.2, mullions=0)
    # south party wall: few windows
    for u in (-14, -5, 5, 14):
        B.rect(sf[0], sf[1], (U1-u)/(U1-U0), 1.7, 9.25, 11.75, mullions=1)
        B.rect(sf[0], sf[1], (U1-u)/(U1-U0), 1.8, 5.5, 8.7, mullions=1)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Masonic Temple", GERS, B,
      [0.78,0.66,0.50,1], [0.38,0.37,0.35,1], [0.16,0.20,0.25,1], 14.1, 16.82,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. Buff brick 3.5-story Second Renaissance Revival, north 7-bay + east 4-bay facades, Ionic terra-cotta columns, pedimented centre 16.82m, cornice 14.1m/parapet 14.9m by story+photo proportion (no Overture height; manifest 5.0m area-default rejected). Footprint 42.9x15.6m rotated rectangle fits; SE notch ignored. No generator, no photo textures.",
      texture="brick")
