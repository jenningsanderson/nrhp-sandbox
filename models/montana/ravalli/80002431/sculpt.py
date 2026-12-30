#!/usr/bin/env python3
"""MANUAL bespoke model: Hamilton Town Hall (80002431), Hamilton.

Sculpted from nomination Section 7 (.cache-nrhp-text/80002431.txt) and
Photos PDF p.1 viewed from cache (view looking northwest: east front
with entry-bell tower at right, long south elevation, 1-story west
fire-truck annex with three garage doors at left), NOT the generic
generator. No photo textures.
Evidence: 1906-07, two-story red brick, simple block plan originally
40 ft wide x 75 ft long (12.2 x 22.9 m), dressed native stone
foundation 19 in above grade, full basement, steep shingled hip roof,
moderately wide wood cornice on carved brackets ~16 in o.c., 1/1
double-hung windows with rectangular transom lights on second floor,
cut stone sills, continuous corbelled-brick string course beneath
second-floor sills, soldier-brick window heads, double brick band
above first-floor east windows (former fire doors), centrally located
east entry-bell tower projecting slightly, large semi-circular arch
framing front door with sidelights + semi-circular transom, blind
semi-circular arch above framing second-floor window, tower above
main roof crowned with slightly flared pyramidal shingled roof
supported at corners by a square column flanked by smaller circular
columns (open belfry, bell visible in photo, finial), 1940s 1-story
west addition with three truck bays.
FOOTPRINT MISMATCH FLAGGED (major): Overture/OSM polygon
(w335825451) is a 41 x 40 m merged block (town hall + west annex +
buildings north and south). Only the hall (east front x~18.6, south
wall y~-1.9, 22.9 x 12.2 m per text) and its west annex are sculpted
inside the polygon; the merged north/south areas are left empty.
Heights: Overture ML 4.96 m rejected (below two stories); eave 7.4 m,
hip ridge 9.9 m, belfry/pyramid to 13.6 m + finial by photo
proportion against the 12.2 m front width. Plan x=east, y=north.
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
 {'gersId':'24790806-3338-40dd-b482-25933e5c517d','version':2,
  'outline':[[-114.1591445,46.2460709],[-114.1592518,46.2460642],[-114.159236,46.245941],[-114.1587173,46.2459729],[-114.1587221,46.2460103],[-114.1587156,46.2460094],[-114.1587286,46.2461038],[-114.1587709,46.246101],[-114.1587737,46.2461215],[-114.1587605,46.2461223],[-114.1587666,46.246168],[-114.1587222,46.2461709],[-114.1587342,46.2462611],[-114.1587778,46.2462584],[-114.1587839,46.2463048],[-114.1591982,46.2462783],[-114.1591749,46.2461007],[-114.1591486,46.2461023],[-114.1591445,46.2460709]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "80002431", "24790806-3338-40dd-b482-25933e5c517d"
# hall rectangle inside merged footprint (text dims 22.9 x 12.2 m)
X0, X1, Y0, Y1 = -4.3, 18.6, -1.9, 10.3
EAVE, RIDGE = 7.4, 10.25
TCY = (Y0 + Y1) / 2  # tower centre on east facade

def build():
    pts, _ = footprint(GERS)
    corners = [[X0, Y0], [X1, Y0], [X1, Y1], [X0, Y1]]
    B = Builder(corners); g = B.g
    E = ([X1, Y0], [X1, Y1]); S = ([X1, Y0], [X0, Y0])
    W = ([X0, Y1], [X0, Y0]); N = ([X0, Y1], [X1, Y1])
    for a, b in (E, S, W, N):
        B.wall(a, b, EAVE, "wall", 0.0)
        B.strip(a, b, 0.0, 0.5, "trim", 0.06)          # stone foundation
        B.strip(a, b, 4.55, 4.78, "wall", 0.13)        # corbelled string course
        B.strip(a, b, EAVE - 0.42, EAVE - 0.08, "trim", 0.24)  # wood cornice
        # carved brackets under cornice
        n, L = B.outward(a, b)
        for i in range(int(L / 1.25)):
            B.rect(a, b, (i + 0.5) / int(L / 1.25), 0.16, EAVE - 0.72, EAVE - 0.42, "trim")
    # steep shingled hip roof + brick chimney on south slope (photo)
    B.hip(X0, X1, Y0, Y1, EAVE, RIDGE, inset=6.0, mat="roof", over=0.45)
    B.chimney(2.0, 2.2, RIDGE - 1.6, RIDGE + 1.15, w=0.85, mat="wall")
    g.cylinder("trim", [6.5, RIDGE - 0.7, -3.4], 0.09, 1.1, segments=8)  # vent pipe

    # ---- east front: tower bay + 2 bays each side (photo) ----
    a, b = E  # south -> north
    for t in (0.14, 0.32, 0.68, 0.86):
        B.rect(a, b, t, 1.05, 5.05, 6.95, "accent", mullions=1)   # 2nd fl + transom
        B.rect(a, b, t, 1.05, 6.55, 6.62, "trim")
        B.rect(a, b, t, 1.2, 7.0, 7.18, "wall")                   # soldier head
        B.rect(a, b, t, 1.05, 1.35, 3.35, "accent", mullions=1)   # 1st fl (ex fire doors)
        B.rect(a, b, t, 1.35, 3.55, 3.95, "wall")                 # double brick band
    # ---- south long elevation: 6 upper bays, 4 lower + annex (photo) ----
    a, b = S  # east -> west
    for i in range(6):
        t = 0.10 + i * 0.16
        B.rect(a, b, t, 1.0, 5.05, 6.95, "accent", mullions=1)
        B.rect(a, b, t, 1.0, 6.55, 6.62, "trim")
    for t in (0.14, 0.34, 0.54, 0.74):
        B.rect(a, b, t, 1.0, 1.35, 3.35, "accent", mullions=1)
    # ---- north elevation (unseen, mirrored rhythm, labeled inference) ----
    a, b = N
    for i in range(6):
        t = 0.10 + i * 0.16
        B.rect(a, b, t, 1.0, 5.05, 6.95, "accent", mullions=1)
        B.rect(a, b, t, 1.0, 1.35, 3.35, "accent", mullions=1)
    # ---- west end (partly behind annex) ----
    a, b = W
    for t in (0.3, 0.7):
        B.rect(a, b, t, 1.0, 5.05, 6.95, "accent", mullions=1)

    # ---- entry-bell tower: projects east, open belfry, flared pyramid ----
    tx0, tx1, ty0, ty1 = X1 - 0.4, X1 + 1.15, TCY - 1.75, TCY + 1.75
    B.box("wall", tx0, tx1, ty0, ty1, 0.0, 10.0)
    B.box("trim", tx0 - 0.05, tx1 + 0.08, ty0 - 0.08, ty1 + 0.08, 0.0, 0.5)
    tE = ([tx1, ty0], [tx1, ty1]); tS = ([tx1, ty0], [tx0, ty0]); tN = ([tx0, ty1], [tx1, ty1])
    # large semi-circular arch + door with sidelights/transom (east)
    B.arch(tE[0], tE[1], 0.5, 2.15, 0.55, 3.95, keystone=False)
    B.door(tE[0], tE[1], 0.5, w=1.25, h0=0.55, h1=2.75, double=True, transom=False)
    for dt in (-0.82, 0.82):
        B.rect(tE[0], tE[1], 0.5 + dt / 3.5, 0.34, 0.75, 2.75, "accent")
    B.steps(tE[0], tE[1], 0.5, w=2.6, top=0.55, n=4)
    # blind arch framing 2nd-floor window
    B.arch(tE[0], tE[1], 0.5, 2.3, 4.7, 7.75)
    B.rect(tE[0], tE[1], 0.5, 1.15, 5.05, 7.0, "accent", mullions=1)
    B.rect(tE[0], tE[1], 0.5, 1.15, 6.6, 6.68, "trim")
    for a, b in (tS, tN):  # tower side windows
        B.rect(a, b, 0.55, 0.8, 5.05, 6.9, "accent")
    # belfry: corner square columns + smaller circular columns, bell
    B.box("trim", tx0 - 0.18, tx1 + 0.18, ty0 - 0.18, ty1 + 0.18, 10.0, 10.28)
    for cx in (tx0 + 0.28, tx1 - 0.28):
        for cy in (ty0 + 0.28, ty1 - 0.28):
            B.column(cx, cy, 10.28, 11.72, r=0.17, square=True)
    for cy in (ty0 + 0.28, ty1 - 0.28):  # circular columns flanking east opening
        B.column(tx1 - 0.28, cy + (0.62 if cy < TCY else -0.62), 10.28, 11.72, r=0.11)
    for cx in (tx0 + 0.28, tx1 - 0.28):
        B.column(cx, TCY, 10.28, 11.72, r=0.11)
    g.cylinder("accent", [(tx0 + tx1) / 2, 10.62, -TCY], 0.42, 0.75, segments=12, radius_top=0.20)
    B.box("trim", tx0 - 0.55, tx1 + 0.55, ty0 - 0.55, ty1 + 0.55, 11.72, 11.95)  # flared eave
    # pyramidal shingled roof (4 triangles to apex) + finial
    apex = [(tx0 + tx1) / 2, 13.85, -TCY]
    sq = [(tx0 - 0.45, ty0 - 0.45), (tx1 + 0.45, ty0 - 0.45),
          (tx1 + 0.45, ty1 + 0.45), (tx0 - 0.45, ty1 + 0.45)]
    for i in range(4):
        g.triangle("roof", P(list(sq[i]), 11.95), P(list(sq[(i + 1) % 4]), 11.95), apex)
    g.cylinder("trim", [apex[0], 13.8, apex[2]], 0.045, 0.7, segments=6)
    g.cylinder("accent", [apex[0], 14.48, apex[2]], 0.13, 0.22, segments=8, radius_top=0.02)

    # ---- 1-story west fire-truck annex: 3 garage doors south (photo) ----
    ax0, ax1, ay0, ay1 = -15.5, X0, Y0 + 0.25, 5.6
    B.box("wall", ax0, ax1, ay0, ay1, 0.0, 3.55)
    B.hip(ax0, ax1, ay0, ay1, 3.55, 5.35, inset=2.9, mat="roof", over=0.35)
    aS = ([ax1, ay0], [ax0, ay0])
    for t in (0.22, 0.5, 0.78):
        B.rect(aS[0], aS[1], t, 2.35, 0.08, 2.85, "trim")
        for k in range(3):
            B.rect(aS[0], aS[1], t + (k - 1) * 0.62 / 11.2, 0.5, 1.95, 2.45, "accent")
    aW = ([ax0, ay1], [ax0, ay0])
    B.rect(aW[0], aW[1], 0.5, 1.0, 1.2, 2.6, "accent")
    return B

def main():
    B = build()
    write_model(REF, "Hamilton Town Hall", GERS, B,
                [0.63, 0.37, 0.28, 1],   # red brick
                [0.52, 0.50, 0.47, 1],   # light shingles (photo)
                [0.16, 0.20, 0.24, 1],   # dark glass / door / bell
                EAVE, 14.7,
                "Manual model from nomination Section 7 + Photos PDF p.1; "
                "40x75ft hall, eave 7.4m, hip ridge 9.9m, bell tower pyramid "
                "13.85m+finial by photo proportion, Overture ML 4.96m rejected. "
                "FOOTPRINT MISMATCH: 41x40m polygon merges hall+annex with "
                "buildings north/south; only hall+west annex sculpted. "
                "No generic generator, no photo textures.",
                texture="brick")

if __name__ == "__main__":
    main()
