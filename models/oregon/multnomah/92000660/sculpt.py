# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'fed772bf-bc99-4073-ae43-f99cb583a696','version':1,
  'outline':[[-122.6033598,45.5145039],[-122.6033595,45.5145607],[-122.6034779,45.5145601],[-122.603477,45.5145102],[-122.603491,45.5145099],[-122.60349,45.514456],[-122.6034761,45.5144564],[-122.6034758,45.5144192],[-122.6033602,45.5144188],[-122.6033606,45.5144599],[-122.6033453,45.5144602],[-122.6033459,45.5145042],[-122.6033598,45.5145039]]},
]
footprints.use(FOOTPRINTS, name='Vetter, Herman, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='92000660'; AZ=-150
# Vetter, Herman, House, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2st Queen Anne weatherboard, steep gable + projecting E/W gables, square NE turret, 1st wraparound porch Tuscan columns, 2st polygonal bays, fishscale gables, elliptical windows; photos north + west
b=B(REF,wall=(0.5, 0.55, 0.5),roof=(0.3, 0.28, 0.26),trim=(0.94, 0.92, 0.86),accent=(0.25, 0.3, 0.28))
EAVE=6.9; TOTAL=10.3; FRONT=1
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
gable_prism(b,bcx,bcy,10.5,14.5,EAVE,TOTAL,axis='y',over=0.35,yaw=0)
panels(b,0,2,1.1,3.1,w=1.1,arch=False,door_at=None)  # edge 0 L=6.3m floor0
panels(b,0,2,4.3,6.3,w=1.1,arch=False,door_at=None)  # edge 0 L=6.3m floor1
panels(b,1,4,1.1,3.1,w=1.1,arch=False,door_at=2)  # edge 1 L=9.2m floor0
panels(b,1,4,4.3,6.3,w=1.1,arch=False,door_at=None)  # edge 1 L=9.2m floor1
panels(b,2,2,1.1,3.1,w=1.1,arch=False,door_at=None)  # edge 2 L=5.5m floor0
panels(b,2,2,4.3,6.3,w=1.1,arch=False,door_at=None)  # edge 2 L=5.5m floor1
panels(b,4,2,1.1,3.1,w=1.1,arch=False,door_at=None)  # edge 4 L=6.0m floor0
panels(b,4,2,4.3,6.3,w=1.1,arch=False,door_at=None)  # edge 4 L=6.0m floor1
panels(b,6,1,1.1,3.1,w=1.1,arch=False,door_at=None)  # edge 6 L=4.1m floor0
panels(b,6,1,4.3,6.3,w=1.1,arch=False,door_at=None)  # edge 6 L=4.1m floor1
panels(b,7,3,1.1,3.1,w=1.1,arch=False,door_at=None)  # edge 7 L=9.0m floor0
panels(b,7,3,4.3,6.3,w=1.1,arch=False,door_at=None)  # edge 7 L=9.0m floor1
panels(b,8,2,1.1,3.1,w=1.1,arch=False,door_at=None)  # edge 8 L=4.5m floor0
panels(b,8,2,4.3,6.3,w=1.1,arch=False,door_at=None)  # edge 8 L=4.5m floor1
panels(b,10,2,1.1,3.1,w=1.1,arch=False,door_at=None)  # edge 10 L=4.9m floor0
panels(b,10,2,4.3,6.3,w=1.1,arch=False,door_at=None)  # edge 10 L=4.9m floor1
b.tower(4.6-b.cx,5.6-b.cy,3.1,8.7,roof_h=1.9,mat='wall')
b.porch(FRONT,width_frac=0.95,h=3.5,depth=2.0)
b.porch(0,width_frac=0.8,h=3.5,depth=1.8)
dormer(b,b.cx,b.cy+3.2,7.4,w=1.4,d=1.2,h=1.3,yaw=0)
b.chimney(-2,-2,10.8)
finish(b,EAVE,TOTAL,['Nomination: 2st Queen Anne weatherboard, steep gable + projecting E/W gables, square NE turret, 1st wraparound porch Tuscan columns, 2st polygonal bays, fishscale gables, elliptical windows; photos north + west', 'Queue footprint 155m2 height 10.3 floors 3 score 100.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
