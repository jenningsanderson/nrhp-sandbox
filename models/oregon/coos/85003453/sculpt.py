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
 {'gersId':'92fa0167-465a-4a55-8e8e-b38bebbb8286','version':1,
  'outline':[[-124.2751698,43.3942958],[-124.2752445,43.3943201],[-124.2752343,43.3943366],[-124.2753334,43.3943689],[-124.275391,43.3942754],[-124.2753173,43.3942514],[-124.2753254,43.3942383],[-124.2752253,43.3942057],[-124.2751698,43.3942958]]},
]
footprints.use(FOOTPRINTS, name='Tower, Maj. Morton, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='85003453'; AZ=315
# Tower, Maj. Morton, House, Coos Bay - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Stick/Eastlake 2st main block+1869 1st ell, steep gables shiplap, south front, 2st rectangular bay, offset hip porch scroll brackets, fishscale upper facade; photos S/SE
# Footprint rooted: queue area 176m2 height None floors None score 75.1 front edge 6 (normal -90deg) GERS 92fa0167-465a-4a55-8e8e-b38bebbb8286
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.25, 0.23, 0.22),trim=(0.3, 0.28, 0.26),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.6; TOTAL=9.8; FRONT=6
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
gable_prism(b,-0.93,-0.03,12.41,14.81,EAVE,TOTAL,axis='x',over=0.38,yaw=-1.990)  # gable ridge -114deg
panels(b,0,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=6.6m floor0
panels(b,0,2,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=6.6m floor1
panels(b,2,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=8.8m floor0
panels(b,2,2,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=8.8m floor1
panels(b,3,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=11.3m floor0
panels(b,3,3,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=11.3m floor1
panels(b,4,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=6.5m floor0
panels(b,4,2,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=6.5m floor1
panels(b,6,2,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 6 L=8.9m floor0
panels(b,6,2,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=8.9m floor1
panels(b,7,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=10.9m floor0
panels(b,7,3,4.15,5.85,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=10.9m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,6.60,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,2.97,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,3.83,5.70,1.0,0.18,yaw=fyaw)
b.chimney(-2.42-b.cx,-3.33-b.cy,10.65)  # chimney 1 on ridge
# Independent review (tranche18, separate agent, did not sculpt): offset hip porch and two-storey bay weak; offset columned porch + projecting bay added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.56,h=3.25,depth=2.25,ncols=4,t_off=-0.16); bay(b,FRONT,t=0.78,w=2.9,depth=1.0,h0=0.3,h1=EAVE)

finish(b,EAVE,TOTAL,['Stick/Eastlake 2st main block+1869 1st ell, steep gables shiplap, south front, 2st rectangular bay, offset hip porch scroll brackets, fishscale upper facade; photos S/SE','Queue footprint 176m2 height None floors None score 75.1 front edge 6'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height None')
