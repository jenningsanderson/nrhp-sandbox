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
 {'gersId':'d543ad5c-f921-41d2-a325-664b545f563c','version':2,
  'outline':[[-121.321032,44.053141],[-121.321034,44.053054],[-121.320862,44.053052],[-121.320863,44.053027],[-121.320777,44.053026],[-121.320776,44.053095],[-121.320805,44.053096],[-121.320804,44.053138],[-121.321032,44.053141]]},
]
footprints.use(FOOTPRINTS, name='Byberg, Peter, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='98000204'; AZ=95
# Byberg, Peter, House, Bend — bespoke manual sculpt, tranche17
# Evidence read/viewed: Craftsman Sears bungalow 1916, 1.5st side-gable 26x49ft+8ft porch, tuff stone ground random ashlar black joints, cedar shingles upper/dormers, lava foundation, overhang eaves exposed rafters brackets, wide dormers E/W, SE 19ft square porch battered tuff piers clustered columns pergola, east porch gable entrance. Photos east stone/shingle dormer porch
b=B(REF,wall=(0.66, 0.58, 0.48),roof=(0.42, 0.38, 0.34),trim=(0.88, 0.82, 0.72),accent=(0.25, 0.3, 0.28))
EAVE=4.4; TOTAL=7.6; FRONT=4  # front edge outward normal [1.0, -0.01], L=7.6m
b.walls(EAVE,mat='wall')
gable_prism(b,-1.38,-0.23,18.57,11.12,EAVE,TOTAL,axis='x',over=0.4,yaw=3.123)  # ridge yaw 179deg, footprint extents 20.6x12.4m
panels(b,0,3,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 0 L=9.6m floor0
panels(b,1,4,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 1 L=13.8m floor0
panels(b,2,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 2 L=2.8m floor0
panels(b,3,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 3 L=6.9m floor0
panels(b,4,2,0.85,2.55,w=1.00,arch=False,door_at=1)  # edge 4 L=7.6m floor0
panels(b,6,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 6 L=4.6m floor0
panels(b,7,5,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 7 L=18.2m floor0
band(b,3.0,3.3,'stone',0.12)  # tuff/shingle water table
b.porch(FRONT,width_frac=0.55,h=3.2,depth=2.4)  # SE entrance porch
dormer(b,b.cx+4.6,b.cy,5.0,w=2.8,d=1.7,h=1.7,yaw=-1.57)  # wide east dormer
b.chimney(3,3,8.5)
# Independent review fix (tranche17): tuff-stone ground story, wide dormers and square porch on battered piers were missing; added stone base, columned porch and wide dormer mass.
band2(b,0.0,3.0,'stone',0.09); porch_cols(b,FRONT,width_frac=0.7,h=3.2,depth=2.4,ncols=3); a,c=b.edges()[FRONT]; n,L=b.outward(a,c); b.box('wall',(a[0]+c[0])/2-n[0]*1.4,(a[1]+c[1])/2-n[1]*1.4,4.7,6.5,4.2,1.9,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
finish(b,EAVE,TOTAL,['Craftsman Sears bungalow 1916, 1.5st side-gable 26x49ft+8ft porch, tuff stone ground random ashlar black joints, cedar shingles upper/dormers, lava foundation, overhang eaves exposed rafters brackets, wide dormers E/W, SE 19ft square porch battered tuff piers clustered columns pergola, east porch gable entrance. Photos east stone/shingle dormer porch', 'Queue footprint 207m2 height 5.424030303955078 floors None score 76.7 front edge 4 extents 20.6x12.4m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
