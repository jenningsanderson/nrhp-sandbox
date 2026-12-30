#!/usr/bin/env python3
"""MANUAL bespoke model: Ancient Order of Hibernians Hall (79003721), Anaconda.
Read Section 7/description (.cache-nrhp-text/79003721.txt) + viewed Photos
PDF p.1 (looking west from Cedar St), p.2 caption, p.3 (looking south from
Commercial St), p.4 caption. Cache-first, no NPS fetch.
No generic generator, no photo textures.
Evidence (text): 1896-99, two-story detached masonry, commercial ground
floor + fraternal hall above, rectangular 50x80ft, five stores (two on
Commercial Ave each 25ft wide with brick party walls, one-story cast-iron
storefront, plate glass; three on Cedar St 16x40ft at right angle), lodge
entrance from Cedar St, Romanesque/Queen Anne, smooth brick 'Lorie'
dormers between rock-faced granite oriels, raised terracotta tile work,
round-headed arches framing pinwheel/sunflower motif, austere cast-iron
commercial front with classical dentils, two elongated Norman stair
towers full height on Cedar (long) side uniting round-arched ground
entrance with lodge room, blind elongated window slits, originally
conical masonry caps + quatrefoil (finials/cones since removed), pressed
brick trimmed sandstone/granite/terracotta.
Evidence (photos): north Commercial front six tall upper windows in three
pairs, gabled brick dormer parapets with terracotta panels over outer
pairs, round-arch lunettes over every upper window, half-round rock-faced
oriel piers between pairs, dentil band over two plate-glass storefronts
with transom lights + recessed doors; east Cedar side fourteen upper
windows in 2-3-3-2-2-2 groups between oriel piers, largely blank brick
ground floor with two round windows, corner storefront at NE, arched
store/entrance openings at south end, flat roof behind parapet, fire
escape (not modeled).
FOOTPRINT MISMATCH (major, flagged): Overture/OSM polygon 30.6x23.6m in
local frame (u=ESE at -13deg, v=NNE) is exactly double the NRHP 50ft
(15.2m) Commercial width; 80ft (24.4m) Cedar depth matches 23.6m side.
Hall sculpted in EAST half (u0..15.33, Cedar face u=+15.33, Commercial
face v=+11.8); western half of polygon left empty (presumed merged
neighbor). Coordinator rematch required. No Overture height; parapet
9.3m/gable dormer peaks 10.5m by photo proportion on 15.2m front.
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
from manual_lib import Builder, footprint, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'e8e177cd-4d16-4fcf-a3eb-be87b8170d8d','version':1,
  'outline':[[-112.9491466,46.1292001],[-112.9490769,46.1294079],[-112.9494631,46.1294701],[-112.9495329,46.1292624],[-112.9491466,46.1292001]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "79003721", "e8e177cd-4d16-4fcf-a3eb-be87b8170d8d"
ANG = math.radians(-13); U = (math.cos(ANG), math.sin(ANG)); V = (-math.sin(ANG), math.cos(ANG))
PARAPET, PEAK = 9.3, 10.55
X0, X1, Y0, Y1 = 0.0, 15.33, -11.8, 11.8   # east half only
POLY = [[-15.33, -11.8], [15.33, -11.8], [15.33, 11.8], [-15.33, 11.8]]

def rotate(B):
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            a = bucket[key]
            for i in range(0, len(a), 3):
                u, h, v = a[i], a[i+1], -a[i+2]
                a[i] = u*U[0] + v*V[0]; a[i+2] = -(u*U[1] + v*V[1]); a[i+1] = h

def upper_win(B, a, b, t):
    """Tall upper window + round-arch terracotta lunette above (photo)."""
    B.rect(a, b, t, 1.02, 5.35, 7.95, mat="accent", mullions=0)
    # lunette: half-disc arch band
    B.arch(a, b, t, 1.25, 8.02, 8.78, mat="accent")
    B.disc(a, b, t, 0.46, 8.34, "trim", 0.10, seg=8)           # pinwheel/sunflower hint

def oriel(B, x, y, along="x"):
    """Rock-faced granite half-round pier, sill band to parapet."""
    B.g.cylinder("accent", [x, 4.55, -y], 0.28, PARAPET-4.55, segments=8)
    B.box("accent", x-0.34, x+0.34, y-0.34, y+0.34, 4.35, 4.75)  # corbel foot
    B.box("accent", x-0.4, x+0.4, y-0.4, y+0.4, PARAPET-0.15, PARAPET+0.22)

def gable_dormer(B, a, b, t, width=4.6):
    """Smooth-brick gabled parapet dormer + terracotta panel (photo)."""
    n, L = B.outward(a, b)
    B.poly(a, b, t, width+0.5, [(-.5, 8.35), (.5, 8.35), (0, PEAK+0.18)], "trim", 0.13)
    B.poly(a, b, t, width, [(-.5, 8.45), (.5, 8.45), (0, PEAK)], "wall", 0.17)
    B.poly(a, b, t, width*0.40, [(-.5, 9.02), (.5, 9.02), (.5, 9.58), (-.5, 9.58)], "accent", 0.21)
    B.disc(a, b, t, 0.44, 9.30, "trim", 0.24, seg=8)

def storefront(B, a, b, t, width):
    """Cast-iron storefront: plate glass, transom band, recessed door, bulkhead."""
    B.poly(a, b, t, width, [(-.5, 0.75), (.5, 0.75), (.5, 3.05), (-.5, 3.05)], "accent", 0.08)
    B.poly(a, b, t, width, [(-.5, 3.12), (.5, 3.12), (.5, 3.95), (-.5, 3.95)], "accent", 0.08)
    B.poly(a, b, t, width, [(-.5, 0.0), (.5, 0.0), (.5, 0.72), (-.5, 0.72)], "wall", 0.09)
    n, L = B.outward(a, b)
    for s in (-0.36, -0.12, 0.12, 0.36):                        # cast-iron mullions
        B.poly(a, b, t + s*width/L, 0.09, [(-.5, 0.7), (.5, 0.7), (.5, 3.95), (-.5, 3.95)], "trim", 0.11)
    B.poly(a, b, t, 1.18, [(-.5, 0.02), (.5, 0.02), (.5, 2.82), (-.5, 2.82)], "trim", 0.10)
    B.poly(a, b, t, 1.02, [(-.5, 0.05), (.5, 0.05), (.5, 2.75), (-.5, 2.75)], "accent", 0.12)

def build():
    _pts, _b = footprint(GERS)
    B = Builder(POLY); g = B.g
    # main masonry block (east half of polygon)
    B.box("wall", X0, X1, Y0, Y1, 0.0, PARAPET)
    B.box("trim", X0-0.05, X1+0.05, Y0-0.05, Y1+0.05, 0.0, 0.85)        # stone base
    B.box("roof", X0+0.25, X1-0.25, Y0+0.25, Y1-0.25, PARAPET-0.35, PARAPET-0.12)  # flat roof
    B.box("accent", 3.5, 4.3, -2.0, -1.2, PARAPET-0.1, PARAPET+0.85)    # roof vent/chimney hint
    north = ([X0, Y1], [X1, Y1]); east = ([X1, Y1], [X1, Y0])
    south = ([X1, Y0], [X0, Y0]); west = ([X0, Y0], [X0, Y1])
    # belt / sill band + dentil cornice over storefronts (all street faces)
    for a, b in (north, east):
        B.strip(a, b, 4.55, 4.95, "wall", 0.16)
        B.strip(a, b, 4.95, 5.18, "trim", 0.20)
        B.strip(a, b, 4.02, 4.32, "trim", 0.24)                          # dentil band
        n, L = B.outward(a, b); count = int(L/0.62)
        for i in range(count):
            B.rect(a, b, (i+0.5)/count, 0.17, 4.32, 4.52, mat="trim", trim=False, mullions=0)
        B.strip(a, b, PARAPET-0.30, PARAPET, "wall", 0.14)               # parapet cap
    # ---- north Commercial front: 6 upper windows, 3 pairs ----
    for t in (0.16, 0.30, 0.44, 0.56, 0.70, 0.84):
        upper_win(B, north[0], north[1], t)
    gable_dormer(B, north[0], north[1], 0.23)
    gable_dormer(B, north[0], north[1], 0.77)
    for x in (0.25, 5.75, 9.6, 15.08):
        oriel(B, x, Y1+0.10)
    storefront(B, north[0], north[1], 0.25, 6.6)
    storefront(B, north[0], north[1], 0.75, 6.6)
    B.box("wall", 7.25, 8.1, Y1-0.05, Y1+0.22, 0.0, 4.05)                # party-wall pier
    # ---- east Cedar side: 14 upper windows 2-3-3-2-2-2 ----
    ts = [0.055, 0.115, 0.20, 0.26, 0.32, 0.415, 0.475, 0.535,
          0.625, 0.685, 0.775, 0.835, 0.915, 0.965]
    for t in ts:
        upper_win(B, east[0], east[1], t)
    for t in (0.155, 0.365, 0.58, 0.73, 0.875):
        # oriel piers between groups (x=X1 face, y from t along north->south)
        oriel(B, X1+0.10, Y1 - t*(Y1-Y0))
    gable_dormer(B, east[0], east[1], 0.085, width=4.2)
    gable_dormer(B, east[0], east[1], 0.475, width=4.2)
    gable_dormer(B, east[0], east[1], 0.94, width=4.2)
    # NE corner storefront wrapping from Commercial
    storefront(B, east[0], east[1], 0.075, 3.4)
    # blank ground floor: two round windows (photo)
    for t in (0.44, 0.58):
        B.disc(east[0], east[1], t, 0.95, 2.45, "accent", 0.09, ring=True, seg=12)
    # Norman stair towers flanking round-arched lodge entrance, south portion
    for y in (-6.2, -9.6):
        B.box("wall", X1-0.15, X1+0.62, y-0.62, y+0.62, 0.0, PARAPET+0.35)
        B.box("accent", X1-0.2, X1+0.68, y-0.68, y+0.68, PARAPET+0.35, PARAPET+0.62)  # flat cap, cone removed
        tower_face = ([X1+0.62, y-0.62], [X1+0.62, y+0.62])
        B.rect(tower_face[0], tower_face[1], 0.5, 0.20, 5.6, 8.6, mat="accent", trim=False, mullions=0)  # blind slit
        B.rect(tower_face[0], tower_face[1], 0.5, 0.20, 2.2, 4.2, mat="accent", trim=False, mullions=0)
    B.arch(east[0], east[1], 0.835, 1.85, 0.05, 3.55, mat="accent", keystone=True)  # lodge entrance
    B.door(east[0], east[1], 0.835, w=1.35, h0=0.05, h1=2.7, double=True, transom=False)
    # Cedar stores at south end: arched storefront openings
    for t in (0.925, 0.975):
        B.arch(east[0], east[1], t, 1.55, 0.05, 3.6, mat="accent")
    # ---- south + west (unseen): plain brick, sparse inferred windows ----
    B.strip(south[0], south[1], PARAPET-0.30, PARAPET, "wall", 0.14)
    B.strip(west[0], west[1], PARAPET-0.30, PARAPET, "wall", 0.14)
    for t in (0.25, 0.5, 0.75):
        upper_win(B, south[0], south[1], t)
    for t in (0.2, 0.4, 0.6, 0.8):
        B.rect(west[0], west[1], t, 1.0, 5.35, 7.95, mat="accent", mullions=0)
    B.door(south[0], south[1], 0.5, w=1.1, h0=0.05, h1=2.6, transom=False)
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "Ancient Order of Hibernians Hall", GERS, B,
                wall=[0.52, 0.33, 0.26, 1], roof=[0.32, 0.30, 0.29, 1],
                accent=[0.20, 0.19, 0.19, 1], eave=PARAPET, total=PEAK,
                note="Manual model from nomination description + Photos pp.1,3; "
                     "2-story pressed-brick hall, cast-iron storefronts, granite oriel "
                     "piers, gabled dormer parapets with terracotta panels, round-arch "
                     "lunettes, Norman stair towers (cones removed) flanking Cedar St "
                     "arched lodge entrance. MAJOR footprint mismatch: polygon double "
                     "NRHP 50ft width; hall in east half, west half empty, rematch needed. "
                     "Parapet 9.3m/peaks 10.55m photo proportion.",
                texture="brick")

if __name__ == "__main__":
    main()
