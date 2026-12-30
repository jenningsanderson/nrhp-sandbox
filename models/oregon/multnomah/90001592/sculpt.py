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
 {'gersId':'2d887407-7605-4e6a-a132-48d431b0fe71','version':1,
  'outline':[[-122.7139683,45.5359433],[-122.7139795,45.5360066],[-122.7139417,45.5360094],[-122.7139448,45.5360892],[-122.7141077,45.5360819],[-122.7141073,45.5360697],[-122.7141479,45.5360668],[-122.71415,45.5359705],[-122.7141267,45.535971],[-122.714125,45.535928],[-122.714029,45.5359319],[-122.7140293,45.5359401],[-122.7139683,45.5359433]]},
]
footprints.use(FOOTPRINTS, name='Morgan, Melinda E., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='90001592'; AZ=35
# Morgan, Melinda E., House, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 2.5st Colonial Revival/Queen Anne weatherboard steep hip hipped dormers, asymmetrical facade, 2st polygonal W bay, Tuscan porch columns, corbelled chimney; photo front
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.35, 0.33, 0.32),trim=(0.96, 0.94, 0.9),accent=(0.5, 0.42, 0.32))
EAVE=7.4; TOTAL=11.2; FRONT=3  # front edge compass 356deg L=12.7m vs nomination/photo front 0deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=7.1m floor0
panels(b,0,2,4.60,6.25,w=1.05,arch=False,door_at=None)  # edge 0 L=7.1m floor1
panels(b,1,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=3.0m floor0
panels(b,1,1,4.60,6.25,w=1.05,arch=False,door_at=None)  # edge 1 L=3.0m floor1
panels(b,2,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=8.8m floor0
panels(b,2,3,4.60,6.25,w=1.05,arch=False,door_at=None)  # edge 2 L=8.8m floor1
panels(b,3,4,0.90,2.55,w=1.05,arch=False,door_at=2)  # edge 3 L=12.7m floor0
panels(b,3,4,4.60,6.25,w=1.05,arch=False,door_at=None)  # edge 3 L=12.7m floor1
panels(b,5,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=3.2m floor0
panels(b,5,1,4.60,6.25,w=1.05,arch=False,door_at=None)  # edge 5 L=3.2m floor1
panels(b,6,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 6 L=10.6m floor0
panels(b,6,4,4.60,6.25,w=1.05,arch=False,door_at=None)  # edge 6 L=10.6m floor1
panels(b,8,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 8 L=4.8m floor0
panels(b,8,2,4.60,6.25,w=1.05,arch=False,door_at=None)  # edge 8 L=4.8m floor1
panels(b,9,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 9 L=7.5m floor0
panels(b,9,2,4.60,6.25,w=1.05,arch=False,door_at=None)  # edge 9 L=7.5m floor1
panels(b,11,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 11 L=4.8m floor0
panels(b,11,2,4.60,6.25,w=1.05,arch=False,door_at=None)  # edge 11 L=4.8m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
bx,by=mid[0]+n[0]*0.55,mid[1]+n[1]*0.55; b.box('wall',bx,by,0,min(EAVE,6.4),3.2,1.1,yaw=yaw); b.box('glass',bx+n[0]*0.45,by+n[1]*0.45,1.0,2.9,2.4,0.25,yaw=yaw)
b.chimney(x=2.3,y=0,h=11.649999999999999)
# Independent review (separate agent, tranche7): Tuscan-column porch, 2st polygonal bay, tall corbelled chimney
porch_cols(b,FRONT,0.62,3.4,2.3,4)
bay(b,FRONT,0.18,2.8,1.0,0.3,6.6)
chimney_at(b,b.cx+3.5,b.cy+2.0,TOTAL+1.6)
finish(b,EAVE,TOTAL,['2.5st Colonial Revival/Queen Anne weatherboard steep hip hipped dormers, asymmetrical facade, 2st polygonal W bay, Tuscan porch columns, corbelled chimney; photo front','Queue footprint 237m2 height 6.1 floors 2 score 100.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
