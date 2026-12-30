#!/usr/bin/env python3
"""MANUAL bespoke: John Sharp House (91000761), 306 College St, Stevensville, 1883-84.
Read S7 + Photo p.1 (caption p.2: south and west elevations).
Evidence: 1.5-story plank-wall house, simple vernacular side-gable form,
central brick chimney, symmetry emphasized by central entrance flanked by
large double-hung windows on primary (south) elevation, set perpendicular
to College St facing south; front sided clapboard, rear additions exposed
plank; gable roof wood shingles modest overhang; modified hip roof on
simple chamfered posts with decorative braces over full-width south porch
(added 1905-06), wooden deck on stone/concrete piers; small early
shed-roofed addition projecting east, vertical board-and-batten; windows
wood double-hung 2-over-2 thin sash, one 4-over-4 in east gable end; plain
slip sills, spoon-carved lintels first floor; 2-panel doors with lights;
stone foundation/piers; traces terra cotta red + dark olive paint, long
unpainted/weathered, Virginia creeper west+south (not modeled as geometry).
Detached bow-roof shed behind house contributes -- separate, not modeled.
Photo p.1: steep side gable, west gable end, full-width vine-covered porch
slender posts, central chimney, east addition glimpsed right background.
Footprint: OSM polygon 21.9x9.6 m; west block (~10.6x9.6) fits house+porch,
east arm to x=+11.9 is far longer than the small east shed addition in text
-- likely merged rear/detached structures. House+small east addition
sculpted in west/central footprint; east arm left empty, flagged.
Heights by photo: eave 3.85 m, ridge 7.2 m (Overture ML 5.65 m between;
manifest total 9.38 m rejected as too tall). Plan x=east, y=north.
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
 {'gersId':'f55f3b8d-175d-4031-8d31-338f053cf900','version':2,
  'outline':[[-114.0905334,46.5092469],[-114.0905507,46.5091764],[-114.090411,46.50916],[-114.0904053,46.5091829],[-114.0902762,46.5091678],[-114.0902644,46.5092155],[-114.0905334,46.5092469]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000761", "f55f3b8d-175d-4031-8d31-338f053cf900"
EAVE, RIDGE = 3.85, 7.2
def build():
    pts, b = footprint(GERS)
    B = Builder([[-10, -5], [3, -5], [3, 5], [-10, 5]]); g = B.g
    # main house x -9.5..-1.0, y -1.6..4.6 (south wall behind porch)
    south = ([-9.5, -1.6], [-1.0, -1.6]); east = ([-1.0, -1.6], [-1.0, 4.6])
    north = ([-1.0, 4.6], [-9.5, 4.6]);   west = ([-9.5, 4.6], [-9.5, -1.6])
    for seg in (south, east, north, west):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.07)   # stone foundation
    B.gable(-9.5, -1.0, -1.6, 4.6, EAVE, RIDGE, axis="x", over=0.36, gable_mat="wall")
    # full-width south porch: deck, chamfered posts, modified hip roof
    B.box("trim", -9.6, -0.9, -4.35, -1.55, 0, 0.45)
    for x in (-9.35, -7.65, -5.95, -4.55, -2.85, -1.15):
        B.column(x, -4.12, 0.45, 3.02, r=0.075, mat="trim", square=True)
        # decorative brace hint
        B.box("trim", x - 0.05, x + 0.05, -4.12, -3.72, 2.62, 3.0)
    B.hip(-9.65, -0.85, -4.5, -1.45, 2.92, 3.62, 1.15, over=0.1)
    B.steps(south[0], south[1], 0.5, w=1.8, top=0.45, n=3)
    # central entrance + flanking large 2-over-2 windows, spoon lintels
    def ts(x): return (x + 9.5) / 8.5
    B.door(south[0], south[1], ts(-5.25), w=1.05, h0=0.45, h1=2.62, transom=False)
    for x in (-7.85, -2.65):
        B.rect(south[0], south[1], ts(x), 1.25, 0.95, 2.85, mullions=1)
        B.rect(south[0], south[1], ts(x), 1.5, 2.92, 3.12, mat="trim",
               trim=False, mullions=0)
    # west gable end: ground + upper window
    def tw(y): return (4.6 - y) / 6.2
    B.rect(west[0], west[1], tw(1.5), 1.05, 0.95, 2.75, mullions=1)
    B.rect(west[0], west[1], tw(1.5), 0.8, 4.75, 5.95, mullions=1)
    B.rect(west[0], west[1], tw(3.6), 0.9, 1.0, 2.6, mullions=1)
    # east gable 4-over-4 upper (above addition roof)
    def te(y): return (y + 1.6) / 6.2
    B.rect(east[0], east[1], te(1.5), 0.85, 4.75, 6.05, mullions=1)
    # north rear windows + door
    def tn(x): return (-1.0 - x) / 8.5
    for x in (-7.6, -3.2):
        B.rect(north[0], north[1], tn(x), 1.05, 0.95, 2.75, mullions=1)
    B.door(north[0], north[1], tn(-5.4), w=0.98, h0=0.45, h1=2.55, transom=False)
    # small east shed-roof addition, board-and-batten (wall mat), x -1..2.6
    a_s = ([-1.0, -0.8], [2.0, -0.8]); a_e = ([2.0, -0.8], [2.0, 3.2])
    a_n = ([2.0, 3.2], [-1.0, 3.2])
    for seg in (a_s, a_e, a_n):
        B.wall(seg[0], seg[1], 2.45, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.4, "trim", 0.06)
    # shed roof sloping down east
    B.roof_quad("roof", ([-1.15, -1.0], 3.05), ([2.25, -1.0], 2.58),
                ([2.25, 3.4], 2.58), ([-1.15, 3.4], 3.05))
    B.rect(a_s[0], a_s[1], 0.55, 1.0, 0.95, 2.35, mullions=1)
    B.rect(a_e[0], a_e[1], 0.5, 0.95, 0.95, 2.35, mullions=1)
    B.door(a_n[0], a_n[1], 0.35, w=0.95, h0=0.4, h1=2.4, transom=False)
    # central brick chimney
    B.chimney(-5.25, 1.5, 6.2, 8.65, w=0.82, mat="roof")
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Sharp, John, House", GERS, B,
        [0.53, 0.41, 0.34, 1], [0.34, 0.30, 0.27, 1], [0.18, 0.22, 0.26, 1],
        EAVE, RIDGE,
        "Manual bespoke from S7+Photo p.1 viewed. 1.5-story side-gable plank/clapboard cottage, weathered terra-cotta traces, central brick chimney, symmetrical south front central door flanked by large 2-over-2 windows with spoon lintels, full-width modified-hip porch on chamfered posts, small east board-and-batten shed addition, 4-over-4 east gable window. Detached shed not modeled. Eave 3.85/ridge 7.2 by photo. Footprint east arm longer than text addition, left empty flagged. No generator, no photo textures.",
        texture="clapboard")
