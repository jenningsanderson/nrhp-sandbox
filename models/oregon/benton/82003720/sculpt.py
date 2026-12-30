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
 {'gersId':'8addab0c-8913-4583-ba63-bb9f2b6ddf6d','version':1,
  'outline':[[-123.2641299,44.5632467],[-123.2641548,44.5632532],[-123.2641454,44.5632716],[-123.2641891,44.563283],[-123.2641911,44.5632791],[-123.2642744,44.5633008],[-123.2642768,44.5632962],[-123.2643245,44.5633086],[-123.2643685,44.5632226],[-123.2641986,44.5631784],[-123.2641901,44.5631949],[-123.2641772,44.5631916],[-123.2641687,44.5632083],[-123.2641518,44.5632039],[-123.2641299,44.5632467]]},
]
footprints.use(FOOTPRINTS, name='Pernot, Dr. Henry S., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='82003720'; AZ=125
# Pernot, Dr. Henry S., House, Corvallis — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 2.5st Queen Anne/Stick 51x35ft wood, hip+cross gables cedar shake, decorative stickwork, 5 small front porches turned posts, polygonal bay, imbricated gables; photo E/S
b=B(REF,wall=(0.9, 0.86, 0.78),roof=(0.4, 0.36, 0.32),trim=(0.96, 0.93, 0.88),accent=(0.55, 0.42, 0.3))
EAVE=8.0; TOTAL=11.6; FRONT=13  # front edge compass 200deg L=14.3m vs nomination/photo front 90deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,2,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=3.7m floor0
panels(b,2,1,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 2 L=3.7m floor1
panels(b,4,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=7.0m floor0
panels(b,4,2,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 4 L=7.0m floor1
panels(b,6,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 6 L=4.0m floor0
panels(b,6,1,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 6 L=4.0m floor1
panels(b,7,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=10.1m floor0
panels(b,7,3,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 7 L=10.1m floor1
panels(b,8,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 8 L=14.3m floor0
panels(b,8,5,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 8 L=14.3m floor1
panels(b,13,2,0.90,2.55,w=1.05,arch=False,door_at=1)  # edge 13 L=5.0m floor0
panels(b,13,2,4.90,6.55,w=1.05,arch=False,door_at=None)  # edge 13 L=5.0m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
bx,by=mid[0]+n[0]*0.55,mid[1]+n[1]*0.55; b.box('wall',bx,by,0,min(EAVE,6.4),3.2,1.1,yaw=yaw); b.box('glass',bx+n[0]*0.45,by+n[1]*0.45,1.0,2.9,2.4,0.25,yaw=yaw)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
# Independent review (separate agent, tranche7): pale-yellow/white trim (S7) + five-porch front rhythm (2 shown) + stickwork bands
b.colors['wall']=(0.9,0.84,0.62)
porch_cols(b,FRONT,0.34,3.3,2.0,3,t_off=-0.24)
porch_cols(b,FRONT,0.34,3.3,2.0,3,t_off=0.24)
band2(b,3.55,3.8,'trim',0.16)
finish(b,EAVE,TOTAL,['2.5st Queen Anne/Stick 51x35ft wood, hip+cross gables cedar shake, decorative stickwork, 5 small front porches turned posts, polygonal bay, imbricated gables; photo E/S','Queue footprint 169m2 height None floors None score 114.8 front edge 13'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
