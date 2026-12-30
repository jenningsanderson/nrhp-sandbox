# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'2da24241-de34-479d-b7ee-09d65d064896','version':2,
  'outline':[[-121.322605,44.055155],[-121.322602,44.055081],[-121.322464,44.055084],[-121.322468,44.055183],[-121.322319,44.055186],[-121.322325,44.055356],[-121.322477,44.055353],[-121.322472,44.055219],[-121.322524,44.055218],[-121.322522,44.055157],[-121.322605,44.055155]]},
]
footprints.use(FOOTPRINTS, name='Congress Apartments')
from _oregon_helpers import T
from _oregon_finish import finish
REF="00001020";AZ=105
# Text+photos: 1924 Congress Apartments 1st Craftsman brick 36.5x61.5 east,
# basalt foundation, near-flat roof stepped parapet E-W, shed entry stoops
# rafter tails/A brackets, 7/1 windows, chimney/sign recess, rear porch.
b=B(REF,wall=(0.62,0.36,0.28),roof=(0.38,0.36,0.33),trim=(0.88,0.80,0.66),accent=(0.45,0.34,0.24))
b.colors.update({"glass":(0.34,0.43,0.45),"stone":(0.42,0.40,0.38),"wood":(0.62,0.50,0.36)})
t=T(b,2.1,2.6,0)
t.walls(0,0,18.7,11.1,0.85,mat="stone");t.walls(0,0,18.7,11.1,4.55,0.85,mat="wall")
t.slab(-0.4,0,18.2,10.6,4.85,mat="roof",thick=0.25);t.box(0,5.65,4.55,5.45,19.0,0.35,"wall");t.box(9.45,0,4.55,5.45,0.35,11.4,"wall")
for i,x in enumerate((-7.5,-2.5,2.5,7.5)):
 t.box(x,5.75,4.55,5.35-i*0.12,4.6,0.35,"wall")
for y in (-3.8,-1.3,1.3,3.8):
 t.panel(9.35,y,1,0,1.25,3.85,w=1.55)
for y in (-2.55,0,2.55):
 t.slab(10.25,y,2.1,2.5,3.95,mat="roof",thick=0.18)
 t.panel(9.35,y,1,0,0.75,3.65,w=1.15,mat="door")
 for dy in (-1.05,1.05):t.box(11.15,y+dy,0.65,3.85,0.24,0.24,"wood")
 t.slab(10.25,y,2.1,2.5,0.68,mat="stone")
t.box(9.55,-0.0,0.85,5.6,0.55,0.85,"brick")
t.box(9.48,4.9,2.4,3.7,0.18,1.5,"accent")
for s in (1,-1):
 for x in (-6,0,6):t.panel(x,s*5.55,0,s,1.35,3.65,w=1.25)
# rear enclosed porch west
t.walls(-10.6,0,2.6,9.5,3.5,mat="wood");t.slab(-10.6,0,3.0,9.9,3.8,mat="roof",thick=0.18)
for y in (-3.2,0,3.2):t.panel(-11.92,y,-1,0,1.25,3.15,w=2.3)
finish(b,4.55,5.6,["Text Sec.7 + photos: 1st Craftsman brick east front, stepped parapet, shed stoops/brackets, rear porch"],["Sign text omitted as recess panel","Render1->2 iteration in README.md"],az=AZ,height_note="1 story parapet ~5m; Overture 4.6m")
