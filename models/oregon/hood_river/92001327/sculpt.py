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
 {'gersId':'c174b28d-ceab-469c-98e1-b0302d751671','version':4,
  'outline':[[-121.5959302,45.5187556],[-121.5959676,45.5189098],[-121.596114,45.5188923],[-121.5960956,45.5188167],[-121.5960532,45.5188217],[-121.5960342,45.5187432],[-121.5959302,45.5187556]]},
]
footprints.use(FOOTPRINTS, name='Ries--Thompson House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='92001327'; AZ=135
# Ries--Thompson House, Parkdale - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Queen Anne cottage 1st 40x36ft+woodshed in footprint, intersecting metal gables, shiplap, pedimented shingle gable ends, wrap hip porch N+E, cutaway bay north, 2 chimneys; photos historic/W/N
# Footprint rooted: queue area 172m2 height 2.241931200027466 floors None score 75.1 front edge 1 (normal 90deg) GERS c174b28d-ceab-469c-98e1-b0302d751671
b=B(REF,wall=(0.58, 0.5, 0.42),roof=(0.72, 0.72, 0.7),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=3.6; TOTAL=6.6; FRONT=1
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-0.33,1.15,16.27,10.89,EAVE,TOTAL,axis='x',over=0.38,yaw=-1.401)  # main gable longest-edge axis -80deg
gable_prism(b,-0.33,1.15,6.02,7.62,EAVE-0.15,TOTAL-0.95,axis='x',over=0.32,yaw=0.170)  # cross gable
panels(b,0,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=17.3m floor0
panels(b,1,3,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 1 L=11.6m floor0
panels(b,2,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=8.5m floor0
panels(b,3,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=3.4m floor0
panels(b,4,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=8.8m floor0
panels(b,5,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=8.2m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.20,depth=1.9)  # front porch/portico
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,3.60,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,1.62,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,2.09,2.70,1.0,0.18,yaw=fyaw)
b.chimney(-1.15-b.cx,5.93-b.cy,7.45)  # chimney 1 on ridge
b.chimney(0.49-b.cx,-3.63-b.cy,7.45)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): wrap hip porch token-sized; full columned wrap porch added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.92,h=3.0,depth=2.35,ncols=6)

finish(b,EAVE,TOTAL,['Queen Anne cottage 1st 40x36ft+woodshed in footprint, intersecting metal gables, shiplap, pedimented shingle gable ends, wrap hip porch N+E, cutaway bay north, 2 chimneys; photos historic/W/N','Queue footprint 172m2 height 2.241931200027466 floors None score 75.1 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 2.241931200027466')
