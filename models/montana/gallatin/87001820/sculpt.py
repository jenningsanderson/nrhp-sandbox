#!/usr/bin/env python3
"""MANUAL bespoke: First Presbyterian Church, Bozeman (87001820), 1908-10.
Read nomination text (Physical Description) + Photos p.1 (caption p.2:
'26 W. Babcock, looking SE', Apr 1987).
Evidence: Gothic Revival, cross-axial plan, square entry-bell tower at the
corner with flat roof + crenelated parapet, six-bay asymmetrical facade,
two offset front entrances (one cut-sandstone Gothic arched entry, other at
south end), enormous stained-glass windows in heavy wood tracery under
lancet/equilateral arches, brick bearing walls on high sandstone
foundation, gable roof red clay tile perpendicular to street, one-story
flat-roofed brick Sunday-school addition (1954) to rear (east).
Photo looking SE: camera NW; west gable facade right of tower with two
huge lancet windows + small arched door at far (south) end; north nave
side left of tower with one huge lancet + cross-gable; tower NW corner,
tall louvered lancet belfry openings, crenellations, buttressed corners;
lower flat-roofed wing at far right (south-east). Communications tower
behind is not part of building, not modeled.
Footprint (Overture): 39x25m polygon, nave block west, east portion
wider N-S (addition/transept). Model: nave x[-20.6,6] y[-10,8.3] gable
ridge E-W; tower NW corner x[-20.6,-14.8] y[2.5,8.3] rising above ridge;
cross transept x[-2,6] y[-13.1,12] gabled N-S; east one-story flat
addition x[6,18.5] y[-13.2,12]. Heights: Overture 8.46m taken as nave
eave approx (photo: eave ~0.55 tower); ridge 12.4, tower parapet 15.8,
crenellation 16.6. Flagged: tower/transept split of footprint is
interpretation; footprint itself fits church+addition envelope.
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
 {'gersId':'9cfe6250-59b7-49cd-b30f-4126c6e14954','version':2,
  'outline':[[-111.0383161,45.6780997],[-111.0383861,45.6780999],[-111.0383869,45.6779344],[-111.0381249,45.6779338],[-111.038125,45.6779059],[-111.037886,45.6779054],[-111.037885,45.6781336],[-111.0383159,45.6781345],[-111.0383161,45.6780997]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001820", "9cfe6250-59b7-49cd-b30f-4126c6e14954"
EAVE, RIDGE, TOWER = 8.46, 12.4, 16.9

def block(B, x0, x1, y0, y1, h, mat="wall", base=1.1):
    B.c = ((x0+x1)/2, (y0+y1)/2)
    faces = {"S": ([x0,y0],[x1,y0]), "E": ([x1,y0],[x1,y1]),
             "N": ([x1,y1],[x0,y1]), "W": ([x0,y1],[x0,y0])}
    for a, b in faces.values():
        B.wall(a, b, h, mat)
        B.strip(a, b, 0, base, "trim", 0.07)          # high sandstone foundation
    return faces

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # --- east one-story flat addition (1954 Sunday school) ---
    f = block(B, 6, 18.5, -13.2, 12.0, 4.6)
    B.box("accent", 5.8, 18.7, -13.4, 12.2, 4.6, 4.85)
    for t in (0.2, 0.4, 0.6, 0.8):
        B.rect(f["E"][0], f["E"][1], t, 1.4, 1.6, 3.8, mullions=1)
    for t in (0.25, 0.5, 0.75):
        B.rect(f["N"][0], f["N"][1], t, 1.4, 1.6, 3.8, mullions=1)
        B.rect(f["S"][0], f["S"][1], t, 1.4, 1.6, 3.8, mullions=1)
    # --- cross transept (cross-axial plan), gable N-S ---
    f = block(B, -2, 6, -13.1, 12.0, EAVE)
    B.gable(-2, 6, -13.1, 12.0, EAVE, RIDGE-0.4, axis="y", mat="roof", over=0.35)
    B.gothic(f["N"][0], f["N"][1], 0.5, 3.2, 2.2, 7.6)   # huge lancet, north transept
    B.gothic(f["S"][0], f["S"][1], 0.5, 3.2, 2.2, 7.6)
    B.disc(f["N"][0], f["N"][1], 0.5, 1.1, 9.6, mat="accent", ring=True)
    B.disc(f["S"][0], f["S"][1], 0.5, 1.1, 9.6, mat="accent", ring=True)
    # --- nave, gable ridge E-W, west gable facade ---
    f = block(B, -20.6, -2, -10.0, 8.3, EAVE)
    B.gable(-20.6, 6, -10.0, 8.3, EAVE, RIDGE, axis="x", mat="roof", over=0.35)
    # west facade: two enormous lancets south of tower + south-end entrance
    B.c = (-11, -1)
    B.gothic(f["W"][0], f["W"][1], 0.56, 2.6, 2.4, 7.8)
    B.gothic(f["W"][0], f["W"][1], 0.76, 2.6, 2.4, 7.8)
    B.gothic(f["W"][0], f["W"][1], 0.94, 1.3, 0.2, 3.6, mat="accent")  # south entrance
    B.disc(f["W"][0], f["W"][1], 0.66, 1.3, 10.3, mat="accent", ring=True)
    B.steps(f["W"][0], f["W"][1], 0.94, w=2.2, top=0.5, n=3)
    # north nave side: lancets between tower and transept (photo: one huge)
    for t in (0.14, 0.36, 0.58):
        B.gothic(f["N"][0], f["N"][1], t, 2.0, 2.4, 7.4)
    for t in (0.2, 0.45, 0.7, 0.9):
        B.gothic(f["S"][0], f["S"][1], t, 1.8, 2.4, 7.2)
    # buttresses at nave corners / bay divisions
    for x, y in [(-20.6,-10), (-14,-10), (-8,-10), (-14,8.3), (-8,8.3)]:
        B.box("wall", x-0.35, x+0.35, y-0.35, y+0.35, 0, 6.2)
    # --- square entry-bell tower, NW corner ---
    f = block(B, -20.6, -14.8, 2.5, 8.3, TOWER, base=1.1)
    # string courses
    for h in (4.6, 8.46, 13.0):
        for a, bb in f.values():
            B.strip(a, bb, h, h+0.28, "trim", 0.09)
    # belfry louvered lancets on W and N (photo), smaller lancets below
    B.c = (-17.7, 5.4)
    B.gothic(f["W"][0], f["W"][1], 0.5, 1.5, 13.5, 16.3)
    B.gothic(f["N"][0], f["N"][1], 0.5, 1.5, 13.5, 16.3)
    B.gothic(f["W"][0], f["W"][1], 0.5, 1.1, 5.2, 8.0)
    B.gothic(f["N"][0], f["N"][1], 0.5, 1.1, 5.2, 8.0)
    B.rect(f["W"][0], f["W"][1], 0.5, 0.8, 9.6, 12.4, mullions=0)
    B.rect(f["N"][0], f["N"][1], 0.5, 0.8, 9.6, 12.4, mullions=0)
    # cut sandstone Gothic arched entry at tower base, west face
    B.gothic(f["W"][0], f["W"][1], 0.5, 1.9, 0.15, 4.2, mat="accent")
    B.steps(f["W"][0], f["W"][1], 0.5, w=2.6, top=0.55, n=3)
    # corner buttresses tower
    for x, y in [(-20.6,8.3), (-20.6,2.5), (-14.8,8.3)]:
        B.box("wall", x-0.4, x+0.4, y-0.4, y+0.4, 0, 11.5)
    # flat tower roof + crenelated parapet
    B.box("roof", -20.6, -14.8, 2.5, 8.3, TOWER-0.15, TOWER)
    for a, bb in f.values():
        B.strip(a, bb, TOWER, TOWER+0.35, "wall", 0.05)
        n = 5
        for i in range(n):
            B.rect(a, bb, (i+0.5)/n, 0.7, TOWER+0.35, TOWER+0.85, mat="wall", trim=False, mullions=0)
    # small chimney on nave roof east
    B.chimney(2.0, -0.85, RIDGE-1.5, RIDGE+0.9, w=0.8)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "First Presbyterian Church", GERS, B,
        [0.52,0.30,0.24,1], [0.58,0.26,0.18,1], [0.35,0.42,0.48,1],
        EAVE, TOWER+0.85,
        "Manual bespoke from nomination Physical Description + Photos p.1 viewed (looking SE). Brick Gothic Revival, NW square entry-bell tower flat roof crenelated parapet 17.75m, nave red clay tile gable ridge 12.4m eave 8.46m (Overture height as eave), huge lancet stained glass, sandstone foundation/entry, cross transept, 1954 one-story flat east addition. No generator, no photo textures.",
        texture="brick")
