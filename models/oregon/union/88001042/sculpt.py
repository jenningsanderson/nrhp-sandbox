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
 {'gersId':'1d317a33-cdee-4391-ae74-2722c73406ec','version':4,
  'outline':[[-118.094628,45.3235412],[-118.0946038,45.3235415],[-118.0946078,45.3236772],[-118.0947981,45.3236745],[-118.0947944,45.3235444],[-118.0947541,45.323545],[-118.0947521,45.3234753],[-118.0946261,45.3234771],[-118.094628,45.3235412]]},
]
footprints.use(FOOTPRINTS, name='La Grande Neighborhood Club')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='88001042'; AZ=35
# La Grande Neighborhood Club, La Grande — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Craftsman bungalow clapboard shingle gables full veranda 6 columns 15-light door paired sash
b=B(REF,wall=(0.6, 0.48, 0.36),roof=(0.32, 0.3, 0.27),trim=(0.9, 0.86, 0.78),accent=(0.55, 0.3, 0.22))
EAVE=3.8; TOTAL=6.8; FRONT=2  # front edge chosen by compass 90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,1,4,1,2.8,w=1.2,arch=False,door_at=None)  # edge 1 L=15.0m floor0
panels(b,2,4,1,2.8,w=1.2,arch=False,door_at=2)  # edge 2 L=14.9m floor0
panels(b,3,4,1,2.8,w=1.2,arch=False,door_at=None)  # edge 3 L=14.4m floor0
panels(b,5,2,1,2.8,w=1.2,arch=False,door_at=None)  # edge 5 L=7.7m floor0
panels(b,6,3,1,2.8,w=1.2,arch=False,door_at=None)  # edge 6 L=9.9m floor0
panels(b,7,2,1,2.8,w=1.2,arch=False,door_at=None)  # edge 7 L=7.1m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.92,h=3.1,depth=2.4)
for _dx,_dy in [(-3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
finish(b,EAVE,TOTAL,['Nomination+photos Craftsman bungalow clapboard shingle gables full veranda 6 columns 15-light door paired sash', 'Queue footprint 294m2 height 5.448980808258057 floors None score 100.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
