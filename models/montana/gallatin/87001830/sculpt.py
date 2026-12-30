#!/usr/bin/env python3
"""MANUAL bespoke: Gallatin Valley Seed Company (87001830), Bozeman, c.1917.
Read Physical Description + Photos p.1 (caption p.2, 'looking NW').
Evidence: central seed plant is large rectangular three-story wood-frame
building covered with galvanized metal; gently sloped gable roof with
multiple machinery/elevator housings projecting above it; evenly spaced
4/1 double-hung windows 3rd floor; continuous bank of 4/4 windows along
south elevation 2nd floor; irregular 4/4 1st floor; large concrete loading
docks west/east/south with large wooden sliding doors; full concrete
basement. Photo: east gable end to S. Wallace with painted sign band
(no lettering modeled), 4 upper + 4 mid windows, sliding doors at grade,
long south wall with window bank, tall elevator headhouse + smaller
housing toward west end of ridge, lower annexes N/S are other complex
buildings (contributing brick warehouse N, garage W, non-contributing
1940s warehouse S) - NOT modeled.
FOOTPRINT FLAG (MAJOR): Overture polygon (~48x39m) merges whole complex
(plant + warehouses + garage). Plant sculpted in SE portion: east gable
on polygon east edge x~19.3, south wall on south edge y~-15.9, extending
west 34m, width 17.4m; N/W/S portions of polygon left empty.
Heights: Overture ML 6.0m rejected (3 industrial stories in photo);
eave 10.2m, ridge 12.6m, headhouse top 15.4m by photo proportion.
Local: u west from east facade, v north from south wall. Plan = (19.3-u, -15.9+v).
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
 {'gersId':'e735b194-fdfd-4f0f-ad86-3217576d4bd3','version':2,
  'outline':[[-111.0286553,45.6773219],[-111.0290906,45.6773178],[-111.029086,45.6770842],[-111.0291865,45.6770833],[-111.0291853,45.6770184],[-111.0292518,45.6770177],[-111.0292508,45.6769655],[-111.029056,45.6769674],[-111.0290566,45.6769978],[-111.0286491,45.6770017],[-111.0286553,45.6773219]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001830", "e735b194-fdfd-4f0f-ad86-3217576d4bd3"
def T(u, v): return [19.3 - u, -15.9 + v]
EAVE, RIDGE, L, W = 10.2, 12.6, 34.0, 17.4
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (2.3, -7.2)
    east = (T(0, W), T(0, 0)); south = (T(0, 0), T(L, 0))
    west = (T(L, 0), T(L, W)); north = (T(L, W), T(0, W))
    for seg in (east, south, west, north):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.7, "trim", 0.05)       # concrete base
        B.strip(seg[0], seg[1], 3.55, 3.75, "trim", 0.04)   # floor bands
        B.strip(seg[0], seg[1], 6.95, 7.15, "trim", 0.04)
    # gable roof, ridge E-W, overhangs
    for a, bb, c, d in [(T(-0.35, -0.35), T(L + 0.35, -0.35), T(L + 0.35, W / 2), T(-0.35, W / 2)),
                        (T(L + 0.35, W + 0.35), T(-0.35, W + 0.35), T(-0.35, W / 2), T(L + 0.35, W / 2))]:
        g.quad("roof", P(a, EAVE), P(bb, EAVE), P(c, RIDGE), P(d, RIDGE), u=10, v=3)
    for u in (0, L):  # gable triangles
        g.triangle("wall", P(T(u, 0), EAVE), P(T(u, W), EAVE), P(T(u, W / 2), RIDGE))
    # machinery / elevator housings on ridge (photo: tall + smaller, west half)
    def housing(u, w, d, top):
        c = T(u, W / 2)
        g.box("wall", [c[0], (RIDGE - 1.2 + top) / 2, -c[1]], [w, top - RIDGE + 1.2, d])
        g.box("roof", [c[0], top + 0.12, -c[1]], [w + 0.5, 0.24, d + 0.5])
        # small window on south face of housing
        seg = (T(u - w / 2, W / 2 - d / 2), T(u + w / 2, W / 2 - d / 2))
        B.rect(seg[0], seg[1], 0.5, 0.8, top - 1.7, top - 0.6, mat="accent", mullions=0)
    housing(26.5, 4.2, 4.6, 15.4)
    housing(31.0, 3.2, 3.6, 14.2)
    c = T(20.5, W / 2); g.cylinder("trim", [c[0], RIDGE - 0.4, -c[1]], 0.32, 1.8, segments=10)  # vent stack
    # EAST gable facade (Wallace): sign band blank, windows, sliding doors
    def atv(v): return 1 - v / W  # east seg runs N->S
    B.strip(east[0], east[1], 7.95, 8.75, "trim", 0.05)   # painted sign band, blank (no lettering)
    for v in (3.2, 6.8, 10.6, 14.2):
        B.rect(east[0], east[1], atv(v), 1.0, 8.9, 9.85, mullions=1)   # 3rd fl above sign band
        B.rect(east[0], east[1], atv(v), 1.05, 4.35, 6.15, mullions=1)   # 2nd fl
        B.rect(east[0], east[1], atv(v), 1.5, 4.05, 4.3, mat="trim", trim=False, mullions=0)  # small balcony/rail ledge
    B.rect(east[0], east[1], atv(W / 2), 0.95, 10.7, 11.7, mullions=0)   # gable window
    for v in (5.2, 12.2):  # large wooden sliding doors
        B.rect(east[0], east[1], atv(v), 3.4, 0.75, 3.45, mat="trim", mullions=1)
    B.door(east[0], east[1], atv(8.7), w=1.1, h0=0.75, h1=3.0, transom=False)
    B.rect(east[0], east[1], atv(15.6), 1.0, 1.2, 2.8, mullions=0)
    # SOUTH long wall: 3rd evenly spaced, 2nd continuous bank, 1st irregular + doors
    def atu(u): return u / L
    for i in range(8):
        B.rect(south[0], south[1], atu(3.2 + i * 4.0), 1.0, 7.5, 9.3, mullions=1)
    for i in range(13):
        B.rect(south[0], south[1], atu(2.2 + i * 2.45), 1.55, 4.25, 6.55, mullions=2)
    for u in (4.5, 11.0, 19.5, 27.0, 32.0):
        B.rect(south[0], south[1], atu(u), 1.05, 1.35, 3.1, mullions=1)
    for u in (7.8, 15.5, 23.5):
        B.rect(south[0], south[1], atu(u), 3.0, 0.75, 3.45, mat="trim", mullions=1)
    # NORTH long wall: inferred plainer, dock doors (text: dock on east/south/west; north inferred)
    for i in range(7):
        B.rect(north[0], north[1], 1 - atu(4.0 + i * 4.4), 1.0, 7.5, 9.3, mullions=1)
    for i in range(9):
        B.rect(north[0], north[1], 1 - atu(3.5 + i * 3.6), 1.25, 4.35, 6.35, mullions=1)
    for u in (8.0, 18.0, 28.0):
        B.rect(north[0], north[1], 1 - atu(u), 3.0, 0.75, 3.45, mat="trim", mullions=1)
    # WEST gable: sliding door, windows, small office addition (text rear/west)
    for v in (4.5, 8.7, 13.0):
        B.rect(west[0], west[1], v / W, 1.0, 7.5, 9.3, mullions=1)
        B.rect(west[0], west[1], v / W, 1.05, 4.35, 6.15, mullions=1)
    B.rect(west[0], west[1], 0.5, 3.4, 0.75, 3.45, mat="trim", mullions=1)
    B.rect(west[0], west[1], 0.5, 0.95, 10.7, 11.7, mullions=0)
    # concrete loading docks: east + south + west platforms
    def dock(u, v, w, d):
        c = T(u, v); g.box("trim", [c[0], 0.37, -c[1]], [w, 0.75, d])
    dock(-1.1, W / 2, 2.2, 15.0); dock(L / 2, -1.1, 30.0, 2.2); dock(L + 1.1, W / 2, 2.2, 13.0)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Gallatin Valley Seed Company", GERS, B,
        [0.74, 0.75, 0.73, 1], [0.38, 0.39, 0.40, 1], [0.16, 0.17, 0.18, 1], EAVE, 15.65,
        "Manual bespoke from Physical Description + Photos p.1 viewed. Galvanized-metal 3-story seed plant, gently sloped gable, elevator housings to 15.4m, eave 10.2m/ridge 12.6m by photo proportion (Overture ML 6.0m rejected, flagged); south 2nd-floor window bank, sliding doors, concrete docks E/S/W, blank sign band (no lettering). FOOTPRINT MAJOR: polygon merges whole complex incl. contributing N brick warehouse + W garage + non-contributing S warehouse (not modeled); plant sculpted SE portion only. No generator, no photo textures.",
        texture="clapboard")
