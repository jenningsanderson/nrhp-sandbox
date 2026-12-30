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
 {'gersId':'e24a691d-89cd-49f2-bf41-f77d40db07eb','version':1,
  'outline':[[-123.4074322,42.0985156],[-123.4075871,42.0986606],[-123.4077591,42.0985933],[-123.4077169,42.0985515],[-123.4078107,42.0984343],[-123.4078686,42.0984401],[-123.4078858,42.0983241],[-123.4076168,42.0983067],[-123.4076168,42.0983902],[-123.407548,42.0984645],[-123.4074322,42.0985156]]},
]
footprints.use(FOOTPRINTS, name='Oregon Caves Chateau')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF = "87001346"; AZ = 8  # indep: gable fronts + balconies (was 60)
# Evidence: Oregon Caves Chateau, six-story hillside wood-frame (perceived
# two-story from drive), shiplap sheathed in shaggy cedar bark, steeply pitched
# main gables pierced by shed dormers broken by gabled dormers, log posts/
# beams, stone retaining walls. Photos: very steep dark shingle gables sweeping
# low, bark-brown walls, north wing gable w/ stacked balconies + steel fire
# escape, rows of windows under eaves, dormers.
# INDEP REVIEW: render read as flat office block; photo is steep
# A-like gables sweeping low over dark cedar-bark walls
b = B(REF, wall=(0.29,0.22,0.16), roof=(0.42,0.38,0.33), trim=(0.45,0.36,0.26), accent=(0.20,0.16,0.12))
b.colors["stone"] = (0.50,0.48,0.44); b.colors["wood"] = (0.40,0.31,0.22)
fp = list(b.pts); cx, cy = b.cx, b.cy
b.walls(2.2, mat="stone")                       # hillside stone base/retaining
b.walls(8.6, 2.15, mat="wall")                  # cedar-bark walls, footprint-rooted
band(b, 8.35, 8.7, "trim", 0.15)
# steep main gable over footprint (principal axis), cross-gable dormer masses
b.gable_roof(8.6, 14.6, hip=False)
for (x,y,yaw) in [(-8,4,0.6),(3,6,0.6),(-5,-8,-0.4)]:  # cross-gable masses breaking main roof (photo)
    # eave dropped to 6.2 + ridge raised: tall triangular gable fronts
    gable_prism(b, cx+x, cy+y, 10.0, 11.0, 6.2, 15.4, axis="y", over=0.55, gable_mat="wood", yaw=yaw)
for (x,y,yaw) in [(-9,6,0.6),(-2,9,0.6),(6,7,0.6),(-11,-6,-0.4),(-3,-10,-0.4),(4,-7,-0.4)]:
    dormer(b, cx+x, cy+y, 10.1, w=2.3, d=2.8, h=2.4, yaw=yaw, mat="trim")
for (x,y) in [(-6,8),(2,9),(-7,-9),(1,-10)]:    # shed dormers between gabled
    b.box("wood", cx+x, cy+y, 9.8, 11.3, 3.2, 1.8, yaw=0.5)
    b.box("glass", cx+x, cy+y+0.95, 10.15, 11.0, 2.5, 0.1, yaw=0.5)
# window rows on substantial facades, three visible levels
for idx,(a,c) in enumerate(b.edges()):
    L = math.hypot(c[0]-a[0], c[1]-a[1])
    if L < 9: continue
    n = max(3, int(L//3.6))
    panels(b, idx, n, 2.8, 4.6, w=1.15)
    panels(b, idx, n, 5.4, 7.1, w=1.05)
    panels(b, idx, n, 0.5, 1.9, w=0.95)
# north-wing stacked balconies + fire-escape suggestion at NE gable (photo)
for z in (3.0, 5.8, 8.6):
    b.box("wood", 12.6, 6.6, z, z+0.22, 6.0, 2.0, yaw=0.72)  # indep render3: was floating off footprint
    b.box("accent", 13.35, 7.25, z+0.22, z+1.25, 6.0, 0.1, yaw=0.72)
for i in range(6):                              # fire-escape stair flights
    b.box("accent", 14.6, 4.4+i*0.55, 3.2+i*0.85, 3.38+i*0.85, 1.0, 0.55, yaw=0.72)
# log-post porch at drive level
for i in range(5):
    b.box("wood", -13+i*3.4, -13.5+i*0.7, 0, 3.1, 0.42, 0.42)
b.box("roof", -6.2, -12.1, 3.1, 3.42, 15.5, 2.2, yaw=0.2)
finish(b, 8.6, 15.4,
 ["Text: six-story hillside wood frame, cedar-bark shiplap, steep main gables w/ shed dormers broken by gabled dormers, log posts/beams, stone retaining walls; perceived two-story from drive",
  "Photos viewed: steep dark gables sweeping low over bark walls, north gable stacked balconies + steel fire escape, dormer rows"],
 ["Hillside level changes flattened to stone base; fire escape suggested, not detailed",
  "Render1: single roof slab, dormers buried - cross-gable masses added, dormers raised/enlarged"], az=AZ,
 height_note="No Overture height; eave/ridge from six-story hillside text + photo proportions")
