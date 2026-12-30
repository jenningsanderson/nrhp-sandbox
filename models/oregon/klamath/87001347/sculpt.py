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
 {'gersId':'49ec490e-630a-4ff4-81f8-d879b52b1dc2','version':1,
  'outline':[[-122.1375331,42.9002951],[-122.1375306,42.9002542],[-122.1375569,42.9002533],[-122.137553,42.9001881],[-122.1375241,42.900189],[-122.1375194,42.9001101],[-122.137435,42.9001128],[-122.1374398,42.9001923],[-122.1374051,42.9001934],[-122.1374089,42.9002573],[-122.1374497,42.900256],[-122.1374523,42.9002978],[-122.1375331,42.9002951]]},
]
footprints.use(FOOTPRINTS, name="Crater Lake Superintendent's Residence")
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF = "87001347"; AZ = 145
# Evidence: Crater Lake Superintendent's Residence, 1.5-story, battered rubble
# stone/concrete first story (enormous boulders), steeply pitched gable roofs,
# vertical board-and-batten gable ends, gabled dormers, shed dormer, stone
# chimney, flagstone terrace, multi-pane windows w/ stone sills+timber frames.
# Photos: dark shingle steep roofs nearly to stone base, 3 dormers one slope,
# big gable window + tall stone chimney at end. Footprint is cross-plan:
# centre E-W block + N and S wings; composed as three volumes in envelope.
# INDEP REVIEW: render roof was a near-black slab vs photo weathered
# light shingles; stone base too pale/smooth vs boulder walls
b = B(REF, wall=(0.42,0.40,0.37), roof=(0.56,0.51,0.44), trim=(0.35,0.28,0.20), accent=(0.22,0.18,0.14))
b.colors["stone"] = (0.44,0.42,0.38); b.colors["wood"] = (0.28,0.21,0.15)
# centre block
setpts(b, rect(0.5, 0, 12.0, 7.4)); b.walls(2.9, mat="stone"); band(b, 0, 0.5, "stone", 0.12)
gable_prism(b, 0.5, 0, 12.0, 7.4, 2.9, 6.9, axis="x", over=0.4, gable_mat="wood")
# south wing (front gable + chimney in photo)
setpts(b, rect(0.9, -8.0, 6.8, 8.8)); b.walls(2.9, mat="stone")
gable_prism(b, 0.9, -8.0, 6.8, 8.8, 2.9, 6.5, axis="y", over=0.4, gable_mat="wood")
# north wing, lower
setpts(b, rect(-0.4, 5.9, 6.4, 4.9)); b.walls(2.7, mat="stone")
gable_prism(b, -0.4, 5.9, 6.4, 4.9, 2.7, 5.4, axis="y", over=0.35, gable_mat="wood")
# dormers: three gabled on centre south slope (photo), shed dormer north
for dx in (-3.6, 0.2, 3.9): dormer(b, dx, -2.7, 3.7, w=1.35, d=1.7, h=1.45, yaw=math.pi, mat="trim")
b.box("wood", 0.5, 2.7, 4.0, 5.5, 4.6, 1.4); b.box("glass", 0.5, 3.45, 4.35, 5.25, 3.6, 0.1)
shed(b, 0.5, 2.7, 5.0, 1.8, 5.9, 5.5, 0, -1)
dormer(b, 0.9, -8.6, 4.1, w=1.1, d=1.4, h=1.15, yaw=math.pi/2)
# tall rubble chimney beside south gable (photo), flagstone terrace
b.box("stone", 4.0, -10.2, 0, 7.15, 0.95, 0.95); b.box("stone", 4.0, -10.2, 7.15, 7.45, 1.2, 1.2)
b.box("stone", 0.9, -13.0, 0, 0.28, 6.4, 1.6)
# windows: stone story multi-pane + big south gable window
setpts(b, rect(0.9, -8.0, 6.8, 8.8)); panels(b, 0, 2, 0.9, 2.3, w=1.0); panels(b, 2, 1, 0.2, 2.4, w=1.05, door_at=0)
b.box("glass", 0.9, -12.48, 3.7, 5.9, 2.3, 0.14); b.box("trim", 0.9, -12.44, 5.9, 6.08, 2.6, 0.16)
setpts(b, rect(0.5, 0, 12.0, 7.4)); panels(b, 0, 4, 0.9, 2.3, w=1.0); panels(b, 2, 4, 0.9, 2.3, w=1.0)
setpts(b, rect(-0.4, 5.9, 6.4, 4.9)); panels(b, 2, 2, 0.9, 2.2, w=0.95)
finish(b, 2.9, 7.45,
 ["Text: 1.5 stories; battered stone/concrete first story, huge boulders; steeply pitched gables; board-and-batten gable ends; stone sills/timber window frames; flagstone terrace",
  "Photos viewed: dark shingle roofs sweeping to stone base, three gabled dormers, shed dormer, big end-gable window, tall rubble chimney"],
 ["Cross-plan footprint composed as centre+N/S wing volumes within envelope; boulder coursing not modelled",
  "Render1: chimney towered over roof and dormers buried - chimney slimmed/lowered, dormers enlarged"], az=AZ,
 height_note="No Overture height; 1.5-story steep-roof form from text/photos, chimney top 7.45m (indep review lowered ridges/chimney to photo proportion)")
