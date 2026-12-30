# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'de187af9-f220-4027-8aef-2d40211ebac3','version':3,
  'outline':[[-122.7277811,45.5153148],[-122.7278569,45.5153234],[-122.7278626,45.5153108],[-122.7281082,45.5153474],[-122.72815,45.5152058],[-122.7282761,45.5152218],[-122.7282894,45.515154],[-122.728075,45.5151254],[-122.7280845,45.5150856],[-122.7278351,45.5150557],[-122.7278219,45.5151008],[-122.7277412,45.5150915],[-122.7277223,45.5151713],[-122.7277555,45.5151753],[-122.7277223,45.5152896],[-122.7277858,45.5152962],[-122.7277811,45.5153148]]},
]
footprints.use(FOOTPRINTS, name='Watzek, Aubrey R., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF = "74001715"; AZ = 225  # indep: into courtyard/pool (was 140)
# Evidence: Aubrey Watzek House, John Yeon 1937; gable roofs, single-story
# wings, wood construction, Northwest Style; reticent blank street walls +
# single door, enclosed courtyard w/ reflecting pool, covered passage, living
# room window wall, dining window wall. Photos: low white/wood wings around
# court+pool, tall slender posts + full-height glazing on living wing, shallow
# gables, brick chimney. Footprint outer ring + courtyard hole: composed as
# wings around the hole within the footprint envelope (not a solid extrusion).
b = B(REF, wall=(0.86,0.83,0.76), roof=(0.52,0.48,0.43), trim=(0.92,0.90,0.85), accent=(0.45,0.38,0.30))
b.colors["wood"] = (0.62,0.52,0.40); b.colors["brick"] = (0.58,0.36,0.28)
b.colors["glass"] = (0.32,0.50,0.55)
# wings around courtyard (hole approx x-11..8, y-7..7 in footprint frame)
wings = [  # cx, cy, sx, sy, yaw, roof axis
    (-2, 11.5, 34, 7.5, -0.10, "x"),    # north wing
    (-19, -1, 9, 20, 0.18, "y"),        # west/street wing, blank walls
    (0, -12.5, 30, 8.5, -0.12, "x"),    # south living/dining wing
    (12.5, 0, 7, 20, 0.05, "y"),        # east wing
]
for cx,cy,sx,sy,yaw,axis in wings:
    setpts(b, rect(cx,cy,sx,sy,yaw)); b.walls(3.15, mat="wall")
    gable_prism(b, cx,cy,sx,sy, 3.15, 4.55, axis=axis, over=0.3, gable_mat="wall", yaw=yaw)  # indep: roof slabs overhung court
# living-room window wall + slender posts, south wing court face (photo)
for i in range(7):
    x = -11+i*3.1
    b.box("trim", x, -8.15, 0, 3.9, 0.22, 0.22)
    if i < 6: b.box("glass", x+1.55, -8.2, 0.25, 3.55, 2.75, 0.1)
# dining window wall east, blank street wall west w/ single door (text)
for i in range(4): b.box("glass", 8.85, -6+i*3.4, 0.4, 2.9, 0.1, 2.7)
b.box("door", -23.2, 0.5, 0, 2.35, 0.16, 1.05, yaw=0.18)
for i in range(5): b.box("glass", -6+i*4.2, 7.65, 0.7, 2.7, 2.6, 0.1)  # north wing court glazing
# reflecting pool in courtyard + covered passage (text/photo)
# INDEP REVIEW: reflecting pool (signature court feature) invisible in
# render2; raised rim+water, enlarged, court paving slab beneath
b.box("stone", -2, -1, 0, 0.14, 19, 9.5, yaw=-0.08)
b.box("trim", -2, -1, 0.1, 0.34, 16.4, 6.2, yaw=-0.08)
b.box("glass", -2, -1, 0.3, 0.44, 15.6, 5.5, yaw=-0.08)
b.box("roof", -13.5, -4.5, 2.55, 2.78, 7.5, 2.0, yaw=0.5)
for dx,dy in ((-16,-6),(-11,-3)): b.box("trim", dx, dy, 0, 2.55, 0.2, 0.2)
b.box("brick", 9.5, 9.5, 3.4, 6.1, 1.0, 1.0)    # chimney (photo)
b.box("brick", -14, 10, 3.2, 5.4, 0.85, 0.85)
finish(b, 3.15, 6.1,
 ["Text: Yeon 1937, gable roofs, single-story wood wings, Northwest Style; blank street walls/single door; enclosed courtyard w/ reflecting pool + covered passage; living/dining window walls",
  "Photos viewed: low pale wings around court/pool, slender posts + full-height glazing, shallow gables, brick chimney, wood-panel interior"],
 ["Footprint includes garden/court walls; wings composed around courtyard hole in envelope, exact wing partitions inferred from hole+photos",
  "Render1: courtyard/pool invisible, read as one bar - view azimuth changed into court, roof lightened, pool/glazing saturated"], az=AZ,
 height_note="Overture heightM 3.72 ~ eave; ridge 4.55, chimney 6.1 from photos")
