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
 {'gersId':'1786b48d-ee30-433e-9aba-cd9008672868','version':1,
  'outline':[[-123.0908081,44.0460178],[-123.0910621,44.0460172],[-123.0910616,44.045895],[-123.0908627,44.0458954],[-123.0908625,44.0458486],[-123.0907498,44.0458488],[-123.0907506,44.0460414],[-123.0908082,44.0460413],[-123.0908081,44.0460178]]},
]
footprints.use(FOOTPRINTS, name='Petersen Apartments')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='05001420'; AZ=305
# Petersen Apartments, Eugene — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 3st raised basement red brick cream stringcourses, false hip parapet flat roof, W rounded-arch entry, regular sash bays, S porch; photo W front
b=B(REF,wall=(0.62, 0.34, 0.28),roof=(0.38, 0.35, 0.33),trim=(0.92, 0.87, 0.74),accent=(0.5, 0.38, 0.28))
EAVE=9.6; TOTAL=11.0; FRONT=1  # front edge compass 270deg L=13.5m vs nomination/photo front 270deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,6,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=20.3m floor0
panels(b,0,6,4.10,5.75,w=1.05,arch=True,door_at=None)  # edge 0 L=20.3m floor1
panels(b,0,6,7.30,8.95,w=1.05,arch=True,door_at=None)  # edge 0 L=20.3m floor2
panels(b,1,4,0.90,2.55,w=1.05,arch=False,door_at=2)  # edge 1 L=13.5m floor0
panels(b,1,4,4.10,5.75,w=1.05,arch=True,door_at=None)  # edge 1 L=13.5m floor1
panels(b,1,4,7.30,8.95,w=1.05,arch=True,door_at=None)  # edge 1 L=13.5m floor2
panels(b,2,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=15.9m floor0
panels(b,2,5,4.10,5.75,w=1.05,arch=True,door_at=None)  # edge 2 L=15.9m floor1
panels(b,2,5,7.30,8.95,w=1.05,arch=True,door_at=None)  # edge 2 L=15.9m floor2
panels(b,3,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=5.2m floor0
panels(b,3,2,4.10,5.75,w=1.05,arch=True,door_at=None)  # edge 3 L=5.2m floor1
panels(b,3,2,7.30,8.95,w=1.05,arch=True,door_at=None)  # edge 3 L=5.2m floor2
panels(b,4,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=9.0m floor0
panels(b,4,3,4.10,5.75,w=1.05,arch=True,door_at=None)  # edge 4 L=9.0m floor1
panels(b,4,3,7.30,8.95,w=1.05,arch=True,door_at=None)  # edge 4 L=9.0m floor2
panels(b,5,6,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=21.3m floor0
panels(b,5,6,4.10,5.75,w=1.05,arch=True,door_at=None)  # edge 5 L=21.3m floor1
panels(b,5,6,7.30,8.95,w=1.05,arch=True,door_at=None)  # edge 5 L=21.3m floor2
panels(b,6,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 6 L=4.6m floor0
panels(b,6,1,4.10,5.75,w=1.05,arch=True,door_at=None)  # edge 6 L=4.6m floor1
panels(b,6,1,7.30,8.95,w=1.05,arch=True,door_at=None)  # edge 6 L=4.6m floor2
panels(b,7,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=2.6m floor0
panels(b,7,1,4.10,5.75,w=1.05,arch=True,door_at=None)  # edge 7 L=2.6m floor1
panels(b,7,1,7.30,8.95,w=1.05,arch=True,door_at=None)  # edge 7 L=2.6m floor2
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
# Independent review (separate agent, tranche7): false-hip parapet cap + rounded-arch W entry + cream stringcourses
cap(b,EAVE+0.5,mat='roof')
arch_front(b,FRONT,0.5,3.2,0.2,4.6)
band2(b,3.3,3.6,'trim',0.18)
band2(b,6.5,6.8,'trim',0.18)
finish(b,EAVE,TOTAL,['3st raised basement red brick cream stringcourses, false hip parapet flat roof, W rounded-arch entry, regular sash bays, S porch; photo W front','Queue footprint 398m2 height None floors None score 100.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
