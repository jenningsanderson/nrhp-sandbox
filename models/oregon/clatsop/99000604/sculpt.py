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
 {'gersId':'4d509f9d-4f09-400f-8f89-d5016ef83659','version':2,
  'outline':[[-123.80472,46.1917598],[-123.8048621,46.1917635],[-123.8048716,46.1915892],[-123.804787,46.191587],[-123.8047858,46.1916086],[-123.8047283,46.1916071],[-123.80472,46.1917598]]},
]
footprints.use(FOOTPRINTS, name='Leinenweber, Christian, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='99000604'; AZ=315
# Leinenweber, Christian, House, Astoria - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Italianate 2st drop siding, shallow hip broad bracketed eaves, south front, full-height bays both ends, segmental-arch upper windows, porch; photos S
# Footprint rooted: queue area 202m2 height 7.28882360458374 floors None score 75.9 front edge 2 (normal -90deg) GERS 4d509f9d-4f09-400f-8f89-d5016ef83659
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=7.0; TOTAL=8.6; FRONT=2
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,-1.05,0.73,18.52,10.52,EAVE,TOTAL,over=0.38,yaw=1.533,ridge_frac=0.5)  # hip roof longest-edge axis 88deg
panels(b,0,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=11.0m floor0
panels(b,0,3,4.35,6.05,w=1.05,arch=True,door_at=None,doors=None)  # edge 0 L=11.0m floor1
panels(b,1,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=19.3m floor0
panels(b,1,5,4.35,6.05,w=1.05,arch=True,door_at=None,doors=None)  # edge 1 L=19.3m floor1
panels(b,2,2,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 2 L=6.5m floor0
panels(b,2,2,4.35,6.05,w=1.05,arch=True,door_at=None,doors=None)  # edge 2 L=6.5m floor1
panels(b,4,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=4.4m floor0
panels(b,4,1,4.35,6.05,w=1.05,arch=True,door_at=None,doors=None)  # edge 4 L=4.4m floor1
panels(b,5,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=16.9m floor0
panels(b,5,5,4.35,6.05,w=1.05,arch=True,door_at=None,doors=None)  # edge 5 L=16.9m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
band(b,6.55,6.82,'trim',0.10)  # cornice/stringcourse
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.22,0.55); prism(b,_x,_y,1.45,0,7.00,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.22,1.85); b.box('glass',_x,_y,1.05,3.15,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.22,1.85); b.box('glass',_x,_y,4.06,6.10,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.78,0.55); prism(b,_x,_y,1.45,0,7.00,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.78,1.85); b.box('glass',_x,_y,1.05,3.15,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.78,1.85); b.box('glass',_x,_y,4.06,6.10,1.0,0.18,yaw=fyaw)
# Independent review (tranche18, separate agent, did not sculpt): full-height end bays and porch missing; both end bays + central porch added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
bay(b,FRONT,t=0.14,w=2.6,depth=1.0,h0=0.3,h1=EAVE); bay(b,FRONT,t=0.86,w=2.6,depth=1.0,h0=0.3,h1=EAVE); porch_cols(b,FRONT,width_frac=0.48,h=3.2,depth=2.1,ncols=4)

finish(b,EAVE,TOTAL,['Italianate 2st drop siding, shallow hip broad bracketed eaves, south front, full-height bays both ends, segmental-arch upper windows, porch; photos S','Queue footprint 202m2 height 7.28882360458374 floors None score 75.9 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 7.28882360458374')
