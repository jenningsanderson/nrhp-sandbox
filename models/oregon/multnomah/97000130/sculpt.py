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
 {'gersId':'0d534405-2414-4454-a268-2bb425f95cc0','version':1,
  'outline':[[-122.6672601,45.5672686],[-122.6670974,45.5672681],[-122.6670968,45.5673603],[-122.6672596,45.5673608],[-122.6672601,45.5672686]]},
]
footprints.use(FOOTPRINTS, name='Crook, Charles, House')
from _oregon_helpers import T
from _oregon_finish import finish
REF="97000130";AZ=118
# Text+photos: 1894 Whidden Queen Anne 2.5st cross-gabled 31x27 east,
# weatherboard/shingle second, brick foundation, attenuated volume,
# arched porch/entry in photos, asymmetrical bays.
b=B(REF,wall=(0.84,0.76,0.61),roof=(0.40,0.36,0.31),trim=(0.95,0.91,0.83),accent=(0.52,0.40,0.28))
b.colors.update({"shingle":(0.66,0.55,0.41),"glass":(0.34,0.43,0.45),"brick":(0.62,0.45,0.36)})
t=T(b,1.2,1.0,0)
t.walls(0,0,8.2,9.4,1.0,mat="brick");t.walls(0,0,8.2,9.4,3.9,1.0,mat="wall")
t.walls(0,0,8.2,9.4,7.3,3.9,mat="shingle")
t.gable(0,0,8.2,9.4,7.3,11.0,axis="v",over=0.65,gable_mat="shingle")
t.box(2.2,0,6.7,9.7,5.2,6.2,"shingle");t.gable(2.2,0,5.2,6.2,9.7,12.2,axis="u",over=0.55,gable_mat="shingle")
t.panel(4.85,0,1,0,8.1,10.2,w=1.25,arch=True)
t.slab(5.15,-2.4,2.6,4.4,4.15,mat="roof",thick=0.2)
for dy in (-1.9,1.9):t.box(6.3,-2.4+dy,1.0,4.05,0.3,0.3,"trim")
t.panel(4.1,-2.4,1,0,1.0,3.85,w=1.35,arch=True,mat="door")
t.panel(4.1,2.5,1,0,1.6,3.8,w=1.6);t.panel(4.1,2.5,1,0,4.8,6.9,w=1.4)
for s in (1,-1):
 for x in (-2.4,1.8):t.panel(x,s*4.7,0,s,1.6,3.8,w=1.15);t.panel(x,s*4.7,0,s,4.8,6.9,w=1.1)
for y in (-2.5,2.5):t.panel(-4.1,y,-1,0,1.6,3.8,w=1.1);t.panel(-4.1,y,-1,0,4.8,6.9,w=1.05)
t.box(-1.5,1.5,10.0,12.8,0.8,0.8,"brick")
finish(b,7.3,12.8,["Text Sec.7 + photos: Whidden Queen Anne cross-gable, weatherboard/shingle, east porch/bays"],["Asymmetry simplified to footprint mass","Render1->2 iteration in README.md"],az=AZ,height_note="Eave 7.3m ridge 12.2m; Overture 10.9m")
