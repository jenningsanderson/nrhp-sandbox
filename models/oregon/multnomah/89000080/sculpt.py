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
 {'gersId':'163bcab8-5b7a-41a0-9280-554e404e79a6','version':1,
  'outline':[[-122.6504304,45.5181843],[-122.6504311,45.5180693],[-122.6502817,45.5180688],[-122.650281,45.5181838],[-122.6504304,45.5181843]]},
]
footprints.use(FOOTPRINTS, name='Munsell, William O., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000080'; AZ=315
# Munsell, William O., House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Colonial/Craftsman 1.5st square weatherboard, hip roof 4 pedimented gable dormers cardinal, south full porch shed Doric columns, tripartite picture windows, polygonal bay west; photos S/W+S
# Footprint rooted: queue area 149m2 height 10.4 floors 2 score 75.1 front edge 1 (normal -90deg) GERS 163bcab8-5b7a-41a0-9280-554e404e79a6
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=4.2; TOTAL=8.8; FRONT=1
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,1.16,-1.28,12.21,11.19,EAVE,TOTAL,over=0.38,yaw=1.567,ridge_frac=0.5)  # hip roof longest-edge axis 90deg
panels(b,0,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=12.7m floor0
panels(b,1,3,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 1 L=11.7m floor0
panels(b,2,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=12.7m floor0
panels(b,3,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=11.7m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,4.20,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,1.89,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,2.44,3.30,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.20,-1.1); dormer(b,_x,_y,4.55,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 1
_x,_y=_fp(0.40,-1.1); dormer(b,_x,_y,4.55,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 2
_x,_y=_fp(0.60,-1.1); dormer(b,_x,_y,4.55,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 3
_x,_y=_fp(0.80,-1.1); dormer(b,_x,_y,4.55,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 4
b.chimney(1.14-b.cx,-4.84-b.cy,9.65)  # chimney 1 on ridge
b.chimney(1.18-b.cx,2.28-b.cy,9.65)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): full south porch token-sized; full columned porch + west polygonal bay added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.96,h=3.1,depth=2.45,ncols=6); bay(b,FRONT,t=0.88,w=2.7,depth=1.0,h0=0.3,h1=3.9)

finish(b,EAVE,TOTAL,['Colonial/Craftsman 1.5st square weatherboard, hip roof 4 pedimented gable dormers cardinal, south full porch shed Doric columns, tripartite picture windows, polygonal bay west; photos S/W+S','Queue footprint 149m2 height 10.4 floors 2 score 75.1 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 10.4')
