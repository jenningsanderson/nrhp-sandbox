#!/usr/bin/env python3
"""MANUAL bespoke: Lewis, Samuel, House (99000342), 1881/1889-90 Queen Anne-
Eastlake, 308 S Bozeman Ave (east side of N-S street, front west).
S7+Photos pp.1,3,7,9,11 viewed (captions looking NE/E/N/SE/NW; p.5 is the
non-contributing garage/studio, NOT modeled): detached 2-story, irregular
massing from central block w/ symmetrical wings (gable-front-and-wings),
brick 1st+2nd floors, unpainted red-orange brick, decorative masonry headers,
north+south gable ends + dormers/pediments imbricated wood shingle, fairly
steep gable central core w/ lower cross gables, rubble foundation, Eastlake
entrance porch steep gable on robust turned posts + latticework, sunburst
pediment over arched entry, stained-glass transoms, canted-corner windows w/
flat overhangs on carved brackets, shed dormer (ca.1920, 3 small windows)
above front entrance, paneled bargeboards + spindle frieze on front gable,
central + interior-end corbeled-cap dark red chimneys, rear pre-1904 brick
addition + small hipped addition, east dormer w/ diamond window.
Footprint stepped polygon read as main block x-9.1..3.3/y-3.9..6.3 + south
cross-gable wing x-2.3..4.8/y-7.8..-3.9 + east rear addition x3.3..10.2/
y-3.2..3.8 (interpretation flagged; canted corners simplified to bay).
Eave 6.0/ridge 9.7/chimney 10.6 by photo proportion; Overture 5.14/7.72
rejected for 2-story steep-gable house (flagged).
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
 {'gersId':'9afc27d0-1c35-4d6e-a9d8-52d86455531e','version':2,
  'outline':[[-111.0341153,45.6758568],[-111.0340231,45.6758569],[-111.0340233,45.6758983],[-111.0339537,45.6758984],[-111.0339539,45.6759621],[-111.0340425,45.675962],[-111.0340426,45.6759845],[-111.0342026,45.6759843],[-111.0342023,45.675892],[-111.0341154,45.6758921],[-111.0341153,45.6758568]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "99000342", "9afc27d0-1c35-4d6e-a9d8-52d86455531e"
EAVE, RIDGE = 6.0, 9.7
def rect_walls(B, x0, x1, y0, y1, h):
    for a, bb in [([x0,y0],[x1,y0]), ([x1,y0],[x1,y1]), ([x1,y1],[x0,y1]), ([x0,y1],[x0,y0])]:
        B.wall(a, bb, h, "wall", 0, 0)
        B.strip(a, bb, 0, 0.55, "trim", 0.07)                  # rubble foundation
def win(B, seg, t, w=0.95, h0=1.15, h1=3.15, transom=True):
    B.rect(seg[0], seg[1], t, w, h0, h1, mullions=1)
    if transom:  # stained-glass transom band (trim-toned panel, no texture)
        B.rect(seg[0], seg[1], t, w, h1+0.07, h1+0.42, mat="trim", trim=False, mullions=2)
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    rect_walls(B, -9.1, 3.3, -3.9, 6.3, EAVE)                  # main block
    rect_walls(B, -2.3, 4.8, -7.8, -3.9, 5.5)                  # south wing
    rect_walls(B, 3.3, 10.2, -3.2, 3.8, 4.9)                   # east rear addition
    # main steep gable ridge E-W, front (west) shingle gable; cross gables N/S
    B.gable(-9.1, 3.3, -1.2, 3.8, EAVE, RIDGE, axis="x", over=0.42, gable_mat="trim")
    B.hip(-9.1, 3.3, 3.8, 6.3, 5.65, 7.5, 2.2, over=0.35)
    B.hip(-9.1, 3.3, -3.9, -1.2, 5.65, 7.5, 2.2, over=0.35)
    B.gable(-6.4, -0.4, 0.8, 6.3, 5.7, 8.55, axis="y", over=0.38, gable_mat="trim")
    B.gable(-1.6, 4.4, -7.8, -1.2, 5.5, 8.35, axis="y", over=0.38, gable_mat="trim")
    B.hip(3.3, 10.2, -3.2, 3.8, 4.9, 6.9, 2.6, over=0.35)      # rear addition roof
    B.box("wall", 8.3, 10.2, -3.2, -0.4, 0, 3.5)               # small hipped annex SE
    B.hip(8.3, 10.2, -3.2, -0.4, 3.5, 4.7, 0.85, over=0.25)
    # bargeboard + spindle frieze suggestion on front gable
    west = [[-9.1,6.3],[-9.1,-3.9]]
    B.rect(west[0], west[1], 0.5, 7.6, 5.72, 5.98, mat="trim", trim=False, mullions=0)
    for i in range(15):
        B.rect(west[0], west[1], 0.16+i*0.048, 0.09, 5.42, 5.72, mat="trim", trim=False, mullions=0)
    # shed dormer above front entrance on south slope, 3 small windows
    B.box("trim", -8.4, -5.2, -3.95, -2.2, 5.55, 6.85)
    g.quad("roof", P([-8.65,-4.15],6.95), P([-4.95,-4.15],6.95),
           P([-4.95,-2.0],7.35), P([-8.65,-2.0],7.35), u=3, v=1)
    for x in (-7.7, -6.8, -5.9):
        B.rect([-8.4,-3.98],[-5.2,-3.98], (x+8.4)/3.2, 0.62, 5.85, 6.65, mullions=0)
    # east dormer w/ diamond window (rear, where wings meet)
    B.box("trim", 2.6, 4.6, 3.75, 5.3, 5.3, 6.7)
    B.gable(2.6, 4.6, 3.75, 5.3, 6.7, 7.55, axis="y", over=0.25, gable_mat="trim")
    B.poly([2.6,5.34],[4.6,5.34], 0.5, 0.62, [(0,5.75),(.5,6.08),(0,6.42),(-.5,6.08)], "accent", 0.09)
    # --- west front: central canted bay, windows, porches N + S ---
    B.box("wall", -9.75, -9.1, 0.1, 2.7, 0, 3.45)              # projecting central bay
    B.box("roof", -9.95, -8.95, -0.05, 2.85, 3.45, 3.68)       # flat overhang
    for y in (0.75, 1.4, 2.05):
        win(B, [[-9.75,2.7],[-9.75,0.1]], (2.7-y)/2.6, w=0.72, h0=0.95, h1=2.95)
    win(B, west, (6.3-4.6)/10.2, h0=3.9, h1=5.55)              # upper north
    win(B, west, (6.3-1.4)/10.2, h0=3.9, h1=5.55)              # upper center (in gable field)
    win(B, west, (6.3-(-1.6))/10.2, h0=3.9, h1=5.55)
    B.rect(west[0], west[1], (6.3-5.6)/10.2, 0.8, 1.5, 2.15, mullions=1)  # small square N
    B.rect(west[0], west[1], (6.3-3.5)/10.2, 0.8, 1.5, 2.15, mullions=1)
    win(B, west, (6.3-(-3.1))/10.2, h0=1.0, h1=3.2)            # tall south front window p.1
    # south Eastlake entrance porch: steep gable, turned posts, lattice, sunburst
    B.gable(-11.15, -9.05, -2.9, -0.1, 3.55, 4.95, axis="x", over=0.3, gable_mat="trim")
    g.triangle("trim", P([-11.5,-2.85],3.55), P([-11.5,-0.15],3.55), P([-11.5,-1.5],4.92))
    B.disc([-11.52,-0.1],[-11.52,-2.9], 0.5, 0.8, 4.12, mat="accent", off=0.06, ring=False)
    for y in (-2.75, -1.5, -0.25):
        B.column(-11.05, y, 0.25, 3.55, r=0.11, mat="trim")
    for y in (-2.75, -0.25):                                   # lattice side panels
        seg = [[-11.05,y],[-9.1,y]]
        B.wall(seg[0], seg[1], 1.55, "trim", 0.35, 0)
        for i in range(5):
            B.rect(seg[0], seg[1], 0.12+i*0.19, 0.1, 0.5, 1.45, mat="accent", trim=False, mullions=0)
    B.arch(west[0], west[1], (6.3-(-1.5))/10.2, 1.35, 0.3, 3.25)
    B.door(west[0], west[1], (6.3-(-1.5))/10.2, w=1.1, h0=0.3, h1=2.75, transom=True)
    B.steps(west[0], west[1], (6.3-(-1.5))/10.2, w=1.9, top=0.32, n=2)
    # north cutaway porch w/ lattice frieze (photo p.1 left)
    B.box("roof", -10.85, -9.05, 3.3, 6.15, 3.3, 3.55)
    for y in (3.5, 4.75, 5.95):
        B.column(-10.7, y, 0.25, 3.3, r=0.1, mat="trim")
    seg = [[-10.7,6.15],[-10.7,3.3]]
    B.rect(seg[0], seg[1], 0.5, 2.7, 2.75, 3.28, mat="trim", trim=False, mullions=6)
    B.door(west[0], west[1], (6.3-4.75)/10.2, w=1.05, h0=0.3, h1=2.7, transom=True)
    # --- north side ---
    north = [[3.3,6.3],[-9.1,6.3]]
    for x in (-7.6, -4.9, -1.8, 1.2):
        win(B, north, (3.3-x)/12.4, h0=1.05, h1=3.2)
    for x in (-6.2, -0.6, 2.0):
        win(B, north, (3.3-x)/12.4, h0=3.95, h1=5.5)
    B.rect(north[0], north[1], (3.3-(-3.4))/12.4, 0.75, 2.6, 3.35, mullions=2)  # small divided
    B.rect([-6.4,6.68],[-0.4,6.68], 0.22, 0.8, 6.15, 7.35, mullions=0)       # gable window
    # --- south side + south wing ---
    south = [[-9.1,-3.9],[-2.3,-3.9]]
    for x in (-7.8, -5.0):
        win(B, south, (x+9.1)/6.8, h0=1.05, h1=3.2)
        win(B, south, (x+9.1)/6.8, h0=3.95, h1=5.5)
    swing_s = [[-2.3,-7.8],[4.8,-7.8]]
    for x in (-0.9, 1.4, 3.6):
        win(B, swing_s, (x+2.3)/7.1, h0=1.05, h1=3.15)
    B.rect([-1.6,-8.18],[4.4,-8.18], 0.5, 1.1, 5.9, 6.9, mullions=0)
    swing_w = [[-2.3,-3.9],[-2.3,-7.8]]
    win(B, swing_w, 0.5, h0=1.05, h1=3.15)
    # --- east rear addition: glass doors south, windows east/north, rear door ---
    add_s = [[3.3,-3.2],[8.3,-3.2]]
    for x in (4.6, 6.1, 7.6):
        B.rect(add_s[0], add_s[1], (x-3.3)/5.0, 1.25, 0.35, 2.85, mullions=1)
    add_e = [[10.2,3.8],[10.2,-3.2]]
    win(B, add_e, (3.8-2.2)/7.0, h0=1.1, h1=3.1)
    B.rect(add_e[0], add_e[1], (3.8-(-1.8))/7.0, 0.7, 1.7, 2.5, mullions=1)  # small annex window
    B.door(add_e[0], add_e[1], (3.8-0.4)/7.0, w=1.05, h0=0.3, h1=2.7, transom=True)
    add_n = [[10.2,3.8],[3.3,3.8]]
    for x in (5.2, 8.2):
        win(B, add_n, (10.2-x)/6.9, h0=1.1, h1=3.1)
    # corbeled-cap chimneys: central, north interior-end, rear pair (p.11)
    for x, y, h1 in [(0.2,1.2,10.6), (-3.4,5.6,9.9), (8.9,2.9,8.2), (9.6,1.4,8.5)]:
        B.chimney(x, y, h1-2.2, h1, w=0.78)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Lewis, Samuel, House", GERS, B,
      [0.58,0.33,0.21,1], [0.33,0.29,0.26,1], [0.17,0.21,0.26,1], EAVE, 10.6,
      "Manual bespoke from S7+Photos pp.1,3,7,9,11 viewed (garage p.5 excluded). West front, red-orange brick Queen Anne-Eastlake, steep main gable ridge 9.7m eave 6.0m, shingle cross gables, Eastlake entrance porch w/ turned posts/lattice/sunburst, north lattice porch, canted bay, stained transoms, shed+east dormers, rear addition, corbeled chimneys to 10.6m. Overture 5.14/7.72m rejected by photo proportion (flagged). No generator, no photo textures.",
      texture="brick")
