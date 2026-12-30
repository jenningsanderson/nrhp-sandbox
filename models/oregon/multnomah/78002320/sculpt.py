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
 {'gersId':'901a3b64-3b20-400a-9efd-6fd056043bc8','version':1,
  'outline':[[-122.6752412,45.5548846],[-122.6752234,45.5548732],[-122.6751795,45.554873],[-122.6751795,45.5548799],[-122.6750597,45.5548795],[-122.6750592,45.5549367],[-122.6750157,45.5549365],[-122.6750154,45.5549847],[-122.6750541,45.5549848],[-122.6750542,45.5549712],[-122.6752375,45.5549719],[-122.6752375,45.5549678],[-122.6753088,45.554968],[-122.6753095,45.5548849],[-122.6752412,45.5548846]]},
]
footprints.use(FOOTPRINTS, name='Palmer, John, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='78002320'; AZ=305
# Palmer, John, House, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 2.5st Queen Anne gable varied bays/porches 5 gable ends spindle patterns, shiplap+fancy shingles bracketed eaves, SW wrap veranda masonry base, stained glass; photo W
b=B(REF,wall=(0.86, 0.78, 0.62),roof=(0.38, 0.34, 0.3),trim=(0.96, 0.93, 0.87),accent=(0.55, 0.42, 0.3))
EAVE=8.0; TOTAL=11.8; FRONT=12  # front edge compass 270deg L=9.2m vs nomination/photo front 270deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,1,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=3.4m floor0
panels(b,1,1,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 1 L=3.4m floor1
panels(b,3,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=9.3m floor0
panels(b,3,3,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 3 L=9.3m floor1
panels(b,4,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=6.3m floor0
panels(b,4,2,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 4 L=6.3m floor1
panels(b,5,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=3.4m floor0
panels(b,5,1,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 5 L=3.4m floor1
panels(b,6,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 6 L=5.3m floor0
panels(b,6,2,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 6 L=5.3m floor1
panels(b,7,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=3.0m floor0
panels(b,7,1,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 7 L=3.0m floor1
panels(b,9,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 9 L=14.3m floor0
panels(b,9,5,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 9 L=14.3m floor1
panels(b,11,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 11 L=5.6m floor0
panels(b,11,2,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 11 L=5.6m floor1
panels(b,12,3,0.90,2.55,w=1.05,arch=False,door_at=1)  # edge 12 L=9.2m floor0
panels(b,12,3,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 12 L=9.2m floor1
panels(b,13,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 13 L=5.3m floor0
panels(b,13,2,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 13 L=5.3m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.88,h=3.2,depth=2.4)
band(b,3.2,3.55,'trim',0.06)
bx,by=mid[0]+n[0]*0.55,mid[1]+n[1]*0.55; b.box('wall',bx,by,0,min(EAVE,6.4),3.2,1.1,yaw=yaw); b.box('glass',bx+n[0]*0.45,by+n[1]*0.45,1.0,2.9,2.4,0.25,yaw=yaw)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
b.chimney(x=3.2,y=0,h=12.25)
# Independent review (separate agent, tranche7): wrap veranda SW + front gable spindle panel + bay
porch_cols(b,FRONT,0.85,3.3,2.3,6)
gablet(b,FRONT,0.5,3.0,EAVE-0.5,TOTAL+0.1)
bay(b,FRONT,0.85,2.5,0.9,0.3,6.2)
finish(b,EAVE,TOTAL,['2.5st Queen Anne gable varied bays/porches 5 gable ends spindle patterns, shiplap+fancy shingles bracketed eaves, SW wrap veranda masonry base, stained glass; photo W','Queue footprint 214m2 height 12.2 floors 3 score 118.1 front edge 12'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
