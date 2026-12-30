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
 {'gersId':'42439a0a-9a52-40a1-aef8-3cc27b220cb1','version':1,
  'outline':[[-122.6612598,45.5188795],[-122.6612616,45.5187451],[-122.6609032,45.5187428],[-122.6608997,45.5190163],[-122.661258,45.5190186],[-122.6612598,45.5188795]]},
]
footprints.use(FOOTPRINTS, name='New Logus Block')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='80003371'; AZ=125
# New Logus Block, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 3st Logus Block pressed red brick/stone, symmetrical Grand facade pilasters, stone architrave/sill courses, corbelled cornice tall ornate parapet raised centre, 3-window bays; photo corner
b=B(REF,wall=(0.58, 0.28, 0.22),roof=(0.38, 0.35, 0.33),trim=(0.78, 0.7, 0.58),accent=(0.45, 0.3, 0.22))
EAVE=13.5; TOTAL=15.2; FRONT=2  # front edge compass 91deg L=30.2m vs nomination/photo front 90deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
# flat cap slab tested iteration2, removed: axis-aligned slab overhung rotated footprint; flat fan+parapet is correct geometry
panels(b,0,4,0.90,4.14,w=2.2,arch=False,door_at=None)  # edge 0 L=14.9m floor0
panels(b,0,4,5.40,7.05,w=1.05,arch=False,door_at=None)  # edge 0 L=14.9m floor1
panels(b,0,4,9.90,11.55,w=1.05,arch=False,door_at=None)  # edge 0 L=14.9m floor2
panels(b,1,8,0.90,4.14,w=2.2,arch=False,door_at=None)  # edge 1 L=28.0m floor0
panels(b,1,8,5.40,7.05,w=1.05,arch=False,door_at=None)  # edge 1 L=28.0m floor1
panels(b,1,8,9.90,11.55,w=1.05,arch=False,door_at=None)  # edge 1 L=28.0m floor2
panels(b,2,8,0.90,4.14,w=2.2,arch=False,door_at=4)  # edge 2 L=30.2m floor0
panels(b,2,8,5.40,7.05,w=1.05,arch=False,door_at=None)  # edge 2 L=30.2m floor1
panels(b,2,8,9.90,11.55,w=1.05,arch=False,door_at=None)  # edge 2 L=30.2m floor2
panels(b,3,8,0.90,4.14,w=2.2,arch=False,door_at=None)  # edge 3 L=27.9m floor0
panels(b,3,8,5.40,7.05,w=1.05,arch=False,door_at=None)  # edge 3 L=27.9m floor1
panels(b,3,8,9.90,11.55,w=1.05,arch=False,door_at=None)  # edge 3 L=27.9m floor2
panels(b,4,4,0.90,4.14,w=2.2,arch=False,door_at=None)  # edge 4 L=15.4m floor0
panels(b,4,4,5.40,7.05,w=1.05,arch=False,door_at=None)  # edge 4 L=15.4m floor1
panels(b,4,4,9.90,11.55,w=1.05,arch=False,door_at=None)  # edge 4 L=15.4m floor2
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
band(b,EAVE+0.3,EAVE+1.05,'wall',0.10)
band(b,EAVE+1.05,EAVE+1.25,'trim',0.16)
# Independent review (separate agent, tranche7): parapet deck cap + raised centre parapet panel (LOGUS) + cornice band
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
band2(b,EAVE-0.5,EAVE,'trim',0.24)
arch_front(b,FRONT,0.5,4.2,EAVE+0.2,TOTAL+0.3,mat='wall')
finish(b,EAVE,TOTAL,['3st Logus Block pressed red brick/stone, symmetrical Grand facade pilasters, stone architrave/sill courses, corbelled cornice tall ornate parapet raised centre, 3-window bays; photo corner','Queue footprint 850m2 height 16.6 floors None score 100.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
