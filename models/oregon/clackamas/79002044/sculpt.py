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
 {'gersId':'ded9351d-5636-40ee-aac0-65674a997776','version':1,
  'outline':[[-122.6088629,45.3534976],[-122.6088198,45.3535411],[-122.6088436,45.3535528],[-122.6088135,45.3535824],[-122.6089047,45.3536287],[-122.6089874,45.3535478],[-122.6088942,45.353501],[-122.6088867,45.353509],[-122.6088629,45.3534976]]},
]
footprints.use(FOOTPRINTS, name='Milne, James, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='79002044'; AZ=125
# Milne, James, House, Oregon City — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: Gothic Revival steep gable central gablet lancet casement, central entry porch bracketed deck turned balusters, pedimented architraves, bay/hip porch; photo front
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.38, 0.36, 0.34),trim=(0.96, 0.94, 0.9),accent=(0.4, 0.35, 0.3))
EAVE=6.2; TOTAL=9.6; FRONT=3  # front edge compass 36deg L=8.8m vs nomination/photo front 90deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=5.9m floor0
panels(b,0,2,4.00,5.65,w=1.05,arch=False,door_at=None)  # edge 0 L=5.9m floor1
panels(b,2,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=4.0m floor0
panels(b,2,1,4.00,5.65,w=1.05,arch=False,door_at=None)  # edge 2 L=4.0m floor1
panels(b,3,3,0.90,2.55,w=1.05,arch=False,door_at=1)  # edge 3 L=8.8m floor0
panels(b,3,3,4.00,5.65,w=1.05,arch=False,door_at=None)  # edge 3 L=8.8m floor1
panels(b,4,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=11.0m floor0
panels(b,4,4,4.00,5.65,w=1.05,arch=False,door_at=None)  # edge 4 L=11.0m floor1
panels(b,5,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=8.9m floor0
panels(b,5,3,4.00,5.65,w=1.05,arch=False,door_at=None)  # edge 5 L=8.9m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
bx,by=mid[0]+n[0]*0.55,mid[1]+n[1]*0.55; b.box('wall',bx,by,0,min(EAVE,6.4),3.2,1.1,yaw=yaw); b.box('glass',bx+n[0]*0.45,by+n[1]*0.45,1.0,2.9,2.4,0.25,yaw=yaw)
b.chimney(x=1.9,y=0,h=10.049999999999999)
dormer(b,mid[0]-n[0]*1.2,mid[1]-n[1]*1.2,EAVE+0.7,w=1.0,d=1.4,h=1.7,yaw=yaw)
# Independent review (separate agent, tranche7): central gablet lancet + bracketed entry porch (S7/photo)
gablet(b,FRONT,0.5,2.4,EAVE-0.6,TOTAL+0.15)
porch_cols(b,FRONT,0.42,2.9,1.9,2)
finish(b,EAVE,TOTAL,['Gothic Revival steep gable central gablet lancet casement, central entry porch bracketed deck turned balusters, pedimented architraves, bay/hip porch; photo front','Queue footprint 111m2 height 6.4 floors None score 100.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
