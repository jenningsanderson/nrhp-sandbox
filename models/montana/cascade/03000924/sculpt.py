#!/usr/bin/env python3
"""MANUAL bespoke: Union Bethel African Methodist Episcopal Church (03000924),
916 Fifth Ave S, Great Falls. Read S7 (pp.1-3) + Photos pp.1,3,5,7,9.
Evidence: tall 1-story rectangular brick-veneer (dark red/brown running bond)
Gothic Revival church facing north, steep parapeted gable roof (asphalt
shingle), crowstep at each lower corner of gable walls, cast-stone coping +
triangular inserts at 1/3 points of facade parapet, elevated on full concrete
basement (10 four-over-four basement windows: 3 E, 3 W, 2 N, 2 S), square
projecting centered brick vestibule/tower on north extending to bell tower:
paired diminutive Gothic windows in brick tower above entrance, wood-shingled
bell house w/ pairs of Gothic louvered openings divided by ornate wooden
brackets, tall shingled spire w/ finial, octagonal above square flared base
w/ generous overhang; steep concrete stairs w/ engaged handrails echoing
parapet crowsteps; flush double doors + large Gothic transom; 2 Gothic
windows flank tower; 3 evenly spaced Gothic windows each E/W nave elevation;
south gable wall unbroken except small horizontal awning window centered;
basement doors below front entrance + SW corner; chimney near S ridge (p.7).
Footprint rectangle 11.1 x 14.1m: nave y-7.1..5.4, tower y5.4..7.1 within
polygon (steps project north beyond it). Heights: Overture ML 5.89m kept as
eave; ridge 10.3m, spire finial 16.8m by photo proportion (generic total
8.15m rejected - below bell house). Dark brick; textured golden glass noted
in text, modeled as dark accent (screens omitted).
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
 {'gersId':'5560b269-83f6-4b44-aa5f-702b45500cd2','version':2,
  'outline':[[-111.29115,47.499568],[-111.29115,47.49944],[-111.291002,47.49944],[-111.291002,47.499568],[-111.29115,47.499568]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "03000924", "5560b269-83f6-4b44-aa5f-702b45500cd2"
EAVE, RIDGE, TOTAL = 5.9, 10.3, 16.8
X, YS, YN, YT = 5.6, -7.1, 5.4, 7.1   # half-width, south, nave north, tower front

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (0, -0.8)
    # nave walls + gable triangles (parapeted: gable wall rises past roof plane)
    for seg in [([-X,YN],[X,YN]), ([X,YN],[X,YS]), ([X,YS],[-X,YS]), ([-X,YS],[-X,YN])]:
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
    for y in (YN, YS):
        g.triangle("wall", P([-X,y],EAVE), P([X,y],EAVE), P([0,y],RIDGE+0.35))
        # cast-stone coping strips along both gable slopes + crowsteps + inserts
        for sgn in (-1, 1):
            yo = y + (0.18 if y > 0 else -0.18)
            B.roof_quad("trim", ([sgn*X, yo], EAVE-0.05), ([0, yo], RIDGE+0.32),
                        ([0, yo], RIDGE+0.58), ([sgn*X, yo], EAVE+0.28))
            # crowstep block at lower corner
            g.box("wall", [sgn*(X-0.25), EAVE+0.35, -y], [0.85, 0.95, 0.42])
            g.box("trim", [sgn*(X-0.25), EAVE+0.88, -y], [0.95, 0.16, 0.5])
            # triangular insert at 1/3 point (small trim box rotated 45 in plane approx)
            g.box("trim", [sgn*X*0.66, EAVE+(RIDGE-EAVE)*0.34, -(y + (0.16 if y>0 else -0.16))],
                  [0.42, 0.42, 0.10])
    # steep gable roof, wide overhangs
    B.gable(-X, X, YS, YN, EAVE+0.12, RIDGE, axis="y", mat="roof", over=0.45, gable_mat="wall")
    # concrete basement band + soldier course, basement windows
    for seg in [([-X,YN],[X,YN]), ([X,YN],[X,YS]), ([X,YS],[-X,YS]), ([-X,YS],[-X,YN]),
                ([-1.9,YT],[1.9,YT])]:
        B.strip(seg[0], seg[1], 0, 1.35, "trim", 0.06)
        B.strip(seg[0], seg[1], 1.35, 1.58, "wall", 0.10)
    for seg, ts in [(([X,YN],[X,YS]), (0.22,0.5,0.78)), (([-X,YS],[-X,YN]), (0.22,0.5,0.78)),
                    (([X,YS],[-X,YS]), (0.28,0.72))]:
        for t in ts:
            B.rect(seg[0], seg[1], t, 0.95, 0.35, 1.15, mullions=1)
    # tower: brick shaft to bell house
    B.c = (0, 6.2)
    for seg in [([-1.9,YT],[1.9,YT]), ([1.9,YT],[1.9,YN]), ([-1.9,YN],[-1.9,YT])]:
        B.wall(seg[0], seg[1], 9.7, "wall", 0, 0)
    B.strip([-1.9,YT],[1.9,YT], 9.35, 9.7, "trim", 0.12)
    front = ([-X,YN],[X,YN]); B.c = (0,-0.8)
    for x in (-3.7, 3.7):  # Gothic windows flanking tower
        B.gothic(front[0], front[1], (x+X)/(2*X), 1.25, 2.3, 5.15)
    tf = ([-1.9,YT],[1.9,YT]); B.c = (0,6.2)
    for x in (-0.62, 0.62):  # paired small Gothic windows in tower
        B.gothic(tf[0], tf[1], (x+1.9)/3.8, 0.72, 6.9, 8.75)
    for seg in [([1.9,YT],[1.9,YN]), ([-1.9,YN],[-1.9,YT])]:
        B.gothic(seg[0], seg[1], 0.5, 0.72, 6.9, 8.75)
    # entrance: double doors + large Gothic transom, steep steps w/ cheek walls
    B.door(tf[0], tf[1], 0.5, w=1.7, h0=1.58, h1=3.95, double=True, transom=False)
    B.gothic(tf[0], tf[1], 0.5, 1.7, 4.05, 5.55)
    B.steps(tf[0], tf[1], 0.5, w=2.3, top=1.58, n=7)
    for sgn in (-1, 1):  # stepped concrete cheek walls w/ crowstep echo
        for i in range(4):
            g.box("trim", [sgn*1.42, 0.45+i*0.42, -(YT+1.55-i*0.42)],
                  [0.42, 0.9+i*0.84, 0.55])
    # bell house: shingled (roof mat), paired louvered Gothic openings, brackets
    for seg in [([-2.15,7.35],[2.15,7.35]), ([2.15,7.35],[2.15,5.15]),
                ([2.15,5.15],[-2.15,5.15]), ([-2.15,5.15],[-2.15,7.35])]:
        B.c = (0,6.25); B.wall(seg[0], seg[1], 11.75, "roof", 9.7, 0)
        for t in (0.32, 0.68):
            B.gothic(seg[0], seg[1], t, 0.68, 10.15, 11.45, mat="accent")
        for t in (0.04, 0.5, 0.96):  # ornate brackets (small trim blocks)
            B.rect(seg[0], seg[1], t, 0.20, 11.45, 11.78, mat="trim", trim=False, mullions=0)
    # flared square spire base + octagonal spire + finial
    base_lo = [(-2.55,3.7),(2.55,3.7),(2.55,8.8),(-2.55,8.8)]  # plan (x, y) rel tower ctr y6.25
    lo = [[x, 6.25+(y-6.25)] for x,y in [(-2.55,3.7),(2.55,3.7),(2.55,8.8),(-2.55,8.8)]]
    lo = [[-2.35,4.15],[2.35,4.15],[2.35,8.35],[-2.35,8.35]]
    hi = [[-1.55,4.95],[1.55,4.95],[1.55,7.55],[-1.55,7.55]]
    for i in range(4):
        B.roof_quad("roof", (lo[i],11.85),(lo[(i+1)%4],11.85),(hi[(i+1)%4],12.75),(hi[i],12.75))
    cx, cy, r = 0, 6.25, 1.72
    ring = [[cx+r*math.cos(math.pi/8+i*math.pi/4), cy+r*math.sin(math.pi/8+i*math.pi/4)]
            for i in range(8)]
    for i in range(8):
        g.triangle("roof", P(ring[i],12.75), P(ring[(i+1)%8],12.75), P([cx,cy],16.45))
    g.cylinder("accent", [cx, 16.4, -cy], 0.045, 0.42, segments=6)
    g.cylinder("accent", [cx, 16.62, -cy], 0.13, 0.08, segments=8)
    # nave side Gothic windows, 3 each
    B.c = (0,-0.8)
    for seg in [([X,YN],[X,YS]), ([-X,YS],[-X,YN])]:
        for t in (0.20, 0.5, 0.80):
            B.gothic(seg[0], seg[1], t, 1.15, 2.35, 5.2)
    # south gable small horizontal window + basement door SW + chimney
    south = ([X,YS],[-X,YS])
    B.rect(south[0], south[1], 0.5, 1.5, 6.6, 7.25, mullions=1)
    B.door(south[0], south[1], 0.86, w=0.95, h0=0.1, h1=1.5, double=False, transom=False)
    B.chimney(3.6, -5.4, 7.6, 9.7, w=0.65)
    # cornerstone hint NE corner (trim block, no lettering)
    g.box("trim", [X-0.35, 1.85, -(YN+0.05)], [0.7, 0.5, 0.12])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Union Bethel African Methodist Episcopal Church", GERS, B,
        [0.38,0.22,0.18,1], [0.20,0.18,0.17,1], [0.30,0.26,0.18,1], EAVE, TOTAL,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. Dark brick Gothic Revival, steep parapeted gable w/ crowsteps+cast-stone coping, concrete basement, projecting N tower w/ paired Gothic windows, shingled bell house, flared-base octagonal spire+finial, concrete entry steps w/ cheek walls. Eave 5.9m Overture ML; ridge 10.3m/spire 16.8m photo proportion (generic 8.15m rejected). No generator, no photo textures.",
        texture="brick")
