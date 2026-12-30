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
 {'gersId':'da8b5982-f603-4636-9a13-8129c05e5181','version':1,
  'outline':[[-122.7104809,45.5272318],[-122.7105403,45.5274705],[-122.7106124,45.5274623],[-122.7105994,45.5274146],[-122.710616,45.5274123],[-122.7106095,45.527387],[-122.7106164,45.5273868],[-122.7106049,45.5273401],[-122.7105966,45.5273412],[-122.7105931,45.5273236],[-122.710582,45.5273248],[-122.7105737,45.5272898],[-122.7105903,45.5272875],[-122.7105723,45.5272203],[-122.7104809,45.5272318]]},
]
footprints.use(FOOTPRINTS, name='Neuberger, Isaac, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='90001512'; AZ=225
# Neuberger, Isaac, House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Tudor 2.5st long narrow, brick 1st/half-timber stucco above, side hip-gable+3 gabled projections, west front, bow bay entry, square stair tower, corbelled chimney, garage south in footprint; photos W
# Footprint rooted: queue area 182m2 height 7.8 floors 2 score 75.7 front edge 12 (normal 180deg) GERS da8b5982-f603-4636-9a13-8129c05e5181
b=B(REF,wall=(0.82, 0.76, 0.64),roof=(0.25, 0.23, 0.22),trim=(0.38, 0.28, 0.2),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.6; TOTAL=10.2; FRONT=12
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,1.57,0.44,23.23,6.44,EAVE,TOTAL,axis='x',over=0.38,yaw=-1.397)  # gable ridge -80deg
panels(b,0,7,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=26.8m floor0
panels(b,0,7,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=26.8m floor1
panels(b,1,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=5.7m floor0
panels(b,1,2,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=5.7m floor1
panels(b,2,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=5.4m floor0
panels(b,2,1,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=5.4m floor1
panels(b,4,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=2.8m floor0
panels(b,4,1,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=2.8m floor1
panels(b,6,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=5.2m floor0
panels(b,6,1,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=5.2m floor1
panels(b,10,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=3.9m floor0
panels(b,10,1,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=3.9m floor1
panels(b,12,2,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 12 L=7.6m floor0
panels(b,12,2,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 12 L=7.6m floor1
panels(b,13,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 13 L=7.2m floor0
panels(b,13,2,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 13 L=7.2m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.55,0,6.60,mat='wall',n=12)  # round/polygonal bay
_x,_y=_fp(0.74,1.95); b.box('glass',_x,_y,1.1,2.97,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.95); b.box('glass',_x,_y,3.83,5.70,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,0.55); cone(b,_x,_y,1.8,6.60,10.20,mat='roof',n=12)  # bay cap
_x,_y=_fp(0.82,0.9); b.box('wall',_x,_y,0,9.00,3.0,3.0,yaw=fyaw)  # square/bell/windmill tower
_x,_y=_fp(0.82,0.9); cone(b,_x,_y,2.3,9.00,10.80,mat='roof',n=4,phase=fyaw)  # tower pyramid cap
_x,_y=_fp(0.82,2.35); b.box('glass',_x,_y,6.20,8.20,1.1,0.18,yaw=fyaw)
_x,_y=_fp(0.16,0.22); b.box('accent',_x,_y,0.05,2.5,3.4,0.22,yaw=fyaw)  # attached garage door
_x,_y=_fp(0.33,-1.1); dormer(b,_x,_y,6.95,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 1
_x,_y=_fp(0.67,-1.1); dormer(b,_x,_y,6.95,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 2
b.chimney(0.40-b.cx,7.11-b.cy,11.05)  # chimney 1 on ridge
# Independent review (tranche18, separate agent, did not sculpt): bow bay entry and stair tower weak; projecting bay + arched entry added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
bay(b,FRONT,t=0.5,w=3.2,depth=1.1,h0=0.3,h1=EAVE); arch_front(b,FRONT,t=0.5,w=2.6,h1=5.8)

finish(b,EAVE,TOTAL,['Tudor 2.5st long narrow, brick 1st/half-timber stucco above, side hip-gable+3 gabled projections, west front, bow bay entry, square stair tower, corbelled chimney, garage south in footprint; photos W','Queue footprint 182m2 height 7.8 floors 2 score 75.7 front edge 12'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 7.8')
