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
 {'gersId':'b8946eac-2a03-477b-b7d8-8694e052a5db','version':1,
  'outline':[[-122.7456251,45.4885921],[-122.7455068,45.4885603],[-122.7454777,45.488613],[-122.7455092,45.4886208],[-122.7454692,45.4886943],[-122.7454417,45.4886891],[-122.7454108,45.488747],[-122.7453655,45.4887354],[-122.7453599,45.4887427],[-122.7453308,45.4887959],[-122.7454097,45.4888172],[-122.7454478,45.4887456],[-122.7454714,45.4887517],[-122.7454369,45.4888168],[-122.7455039,45.4888342],[-122.7455384,45.4887682],[-122.7455463,45.4887703],[-122.7455718,45.4887238],[-122.745554,45.4887194],[-122.7455759,45.48868],[-122.7455897,45.4886833],[-122.7456115,45.4886442],[-122.7455977,45.4886408],[-122.7456251,45.4885921]]},
]
footprints.use(FOOTPRINTS, name='Michos, Thomas, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='91001552'; AZ=125
# Michos, Thomas, House, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: English Cottage/Elizabethan stucco long gable plan 90x45ft intersecting gabled wings, wood shingle roof, 2 front gable dormers, 3-sided bays, exterior chimney, multi-pane casements; photo aerial+front
b=B(REF,wall=(0.9, 0.86, 0.78),roof=(0.45, 0.32, 0.24),trim=(0.55, 0.25, 0.2),accent=(0.6, 0.3, 0.24))
EAVE=5.6; TOTAL=8.6; FRONT=3  # front edge compass 111deg L=8.7m vs nomination/photo front 90deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,3,0.90,2.52,w=1.05,arch=False,door_at=None)  # edge 0 L=9.9m floor0
panels(b,0,3,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 0 L=9.9m floor1
panels(b,1,2,0.90,2.52,w=1.05,arch=False,door_at=None)  # edge 1 L=6.3m floor0
panels(b,1,2,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 1 L=6.3m floor1
panels(b,2,1,0.90,2.52,w=1.05,arch=False,door_at=None)  # edge 2 L=2.6m floor0
panels(b,2,1,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 2 L=2.6m floor1
panels(b,3,3,0.90,2.52,w=1.05,arch=False,door_at=1)  # edge 3 L=8.7m floor0
panels(b,3,3,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 3 L=8.7m floor1
panels(b,5,2,0.90,2.52,w=1.05,arch=False,door_at=None)  # edge 5 L=6.8m floor0
panels(b,5,2,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 5 L=6.8m floor1
panels(b,6,1,0.90,2.52,w=1.05,arch=False,door_at=None)  # edge 6 L=3.8m floor0
panels(b,6,1,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 6 L=3.8m floor1
panels(b,8,2,0.90,2.52,w=1.05,arch=False,door_at=None)  # edge 8 L=6.3m floor0
panels(b,8,2,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 8 L=6.3m floor1
panels(b,9,2,0.90,2.52,w=1.05,arch=False,door_at=None)  # edge 9 L=6.6m floor0
panels(b,9,2,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 9 L=6.6m floor1
panels(b,10,2,0.90,2.52,w=1.05,arch=False,door_at=None)  # edge 10 L=8.5m floor0
panels(b,10,2,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 10 L=8.5m floor1
panels(b,12,2,0.90,2.52,w=1.05,arch=False,door_at=None)  # edge 12 L=7.7m floor0
panels(b,12,2,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 12 L=7.7m floor1
panels(b,13,2,0.90,2.52,w=1.05,arch=False,door_at=None)  # edge 13 L=5.6m floor0
panels(b,13,2,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 13 L=5.6m floor1
panels(b,14,2,0.90,2.52,w=1.05,arch=False,door_at=None)  # edge 14 L=7.8m floor0
panels(b,14,2,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 14 L=7.8m floor1
panels(b,16,2,0.90,2.52,w=1.05,arch=False,door_at=None)  # edge 16 L=5.5m floor0
panels(b,16,2,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 16 L=5.5m floor1
panels(b,18,1,0.90,2.52,w=1.05,arch=False,door_at=None)  # edge 18 L=4.7m floor0
panels(b,18,1,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 18 L=4.7m floor1
panels(b,20,1,0.90,2.52,w=1.05,arch=False,door_at=None)  # edge 20 L=4.6m floor0
panels(b,20,1,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 20 L=4.6m floor1
panels(b,22,2,0.90,2.52,w=1.05,arch=False,door_at=None)  # edge 22 L=5.8m floor0
panels(b,22,2,3.70,5.25,w=1.05,arch=False,door_at=None)  # edge 22 L=5.8m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
bx,by=mid[0]+n[0]*0.55,mid[1]+n[1]*0.55; b.box('wall',bx,by,0,min(EAVE,6.4),3.2,1.1,yaw=yaw); b.box('glass',bx+n[0]*0.45,by+n[1]*0.45,1.0,2.9,2.4,0.25,yaw=yaw)
b.chimney(x=3.2,y=0,h=9.049999999999999)
# Independent review (separate agent, tranche7): intersecting front gabled wings + conical bay roof; stucco/red sash accent
gablet(b,FRONT,0.28,3.2,EAVE-1.2,TOTAL+0.2)
gablet(b,FRONT,0.74,3.2,EAVE-1.2,TOTAL+0.2)
bay(b,FRONT,0.5,2.4,0.9,0.3,3.4)
finish(b,EAVE,TOTAL,['English Cottage/Elizabethan stucco long gable plan 90x45ft intersecting gabled wings, wood shingle roof, 2 front gable dormers, 3-sided bays, exterior chimney, multi-pane casements; photo aerial+front','Queue footprint 287m2 height 5.4 floors None score 100.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
