#!/usr/bin/env python3
"""MANUAL bespoke: First Baptist Church, Stevensville (91000737), 1886 Stick Style.
Read S7 + Photos p.1 viewed (p.2 caption). Evidence: rectangular single-story
gable-roofed original core, main entrance west to Church St, wood clapboard,
wood-shingle roof, coursed rubble stone foundation, corner boards, regularly
spaced double-hung windows w/ stained-glass borders, pedimented window
moldings + slip sills, square bell tower at west end of gabled roof topped by
hipped spire + finial/weathervane, tower base diagonal siding separated by
sawn ornament from double arches each side, brick chimney center of roofline,
facade vertical/horizontal/diagonal stickwork + fish-scale shingles upper
gable, circular leaded window centered in stickwork, brackets at eaves,
small gable-roofed overdoor, double doors w/ diamond windows + stained
transom, side small gable dormers cut into eave above some windows.
Photo p.1 (west+south): white clapboard, 2 tall west windows flanking doors,
4 tall south windows, 1 south dormer visible, dark steep roof/spire.
FOOTPRINT MISMATCH (flagged): Overture/OSM polygon 9.8x11.5m/111m2 is the
1886 core only; 1970s gabled ell addition (3,000 sq ft, aluminum siding,
asphalt roof, horizontal sliders, concrete foundation, S7) is NOT in the
footprint and is not modeled beyond flagging. Overture height 3.12m (ML) is
below eave; heights from photo proportions.
Plan: x=east (depth 9.8), y=north (front width 11.5), centroid origin.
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
 {'gersId':'e90fa60d-9ce6-44f6-816d-8fb5fbe51479','version':2,
  'outline':[[-114.0921294,46.5079617],[-114.0922557,46.5079606],[-114.0922539,46.5078574],[-114.0921275,46.5078585],[-114.0921294,46.5079617]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000737", "e90fa60d-9ce6-44f6-816d-8fb5fbe51479"
EAVE, RIDGE = 4.35, 8.9
X0, X1, Y0, Y1 = -4.85, 4.85, -5.7, 5.7

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # walls: stone foundation band + white clapboard, corner boards
    edges = [([X0,Y0],[X0,Y1]), ([X0,Y1],[X1,Y1]), ([X1,Y1],[X1,Y0]), ([X1,Y0],[X0,Y0])]
    for a, bb in edges:
        B.wall(a, bb, 0.55, "roof", 0, 0.04)          # rubble stone foundation (dark)
        B.wall(a, bb, EAVE, "wall", 0.55, 0)
        B.strip(a, bb, EAVE-0.18, EAVE, "trim", 0.14) # eave board / brackets shadow
        B.strip(a, bb, 0.55, 0.72, "trim", 0.06)      # watertable
    for (cx, cy) in [(X0,Y0),(X0,Y1),(X1,Y0),(X1,Y1)]:
        g.box("trim", [cx, EAVE/2, -cy], [0.22, EAVE, 0.22])  # corner boards
    # steep gable roof, ridge E-W, overhang; gable triangles W/E
    e = 0.45
    B.roof_quad("roof", ([X0-e,Y0-e],EAVE), ([X1+e,Y0-e],EAVE), ([X1+e,0],RIDGE), ([X0-e,0],RIDGE))
    B.roof_quad("roof", ([X1+e,Y1+e],EAVE), ([X0-e,Y1+e],EAVE), ([X0-e,0],RIDGE), ([X1+e,0],RIDGE))
    g.triangle("wall", P([X0,Y1],EAVE), P([X0,Y0],EAVE), P([X0,0],RIDGE))
    g.triangle("wall", P([X1,Y0],EAVE), P([X1,Y1],EAVE), P([X1,0],RIDGE))
    # fish-scale shingle band across upper west gable (photo: mid-gable band)
    B.poly([X0,Y0],[X0,Y1],0.5,7.2,[(-.5,4.85),(.5,4.85),(.5,5.35),(-.5,5.35)],"trim",0.04)
    west = ([X0,Y0],[X0,Y1])
    B.disc(west[0], west[1], 0.5, 1.05, 6.55, "accent", 0.12, ring=True)  # circular leaded window
    for t in (0.18, 0.5, 0.82):  # vertical stickwork west
        B.poly(west[0], west[1], t, 0.14, [(-.5,0.7),(.5,0.7),(.5,5.5),(-.5,5.5)], "trim", 0.05)
    B.poly(west[0], west[1], 0.5, 9.6, [(-.5,5.42),(.5,5.42),(.5,5.6),(-.5,5.6)], "trim", 0.06)
    B.poly(west[0], west[1], 0.5, 9.6, [(-.5,3.95),(.5,3.95),(.5,4.12),(-.5,4.12)], "trim", 0.06)
    # west windows flanking entry, pedimented heads
    for t in (0.20, 0.80):
        B.rect(west[0], west[1], t, 1.05, 1.25, 3.55, mullions=1)
        B.poly(west[0], west[1], t, 1.45, [(-.5,3.62),(.5,3.62),(0,4.05)], "trim", 0.09)
    # double doors + diamond lights + stained transom + gabled overdoor
    B.door(west[0], west[1], 0.5, w=1.7, h0=0.55, h1=2.75, double=True, transom=True)
    for t in (0.462, 0.538):
        B.poly(west[0], west[1], t, 0.34, [(0,1.55),(.5,1.85),(0,2.15),(-.5,1.85)], "trim", 0.11)
    B.steps(west[0], west[1], 0.5, w=2.2, top=0.55, n=3)
    # overdoor: small gable canopy on brackets
    B.roof_quad("roof", ([X0-1.15,-1.35],3.55), ([X0-1.15,0],4.25), ([X0+0.1,0],4.25), ([X0+0.1,-1.35],3.55))
    B.roof_quad("roof", ([X0-1.15,0],4.25), ([X0-1.15,1.35],3.55), ([X0+0.1,1.35],3.55), ([X0+0.1,0],4.25))
    g.triangle("trim", P([X0-1.12,-1.3],3.58), P([X0-1.12,1.3],3.58), P([X0-1.12,0],4.2))
    for yy in (-1.05, 1.05):
        g.box("trim", [X0-0.45, 3.25, -yy], [0.85, 0.14, 0.14])
    # side elevations: 4 tall double-hung each (photo south=4), pediment heads
    south = ([X1,Y0],[X0,Y0]); north = ([X0,Y1],[X1,Y1])
    for seg in (south, north):
        for t in (0.16, 0.39, 0.62, 0.85):
            B.rect(seg[0], seg[1], t, 0.95, 1.25, 3.55, mullions=1)
            B.poly(seg[0], seg[1], t, 1.3, [(-.5,3.62),(.5,3.62),(0,4.0)], "trim", 0.09)
    # east gable: circular window + 2 windows (inferred symmetry, labeled)
    east = ([X1,Y1],[X1,Y0])
    B.disc(east[0], east[1], 0.5, 0.9, 6.4, "accent", 0.1, ring=True)
    for t in (0.28, 0.72):
        B.rect(east[0], east[1], t, 0.95, 1.25, 3.4, mullions=1)
    # small gable dormers cut into eave, S+N above 2nd window (photo: 1 S visible)
    for sgn in (-1, 1):
        cx, cy = -0.6, sgn*(5.7)
        # dormer cheeks/front
        g.box("wall", [cx, 4.8, -(cy+sgn*0.02)], [1.3, 1.3, 0.7])
        B.rect([cx-0.55, cy+sgn*0.34], [cx+0.55, cy+sgn*0.34], 0.5, 0.62, 4.45, 5.25, mullions=0)
        B.roof_quad("roof", ([cx-0.75,cy+sgn*0.45],5.35), ([cx,cy+sgn*0.45],5.95), ([cx,cy-sgn*1.15],5.95), ([cx-0.75,cy-sgn*1.15],5.35))
        B.roof_quad("roof", ([cx,cy+sgn*0.45],5.95), ([cx+0.75,cy+sgn*0.45],5.35), ([cx+0.75,cy-sgn*1.15],5.35), ([cx,cy-sgn*1.15],5.95))
    # bell tower astride west ridge: diagonal-sided base, double-arch belfry, spire
    tx, ty, tw = X0+1.4, 0, 2.3
    g.box("wall", [tx, 7.6, -ty], [tw, 3.4, tw])                    # base 5.9-9.3
    g.box("trim", [tx, 9.38, -ty], [tw+0.35, 0.18, tw+0.35])        # sawn ornament band
    g.box("wall", [tx, 10.25, -ty], [tw-0.15, 1.6, tw-0.15])        # belfry 9.45-11.05
    # double arches each face
    faces = [([tx-tw/2,ty-tw/2],[tx-tw/2,ty+tw/2]), ([tx+tw/2,ty+tw/2],[tx+tw/2,ty-tw/2]),
             ([tx-tw/2,ty+tw/2],[tx+tw/2,ty+tw/2]), ([tx+tw/2,ty-tw/2],[tx-tw/2,ty-tw/2])]
    for a, bb in faces:
        for t in (0.30, 0.70):
            B.arch(a, bb, t, 0.58, 9.65, 10.85)
    g.box("trim", [tx, 11.18, -ty], [tw+0.55, 0.26, tw+0.55])       # cornice
    # steep hipped spire (pyramid) + finial/weathervane
    hw = tw/2 + 0.22; apex = [tx, 14.9, -ty]
    corners = [(tx-hw,ty-hw),(tx+hw,ty-hw),(tx+hw,ty+hw),(tx-hw,ty+hw)]
    for i in range(4):
        a = corners[i]; bb = corners[(i+1)%4]
        g.triangle("roof", P(list(a),11.3), P(list(bb),11.3), apex)
    g.cylinder("accent", [tx, 14.85, -ty], 0.045, 1.15, segments=6)
    g.box("accent", [tx, 15.75, -ty], [0.55, 0.16, 0.04])           # weathervane
    g.box("accent", [tx, 15.35, -ty], [0.04, 0.3, 0.4])
    # brick chimney center of roofline (photo: east of tower on ridge)
    B.chimney(0.9, 0, 7.6, 9.85, w=0.68, mat="roof")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "First Baptist Church", GERS, B,
        [0.92,0.90,0.84,1], [0.24,0.23,0.24,1], [0.15,0.18,0.22,1], EAVE, 15.9,
        "Manual bespoke from S7+Photo p.1 viewed. White clapboard Stick Style core, eave 4.35m ridge 8.9m (photo proportions; Overture ML height 3.12m superseded), tower belfry to 11.3m, spire 14.9m, finial/weathervane 15.9m. Footprint is 1886 core only; 1970s ell addition in S7 not in footprint, flagged not modeled. No generator, no photo textures.",
        texture="clapboard")
