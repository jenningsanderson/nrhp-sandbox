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
 {'gersId':'d585c3ee-43a9-4e1f-9bc3-900adeb6cfc1','version':1,
  'outline':[[-122.688547,45.5281665],[-122.6885484,45.5281997],[-122.6888105,45.5281946],[-122.6888089,45.5281548],[-122.6887011,45.5281569],[-122.6887006,45.5281432],[-122.6887435,45.5281424],[-122.6887419,45.5280994],[-122.6886851,45.5281005],[-122.6886847,45.5280908],[-122.6886196,45.528092],[-122.6886182,45.5280575],[-122.6887161,45.5280556],[-122.6887155,45.5280392],[-122.6887397,45.5280387],[-122.6887418,45.5280899],[-122.6887932,45.5280889],[-122.6887919,45.5280571],[-122.688813,45.5280567],[-122.6888123,45.5280394],[-122.6888306,45.5280391],[-122.6888328,45.5280921],[-122.6888969,45.5280908],[-122.6888955,45.5280579],[-122.6889138,45.5280578],[-122.6889078,45.5279521],[-122.6885076,45.5279605],[-122.6885132,45.5280981],[-122.6885677,45.528097],[-122.6885705,45.528166],[-122.688547,45.5281665]]},
]
footprints.use(FOOTPRINTS, name='Campbell Townhouses')
from _oregon_helpers import T
from _oregon_finish import finish
REF="80003360";AZ=52
# Text+photos: 1893 six brick Queen Anne townhouses, 4 Irving + 2 NW17th,
# each entrance porch + 2st square bay (gable Irving/hip 17th), relieving
# arches/sunbursts, basement entries. L footprint is the complex itself.
b=B(REF,wall=(0.58,0.34,0.27),roof=(0.36,0.33,0.30),trim=(0.90,0.85,0.75),accent=(0.42,0.30,0.22))
b.colors.update({"glass":(0.32,0.40,0.44),"stone":(0.68,0.64,0.56)})
b.walls(1.2,0,"stone");b.walls(9.0,1.2,"wall")
t=T(b,0.7,-1.7,0);t.slab(0,-8,31,9,9.15,mat="roof",thick=0.25);t.slab(10,4,11,18,9.15,mat="roof",thick=0.25)
# south Irving row: 4 units
for i,x in enumerate((-11.4,-3.8,3.8,11.4)):
 t.box(x-1.7,-13.2,1.2,7.6,3.6,1.5,"wall")
 if i%2:t.gable(x-1.7,-13.2,3.9,1.8,7.6,9.1,axis="v",over=0.2)
 else:t.hip(x-1.7,-13.2,3.9,1.8,7.6,8.8,over=0.2)
 t.panel(x-1.7,-14.0,0,-1,1.7,4.1,w=2.4);t.panel(x-1.7,-14.0,0,-1,4.9,7.2,w=2.0,arch=True)
 t.slab(x+1.9,-13.3,3.4,2.2,4.55,mat="roof",thick=0.18)
 if i%2==0:t.gable(x+1.9,-13.3,3.4,2.2,4.55,5.65,axis="v",over=0.18,gable_mat="trim")
 for dx in (-1.45,1.45):t.box(x+1.9+dx,-14.25,1.2,4.45,0.34,0.34,"wall")
 t.panel(x+1.9,-12.55,0,-1,1.2,4.25,w=1.25,arch=True,mat="door")
 t.panel(x+1.9,-12.55,0,-1,5.1,7.5,w=1.15,arch=True)
 t.box(x+3.75,-13.0,1.2,9.0,0.22,1.8,"trim")
# east 17th row: 2 units (approx along east edge)
for i,y in enumerate((-5.5,4.5)):
 t.box(15.6,y-1.7,1.2,7.6,1.5,3.6,"wall");t.hip(15.6,y-1.7,1.8,3.9,7.6,8.8,over=0.2)
 t.panel(16.4,y-1.7,1,0,1.7,4.1,w=2.4);t.panel(16.4,y-1.7,1,0,4.9,7.2,w=2.0,arch=True)
 t.slab(15.7,y+1.9,2.2,3.4,4.55,mat="roof",thick=0.18)
 t.panel(15.0,y+1.9,1,0,1.2,4.25,w=1.25,arch=True,mat="door")
 t.panel(15.0,y+1.9,1,0,5.1,7.5,w=1.15,arch=True)
for x in (-12,-6,0,6,12):
 for h0 in (2.0,5.2):t.panel(x,12.8,0,1,h0,h0+2.1,w=1.1,arch=True)
finish(b,9.0,9.35,["Text Sec.7 + photos: six brick townhouses, each porch + square bay, gable/hip bay caps, relieving arches"],["Unit-by-unit sunburst/tin detail simplified; L complex footprint retained","Render1->2 iteration in README.md"],az=AZ,height_note="Top 9m; Overture 9.8m/3 floors")
