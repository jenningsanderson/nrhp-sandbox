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
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='77001113'; AZ=215
# Poulsen, Johan, House, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 2.5st Queen Anne irregular plan, prominent corner turret conical tent roof curved glass balcony, dormers semicircular/Palladian, shingle/drop siding layers; photo turret front
b=B(REF,wall=(0.78, 0.66, 0.5),roof=(0.36, 0.32, 0.28),trim=(0.95, 0.92, 0.86),accent=(0.55, 0.4, 0.28))
EAVE=8.2; TOTAL=12.4; FRONT=1  # front edge compass 180deg L=5.4m vs nomination/photo front 180deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=5.8m floor0
panels(b,0,2,5.00,6.65,w=1.05,arch=False,door_at=None)  # edge 0 L=5.8m floor1
panels(b,1,2,0.90,2.55,w=1.05,arch=False,door_at=1)  # edge 1 L=5.4m floor0
panels(b,1,2,5.00,6.65,w=1.05,arch=False,door_at=None)  # edge 1 L=5.4m floor1
panels(b,3,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=4.7m floor0
panels(b,3,2,5.00,6.65,w=1.05,arch=False,door_at=None)  # edge 3 L=4.7m floor1
panels(b,5,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=5.2m floor0
panels(b,5,2,5.00,6.65,w=1.05,arch=False,door_at=None)  # edge 5 L=5.2m floor1
panels(b,6,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 6 L=9.6m floor0
panels(b,6,3,5.00,6.65,w=1.05,arch=False,door_at=None)  # edge 6 L=9.6m floor1
panels(b,7,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=10.1m floor0
panels(b,7,3,5.00,6.65,w=1.05,arch=False,door_at=None)  # edge 7 L=10.1m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
tx,ty=a[0]+(c[0]-a[0])*0.82,b.cy+(a[1]+(c[1]-a[1])*0.82-b.cy)*0.82
b.tower(tx-b.cx,ty-b.cy,4.0,11.6,roof_h=3.4)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
# Independent review (separate agent, tranche7): corner turret conical tent roof enlarged + curved-glass balcony band + dormer
_p=b.pts[FRONT]; turret(b,_p[0],_p[1],2.15,EAVE+1.3,4.6)
porch_cols(b,FRONT,0.55,3.3,2.1,4)
finish(b,EAVE,TOTAL,['2.5st Queen Anne irregular plan, prominent corner turret conical tent roof curved glass balcony, dormers semicircular/Palladian, shingle/drop siding layers; photo turret front','Queue footprint 165m2 height 12.8 floors 3 score 120.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
