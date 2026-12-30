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
 {'gersId':'e132c134-e7d6-439e-90d0-2bd2e03417a1','version':1,
  'outline':[[-122.6977407,45.5200096],[-122.6977411,45.5201207],[-122.6979545,45.5201202],[-122.6979547,45.5201551],[-122.6979841,45.5201551],[-122.6979846,45.5202532],[-122.6980882,45.5202529],[-122.6980878,45.5201666],[-122.6980715,45.5201667],[-122.6980706,45.5199952],[-122.6980047,45.5199953],[-122.6980045,45.5199607],[-122.6978988,45.519961],[-122.6978991,45.5200092],[-122.6977407,45.5200096]]},
]
footprints.use(FOOTPRINTS, name='Portland Garden Club')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='05001151'; AZ=305
# Portland Garden Club, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 1st NW Regional closed-L legs ~81ft wood vertical redwood siding, broad dark hip deep eaves, extensive glass E, Vista facade screened; photo W
b=B(REF,wall=(0.62, 0.48, 0.34),roof=(0.34, 0.3, 0.27),trim=(0.9, 0.85, 0.76),accent=(0.45, 0.36, 0.28))
EAVE=4.2; TOTAL=6.4; FRONT=8  # front edge compass 270deg L=19.0m vs nomination/photo front 270deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=12.3m floor0
panels(b,1,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=16.6m floor0
panels(b,2,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=3.9m floor0
panels(b,4,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=10.8m floor0
panels(b,5,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=8.1m floor0
panels(b,6,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 6 L=9.5m floor0
panels(b,8,5,0.90,2.55,w=1.05,arch=False,door_at=2)  # edge 8 L=19.0m floor0
panels(b,9,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 9 L=5.1m floor0
panels(b,10,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 10 L=3.8m floor0
panels(b,11,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 11 L=8.2m floor0
panels(b,12,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 12 L=5.3m floor0
panels(b,13,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 13 L=12.4m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
# Independent review (separate agent, tranche7): floor-to-ceiling glass E/inner-L + deep-eave band; redwood colour kept
band2(b,EAVE-0.35,EAVE+0.1,'roof',0.5)
bay(b,FRONT,0.5,6.0,0.35,0.25,3.9,mat='glass')
finish(b,EAVE,TOTAL,['1st NW Regional closed-L legs ~81ft wood vertical redwood siding, broad dark hip deep eaves, extensive glass E, Vista facade screened; photo W','Queue footprint 492m2 height 5.9 floors 1 score 115.7 front edge 8'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
