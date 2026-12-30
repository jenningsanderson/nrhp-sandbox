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
 {'gersId':'c2ce5500-fb09-4b1a-9955-db79221959f6','version':1,
  'outline':[[-122.6221994,45.5024531],[-122.6222,45.5024638],[-122.6223338,45.5024648],[-122.6223345,45.5023825],[-122.6223038,45.5023824],[-122.6223041,45.5023403],[-122.62224,45.5023402],[-122.622239,45.5023706],[-122.6222279,45.5023709],[-122.6222287,45.5023836],[-122.6221911,45.5023838],[-122.622191,45.5024533],[-122.6221994,45.5024531]]},
]
footprints.use(FOOTPRINTS, name='Kendall, Joseph, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='79002134'; AZ=135
# Kendall, Joseph, House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Romanesque/Queen Anne 3st brick 35x45ft stone trim, square turret front corner, round stair bay, arched openings, round-column porch; photos N+W 1889/1909
# Footprint rooted: queue area 125m2 height 10.5 floors 2 score 76.3 front edge 1 (normal 90deg) GERS c2ce5500-fb09-4b1a-9955-db79221959f6
b=B(REF,wall=(0.48, 0.28, 0.22),roof=(0.25, 0.23, 0.22),trim=(0.72, 0.66, 0.56),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=9.0; TOTAL=12.6; FRONT=1
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,-1.34,-0.13,10.78,13.19,EAVE,TOTAL,over=0.38,yaw=-0.011,ridge_frac=0.5)  # hip roof longest-edge axis -1deg
panels(b,1,3,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 1 L=10.4m floor0
panels(b,1,3,3.85,5.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=10.4m floor1
panels(b,1,3,6.85,8.55,w=1.05,arch=True,door_at=None,doors=None)  # edge 1 L=10.4m floor2
panels(b,2,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=9.1m floor0
panels(b,2,3,3.85,5.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=9.1m floor1
panels(b,2,3,6.85,8.55,w=1.05,arch=True,door_at=None,doors=None)  # edge 2 L=9.1m floor2
panels(b,4,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=4.7m floor0
panels(b,4,1,3.85,5.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=4.7m floor1
panels(b,4,1,6.85,8.55,w=1.05,arch=True,door_at=None,doors=None)  # edge 4 L=4.7m floor2
panels(b,5,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=5.0m floor0
panels(b,5,1,3.85,5.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=5.0m floor1
panels(b,5,1,6.85,8.55,w=1.05,arch=True,door_at=None,doors=None)  # edge 5 L=5.0m floor2
panels(b,6,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=3.4m floor0
panels(b,6,1,3.85,5.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=3.4m floor1
panels(b,6,1,6.85,8.55,w=1.05,arch=True,door_at=None,doors=None)  # edge 6 L=3.4m floor2
panels(b,9,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=2.9m floor0
panels(b,9,1,3.85,5.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=2.9m floor1
panels(b,9,1,6.85,8.55,w=1.05,arch=True,door_at=None,doors=None)  # edge 9 L=2.9m floor2
panels(b,10,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=7.7m floor0
panels(b,10,2,3.85,5.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=7.7m floor1
panels(b,10,2,6.85,8.55,w=1.05,arch=True,door_at=None,doors=None)  # edge 10 L=7.7m floor2
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.55,0,9.00,mat='wall',n=12)  # round/polygonal bay
_x,_y=_fp(0.74,1.95); b.box('glass',_x,_y,1.1,4.05,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.95); b.box('glass',_x,_y,5.22,8.10,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,0.55); cone(b,_x,_y,1.8,9.00,12.60,mat='roof',n=12)  # bay cap
_x,_y=_fp(0.82,0.9); b.box('wall',_x,_y,0,11.40,3.0,3.0,yaw=fyaw)  # square/bell/windmill tower
_x,_y=_fp(0.82,0.9); cone(b,_x,_y,2.3,11.40,13.20,mat='roof',n=4,phase=fyaw)  # tower pyramid cap
_x,_y=_fp(0.82,2.35); b.box('glass',_x,_y,8.60,10.60,1.1,0.18,yaw=fyaw)
# Independent review (tranche18, separate agent, did not sculpt): square front-corner turret barely read; turret shaft raised to near ridge with conical cap at front corner
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
_x,_y=_fp(0.88,0.4); b.box('wall',_x,_y,0,TOTAL-0.4,3.0,3.0,yaw=_fyaw); cone(b,_x,_y,2.3,TOTAL-0.4,TOTAL+0.7)

finish(b,EAVE,TOTAL,['Romanesque/Queen Anne 3st brick 35x45ft stone trim, square turret front corner, round stair bay, arched openings, round-column porch; photos N+W 1889/1909','Queue footprint 125m2 height 10.5 floors 2 score 76.3 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 10.5')
