#!/usr/bin/env python3
"""MANUAL bespoke: O'Donnell, I. D., House (77000823), 1905, 105 Clark Ave, Billings.
Read text S7 + Photo p.1 (caption p.2: SE corner looking NW, 1970).
Evidence: 'two and one half story frame mansion'; 'narrow horizontal lap
siding', sandstone foundation; 'three story octagonal tower sits at the
southeast corner of the rectangular house, with a single story entry porch
wrapped around the house and tower at that corner'; 'Full height bay windows
on the east and west facades'; 'second story bay window projects from the
south facade'; 'Wood shingles cover the steep hip roof, the octagonal roof
over the tower, and the several dormers'; 'Two tall brick chimneys';
'centrally located, second story, oval window with neo-classical
inframement... front (south)'; floral panels between 2nd/3rd tower windows;
pediment+finial over stained-glass east stair window; diamond/leaded glass;
'Paired wooden consoles with elaborate scroll work hang from the wide roof
overhang'. Photo: tower diamond-pane 3rd story, porch lattice railing on
stone piers, south dormer w/ 3 windows, south 2-story bay right of tower.
FOOTPRINT: polygon x[-8.4,7.7] y[-10.7,9.5]; main rectangle y[-7.2,9.4] plus
SE south protrusion x[-2.1,7.7] y[-10.7,-7.2] = porch/tower zone. Model main
block in rectangle, octagonal tower at SE corner (6.0,-6.2), porch wrapping
south+east of tower into protrusion. East porch edge flush w/ footprint.
Heights: main eave 7.6m, hip ridge 11.3m, tower eave 9.4m, tower roof 13.4m
(photo proportion; manifest total 13.62 retained approx, ML eave 6.42 low).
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
 {'gersId':'9b0bd79f-fd73-4db1-8bf6-18c3e8e2665b','version':2,
  'outline':[[-108.518203,45.780495],[-108.51841,45.780494],[-108.518408,45.780344],[-108.518328,45.780344],[-108.518328,45.780313],[-108.518202,45.780314],[-108.518203,45.780495]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "77000823", "9b0bd79f-fd73-4db1-8bf6-18c3e8e2665b"
X0, X1, Y0, Y1, EAVE, RIDGE = -8.35, 7.65, -7.2, 9.45, 7.6, 11.3
TX, TY, TR = 5.9, -5.9, 2.35   # octagonal tower centre/radius, SE corner
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.box("wall", X0, X1, Y0, Y1, 0.7, EAVE)
    B.box("trim", X0-.08, X1+.08, Y0-.08, Y1+.08, 0, 0.75)      # sandstone foundation
    B.box("trim", X0-.12, X1+.12, Y0-.12, Y1+.12, EAVE-.28, EAVE)  # wide overhang cornice
    # paired consoles under overhang, south + east
    for x in [X0+1+i*1.55 for i in range(10)]:
        B.box("trim", x-.09, x+.09, Y0-.34, Y0-.05, EAVE-.85, EAVE-.25)
    for y in [Y0+1+i*1.55 for i in range(10)]:
        B.box("trim", X1+.05, X1+.34, y-.09, y+.09, EAVE-.85, EAVE-.25)
    B.hip(X0, X1, Y0, Y1, EAVE, RIDGE, inset=4.6, mat="roof", over=0.55)
    # dormers: south 3-window gabled (photo), east + west smaller, north one
    def dormer(cx, cy, facing, w=2.2):
        # facing: unit plan vector outward; gabled dormer, windows on face
        fx, fy = facing; px, py = -fy, fx
        a = [cx+fx*0.75-px*w/2, cy+fy*0.75-py*w/2]; bb = [cx+fx*0.75+px*w/2, cy+fy*0.75+py*w/2]
        back_a = [cx-fx*0.75-px*w/2, cy-fy*0.75-py*w/2]; back_b = [cx-fx*0.75+px*w/2, cy-fy*0.75+py*w/2]
        B.wall(a, bb, EAVE+1.55, "wall", EAVE-0.1, 0)
        B.wall(bb, back_b, EAVE+1.55, "wall", EAVE-0.1, 0)
        B.wall(back_a, a, EAVE+1.55, "wall", EAVE-0.1, 0)
        g.triangle("wall", P(a, EAVE+1.55), P(bb, EAVE+1.55), P([cx+fx*0.75, cy+fy*0.75], EAVE+2.25))
        B.roof_quad("roof", ([a[0]-px*0.18, a[1]-py*0.18], EAVE+1.5), ([back_a[0]-px*0.18, back_a[1]-py*0.18], EAVE+1.5),
                    ([cx-fx*0.85, cy-fy*0.85], EAVE+2.3), ([cx+fx*0.9, cy+fy*0.9], EAVE+2.3))
        B.roof_quad("roof", ([back_b[0]+px*0.18, back_b[1]+py*0.18], EAVE+1.5), ([bb[0]+px*0.18, bb[1]+py*0.18], EAVE+1.5),
                    ([cx+fx*0.9, cy+fy*0.9], EAVE+2.3), ([cx-fx*0.85, cy-fy*0.85], EAVE+2.3))
        for t in ((0.22, 0.5, 0.78) if w > 2 else (0.3, 0.7)):
            B.rect(a, bb, t, 0.5, EAVE+0.25, EAVE+1.35, mullions=0)
    dormer(1.8, Y0+1.15, (0, -1), w=2.6)     # south 3-window (photo)
    dormer(-4.5, Y0+1.3, (0, -1), w=1.6)
    dormer(X1-1.15, 3.5, (1, 0), w=1.8)      # east
    dormer(X0+1.15, 2.0, (-1, 0), w=1.8)     # west
    dormer(-1.0, Y1-1.15, (0, 1), w=2.0)     # north
    # octagonal tower, 3 stories, floral spandrel panels, diamond 3rd windows
    oct_pts = [[TX+TR*math.cos(math.pi/8+i*math.pi/4), TY+TR*math.sin(math.pi/8+i*math.pi/4)] for i in range(8)]
    for i in range(8):
        a, bb = oct_pts[i], oct_pts[(i+1) % 8]
        B.wall(a, bb, 9.4, "wall", 0.7, 0)
        B.strip(a, bb, 6.55, 7.05, "trim", 0.06)   # floral panel band 2nd/3rd
        B.strip(a, bb, 3.55, 3.85, "trim", 0.06)
        B.rect(a, bb, 0.5, 0.95, 4.15, 6.35, mullions=0)          # 2nd story
        B.rect(a, bb, 0.5, 0.95, 7.35, 9.05, mullions=2)          # 3rd diamond-pane
        B.rect(a, bb, 0.5, 0.95, 1.15, 3.25, mullions=0)          # 1st (behind porch S/E)
    B.mansard_poly(oct_pts, 9.4, 13.4, inset=2.15, mat="roof", bell=False)  # steep oct roof
    g.cylinder("trim", [TX, 13.35, -TY], 0.09, 0.7, segments=8)  # finial
    # porch wrapping south + east of tower into SE protrusion: hip roof,
    # columns on stone piers, lattice railing (photo)
    px0, px1, py0 = -2.1, 7.65, -10.65
    B.box("trim", px0, px1, py0, Y0, 0, 0.55)                    # porch stone base S
    B.box("trim", 7.65-1.9, 7.65, Y0, -1.5, 0, 0.55)             # east porch base (flush)
    B.hip(px0, px1, py0, Y0+1.2, 3.55, 4.45, inset=2.6, mat="roof", over=0.35)
    B.roof_quad("roof", ([7.95, -1.5], 3.55), ([7.95, Y0], 3.55), ([6.1, Y0], 4.3), ([6.1, -1.5], 4.3))
    for x in (-1.7, 0.6, 2.9, 5.0, 7.25):
        B.box("trim", x-.34, x+.34, py0+.05, py0+.73, 0, 1.05)   # stone pier
        B.column(x, py0+0.39, 1.05, 3.5, r=0.13)
    for y in (-6.6, -4.4, -2.2):
        B.box("trim", 6.95, 7.63, y-.34, y+.34, 0, 1.05)
        B.column(7.29, y, 1.05, 3.5, r=0.13)
    for x0, x1 in [(-1.7, 0.6), (0.6, 2.9), (2.9, 5.0), (5.0, 7.25)]:
        B.box("trim", x0, x1, py0+0.28, py0+0.42, 0.62, 1.02)    # lattice railing band
    # south facade: oval window centre 2nd, 2nd-story bay, windows, entry
    south = ([X0, Y0], [X1, Y0])
    def st(x): return (x-X0)/(X1-X0)
    B.disc(south[0], south[1], st(-1.2), 0.85, 5.9, mat="accent", off=0.09, ring=True, seg=18)
    # south bay (2-story projecting, photo right of tower)
    B.box("wall", 0.4, 3.4, Y0-0.75, Y0, 0.7, 6.9)
    B.hip(0.4, 3.4, Y0-0.75, Y0+0.4, 6.9, 7.55, inset=1.1, mat="roof", over=0.25)
    bay_s = ([0.4, Y0-0.75], [3.4, Y0-0.75])
    for t in (0.28, 0.72):
        B.rect(bay_s[0], bay_s[1], t, 0.95, 4.1, 6.35, mullions=0)
        B.rect(bay_s[0], bay_s[1], t, 0.95, 1.1, 3.25, mullions=0)
    for x in (-6.8, -4.6, -2.4):
        B.rect(south[0], south[1], st(x), 1.0, 4.15, 6.4, mullions=0)
        B.rect(south[0], south[1], st(x), 1.0, 1.1, 3.3, mullions=0)
    B.door(south[0], south[1], st(4.35), w=1.25, h0=0.55, h1=2.95, double=True)
    # east + west full-height bays
    for side, (a, bb) in {"east": ([X1, Y0], [X1, Y1]), "west": ([X0, Y1], [X0, Y0])}.items():
        sgn = 1 if side == "east" else -1
        cx = X1 if side == "east" else X0
        B.box("wall", min(cx, cx+sgn*0.8), max(cx, cx+sgn*0.8), 1.2, 4.6, 0.7, 6.9)
        face = ([cx+sgn*0.8, 1.2], [cx+sgn*0.8, 4.6]) if sgn > 0 else ([cx+sgn*0.8, 4.6], [cx+sgn*0.8, 1.2])
        for t in (0.3, 0.7):
            B.rect(face[0], face[1], t, 0.95, 4.15, 6.4, mullions=0)
            B.rect(face[0], face[1], t, 0.95, 1.1, 3.3, mullions=0)
        for t in (0.18, 0.82):
            B.rect(a, bb, t, 1.0, 4.15, 6.4, mullions=0)
            B.rect(a, bb, t, 1.0, 1.1, 3.3, mullions=0)
    # east stair stained-glass w/ pediment + finial (text)
    east = ([X1, Y0], [X1, Y1])
    B.rect(east[0], east[1], 0.38, 1.1, 3.6, 6.2, mullions=2)
    B.poly(east[0], east[1], 0.38, 1.7, [(-.5, 6.35), (.5, 6.35), (0, 6.95)], "trim", 0.1)
    # north facade regular windows + rear door
    north = ([X1, Y1], [X0, Y1])
    for t in (0.18, 0.38, 0.58, 0.78):
        B.rect(north[0], north[1], t, 1.0, 4.15, 6.4, mullions=0)
        B.rect(north[0], north[1], t, 1.0, 1.1, 3.3, mullions=0)
    B.door(north[0], north[1], 0.5, w=1.1, h0=0.55, h1=2.9, transom=False)
    # two tall brick chimneys
    B.chimney(3.2, 2.5, 9.5, 12.6, w=0.85, mat="wall")
    B.chimney(-4.8, 4.5, 9.5, 12.3, w=0.85, mat="wall")
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "O'Donnell, I. D., House", GERS, B,
      [0.88,0.85,0.78,1],[0.32,0.28,0.25,1],[0.20,0.26,0.32,1], EAVE, 13.4,
      "Manual bespoke from S7 + Photo p.1 viewed (SE corner looking NW). 2.5-story lap-sided frame mansion, sandstone foundation, 3-story octagonal SE tower w/ diamond-pane 3rd story + floral spandrels + steep oct roof, wrap porch on stone piers w/ lattice railing, steep hip roof + dormers, south oval window + 2nd-story bay, E/W full-height bays, east stained-glass pediment, consoles, 2 brick chimneys. Eave 7.6m total 13.4m photo proportion. No generator, no photo textures.",
      texture="clapboard")
