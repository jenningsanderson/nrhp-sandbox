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
from footprint_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'5757ed6b-6b0d-4941-b5db-3b7a455e3e56','version':1,
  'outline':[[-123.113464,45.5214439],[-123.1134642,45.5214923],[-123.1135303,45.5214922],[-123.1135304,45.5215088],[-123.1135701,45.5215087],[-123.1135704,45.5215756],[-123.1136793,45.5215755],[-123.1136789,45.5214435],[-123.113464,45.5214439]]},
]
footprints.use(FOOTPRINTS, name='Blank, Stephen and Parthena M., House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="88001035"; AZ=255
# Evidence: Text Sec.7 read + Photos viewed (principal west, north, east
# rear, south). Blank House/Old Stagecoach Stop 1858-59 Greek Revival
# gable-front-and-wing, 2 stories evolved T then L plan, white narrow
# weatherboard cornerboards, low-pitch roofs boxed cornice partial returns
# wide frieze, porch in west angle hipped open end square Doric columns,
# bay windows west (full-height casements) + south, 6-over-6 sash, stone
# pier foundation, corbelled brick chimneys. Footprint L west main+east add.
b=B(REF, wall=(0.92,0.90,0.85), roof=(0.36,0.34,0.32), trim=(0.96,0.94,0.90),
    accent=(0.50,0.42,0.34))
b.colors.update({"brick":(0.55,0.37,0.30),"glass":(0.32,0.40,0.44),
                 "stone":(0.60,0.57,0.52)})
t=T(b,0,0,0)
# main west block (gable front west): x[-10,-1.6] y[-6,8.5] split N/S volumes
def vol(cx,cy,su,sv,eave,ridge,axis):
    t.walls(cx,cy,su,sv,0.75,mat="stone")
    t.walls(cx,cy,su,sv,eave,0.75,mat="wall")
    t.gable(cx,cy,su,sv,eave,ridge,axis=axis,over=0.45)
    t.box(cx-su/2-0.1,cy,eave-0.5,eave-0.18,0.24,sv+0.3,"trim")  # frieze
vol(-5.8,4.6,8.4,7.8,6.1,8.2,"v")                     # north main, gable N-S
vol(-5.8,-3.2,8.4,5.8,6.1,8.2,"v")                    # south extension
vol(2.5,-3.35,8.2,5.3,4.9,6.3,"u")                    # east 1.5st additions
# west bay full-height casements (north block) + south bay
t.box(-10.45,4.6,0.75,5.6,1.1,3.6,"wall"); t.hip(-10.45,4.6,1.4,3.9,5.6,6.5,over=0.2)
for dy in (-1.15,0,1.15): t.panel(-11.02,4.6+dy,-1,0,1.0,5.25,w=0.85)
t.box(-5.8,-6.55,0.75,4.6,3.4,1.1,"wall"); t.hip(-5.8,-6.55,3.7,1.4,4.6,5.4,over=0.2)
for dx in (-1.05,0,1.05): t.panel(-5.8+dx,-7.12,0,-1,1.15,4.25,w=0.8)
# porch in west angle between blocks: hip roof, square Doric columns
t.slab(-10.7,0.4,2.2,5.6,0.7,mat="stone")
t.hip(-10.7,0.4,2.5,5.9,3.55,4.45,over=0.25)
for dy in (-2.5,-0.85,0.85,2.5):
    t.box(-11.65,0.4+dy,0.7,3.55,0.28,0.28,"trim")
    t.box(-11.65,0.4+dy,3.25,3.55,0.44,0.44,"trim")
t.panel(-10.0,0.4,-1,0,0.7,3.3,w=1.2,mat="door")
t.panel(-10.0,2.2,-1,0,3.9,5.8,w=1.3); t.panel(-10.0,-1.6,-1,0,3.9,5.8,w=1.3)
# sash: west upper, north, south, east addition
for cy in (4.6,-3.2):
    for dy in (-2.4,2.4):
        t.panel(-10.0,cy+dy,-1,0,3.9,5.8,w=0.95)
for x in (-8.4,-5.8,-3.2):
    t.panel(x,8.5,0,1,1.15,3.3,w=0.95); t.panel(x,8.5,0,1,3.9,5.8,w=0.95)
    t.panel(x,-6.1,0,-1,3.9,5.8,w=0.95)
for x in (-0.5,2.5,5.5):
    t.panel(x,-6.0,0,-1,1.1,3.1,w=0.95); t.panel(x,-0.7,0,1,1.1,3.1,w=0.95)
t.panel(6.7,-3.35,1,0,0.7,3.1,w=1.1,mat="door")
t.box(-5.8,7.6,6.8,9.3,0.8,0.8,"brick"); t.box(-5.8,-0.4,6.8,9.1,0.8,0.8,"brick")
finish(b,6.1,9.3,
 ["Text Sec.7: 1858-59 Greek Revival gable-front-and-wing 2st T/L plan, white weatherboard, low-pitch boxed cornice wide frieze, west-angle porch square Doric columns, west+south bays, 6-over-6 sash, stone piers, brick chimneys",
  "Photos viewed: white gabled west front with bay+porch, plain north/east rear additions"],
 ["East additions modelled as one 1.5-story volume (text: two additions); porch southern third lost per text, modelled present length",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Eave 6.1m/ridge 8.2m low pitch; Overture heightM 7.4")
