#!/usr/bin/env python3
"""MANUAL bespoke: Glendive City Water Filtration Plant (87002512).
Read nomination text + Photos pp.1,3,5 (captions 2,4,6; Apr 1987).
Evidence: 1917 front (south/Bell St) 1-story rectangular brick, 3 front +
3 side bays, concrete foundation, gable cedar-shingle roof, overhanging
eaves/exposed rafter tails, wide gable fascia w/ exposed purlins+diagonal
braces (king post/collar/tie), subtle brick corbelling, pilasters flanking
side windows, multi-paned fixed metal windows w/ inset casements, concrete
lintels/sills, elevated concrete porch w/ thick railings centered south,
double metal door + fixed transom + concrete architrave, large elevated
concrete deck east. 1923 rear 2-story brick addition, hip cedar roof,
detailing follows 1917; rear flat-roofed flocculator portion. 1960 rear
1-story flat CMU addition, irregular/curved east wall, thick concrete
foundation, back multi-pane metal window, concrete platform+steps east,
large metal cylindrical lime silo w/ funnel bottom atop flat roof.
Photos: p.3 looking north = south gable front (attic vent slot, paired
windows flanking double door, concrete porch cheeks), 2-story hip block
behind, low flat deck/addition foreground; p.5 looking west = east side
windows + tall 2-story block to north over concrete retaining/deck wall;
p.1 distant west view across settling basins (context only).
FOOTPRINT: OSM polygon 25.4x13.5m merges historic west block + eastern
flat additions/deck; eastern diagonal edge approximates curved 1960 wall.
Model rooted in it: historic block west (x -11.2..-0.6), flat east wing
following polygon arm to x14. Heights: no Overture height (area-default
5m in manifest rejected); eave/total from stories+photo proportion:
1917 eave 3.9/ridge 6.3, 1923 eave 6.6/hip 8.4, silo top 9.6 (total).
Painted pale brick per B/W photos (text: brick, colour unstated).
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
 {'gersId':'2891934c-c448-4a93-8f26-a19d36e521b1','version':1,
  'outline':[[-104.7177111,47.1060071],[-104.7180373,47.1059985],[-104.7180346,47.1058871],[-104.7179086,47.1058853],[-104.7178844,47.1058999],[-104.7178093,47.1059035],[-104.7178093,47.1059309],[-104.717702,47.1059419],[-104.7177111,47.1060071]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87002512", "2891934c-c448-4a93-8f26-a19d36e521b1"

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # --- historic west block: front 1917 (south) + 1923 (north) ---
    B.c = (-5.9, -1.0)
    X0, X1 = -11.2, -0.6          # 10.6m wide (~30ft front + pilasters)
    YS, YM, YN = -7.3, -0.8, 5.4  # front block / junction / rear wall
    # walls: front block 1 story, rear block 2 story
    B.wall([X0, YS], [X1, YS], 3.9)                       # south gable wall
    B.wall([X1, YS], [X1, YM], 3.9); B.wall([X0, YM], [X0, YS], 3.9)
    B.wall([X1, YM], [X1, YN], 6.6); B.wall([X1, YN], [X0, YN], 6.6)
    B.wall([X0, YN], [X0, YM], 6.6)
    # concrete foundation / water table + corbel band
    for seg, h in [(([X0, YS], [X1, YS]), 3.9), (([X1, YS], [X1, YN]), 6.6),
                   (([X0, YN], [X0, YS]), 6.6), (([X1, YN], [X0, YN]), 6.6)]:
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.07)
    B.strip([X0, YS], [X1, YS], 3.45, 3.72, "wall", 0.12)  # corbelling
    B.strip([X1, YM], [X1, YN], 6.15, 6.42, "wall", 0.12)
    B.strip([X0, YN], [X0, YM], 6.15, 6.42, "wall", 0.12)
    B.strip([X1, YN], [X0, YN], 6.15, 6.42, "wall", 0.12)
    # 1917 gable roof, ridge N-S, wide overhang; gable triangles S (+N hidden)
    B.gable(X0, X1, YS, YM + 0.4, 3.9, 6.3, axis="y", over=0.55, gable_mat="wall")
    # exposed rafter tails under east/west eaves + king-post brace on south gable
    for i in range(9):
        y = YS + 0.5 + i * 0.78
        for x in (X0 - 0.42, X1 + 0.42):
            g.box("trim", [x, 3.78, -y], [0.5, 0.13, 0.13])
    cx = (X0 + X1) / 2
    B.rect([X0, YS], [X1, YS], 0.5, 0.16, 4.0, 6.05, mat="trim", trim=False, mullions=0)  # king post
    B.rect([X0, YS], [X1, YS], 0.5, 3.4, 4.72, 4.9, mat="trim", trim=False, mullions=0)   # collar beam
    B.rect([X0, YS], [X1, YS], 0.5, 1.8, 5.45, 5.72, mat="accent", trim=False, mullions=0)  # attic vent slot (photo)
    # 1923 hip roof
    B.hip(X0, X1, YM, YN, 6.6, 8.4, inset=3.4, over=0.45)
    # south facade: double door centre, windows flanking (3 bays), porch
    s = ([X0, YS], [X1, YS])
    B.door(s[0], s[1], 0.5, w=1.7, h0=0.95, h1=3.05, double=True, transom=True)
    for t in (0.17, 0.83):
        B.rect(s[0], s[1], t, 1.25, 1.25, 3.15, mullions=2)
    # elevated concrete porch: slab, thick cheek railings, steps
    B.box("trim", cx - 1.9, cx + 1.9, YS - 1.7, YS, 0, 0.95)
    B.box("trim", cx - 1.9, cx - 1.55, YS - 1.7, YS, 0.95, 1.85)
    B.box("trim", cx + 1.55, cx + 1.9, YS - 1.7, YS, 0.95, 1.85)
    B.box("trim", cx - 1.9, cx - 0.75, YS - 1.7, YS - 1.38, 0.95, 1.85)
    B.box("trim", cx + 0.75, cx + 1.9, YS - 1.7, YS - 1.38, 0.95, 1.85)
    for i in range(4):
        hh=0.95*(4-i)/4; B.box("trim", cx-0.75, cx+0.75, YS-1.7-(i+1)*0.32, YS-1.7-i*0.32, 0, hh)
    # side elevations: 3 bays front block w/ pilasters; 2-story rear windows
    for seg, ts in [(([X1, YS], [X1, YM]), (0.2, 0.5, 0.8)),
                    (([X0, YM], [X0, YS]), (0.2, 0.5, 0.8))]:
        for t in ts:
            B.rect(seg[0], seg[1], t, 1.15, 1.25, 3.15, mullions=2)
        for t in (0.05, 0.35, 0.65, 0.95):
            B.rect(seg[0], seg[1], t, 0.42, 0.55, 3.45, mat="wall", trim=False, mullions=0)
    for seg in [([X1, YM], [X1, YN]), ([X0, YN], [X0, YM])]:
        for t in (0.22, 0.5, 0.78):
            B.rect(seg[0], seg[1], t, 1.1, 1.2, 2.9, mullions=2)
            B.rect(seg[0], seg[1], t, 1.1, 4.15, 5.85, mullions=2)
        for t in (0.08, 0.36, 0.64, 0.92):
            B.rect(seg[0], seg[1], t, 0.42, 0.55, 6.15, mat="wall", trim=False, mullions=0)
    n = ([X1, YN], [X0, YN])
    for t in (0.25, 0.5, 0.75):
        B.rect(n[0], n[1], t, 1.15, 1.2, 2.9, mullions=2)
        B.rect(n[0], n[1], t, 1.15, 4.15, 5.85, mullions=2)
    # --- eastern flat wing (flocculator + 1960 CMU), follows polygon arm ---
    B.c = (6.5, 0.2)
    wing = [[-0.6, -5.6], [6.0, -5.3], [6.0, -2.3], [14.0, -1.2], [13.3, 6.0], [-0.6, 5.4]]
    for i in range(len(wing)):
        a, bb = wing[i], wing[(i + 1) % len(wing)]
        if i == 5:
            continue  # against historic block
        B.wall(a, bb, 3.6, "trim")            # pale CMU/concrete
        B.strip(a, bb, 3.6, 3.85, "trim", 0.1)  # parapet coping
        B.strip(a, bb, 0, 0.5, "wall", 0.06)    # thick concrete foundation band
    for i in range(1, len(wing) - 1):  # flat roof fan
        g.triangle("trim", P(wing[0], 3.62), P(wing[i], 3.62), P(wing[i + 1], 3.62), normal=[0, 1, 0])
    # windows: south + east diagonal + north back window (text)
    B.rect([-0.6, -5.6], [6.0, -5.3], 0.35, 1.5, 1.3, 2.9, mullions=2)
    B.rect([-0.6, -5.6], [6.0, -5.3], 0.75, 1.5, 1.3, 2.9, mullions=2)
    B.rect([6.0, -2.3], [14.0, -1.2], 0.5, 1.6, 1.3, 2.9, mullions=2)
    B.rect([13.3, 6.0], [-0.6, 5.4], 0.3, 1.6, 1.3, 2.9, mullions=2)
    B.door([6.0, -5.3], [6.0, -2.3], 0.5, w=1.1, h0=0.5, h1=2.6, transom=False)
    # east concrete platform + steps
    B.box("trim", 6.0, 8.6, -5.3, -2.3, 0, 0.5)
    # lime silo: funnel bottom + cylinder + cap, atop flat roof (east part)
    sx, sy = 10.6, 2.2
    g.cylinder("accent", [sx, 3.85, -sy], 0.35, 1.5, segments=18, radius_top=1.45)  # funnel
    g.cylinder("accent", [sx, 5.35, -sy], 1.45, 3.6, segments=18)
    g.cone("roof", [sx, 8.95, -sy], 1.55, 0.65, segments=18)
    for dx, dy in [(-1.2, -1.2), (1.2, -1.2), (-1.2, 1.2), (1.2, 1.2)]:
        B.column(sx + dx, sy + dy, 3.85, 5.0, r=0.09, mat="accent", square=True)
    # small roof vent on hip block
    B.chimney(-9.6, 3.6, 7.4, 8.9, w=0.65, mat="wall")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Glendive City Water Filtration Plant", GERS, B,
        [0.90, 0.85, 0.76, 1], [0.42, 0.36, 0.30, 1], [0.20, 0.24, 0.28, 1],
        6.6, 9.6,
        "Manual bespoke from nomination text + Photos pp.1,3,5 viewed. 1917 south gable front (3 bays, concrete porch, king-post gable, rafter tails), 1923 2-story hip rear, eastern flat CMU wing in OSM polygon arm with funnel-bottom lime silo to 9.6m. No Overture height; heights by stories/photo. Footprint merges historic+1960/deck (flagged). No generator, no photo textures.",
        texture="brick")
