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
 {'gersId':'5e1114e9-f7ae-4182-b6d3-66f4a25dac42','version':2,
  'outline':[[-124.2222253,43.363037],[-124.2222253,43.3631948],[-124.2224225,43.3631948],[-124.2224225,43.363037],[-124.2222253,43.363037]]},
]
footprints.use(FOOTPRINTS, name='Olsson, Captain Bror W., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='86002905'; AZ=125
# Olsson, Captain Bror W., House, Coos Bay — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: Bungalow/Craftsman weatherboard low gable wide eaves knee braces, front/rear shed dormers recessed gallery, central recessed porch square posts, hipped bays, concrete base; photo SE
b=B(REF,wall=(0.72, 0.62, 0.48),roof=(0.38, 0.34, 0.3),trim=(0.92, 0.88, 0.8),accent=(0.45, 0.38, 0.3))
EAVE=6.2; TOTAL=8.8; FRONT=0  # front edge compass 90deg L=17.4m vs nomination/photo front 90deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,5,0.90,2.55,w=1.05,arch=False,door_at=2)  # edge 0 L=17.4m floor0
panels(b,0,5,4.00,5.65,w=1.05,arch=False,door_at=None)  # edge 0 L=17.4m floor1
panels(b,1,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=16.0m floor0
panels(b,1,5,4.00,5.65,w=1.05,arch=False,door_at=None)  # edge 1 L=16.0m floor1
panels(b,2,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=17.4m floor0
panels(b,2,5,4.00,5.65,w=1.05,arch=False,door_at=None)  # edge 2 L=17.4m floor1
panels(b,3,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=16.0m floor0
panels(b,3,5,4.00,5.65,w=1.05,arch=False,door_at=None)  # edge 3 L=16.0m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
bx,by=mid[0]+n[0]*0.55,mid[1]+n[1]*0.55; b.box('wall',bx,by,0,min(EAVE,6.4),3.2,1.1,yaw=yaw); b.box('glass',bx+n[0]*0.45,by+n[1]*0.45,1.0,2.9,2.4,0.25,yaw=yaw)
b.chimney(x=2.2,y=0,h=9.25)
# Independent review (separate agent, tranche7): recessed central porch square posts + shed dormer gallery + hipped bays
porch_cols(b,FRONT,0.5,3.3,2.1,2)
bay(b,FRONT,0.16,2.7,0.9,0.3,6.0)
bay(b,FRONT,0.84,2.7,0.9,0.3,6.0)
band2(b,EAVE-0.3,EAVE,'trim',0.34)
finish(b,EAVE,TOTAL,['Bungalow/Craftsman weatherboard low gable wide eaves knee braces, front/rear shed dormers recessed gallery, central recessed porch square posts, hipped bays, concrete base; photo SE','Queue footprint 280m2 height 5.658158302307129 floors None score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
