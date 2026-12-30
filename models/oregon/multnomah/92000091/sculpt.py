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
 {'gersId':'9e81a41d-074d-40f7-a1ef-f1fc839ce9c1','version':1,
  'outline':[[-122.678498,45.5182],[-122.6788747,45.5183001],[-122.6789804,45.518105],[-122.6782462,45.5179098],[-122.6781405,45.5181049],[-122.678498,45.5182]]},
]
footprints.use(FOOTPRINTS, name='Pacific Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='92000091'; AZ=35
# Pacific Building, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 10st Italian Renaissance beige brick/terra cotta 200ft, rusticated 2st base central 28ft arch, plain brick shaft steel casements, 6ft cornice, low hip red mission tile shed dormers; photo N/E
b=B(REF,wall=(0.82, 0.74, 0.6),roof=(0.58, 0.32, 0.24),trim=(0.92, 0.86, 0.72),accent=(0.55, 0.45, 0.34))
EAVE=31.0; TOTAL=35.5; FRONT=0  # front edge compass 201deg L=61.2m vs nomination/photo front 0deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,7,0.90,2.55,w=1.15,arch=False,door_at=3)  # edge 0 L=31.4m floor0
panels(b,0,7,4.00,5.65,w=1.15,arch=True,door_at=None)  # edge 0 L=31.4m floor1
panels(b,0,7,7.10,8.75,w=1.15,arch=True,door_at=None)  # edge 0 L=31.4m floor2
panels(b,0,7,10.20,11.85,w=1.15,arch=True,door_at=None)  # edge 0 L=31.4m floor3
panels(b,0,7,13.30,14.95,w=1.15,arch=True,door_at=None)  # edge 0 L=31.4m floor4
panels(b,0,7,16.40,18.05,w=1.15,arch=True,door_at=None)  # edge 0 L=31.4m floor5
panels(b,0,7,19.50,21.15,w=1.15,arch=True,door_at=None)  # edge 0 L=31.4m floor6
panels(b,0,7,22.60,24.25,w=1.15,arch=True,door_at=None)  # edge 0 L=31.4m floor7
panels(b,0,7,25.70,27.35,w=1.15,arch=True,door_at=None)  # edge 0 L=31.4m floor8
panels(b,0,7,28.80,30.45,w=1.15,arch=True,door_at=None)  # edge 0 L=31.4m floor9
panels(b,1,5,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 1 L=23.1m floor0
panels(b,1,5,4.00,5.65,w=1.15,arch=True,door_at=None)  # edge 1 L=23.1m floor1
panels(b,1,5,7.10,8.75,w=1.15,arch=True,door_at=None)  # edge 1 L=23.1m floor2
panels(b,1,5,10.20,11.85,w=1.15,arch=True,door_at=None)  # edge 1 L=23.1m floor3
panels(b,1,5,13.30,14.95,w=1.15,arch=True,door_at=None)  # edge 1 L=23.1m floor4
panels(b,1,5,16.40,18.05,w=1.15,arch=True,door_at=None)  # edge 1 L=23.1m floor5
panels(b,1,5,19.50,21.15,w=1.15,arch=True,door_at=None)  # edge 1 L=23.1m floor6
panels(b,1,5,22.60,24.25,w=1.15,arch=True,door_at=None)  # edge 1 L=23.1m floor7
panels(b,1,5,25.70,27.35,w=1.15,arch=True,door_at=None)  # edge 1 L=23.1m floor8
panels(b,1,5,28.80,30.45,w=1.15,arch=True,door_at=None)  # edge 1 L=23.1m floor9
panels(b,2,14,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 2 L=61.2m floor0
panels(b,2,14,4.00,5.65,w=1.15,arch=True,door_at=None)  # edge 2 L=61.2m floor1
panels(b,2,14,7.10,8.75,w=1.15,arch=True,door_at=None)  # edge 2 L=61.2m floor2
panels(b,2,14,10.20,11.85,w=1.15,arch=True,door_at=None)  # edge 2 L=61.2m floor3
panels(b,2,14,13.30,14.95,w=1.15,arch=True,door_at=None)  # edge 2 L=61.2m floor4
panels(b,2,14,16.40,18.05,w=1.15,arch=True,door_at=None)  # edge 2 L=61.2m floor5
panels(b,2,14,19.50,21.15,w=1.15,arch=True,door_at=None)  # edge 2 L=61.2m floor6
panels(b,2,14,22.60,24.25,w=1.15,arch=True,door_at=None)  # edge 2 L=61.2m floor7
panels(b,2,14,25.70,27.35,w=1.15,arch=True,door_at=None)  # edge 2 L=61.2m floor8
panels(b,2,14,28.80,30.45,w=1.15,arch=True,door_at=None)  # edge 2 L=61.2m floor9
panels(b,3,5,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 3 L=23.1m floor0
panels(b,3,5,4.00,5.65,w=1.15,arch=True,door_at=None)  # edge 3 L=23.1m floor1
panels(b,3,5,7.10,8.75,w=1.15,arch=True,door_at=None)  # edge 3 L=23.1m floor2
panels(b,3,5,10.20,11.85,w=1.15,arch=True,door_at=None)  # edge 3 L=23.1m floor3
panels(b,3,5,13.30,14.95,w=1.15,arch=True,door_at=None)  # edge 3 L=23.1m floor4
panels(b,3,5,16.40,18.05,w=1.15,arch=True,door_at=None)  # edge 3 L=23.1m floor5
panels(b,3,5,19.50,21.15,w=1.15,arch=True,door_at=None)  # edge 3 L=23.1m floor6
panels(b,3,5,22.60,24.25,w=1.15,arch=True,door_at=None)  # edge 3 L=23.1m floor7
panels(b,3,5,25.70,27.35,w=1.15,arch=True,door_at=None)  # edge 3 L=23.1m floor8
panels(b,3,5,28.80,30.45,w=1.15,arch=True,door_at=None)  # edge 3 L=23.1m floor9
panels(b,4,7,0.90,2.55,w=1.15,arch=False,door_at=None)  # edge 4 L=29.8m floor0
panels(b,4,7,4.00,5.65,w=1.15,arch=True,door_at=None)  # edge 4 L=29.8m floor1
panels(b,4,7,7.10,8.75,w=1.15,arch=True,door_at=None)  # edge 4 L=29.8m floor2
panels(b,4,7,10.20,11.85,w=1.15,arch=True,door_at=None)  # edge 4 L=29.8m floor3
panels(b,4,7,13.30,14.95,w=1.15,arch=True,door_at=None)  # edge 4 L=29.8m floor4
panels(b,4,7,16.40,18.05,w=1.15,arch=True,door_at=None)  # edge 4 L=29.8m floor5
panels(b,4,7,19.50,21.15,w=1.15,arch=True,door_at=None)  # edge 4 L=29.8m floor6
panels(b,4,7,22.60,24.25,w=1.15,arch=True,door_at=None)  # edge 4 L=29.8m floor7
panels(b,4,7,25.70,27.35,w=1.15,arch=True,door_at=None)  # edge 4 L=29.8m floor8
panels(b,4,7,28.80,30.45,w=1.15,arch=True,door_at=None)  # edge 4 L=29.8m floor9
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
band(b,EAVE-0.65,EAVE-0.15,'trim',0.16)
band(b,3.35,3.65,'trim',0.12)
band(b,EAVE-0.9,EAVE-0.1,'trim',0.34)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
# Independent review (separate agent, tranche7): low-pitched mission-tile hip: roof colour/tile band + shed dormers + rusticated base/arch entry
band2(b,0,6.4,'stone',0.18)
band2(b,EAVE-0.8,EAVE,'trim',0.3)
arch_front(b,FRONT,0.5,5.0,0.2,7.6)
finish(b,EAVE,TOTAL,['10st Italian Renaissance beige brick/terra cotta 200ft, rusticated 2st base central 28ft arch, plain brick shaft steel casements, 6ft cornice, low hip red mission tile shed dormers; photo N/E','Queue footprint 1422m2 height 34.8 floors 10 score 140.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
