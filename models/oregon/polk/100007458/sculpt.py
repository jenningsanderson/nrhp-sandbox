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
 {'gersId':'9819fe9f-b486-4307-b131-56787a9aab6a','version':2,
  'outline':[[-123.2379223,44.8458619],[-123.2377346,44.8458635],[-123.2377361,44.8459481],[-123.2378192,44.8459474],[-123.2378188,44.8459255],[-123.2379234,44.8459246],[-123.2379223,44.8458619]]},
]
footprints.use(FOOTPRINTS, name='Burford-Stanley House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="100007458";AZ=118
# SUBSTITUTE Oregon SHPO nomination PDF read: 1857 Federal Revival vernacular
# 2st side-gable front east 28.5x18ft, broad hip porch, 1st kitchen wing
# 20.5x24ft rear, shiplap, symmetrical 1/1 sash, central half-light door.
b=B(REF,wall=(0.90,0.87,0.79),roof=(0.48,0.50,0.50),trim=(0.97,0.95,0.90),accent=(0.45,0.38,0.30))
b.colors.update({"glass":(0.32,0.40,0.44),"stone":(0.62,0.59,0.52)})
t=T(b,0.8,0,0)
t.walls(3.6,0,5.6,8.8,6.2,mat="wall");t.walls(3.6,0,5.6,8.8,0.55,mat="stone")
t.gable(3.6,0,5.6,8.8,6.2,8.0,axis="v",over=0.45)
t.walls(-3.4,0,7.4,6.3,3.5,mat="wall");t.gable(-3.4,0,7.4,6.3,3.5,5.5,axis="u",over=0.4)
# hip porch east
t.slab(7.55,0,2.5,9.4,0.42,mat="stone");t.hip(7.55,0,2.7,9.6,3.25,4.15,over=0.25)
for y in (-4.4,-1.5,1.5,4.4):t.box(8.65,y,0.42,3.2,0.24,0.24,"trim")
t.panel(6.4,0,1,0,0.4,3.0,w=1.25,mat="door")
for y in (-2.9,2.9):
 t.panel(6.4,y,1,0,1.15,3.0,w=1.05);t.panel(6.4,y,1,0,4.15,5.85,w=1.05)
t.panel(6.4,0,1,0,4.15,5.85,w=1.05)
for s in (1,-1):
 for x in (2.2,5.0):t.panel(x,s*4.4,0,s,1.15,3.0,w=1.0);t.panel(x,s*4.4,0,s,4.15,5.85,w=1.0)
 for x in (-6,-3.4,-0.8):t.panel(x,s*3.15,0,s,1.1,2.85,w=1.0)
t.panel(-7.1,-1.4,-1,0,1.15,2.9,w=0.95);t.panel(-7.1,1.4,-1,0,1.15,2.9,w=0.95)
t.box(2.8,0,7.2,9.0,0.7,0.7,"brick")
finish(b,6.2,9.0,["SUBSTITUTE Oregon SHPO nomination text read: 1857 2st side-gable east front, hip porch, rear kitchen wing, shiplap, symmetrical sash"],["Nomination photos not digitized at NPS; SHPO text used, porch posts simplified","Render1->2 iteration in README.md"],az=AZ,height_note="Main eave 6.2m ridge 8m; Overture 5.85m")
