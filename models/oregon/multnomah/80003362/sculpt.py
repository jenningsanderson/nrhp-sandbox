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
 {'gersId':'6b20af1a-96b4-405f-b464-cd5da0ce9dfb','version':1,
  'outline':[[-122.6891471,45.5280925],[-122.6891475,45.528104],[-122.6890941,45.5281047],[-122.6890964,45.5281902],[-122.6892835,45.5281878],[-122.6892812,45.5281034],[-122.6892177,45.5281043],[-122.6892173,45.5280916],[-122.6891471,45.5280925]]},
]
footprints.use(FOOTPRINTS, name='Couch Family Investment Development')
from _oregon_helpers import T
from _oregon_finish import finish
REF="80003362";AZ=35
# Text+photos: Couch/Irving ensemble FOUR identical 26x45 Queen Anne/
# Eastlake houses 2.5st, gable/hip dentil cornice, shingle belt courses,
# slant bay sunburst, entrance bay. Footprint 145m2 = about one house only,
# so HELD partial ensemble; model one intact house at footprint.
b=B(REF,wall=(0.82,0.74,0.60),roof=(0.40,0.36,0.31),trim=(0.95,0.91,0.83),accent=(0.52,0.40,0.28))
b.colors.update({"shingle":(0.66,0.55,0.41),"glass":(0.34,0.43,0.45),"brick":(0.62,0.45,0.36)})
t=T(b,-0.6,2.4,0)
t.walls(0,0,13.7,7.9,1.0,mat="brick");t.walls(0,0,13.7,7.9,7.1,1.0,mat="wall")
t.box(0,0,3.75,4.2,13.9,8.1,"shingle");t.box(0,0,6.65,7.05,13.9,8.1,"shingle")
t.hip(0,0,13.7,7.9,7.1,10.5,over=0.65)
t.box(-3.5,-2.8,6.5,8.6,5.6,5.2,"shingle");t.gable(-3.5,-2.8,5.6,5.2,8.6,10.8,axis="v",over=0.55,gable_mat="shingle")
t.box(3.8,-4.45,1.0,4.2,4.2,1.25,"wall");t.panel(3.8,-5.1,0,-1,1.65,3.85,w=2.4)
t.slab(3.8,-4.5,4.7,1.7,4.5,mat="roof",thick=0.2)
t.slab(-3.5,-5.0,5.2,2.4,4.15,mat="roof",thick=0.2)
for dx in (-2.3,2.3):t.box(-3.5+dx,-6.05,1.0,4.05,0.28,0.28,"trim")
t.panel(-3.5,-3.95,0,-1,1.0,3.9,w=1.45,mat="door")
for x in (-3.5,3.8):t.panel(x,-3.95,0,-1,4.85,6.75,w=1.35)
for s in (1,-1):
 for y in (-2.2,1.8):t.panel(s*6.85,y,s,0,1.65,3.85,w=1.15);t.panel(s*6.85,y,s,0,4.85,6.75,w=1.1)
for x in (-4,0,4):t.panel(x,3.95,0,1,1.65,3.85,w=1.15);t.panel(x,3.95,0,1,4.85,6.75,w=1.1)
finish(b,7.1,11.5,["Text Sec.7 + photos: four-house Irving ensemble, Queen Anne/Eastlake, shingle belts, slant bay, dentil cornice"],["HELD: 145m2 footprint covers about one of four houses; modelled one intact house only","Render1->2 iteration in README.md"],held=True,held_reason="Footprint covers only one of four Couch/Irving ensemble houses; partial match",mismatch="145 m2 vs four 26x45ft houses",az=AZ,height_note="Eave 7.1m ridge 11.5m; Overture 12m")
