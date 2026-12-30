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
 {'gersId':'0bc48eea-6378-4dea-b640-0e951cbb559c','version':1,
  'outline':[[-122.6327989,45.4677254],[-122.6327997,45.4676021],[-122.6326551,45.4676016],[-122.6326543,45.467725],[-122.6327989,45.4677254]]},
]
footprints.use(FOOTPRINTS, name='Reinhart, Jacques and Amelia, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='85003081'; AZ=125
# Reinhart, Jacques and Amelia, House, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 2.5st Colonial Revival 47x30ft stucco/weatherboard steep Georgian hip, 3-bay facade Tuscan cluster portico Palladian window, wide pedimented dormer, E bays; photo E facade/interior
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.36, 0.34, 0.32),trim=(0.96, 0.94, 0.9),accent=(0.45, 0.5, 0.45))
EAVE=7.8; TOTAL=11.2; FRONT=2  # front edge compass 90deg L=13.6m vs nomination/photo front 90deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=13.6m floor0
panels(b,0,4,4.80,6.45,w=1.05,arch=False,door_at=None)  # edge 0 L=13.6m floor1
panels(b,1,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=11.3m floor0
panels(b,1,3,4.80,6.45,w=1.05,arch=False,door_at=None)  # edge 1 L=11.3m floor1
panels(b,2,4,0.90,2.55,w=1.05,arch=False,door_at=2)  # edge 2 L=13.6m floor0
panels(b,2,4,4.80,6.45,w=1.05,arch=False,door_at=None)  # edge 2 L=13.6m floor1
panels(b,3,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=11.3m floor0
panels(b,3,3,4.80,6.45,w=1.05,arch=False,door_at=None)  # edge 3 L=11.3m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.34,h=6.8,depth=2.6)
for s in (-0.13,0.13):
 x=mid[0]+(c[0]-a[0])*s+n[0]*1.9; y=mid[1]+(c[1]-a[1])*s+n[1]*1.9; b.box('trim',x,y,0,6.8,0.42,0.42)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
bx,by=mid[0]+n[0]*0.55,mid[1]+n[1]*0.55; b.box('wall',bx,by,0,min(EAVE,6.4),3.2,1.1,yaw=yaw); b.box('glass',bx+n[0]*0.45,by+n[1]*0.45,1.0,2.9,2.4,0.25,yaw=yaw)
# Independent review (separate agent, tranche7): Tuscan cluster portico w/ upper deck + wide pedimented dormer + Palladian window
porch_cols(b,FRONT,0.52,3.6,2.3,4)
gablet(b,FRONT,0.5,4.2,EAVE-0.7,TOTAL+0.15)
arch_front(b,FRONT,0.5,2.2,4.4,7.2)
finish(b,EAVE,TOTAL,['2.5st Colonial Revival 47x30ft stucco/weatherboard steep Georgian hip, 3-bay facade Tuscan cluster portico Palladian window, wide pedimented dormer, E bays; photo E facade/interior','Queue footprint 155m2 height 11.5 floors 3 score 113.2 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
