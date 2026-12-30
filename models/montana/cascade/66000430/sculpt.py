#!/usr/bin/env python3
"""MANUAL bespoke: Charles M. Russell House and Studio (66000430), Great Falls.
Read S7 + Photos pp.1,3,5,7,9,11,13 (captions 2,4,6,8,10,12,14).
This model is the HOUSE (1900, moved 1973); the log-cabin STUDIO (1903,
30x24 ft, horizontal logs, wide south porch, large stone east chimney,
c.1926-30 log gallery addition west) is a separate contributing building
west of the house and is NOT in this footprint -- flagged, not modeled.
Evidence (house): frame 1.5-story, clapboarded painted white, no exterior
ornament, L-shaped, entrance southeast sheltered by roofed wooden porch
(plain columns, railing, steps) halfway across front (south, onto 4th Ave N)
wrapping east side; west side of front projects several feet 1.5 stories
with small gable; one-story bay middle of west side; main N-S gable roof
intersected by cross gable (small gable one window west, larger gable east);
windows mostly 1-over-1 double-hung, large square single-pane west living
room, rectangular horizontal stained-glass near front entrance.
Photo p.11 (front+west from SW): south gable end, porch wrapping east,
west bay with hip cap under small cross gable, large square west window,
two brick chimneys. Photo p.13 (rear+west from NW): north gable, west
facade door/windows, lower rear portion. Photo p.1 before relocation.
Footprint: plain OSM rectangle 11.7x17.3 m (198 m2) = house bounding box
incl. porch east + bay west; L-shape/porch/bay sculpted inside it, corners
of rectangle left empty. Eave 4.7 m, ridge 8.0 m (Overture ML height 5.35 m
is between eave and ridge; manifest total 7.87 m retained approx).
Plan x=east, y=north; front south y=-7.6.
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
 {'gersId':'090d6dba-4f32-4d0f-8f12-27b2703ef56b','version':2,
  'outline':[[-111.2854942,47.5100585],[-111.2856472,47.51006],[-111.2856502,47.5099052],[-111.2854972,47.5099037],[-111.2854942,47.5100585]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "66000430", "090d6dba-4f32-4d0f-8f12-27b2703ef56b"
EAVE, RIDGE = 4.7, 8.0
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # main block x -3.9..2.9, y -7.6..4.8
    south = ([-3.9, -7.6], [2.9, -7.6]); east = ([2.9, -7.6], [2.9, 4.8])
    north = ([2.9, 4.8], [-3.9, 4.8]);   west = ([-3.9, 4.8], [-3.9, -7.6])
    for seg in (south, east, north, west):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.42, "trim", 0.06)
    B.gable(-3.9, 2.9, -7.6, 4.8, EAVE, RIDGE, axis="y", over=0.32, gable_mat="wall")
    # SW front projection x -4.7..-0.8, y -7.6..-3.6, own south gable
    proj_s = ([-4.7, -7.6], [-1.6, -7.6]); proj_w = ([-4.7, -3.6], [-4.7, -7.6])
    B.wall(proj_s[0], proj_s[1], EAVE, "wall", 0, 0.02)
    B.wall(proj_w[0], proj_w[1], EAVE, "wall", 0, 0)
    B.strip(proj_s[0], proj_s[1], 0, 0.42, "trim", 0.08)
    B.strip(proj_w[0], proj_w[1], 0, 0.42, "trim", 0.06)
    B.gable(-4.7, -1.6, -7.6, -3.6, EAVE, 6.95, axis="y", over=0.28, gable_mat="wall")
    # rear (north) lower wing x -3.9..1.2, y 4.8..8.45
    rw_e = ([1.2, 4.8], [1.2, 8.45]); rw_n = ([1.2, 8.45], [-3.9, 8.45])
    rw_w = ([-3.9, 8.45], [-3.9, 4.8])
    for seg in (rw_e, rw_n, rw_w):
        B.wall(seg[0], seg[1], 3.35, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.42, "trim", 0.06)
    B.gable(-3.9, 1.2, 4.8, 8.45, 3.35, 5.55, axis="y", over=0.3, gable_mat="wall")
    # one-story angled bay, middle of west side, y -1.3..1.9
    bay = [([-3.9, 1.9], [-5.15, 1.15]), ([-5.15, 1.15], [-5.15, -0.55]),
           ([-5.15, -0.55], [-3.9, -1.3])]
    for seg in bay:
        B.wall(seg[0], seg[1], 2.95, "wall", 0, 0)
        B.rect(seg[0], seg[1], 0.5, 0.95, 0.95, 2.6, mullions=1)
    B.hip(-5.35, -3.7, -1.5, 2.1, 2.95, 3.75, 0.55, over=0.12)
    # small cross gable over bay: implied by upper west window only
    # (protruding dormer geometry read as a fin in renders 1-3, removed)
    B.rect(west[0], west[1], (4.8 - 0.3) / 12.4, 0.62, 3.55, 4.45, mullions=0)
    # larger cross gable east: flush upper window on east wall (roof
    # intersection implied; a protruding dormer fin read wrong in render2)
    # porch: south strip + east wrap, shed roof, plain columns, railing
    B.box("trim", -0.6, 5.45, -8.55, -7.55, 0, 0.42)          # south deck
    B.box("trim", 2.9, 5.45, -8.55, -1.9, 0, 0.42)            # east deck
    B.box("roof", -0.75, 5.6, -8.7, -7.45, 3.02, 3.22)        # south porch roof
    B.box("roof", 2.85, 5.6, -8.7, -1.75, 3.02, 3.22)         # east porch roof
    for x, y in ((-0.45, -8.35), (1.6, -8.35), (3.6, -8.35), (5.25, -8.35),
                 (5.25, -6.2), (5.25, -4.0), (5.25, -2.05)):
        B.column(x, y, 0.42, 3.02, r=0.09, mat="trim", square=True)
    # railing top rails + baluster strips (south and east edges, gap at steps)
    B.box("trim", -0.6, 0.7, -8.5, -8.38, 0.95, 1.07)
    B.box("trim", 2.5, 5.45, -8.5, -8.38, 0.95, 1.07)
    B.box("trim", 5.33, 5.45, -8.55, -1.9, 0.95, 1.07)
    for x in [i * 0.45 - 0.4 for i in range(4)] + [2.7 + i * 0.45 for i in range(6)]:
        B.box("trim", x, x + 0.06, -8.47, -8.41, 0.42, 0.95)
    for y in [-8.2 + i * 0.45 for i in range(14)]:
        B.box("trim", 5.36, 5.42, y, y + 0.06, 0.42, 0.95)
    B.steps(south[0], south[1], (1.6 + 3.9) / 6.8, w=1.7, top=0.42, n=3)
    # entrance SE + stained glass + south windows
    B.door(south[0], south[1], (1.55 + 3.9) / 6.8, w=1.05, h0=0.42, h1=2.62, transom=False)
    B.rect(south[0], south[1], (0.15 + 3.9) / 6.8, 1.5, 2.05, 2.72, mullions=2)  # stained glass
    B.rect(south[0], south[1], (-1.15 + 3.9) / 6.8, 0.95, 0.95, 2.7, mullions=0)
    B.rect(proj_s[0], proj_s[1], 0.42, 0.95, 0.95, 2.75, mullions=0)             # SW ground
    B.rect(proj_s[0], proj_s[1], 0.5, 0.75, 5.0, 6.15, mullions=0)              # SW gable upper
    B.rect(south[0], south[1], (-0.5 + 3.9) / 6.8, 0.8, 5.05, 6.35, mullions=0)   # main gable upper
    # west facade: large square living-room window S of bay, others N
    def tw(y): return (4.8 - y) / 12.4
    B.rect(west[0], west[1], tw(-3.05), 1.55, 1.05, 2.65, mullions=0)
    B.rect(west[0], west[1], tw(3.55), 0.9, 1.0, 2.6, mullions=0)
    B.rect(proj_w[0], proj_w[1], 0.5, 0.9, 1.0, 2.6, mullions=0)
    B.rect(rw_w[0], rw_w[1], 0.45, 0.9, 1.0, 2.45, mullions=0)
    B.door(rw_w[0], rw_w[1], 0.82, w=0.95, h0=0.42, h1=2.45, transom=False)
    # east facade windows (behind porch + north of it)
    def te(y): return (y + 7.6) / 12.4
    for y in (-5.6, -3.4, 3.6):
        B.rect(east[0], east[1], te(y), 0.92, 1.0, 2.65, mullions=0)
    B.rect(rw_e[0], rw_e[1], 0.55, 0.9, 1.0, 2.45, mullions=0)
    # north rear windows
    B.rect(rw_n[0], rw_n[1], 0.35, 0.9, 1.0, 2.45, mullions=0)
    B.rect(rw_n[0], rw_n[1], 0.72, 0.9, 3.7, 4.85, mullions=0)
    B.rect(north[0], north[1], 0.82, 0.85, 5.2, 6.7, mullions=0)
    # two brick chimneys (roof-mat = dark brick tone; only 4 materials)
    B.chimney(-0.5, -4.6, 6.8, 9.05, w=0.78, mat="roof")
    B.chimney(-1.1, 3.9, 6.6, 8.75, w=0.72, mat="roof")
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Russell, Charles M., House and Studio", GERS, B,
        [0.96, 0.95, 0.91, 1], [0.30, 0.28, 0.27, 1], [0.18, 0.22, 0.26, 1],
        EAVE, RIDGE,
        "Manual bespoke HOUSE only from S7+Photos pp.1,3,5,7,9,11,13 viewed; log studio is separate contributing building west, not in footprint, flagged not modeled. White clapboard 1.5-story L-shaped, N-S main gable + cross gables, SW projection, west bay, SE entrance porch wrapping east, stained-glass window, large square west window. Eave 4.7/ridge 8.0. Footprint is bounding rectangle; L/porch/bay inside it. No generator, no photo textures.",
        texture="clapboard")
