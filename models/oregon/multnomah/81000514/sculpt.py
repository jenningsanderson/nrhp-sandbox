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
 {'gersId':'fdc18c7a-4ac1-4a0d-9ebe-cbabe6a05dba','version':2,
  'outline':[[-122.6796445,45.5032046],[-122.6796476,45.5030615],[-122.6794722,45.5030596],[-122.6794691,45.5032027],[-122.6796445,45.5032046]]},
]
footprints.use(FOOTPRINTS, name='Corkish Apartments')
from _oregon_helpers import T
from _oregon_finish import finish
REF="81000514";AZ=252
# Text+photos: c1890 Queen Anne apartments 47x39 2.5st hip, siding lower/
# shingle upper, west 3 bays slant bays carved panels/leaded glass, cross
# frontal gables round arch vergeboards, bracket cornice, south dormer.
b=B(REF,wall=(0.80,0.72,0.58),roof=(0.40,0.36,0.31),trim=(0.94,0.90,0.82),accent=(0.52,0.40,0.28))
b.colors.update({"shingle":(0.64,0.53,0.40),"glass":(0.36,0.45,0.46),"brick":(0.60,0.42,0.33)})
t=T(b,1.3,-1.6,0)
t.walls(0,0,11.9,14.3,0.9,mat="brick");t.walls(0,0,11.9,14.3,3.7,0.9,mat="wall")
t.walls(0,0,11.9,14.3,7.0,3.7,mat="shingle");t.hip(0,0,11.9,14.3,7.0,10.4,over=0.7)
for y in (-4.6,4.6):
 t.box(-5.2,y,6.4,8.4,4.4,4.8,"shingle");t.gable(-5.2,y,4.4,4.8,8.4,10.5,axis="u",over=0.5,gable_mat="shingle")
 t.panel(-7.62,y,-1,0,7.35,9.35,w=1.35,arch=True)
 t.box(-6.45,y,0.9,6.7,1.25,3.9,"wall")
 t.panel(-7.1,y,-1,0,1.55,3.55,w=2.2);t.panel(-7.1,y,-1,0,4.45,6.45,w=2.0)
t.panel(-5.95,0,-1,0,0.9,3.65,w=1.35,mat="door");t.panel(-5.95,0,-1,0,4.45,6.45,w=1.5)
t.box(0,-6.4,6.4,8.8,4.6,3.2,"shingle");t.gable(0,-6.4,4.6,3.2,8.8,10.6,axis="v",over=0.45,gable_mat="shingle")
t.panel(0,-8.02,0,-1,7.2,9.1,w=1.3,arch=True)
for s in (1,-1):
 for x in (-3.5,1.5,4.5):t.panel(x,s*7.15,0,s,1.55,3.55,w=1.15);t.panel(x,s*7.15,0,s,4.45,6.45,w=1.1)
for y in (-4,0,4):t.panel(5.95,y,1,0,1.55,3.55,w=1.15);t.panel(5.95,y,1,0,4.45,6.45,w=1.1)
t.box(2.5,2,9.2,12.0,0.8,0.8,"brick")
finish(b,7.0,12.0,["Text Sec.7 + photos: Queen Anne hip/cross gables, slant bays, shingle upper, bracket cornice"],["Carved/vergeboard detail simplified","Render1->2 iteration in README.md"],az=AZ,height_note="Eave 7m gable 11.2m; Overture 5.55m")
