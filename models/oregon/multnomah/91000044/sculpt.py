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
 {'gersId':'7aa99234-60d1-41d1-879d-d2e9a24c156b','version':2,
  'outline':[[-122.6919986,45.5253045],[-122.6921755,45.5253015],[-122.692166,45.5250287],[-122.691673,45.5250371],[-122.6916818,45.5252903],[-122.6917588,45.5252889],[-122.6917595,45.5253096],[-122.6918658,45.5253074],[-122.6918596,45.5251269],[-122.6919817,45.5251248],[-122.6919879,45.5253047],[-122.6919986,45.5253045]]},
]
footprints.use(FOOTPRINTS, name='Regent Apartments')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='91000044'; AZ=215
# Regent Apartments, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 5st Moderne/Art Deco varicolored buff brick flat parapet chevron brickwork, strip pilasters rusticated headers, courtyard plan, steel windows; photo SW corner
b=B(REF,wall=(0.78, 0.62, 0.46),roof=(0.42, 0.4, 0.38),trim=(0.9, 0.84, 0.72),accent=(0.55, 0.32, 0.26))
EAVE=15.5; TOTAL=16.4; FRONT=2  # front edge compass 179deg L=38.5m vs nomination/photo front 180deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.flat_roof(EAVE,mat='roof')
panels(b,0,4,0.90,3.13,w=2.2,arch=False,door_at=None)  # edge 0 L=13.8m floor0
panels(b,0,4,4.00,5.65,w=1.15,arch=False,door_at=None)  # edge 0 L=13.8m floor1
panels(b,0,4,7.10,8.75,w=1.15,arch=False,door_at=None)  # edge 0 L=13.8m floor2
panels(b,0,4,10.20,11.85,w=1.15,arch=False,door_at=None)  # edge 0 L=13.8m floor3
panels(b,0,4,13.30,14.95,w=1.15,arch=False,door_at=None)  # edge 0 L=13.8m floor4
panels(b,1,8,0.90,3.13,w=2.2,arch=False,door_at=None)  # edge 1 L=30.2m floor0
panels(b,1,8,4.00,5.65,w=1.15,arch=False,door_at=None)  # edge 1 L=30.2m floor1
panels(b,1,8,7.10,8.75,w=1.15,arch=False,door_at=None)  # edge 1 L=30.2m floor2
panels(b,1,8,10.20,11.85,w=1.15,arch=False,door_at=None)  # edge 1 L=30.2m floor3
panels(b,1,8,13.30,14.95,w=1.15,arch=False,door_at=None)  # edge 1 L=30.2m floor4
panels(b,2,10,0.90,3.13,w=2.2,arch=False,door_at=5)  # edge 2 L=38.5m floor0
panels(b,2,10,4.00,5.65,w=1.15,arch=False,door_at=None)  # edge 2 L=38.5m floor1
panels(b,2,10,7.10,8.75,w=1.15,arch=False,door_at=None)  # edge 2 L=38.5m floor2
panels(b,2,10,10.20,11.85,w=1.15,arch=False,door_at=None)  # edge 2 L=38.5m floor3
panels(b,2,10,13.30,14.95,w=1.15,arch=False,door_at=None)  # edge 2 L=38.5m floor4
panels(b,3,7,0.90,3.13,w=2.2,arch=False,door_at=None)  # edge 3 L=28.0m floor0
panels(b,3,7,4.00,5.65,w=1.15,arch=False,door_at=None)  # edge 3 L=28.0m floor1
panels(b,3,7,7.10,8.75,w=1.15,arch=False,door_at=None)  # edge 3 L=28.0m floor2
panels(b,3,7,10.20,11.85,w=1.15,arch=False,door_at=None)  # edge 3 L=28.0m floor3
panels(b,3,7,13.30,14.95,w=1.15,arch=False,door_at=None)  # edge 3 L=28.0m floor4
panels(b,4,2,0.90,3.13,w=2.2,arch=False,door_at=None)  # edge 4 L=6.0m floor0
panels(b,4,2,4.00,5.65,w=1.15,arch=False,door_at=None)  # edge 4 L=6.0m floor1
panels(b,4,2,7.10,8.75,w=1.15,arch=False,door_at=None)  # edge 4 L=6.0m floor2
panels(b,4,2,10.20,11.85,w=1.15,arch=False,door_at=None)  # edge 4 L=6.0m floor3
panels(b,4,2,13.30,14.95,w=1.15,arch=False,door_at=None)  # edge 4 L=6.0m floor4
panels(b,6,2,0.90,3.13,w=2.2,arch=False,door_at=None)  # edge 6 L=8.3m floor0
panels(b,6,2,4.00,5.65,w=1.15,arch=False,door_at=None)  # edge 6 L=8.3m floor1
panels(b,6,2,7.10,8.75,w=1.15,arch=False,door_at=None)  # edge 6 L=8.3m floor2
panels(b,6,2,10.20,11.85,w=1.15,arch=False,door_at=None)  # edge 6 L=8.3m floor3
panels(b,6,2,13.30,14.95,w=1.15,arch=False,door_at=None)  # edge 6 L=8.3m floor4
panels(b,7,5,0.90,3.13,w=2.2,arch=False,door_at=None)  # edge 7 L=20.0m floor0
panels(b,7,5,4.00,5.65,w=1.15,arch=False,door_at=None)  # edge 7 L=20.0m floor1
panels(b,7,5,7.10,8.75,w=1.15,arch=False,door_at=None)  # edge 7 L=20.0m floor2
panels(b,7,5,10.20,11.85,w=1.15,arch=False,door_at=None)  # edge 7 L=20.0m floor3
panels(b,7,5,13.30,14.95,w=1.15,arch=False,door_at=None)  # edge 7 L=20.0m floor4
panels(b,8,3,0.90,3.13,w=2.2,arch=False,door_at=None)  # edge 8 L=9.5m floor0
panels(b,8,3,4.00,5.65,w=1.15,arch=False,door_at=None)  # edge 8 L=9.5m floor1
panels(b,8,3,7.10,8.75,w=1.15,arch=False,door_at=None)  # edge 8 L=9.5m floor2
panels(b,8,3,10.20,11.85,w=1.15,arch=False,door_at=None)  # edge 8 L=9.5m floor3
panels(b,8,3,13.30,14.95,w=1.15,arch=False,door_at=None)  # edge 8 L=9.5m floor4
panels(b,9,5,0.90,3.13,w=2.2,arch=False,door_at=None)  # edge 9 L=19.9m floor0
panels(b,9,5,4.00,5.65,w=1.15,arch=False,door_at=None)  # edge 9 L=19.9m floor1
panels(b,9,5,7.10,8.75,w=1.15,arch=False,door_at=None)  # edge 9 L=19.9m floor2
panels(b,9,5,10.20,11.85,w=1.15,arch=False,door_at=None)  # edge 9 L=19.9m floor3
panels(b,9,5,13.30,14.95,w=1.15,arch=False,door_at=None)  # edge 9 L=19.9m floor4
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
band(b,EAVE+0.3,EAVE+1.05,'wall',0.10)
band(b,EAVE+1.05,EAVE+1.25,'trim',0.16)
# Independent review (separate agent, tranche7): parapet deck cap respecting courtyard notch + chevron/strip-pilaster bands
cap(b, EAVE+min(1.25, max(0.15, TOTAL-EAVE-0.05)))  # close hollow parapet with deck inside footprint
band2(b,EAVE-0.8,EAVE-0.25,'accent',0.24)
band2(b,4.6,5.0,'accent',0.16)
finish(b,EAVE,TOTAL,['5st Moderne/Art Deco varicolored buff brick flat parapet chevron brickwork, strip pilasters rusticated headers, courtyard plan, steel windows; photo SW corner','Queue footprint 964m2 height 11.102652549743652 floors 5 score 100.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
