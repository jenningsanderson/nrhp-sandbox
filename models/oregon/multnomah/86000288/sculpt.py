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
 {'gersId':'4c2891c6-f594-434f-8bec-240165e0e390','version':1,
  'outline':[[-122.7014329,45.5075191],[-122.701404,45.5075228],[-122.701418,45.5076541],[-122.7016518,45.5076496],[-122.701651,45.5076277],[-122.7017109,45.5076234],[-122.7017227,45.5075825],[-122.7017098,45.5075373],[-122.7016608,45.5075366],[-122.7016601,45.5075179],[-122.7016022,45.507519],[-122.701597,45.5075003],[-122.7015547,45.5075011],[-122.7015572,45.5074509],[-122.7014659,45.5074526],[-122.7014633,45.5074997],[-122.7014329,45.5075191]]},
]
footprints.use(FOOTPRINTS, name='Ainsworth, Maud and Belle, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='86000288'; AZ=85
# Ainsworth, Maud and Belle, House, Portland — bespoke manual sculpt, tranche17
# Evidence read/viewed: Arts/Crafts Chalet 1907 Knighton, 2.5st wood frame, two enormous intersecting steep 45deg gables smaller dormer gables, shingled walls upper, lower faced red brick 1916 flared shingle bell, heavy brackets latticed windows, west 2st gabled bay recessed entrance porch brick piers segmental arches, polygonal bay, massive central brick chimney north gable, octagonal summer dining room. Photos west facade steep gables/brick lower
b=B(REF,wall=(0.62, 0.52, 0.42),roof=(0.3, 0.28, 0.26),trim=(0.88, 0.82, 0.72),accent=(0.52, 0.3, 0.24))
EAVE=6.8; TOTAL=11.4; FRONT=6  # front edge outward normal [-0.98, -0.2], L=5.1m
b.walls(EAVE,mat='wall')
gable_prism(b,0.55,1.00,18.26,16.40,EAVE,TOTAL,axis='x',over=0.4,yaw=-3.114)  # ridge yaw -178deg, footprint extents 24.7x22.2m
panels(b,0,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 0 L=2.3m floor0
panels(b,0,1,4.35,6.05,w=1.00,arch=False,door_at=None)  # edge 0 L=2.3m floor1
panels(b,1,4,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 1 L=14.6m floor0
panels(b,1,4,4.35,6.05,w=1.00,arch=False,door_at=None)  # edge 1 L=14.6m floor1
panels(b,2,5,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 2 L=18.2m floor0
panels(b,2,5,4.35,6.05,w=1.00,arch=False,door_at=None)  # edge 2 L=18.2m floor1
panels(b,3,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 3 L=2.4m floor0
panels(b,3,1,4.35,6.05,w=1.00,arch=False,door_at=None)  # edge 3 L=2.4m floor1
panels(b,4,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 4 L=4.7m floor0
panels(b,4,1,4.35,6.05,w=1.00,arch=False,door_at=None)  # edge 4 L=4.7m floor1
panels(b,5,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 5 L=4.6m floor0
panels(b,5,1,4.35,6.05,w=1.00,arch=False,door_at=None)  # edge 5 L=4.6m floor1
panels(b,6,1,0.85,2.55,w=1.00,arch=False,door_at=0)  # edge 6 L=5.1m floor0
panels(b,6,1,4.35,6.05,w=1.00,arch=False,door_at=None)  # edge 6 L=5.1m floor1
panels(b,7,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 7 L=3.8m floor0
panels(b,7,1,4.35,6.05,w=1.00,arch=False,door_at=None)  # edge 7 L=3.8m floor1
panels(b,9,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 9 L=4.5m floor0
panels(b,9,1,4.35,6.05,w=1.00,arch=False,door_at=None)  # edge 9 L=4.5m floor1
panels(b,11,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 11 L=3.3m floor0
panels(b,11,1,4.35,6.05,w=1.00,arch=False,door_at=None)  # edge 11 L=3.3m floor1
panels(b,12,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 12 L=5.6m floor0
panels(b,12,2,4.35,6.05,w=1.00,arch=False,door_at=None)  # edge 12 L=5.6m floor1
panels(b,13,2,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 13 L=7.1m floor0
panels(b,13,2,4.35,6.05,w=1.00,arch=False,door_at=None)  # edge 13 L=7.1m floor1
panels(b,14,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 14 L=5.2m floor0
panels(b,14,1,4.35,6.05,w=1.00,arch=False,door_at=None)  # edge 14 L=5.2m floor1
panels(b,15,1,0.85,2.55,w=1.00,arch=False,door_at=None)  # edge 15 L=3.2m floor0
panels(b,15,1,4.35,6.05,w=1.00,arch=False,door_at=None)  # edge 15 L=3.2m floor1
band(b,0.0,3.2,'accent',0.08)  # 1916 red brick lower facing
b.porch(FRONT,width_frac=0.36,h=3.4,depth=2.0)  # recessed west entrance porch
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); prism(b,a[0]+(c[0]-a[0])*0.78+n[0]*0.7,a[1]+(c[1]-a[1])*0.78+n[1]*0.7,1.8,0,6.4,mat='wall',n=6)  # polygonal bay
dormer(b,b.cx-4.5,b.cy+2.5,7.6,w=1.8,d=1.5,h=1.8,yaw=1.57)  # gabled dormer
b.chimney(0,4,12.2)  # massive central brick chimney
# Independent review fix (tranche17): two enormous intersecting steep gables read as one; added perpendicular cross-gable prism, arched recessed porch and enlarged chimney.
gable_prism(b,b.cx-2.0,b.cy,10.0,13.0,5.6,TOTAL-0.4,axis='y',over=0.35,yaw=0); arch_front(b,FRONT,t=0.5,w=2.2,h0=0.2,h1=4.2); chimney_at(b,b.cx,b.cy+4,12.6,s=1.3)
finish(b,EAVE,TOTAL,['Arts/Crafts Chalet 1907 Knighton, 2.5st wood frame, two enormous intersecting steep 45deg gables smaller dormer gables, shingled walls upper, lower faced red brick 1916 flared shingle bell, heavy brackets latticed windows, west 2st gabled bay recessed entrance porch brick piers segmental arches, polygonal bay, massive central brick chimney north gable, octagonal summer dining room. Photos west facade steep gables/brick lower', 'Queue footprint Nonem2 height None floors 2 score 76.5 front edge 6 extents 24.7x22.2m'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/form checked vs Overture height; see evidence')
