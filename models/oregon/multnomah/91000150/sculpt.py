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
 {'gersId':'d2736168-e682-4f39-b78e-b09db95ff0ab','version':1,
  'outline':[[-122.7098329,45.5256123],[-122.7098163,45.5256301],[-122.7097984,45.5256642],[-122.7098998,45.5257054],[-122.7099218,45.525678],[-122.7099586,45.5256382],[-122.7099694,45.5256204],[-122.709987,45.5256282],[-122.7100093,45.5256102],[-122.7099821,45.5256013],[-122.7099738,45.5255839],[-122.7100193,45.5255696],[-122.7099888,45.5255257],[-122.7099528,45.5255371],[-122.7099219,45.5254851],[-122.7098821,45.5254967],[-122.7098683,45.5254862],[-122.7098585,45.525481],[-122.7098298,45.5254829],[-122.7098147,45.5254912],[-122.7098076,45.5255049],[-122.70981,45.525517],[-122.7098181,45.5255276],[-122.709801,45.5255333],[-122.7098335,45.5255785],[-122.7098329,45.5256123]]},
]
footprints.use(FOOTPRINTS, name='Poole, Otho, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='91000150'; AZ=180
# Poole, Otho, House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Spanish Colonial Revival stucco butterfly plan, low hip clay tile, polygonal bays, iron balconies, arched leaded casements, bell tower, NW entry porch twisted columns; photos NW/entry
# Footprint rooted: queue area 261m2 height 9.3 floors 3 score 75.5 front edge 7 (normal 135deg) GERS d2736168-e682-4f39-b78e-b09db95ff0ab
b=B(REF,wall=(0.9, 0.85, 0.76),roof=(0.62, 0.36, 0.24),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=7.2; TOTAL=10.8; FRONT=7
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,0.58,1.68,17.04,18.98,EAVE,TOTAL,over=0.38,yaw=-0.523,ridge_frac=0.5)  # hip roof longest-edge axis -30deg
panels(b,1,1,0.85,2.10,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=4.0m floor0
panels(b,1,1,3.25,4.50,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=4.0m floor1
panels(b,1,1,5.65,6.90,w=1.05,arch=True,door_at=None,doors=None)  # edge 1 L=4.0m floor2
panels(b,2,3,0.85,2.10,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=9.1m floor0
panels(b,2,3,3.25,4.50,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=9.1m floor1
panels(b,2,3,5.65,6.90,w=1.05,arch=True,door_at=None,doors=None)  # edge 2 L=9.1m floor2
panels(b,3,1,0.85,2.10,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=3.5m floor0
panels(b,3,1,3.25,4.50,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=3.5m floor1
panels(b,3,1,5.65,6.90,w=1.05,arch=True,door_at=None,doors=None)  # edge 3 L=3.5m floor2
panels(b,4,1,0.85,2.10,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=5.3m floor0
panels(b,4,1,3.25,4.50,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=5.3m floor1
panels(b,4,1,5.65,6.90,w=1.05,arch=True,door_at=None,doors=None)  # edge 4 L=5.3m floor2
panels(b,7,1,0.85,2.10,w=1.05,arch=False,door_at=0,doors=None)  # edge 7 L=2.6m floor0
panels(b,7,1,3.25,4.50,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=2.6m floor1
panels(b,7,1,5.65,6.90,w=1.05,arch=True,door_at=None,doors=None)  # edge 7 L=2.6m floor2
panels(b,10,1,0.85,2.10,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=3.9m floor0
panels(b,10,1,3.25,4.50,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=3.9m floor1
panels(b,10,1,5.65,6.90,w=1.05,arch=True,door_at=None,doors=None)  # edge 10 L=3.9m floor2
panels(b,11,2,0.85,2.10,w=1.05,arch=False,door_at=None,doors=None)  # edge 11 L=5.4m floor0
panels(b,11,2,3.25,4.50,w=1.05,arch=False,door_at=None,doors=None)  # edge 11 L=5.4m floor1
panels(b,11,2,5.65,6.90,w=1.05,arch=True,door_at=None,doors=None)  # edge 11 L=5.4m floor2
panels(b,12,1,0.85,2.10,w=1.05,arch=False,door_at=None,doors=None)  # edge 12 L=3.1m floor0
panels(b,12,1,3.25,4.50,w=1.05,arch=False,door_at=None,doors=None)  # edge 12 L=3.1m floor1
panels(b,12,1,5.65,6.90,w=1.05,arch=True,door_at=None,doors=None)  # edge 12 L=3.1m floor2
panels(b,13,2,0.85,2.10,w=1.05,arch=False,door_at=None,doors=None)  # edge 13 L=6.2m floor0
panels(b,13,2,3.25,4.50,w=1.05,arch=False,door_at=None,doors=None)  # edge 13 L=6.2m floor1
panels(b,13,2,5.65,6.90,w=1.05,arch=True,door_at=None,doors=None)  # edge 13 L=6.2m floor2
panels(b,14,1,0.85,2.10,w=1.05,arch=False,door_at=None,doors=None)  # edge 14 L=3.4m floor0
panels(b,14,1,3.25,4.50,w=1.05,arch=False,door_at=None,doors=None)  # edge 14 L=3.4m floor1
panels(b,14,1,5.65,6.90,w=1.05,arch=True,door_at=None,doors=None)  # edge 14 L=3.4m floor2
panels(b,23,2,0.85,2.10,w=1.05,arch=False,door_at=None,doors=None)  # edge 23 L=5.6m floor0
panels(b,23,2,3.25,4.50,w=1.05,arch=False,door_at=None,doors=None)  # edge 23 L=5.6m floor1
panels(b,23,2,5.65,6.90,w=1.05,arch=True,door_at=None,doors=None)  # edge 23 L=5.6m floor2
panels(b,24,1,0.85,2.10,w=1.05,arch=False,door_at=None,doors=None)  # edge 24 L=3.7m floor0
panels(b,24,1,3.25,4.50,w=1.05,arch=False,door_at=None,doors=None)  # edge 24 L=3.7m floor1
panels(b,24,1,5.65,6.90,w=1.05,arch=True,door_at=None,doors=None)  # edge 24 L=3.7m floor2
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.5,0.65); b.box('trim',_x,_y,3.74,3.96,min(L*0.55,6.0),1.3,yaw=fyaw)  # balcony slab
_x,_y=_fp(0.5,1.25); b.box('accent',_x,_y,3.96,4.79,min(L*0.55,6.0),0.09,yaw=fyaw)  # balcony rail
_x,_y=_fp(0.5,0.9); b.box('wall',_x,_y,0,12.40,3.0,3.0,yaw=fyaw)  # square/bell/windmill tower
_x,_y=_fp(0.5,0.9); cone(b,_x,_y,2.3,12.40,14.20,mat='roof',n=4,phase=fyaw)  # tower pyramid cap
_x,_y=_fp(0.5,2.35); b.box('glass',_x,_y,9.60,11.60,1.1,0.18,yaw=fyaw)
# Independent review (tranche18, separate agent, did not sculpt): bell tower/campanile barely read; tower shaft raised above roof with tile cap at entry
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
_x,_y=_fp(0.5,0.6); b.box('wall',_x,_y,0,TOTAL+1.3,3.3,3.3,yaw=_fyaw); cone(b,_x,_y,2.6,TOTAL+1.3,TOTAL+2.4,mat='roof',n=4,phase=_fyaw+0.785)

finish(b,EAVE,TOTAL,['Spanish Colonial Revival stucco butterfly plan, low hip clay tile, polygonal bays, iron balconies, arched leaded casements, bell tower, NW entry porch twisted columns; photos NW/entry','Queue footprint 261m2 height 9.3 floors 3 score 75.5 front edge 7'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 9.3')
