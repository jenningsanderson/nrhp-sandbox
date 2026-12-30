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
 {'gersId':'65166a53-f97d-4248-a03c-de531d5c6528','version':2,
  'outline':[[-123.0470205,44.9250835],[-123.0470612,44.9250575],[-123.0471291,44.9250595],[-123.0471365,44.9249344],[-123.0470509,44.9249319],[-123.0470483,44.9249755],[-123.0470183,44.9249746],[-123.0470173,44.9249926],[-123.0469783,44.9249914],[-123.0469769,44.9250165],[-123.046878,44.9250797],[-123.0469349,44.9251243],[-123.0470107,44.9250759],[-123.0470205,44.9250835]]},
]
footprints.use(FOOTPRINTS, name='Pierce, Edgar T., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='97000136'; AZ=225
# Pierce, Edgar T., House, Salem - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): French Renaissance painted brick 2st oblique wings 45deg, high hip roofs dormers, central octagonal entry tower tent roof, polygonal bay, tall corbelled chimneys; photos front/side
# Footprint rooted: queue area 203m2 height 6.509922981262207 floors None score 75.0 front edge 2 (normal 180deg) GERS 65166a53-f97d-4248-a03c-de531d5c6528
b=B(REF,wall=(0.78, 0.68, 0.56),roof=(0.42, 0.38, 0.36),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.8; TOTAL=11.4; FRONT=2
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,1.11,0.14,18.70,17.00,EAVE,TOTAL,over=0.38,yaw=1.529,ridge_frac=0.38)  # hip roof longest-edge axis 88deg
panels(b,0,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=4.3m floor0
panels(b,0,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=4.3m floor1
panels(b,1,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=5.4m floor0
panels(b,1,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=5.4m floor1
panels(b,2,4,0.85,2.55,w=1.05,arch=False,door_at=2,doors=None)  # edge 2 L=13.8m floor0
panels(b,2,4,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=13.8m floor1
panels(b,3,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=6.8m floor0
panels(b,3,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=6.8m floor1
panels(b,4,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=4.8m floor0
panels(b,4,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=4.8m floor1
panels(b,7,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=3.1m floor0
panels(b,7,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=3.1m floor1
panels(b,8,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=2.8m floor0
panels(b,8,1,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=2.8m floor1
panels(b,9,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=10.5m floor0
panels(b,9,3,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=10.5m floor1
panels(b,10,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=6.7m floor0
panels(b,10,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 10 L=6.7m floor1
panels(b,11,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 11 L=8.0m floor0
panels(b,11,2,4.25,5.95,w=1.05,arch=False,door_at=None,doors=None)  # edge 11 L=8.0m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,6.80,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,3.06,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,3.94,5.90,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.82,0.7); prism(b,_x,_y,1.9,0,9.60,mat='wall',n=8)  # entry/round tower
_x,_y=_fp(0.82,0.7); cone(b,_x,_y,2.25,9.60,12.00,mat='roof',n=8)  # conical tower roof
_x,_y=_fp(0.82,2.45); b.box('glass',_x,_y,6.80,8.60,0.9,0.18,yaw=fyaw)
_x,_y=_fp(0.33,-1.1); dormer(b,_x,_y,7.15,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 1
_x,_y=_fp(0.67,-1.1); dormer(b,_x,_y,7.15,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 2
b.chimney(0.88-b.cx,-5.31-b.cy,12.25)  # chimney 1 on ridge
b.chimney(1.34-b.cx,5.59-b.cy,12.25)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): central octagonal entry tower flattened; octagonal turret with tent spire + arched entry added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
_x,_y=_fp(0.5,0.7); turret(b,_x,_y,r=2.05,h=EAVE+1.1,spire=TOTAL-EAVE-0.4,n=8); arch_front(b,FRONT,t=0.5,w=2.4,h1=5.4)

finish(b,EAVE,TOTAL,['French Renaissance painted brick 2st oblique wings 45deg, high hip roofs dormers, central octagonal entry tower tent roof, polygonal bay, tall corbelled chimneys; photos front/side','Queue footprint 203m2 height 6.509922981262207 floors None score 75.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 6.509922981262207')
