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
 {'gersId':'7625e136-dcb3-4e11-be08-8da578415e7c','version':4,
  'outline':[[-123.2149839,42.9736501],[-123.2150141,42.9737388],[-123.2153474,42.9736779],[-123.2153172,42.9735892],[-123.2149839,42.9736501]]},
]
footprints.use(FOOTPRINTS, name='Weaver-Worthington Farmstead')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='84002996'; AZ=315
# Weaver-Worthington Farmstead, Canyonville - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Gothic Revival farmhouse 2st T-plan shiplap, five-gabled 12/12 cedar roof, central chimney, south porch+balcony (removed), kitchen+1977 flat addition; photos S 1915/1968
# Footprint rooted: queue area 284m2 height 1.142881155014038 floors None score 75.5 front edge 3 (normal -90deg) GERS 7625e136-dcb3-4e11-be08-8da578415e7c
# HELD: Footprint 284m2 plain 28x10.1m rectangle, Overture height 1.1m, vs T-plan house+kitchen/addition; clearly wrong/merged farm building, needs rematch
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.6; TOTAL=10.2; FRONT=3
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-2.96,0.31,26.32,9.50,EAVE,TOTAL,axis='x',over=0.38,yaw=0.243)  # main gable longest-edge axis 14deg
gable_prism(b,-2.96,0.31,5.26,12.32,EAVE-0.15,TOTAL-0.95,axis='x',over=0.32,yaw=1.814)  # cross gable
panels(b,0,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=10.1m floor0
panels(b,0,3,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=10.1m floor1
panels(b,1,7,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=28.0m floor0
panels(b,1,7,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=28.0m floor1
panels(b,2,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=10.1m floor0
panels(b,2,3,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=10.1m floor1
panels(b,3,7,0.85,2.55,w=1.05,arch=False,door_at=3,doors=None)  # edge 3 L=28.0m floor0
panels(b,3,7,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=28.0m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.5,0.65); b.box('trim',_x,_y,3.43,3.65,min(L*0.55,6.0),1.3,yaw=fyaw)  # balcony slab
_x,_y=_fp(0.5,1.25); b.box('accent',_x,_y,3.65,4.48,min(L*0.55,6.0),0.09,yaw=fyaw)  # balcony rail
b.chimney(-10.57-b.cx,-1.58-b.cy,11.05)  # chimney 1 on ridge
# Independent review (tranche18, separate agent, did not sculpt): held: south porch/balcony absent on merged rectangle; two-tier porch added, wrong-footprint hold retained
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.5,h=3.2,depth=2.3,ncols=6); porch_cols(b,FRONT,width_frac=0.5,h=6.1,depth=1.6,ncols=6)

finish(b,EAVE,TOTAL,['Gothic Revival farmhouse 2st T-plan shiplap, five-gabled 12/12 cedar roof, central chimney, south porch+balcony (removed), kitchen+1977 flat addition; photos S 1915/1968','Queue footprint 284m2 height 1.142881155014038 floors None score 75.5 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=True,held_reason='Footprint 284m2 plain 28x10.1m rectangle, Overture height 1.1m, vs T-plan house+kitchen/addition; clearly wrong/merged farm building, needs rematch',mismatch='footprint-wrong-rectangle',az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 1.142881155014038')
