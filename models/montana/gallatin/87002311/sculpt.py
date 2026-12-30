#!/usr/bin/env python3
"""MANUAL bespoke: Hines House (87002311), 1926, 420 W College, Bozeman.
Read nomination text + Photos p.1 (caption p.2: looking south, Apr 1987).
Evidence: detached one-story bungalow, rectangular plan, gable roof axis
perpendicular to street (ridge N-S, front gable north), brown asphalt
shingles, overhanging eaves + exposed tapered rafter tails, central brick
chimney, bevel wood siding, wood shingles in gable end, raised concrete
foundation, glassed-in front porch with side access: battered pebble-stucco
piers, large square paneled columns, solid porch rail, two large glazed
panels bordered by small clear lights. Photo: porch spans west/centre of
north front, side door + steps on east side near front under a shed hood,
three tall narrow windows on east elevation, porch gable lower than main.
Footprint 8.4x12.9m simple rectangle fits well (porch included).
Heights: Overture ML 5.1m read as approx total, not eave; eave 3.55m,
ridge 5.9m by photo proportion (flagged in review). No generator/textures.
Plan: x east, y north; front (porch) at +y.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'6ba5f7bb-15b6-4258-81f4-43ce515af6fc','version':1,
  'outline':[[-111.0434688,45.6709854],[-111.0433643,45.6709872],[-111.0433684,45.6711023],[-111.0434729,45.6711005],[-111.0434688,45.6709854]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "87002311", "6ba5f7bb-15b6-4258-81f4-43ce515af6fc"
EAVE, RIDGE = 3.55, 5.9

def build():
    pts, b = footprint(GERS)
    B = Builder(pts)
    # main block (porch occupies north 2.5m of footprint)
    X0, X1, Y0, Y1 = -4.05, 4.05, -6.4, 3.85   # main walls
    PY = 6.35                                   # porch front plane
    N = ([X0, Y1], [X1, Y1]); S = ([X0, Y0], [X1, Y0])
    E = ([X1, Y0], [X1, Y1]); W = ([X0, Y0], [X0, Y1])
    def tx(x): return (x - X0) / (X1 - X0)
    def ty(y): return (y - Y0) / (Y1 - Y0)
    # raised concrete foundation + walls
    B.box("trim", X0 - .06, X1 + .06, Y0 - .06, Y1 + .06, 0, 0.55)
    B.box("trim", -3.91, 1.61, Y1, PY + .06, 0, 0.55)  # porch foundation only
    for seg in (N, S, E, W):
        B.wall(seg[0], seg[1], EAVE, "wall", 0.55)
    # corner boards
    for x in (X0, X1):
        for y in (Y0, Y1):
            B.box("trim", x - .09, x + .09, y - .09, y + .09, 0.55, EAVE)
    # main gable roof, ridge N-S, wide overhang; shingled gable ends
    B.gable(X0, X1, Y0, Y1 + 0.4, EAVE, RIDGE, axis="y", mat="roof",
            over=0.55, gable_mat="wall")
    # gable-end shingle courses (north, visible in photo) + small vent
    for i, h in enumerate([4.25, 4.85]):
        wdt = 7.6 * (RIDGE - h) / (RIDGE - EAVE)
        B.rect([X0, Y1 + 0.42], [X1, Y1 + 0.42], 0.5, wdt, h, h + 0.07,
               mat="roof", trim=False, mullions=0)
    B.disc([X0, Y1 + 0.42], [X1, Y1 + 0.42], 0.5, 0.42, 4.75, "accent", 0.1)
    # exposed rafter tails along both eaves (tapered look: small boxes)
    for sx in (X0 - 0.5, X1 + 0.5):
        y = Y0 + 0.3
        while y < Y1 + 0.2:
            B.box("trim", sx - .05, sx + .05, y - .05, y + .05, EAVE - .22, EAVE - .05)
            y += 0.62
    # central brick chimney with cap (photo: small, near ridge centre-north)
    B.chimney(0.0, 0.6, 4.6, 6.45, w=0.62, mat="roof")
    # ---- glassed-in front porch (west/centre of front; side access east)
    PX0, PX1 = -3.85, 1.55
    # solid stucco rail / base panel
    B.box("trim", PX0, PX1, PY - 0.28, PY, 0.55, 1.58)
    B.box("trim", PX0, PX0 + 0.28, Y1, PY, 0.55, 1.58)          # west return
    # battered piers: three, stacked tapering boxes, pebble stucco (trim)
    for px in (PX0 + 0.28, (PX0 + PX1) / 2, PX1 - 0.28):
        B.box("trim", px - .34, px + .34, PY - .38, PY + .05, 0.3, 0.95)
        B.box("trim", px - .28, px + .28, PY - .33, PY + .02, 0.95, 1.45)
        # large square paneled column above pier to porch eave
        B.box("trim", px - .21, px + .21, PY - .30, PY + .02, 1.45, 3.02)
        B.box("accent", px - .13, px + .13, PY + .02, PY + .06, 1.7, 2.8)
    # two large glazed panels between columns, small-light borders
    PF = ([PX0, PY], [PX1, PY])
    for cx in ((PX0 + (PX0 + PX1) / 2) / 2 + 0.14, ((PX0 + PX1) / 2 + PX1) / 2 - 0.14):
        t = (cx - PX0) / (PX1 - PX0)
        B.rect(PF[0], PF[1], t, 1.95, 1.68, 2.92, mat="accent", mullions=4)
    # west return glazing
    B.rect([PX0, Y1], [PX0, PY], 0.55, 1.7, 1.68, 2.92, mat="accent", mullions=3)
    # porch gable roof (ridge N-S), lower than main, overhang + rafter tails
    B.gable(PX0, PX1, Y1 - 0.2, PY, 3.05, 4.55, axis="y", mat="roof",
            over=0.5, gable_mat="roof")
    for sx in (PX0 - 0.45, PX1 + 0.45):
        y = Y1 + 0.1
        while y < PY:
            B.box("trim", sx - .05, sx + .05, y - .05, y + .05, 2.85, 3.0)
            y += 0.55
    # front door behind porch (off-centre, on main north wall) + window
    B.door(N[0], N[1], tx(-1.15), w=1.0, h0=0.55, h1=2.75, transom=True)
    B.rect(N[0], N[1], tx(0.55), 1.5, 1.25, 2.8, mullions=1)
    # east bay of front wall (outside porch): fixed + double-hung window
    B.rect(N[0], N[1], tx(2.95), 1.35, 1.2, 2.85, mullions=1)
    # ---- east elevation: side door near front, shed hood, steps, 3 tall windows
    B.door(E[0], E[1], ty(2.9), w=0.95, h0=0.55, h1=2.7, transom=False)
    B.box("roof", X1, X1 + 0.85, 2.15, 3.65, 2.92, 3.05)        # shed hood
    B.steps(E[0], E[1], ty(2.9), w=1.3, top=0.55, n=3)
    for y in (0.9, -1.5, -3.9):
        B.rect(E[0], E[1], ty(y), 0.85, 1.15, 2.95, mullions=0)
    # ---- west elevation (inferred from photo edge): 3 windows
    for y in (2.2, -0.6, -3.6):
        B.rect(W[0], W[1], ty(y), 1.05, 1.2, 2.85, mullions=1)
    # ---- rear (south, unseen): two windows + back door
    B.rect(S[0], S[1], tx(-2.2), 1.2, 1.25, 2.8, mullions=1)
    B.rect(S[0], S[1], tx(2.4), 1.2, 1.25, 2.8, mullions=1)
    B.door(S[0], S[1], tx(0.2), w=0.95, h0=0.55, h1=2.65, transom=False)
    B.steps(S[0], S[1], tx(0.2), w=1.3, top=0.55, n=3)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Hines House", GERS, B,
                [0.84, 0.80, 0.70, 1], [0.36, 0.26, 0.19, 1], [0.16, 0.20, 0.24, 1],
                EAVE, RIDGE,
                "Manual bespoke from nomination text + Photos p.1 viewed (looking south). "
                "One-story bungalow, N-S gable ridge perpendicular to street, brown shingles, "
                "overhanging eaves/exposed rafter tails, central brick chimney, bevel siding, "
                "raised concrete foundation, glassed-in front porch with battered pebble-stucco "
                "piers, square paneled columns, solid rail, two glazed panels with small-light "
                "borders, east side access. Footprint 8.4x12.9m Overture rectangle fits; "
                "Overture ML height 5.1m treated as approx total: eave 3.55m, ridge 5.9m by "
                "photo proportion (flagged). No generator, no photo textures.",
                texture="clapboard")
