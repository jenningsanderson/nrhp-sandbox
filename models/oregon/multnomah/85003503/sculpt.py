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
 {'gersId':'c407ac9e-ff73-41f4-91ef-6c2fff54cf4e','version':1,
  'outline':[[-122.6736087,45.5251703],[-122.673631,45.5251812],[-122.6739773,45.525176],[-122.6739728,45.52503],[-122.6736045,45.5250356],[-122.6736087,45.5251703]]},
]
footprints.use(FOOTPRINTS, name='Pallay Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='85003503'; AZ=35
# Pallay Building, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 2st 50x95ft red brick, ground steel shopfronts transoms, 2nd paired frameless 1/1 sash stone stringcourse, corbelled cornice stucco parapet crests; photo corner
b=B(REF,wall=(0.62, 0.34, 0.28),roof=(0.42, 0.4, 0.38),trim=(0.88, 0.82, 0.7),accent=(0.5, 0.36, 0.28))
EAVE=8.6; TOTAL=9.4; FRONT=1  # front edge compass 359deg L=27.0m vs nomination/photo front 0deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
# flat cap slab tested iteration2, removed: axis-aligned slab overhung rotated footprint; flat fan+parapet is correct geometry
panels(b,1,7,0.90,4.00,w=2.2,arch=False,door_at=3)  # edge 1 L=27.0m floor0
panels(b,1,7,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 1 L=27.0m floor1
panels(b,2,4,0.90,4.00,w=2.2,arch=False,door_at=None)  # edge 2 L=16.1m floor0
panels(b,2,4,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 2 L=16.1m floor1
panels(b,3,8,0.90,4.00,w=2.2,arch=False,door_at=None)  # edge 3 L=28.7m floor0
panels(b,3,8,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 3 L=28.7m floor1
panels(b,4,4,0.90,4.00,w=2.2,arch=False,door_at=None)  # edge 4 L=14.9m floor0
panels(b,4,4,5.20,6.85,w=1.05,arch=False,door_at=None)  # edge 4 L=14.9m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE+0.3,EAVE+1.05,'wall',0.10)
band(b,EAVE+1.05,EAVE+1.25,'trim',0.16)
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
# Independent review (separate agent, tranche7): parapet deck cap + beveled corner entrance bay + corbelled cornice/stringcourse
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
bay(b,FRONT,0.06,2.6,1.0,0.2,7.6)
band2(b,4.5,4.85,'trim',0.2)
band2(b,EAVE-0.45,EAVE,'trim',0.24)
finish(b,EAVE,TOTAL,['2st 50x95ft red brick, ground steel shopfronts transoms, 2nd paired frameless 1/1 sash stone stringcourse, corbelled cornice stucco parapet crests; photo corner','Queue footprint 466m2 height 9.1 floors 2 score 114.3 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
