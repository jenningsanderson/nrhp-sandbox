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
 {'gersId':'bf60c903-db79-4a04-a8a0-8b5a0a79e810','version':3,
  'outline':[[-118.9568808,44.4187557],[-118.9569888,44.4187323],[-118.9569338,44.4186035],[-118.9568258,44.4186269],[-118.9568528,44.4186912],[-118.9568298,44.4186963],[-118.9568388,44.4187188],[-118.9568628,44.4187137],[-118.9568808,44.4187557]]},
]
footprints.use(FOOTPRINTS, name='Kam Wah Chung Company Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF = "73001575"; AZ = 85  # indep: east front stair/balcony (was 130, rear)
# Evidence (NHL nomination text read): 47ft N-S x 26ft7 E-W; native tuffa stone
# first floor/foundation, wood (pine) plank top story smaller + not square on
# lower; front-facing gable roof w/ shed lean-tos N+S, small shuttered inset
# windows, metal roof, brick/stone chimneys; 1890s second story, c.1917 north
# masonry wing. Photos: stone ground floor, weathered wood upper + balcony w/
# exterior stair SE, lean-to roofs, small north wing.
b = B(REF, wall=(0.66,0.60,0.52), roof=(0.45,0.42,0.40), trim=(0.42,0.34,0.25), accent=(0.36,0.29,0.21))
b.colors["stone"] = (0.64,0.58,0.50); b.colors["wood"] = (0.48,0.39,0.29)
fp = list(b.pts)
b.walls(2.75, mat="stone")                      # tuffa ground floor, footprint-rooted
# lean-to shed roofs over N/S sides of ground floor (text/photo)
shed(b, -1.2, 4.6, 8.6, 4.6, 3.55, 2.8, -0.25, -1, yaw=0.24)
shed(b, -0.6, -7.6, 8.6, 4.8, 3.55, 2.8, 0.25, 1, yaw=0.24)
# smaller wood upper story, offset/not square (text), front gable metal roof
# INDEP REVIEW: upper wood volume overpowered stone base vs photo
setpts(b, rect(-1.3, -0.6, 5.0, 7.8, yaw=0.20)); b.walls(4.95, 2.7, mat="wood")
gable_prism(b, -1.3, -0.6, 5.0, 7.8, 4.95, 6.45, axis="y", over=0.4, gable_mat="wood", yaw=0.20)
panels(b, 1, 2, 3.4, 4.6, w=0.7)                # small shuttered upper windows
panels(b, 3, 2, 3.4, 4.6, w=0.7)
# north masonry wing (c.1917) lower gable, at footprint NE lobe
setpts(b, rect(2.4, 0.9, 3.6, 4.6, yaw=0.24)); b.walls(2.55, mat="stone")
gable_prism(b, 2.4, 0.9, 3.6, 4.6, 2.55, 3.9, axis="y", over=0.35, gable_mat="stone", yaw=0.24)
panels(b, 1, 1, 0.9, 2.0, w=0.75)
# exterior stair + wood balcony SE (photo): landing, rails, stair treads
# INDEP REVIEW: balcony/stair (signature east feature, photo+text) was
# tiny/hidden; enlarged platform, tall board railing, wider stair flight
b.box("wood", 3.3, -4.4, 2.55, 2.8, 4.3, 2.2, yaw=0.24)
for i in range(8):
    b.box("wood", 4.9, -7.0+i*0.36, 0.18+i*0.34, 0.38+i*0.34, 1.5, 0.38, yaw=0.24)
b.box("wood", 3.3, -5.45, 2.8, 4.05, 4.3, 0.14, yaw=0.24)   # tall board rail S
b.box("wood", 5.35, -4.4, 2.8, 4.05, 0.14, 2.2, yaw=0.24)   # tall board rail E
for dx in (-1.9,-0.65,0.65,1.9):
    b.box("wood", 3.3+dx, -5.45, 2.8, 4.15, 0.13, 0.13)
# ground-floor door + small inset windows on long stone faces
setpts(b, fp)
for idx in (1, 3):
    panels(b, idx, 3, 0.95, 2.15, w=0.8, door_at=(1 if idx == 3 else None))
b.box("stone", -2.6, 2.8, 5.2, 7.0, 0.65, 0.65)  # stone chimney
finish(b, 4.95, 7.0,
 ["Text: 47x26.7ft; tuffa stone first floor, pine-plank smaller upper story not square on lower; front gable + shed lean-tos; small shuttered inset windows; metal roof; c.1917 north masonry wing",
  "Photos viewed: stone base, weathered wood upper, SE exterior stair to balcony, lean-to roofs, low north wing"],
 ["Upper-story offset approximated; balcony/stair simplified",
  "Render1: wood upper storey overpowered stone base vs photo - upper volume shrunk, roof lowered"], az=AZ,
 height_note="Overture heightM 3.57 is ground-floor/lean-to scale only; total 7.3m from two-story text/photos")
