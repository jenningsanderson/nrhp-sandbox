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
 {'gersId':'417e6cd9-0e28-48bb-a8fe-e0fd1b6d7c9e','version':1,
  'outline':[[-122.6438813,45.5234883],[-122.6438819,45.5233933],[-122.6436484,45.5233925],[-122.6436478,45.5234876],[-122.6438813,45.5234883]]},
]
footprints.use(FOOTPRINTS, name='Groat--Gates House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000062'; AZ=45
# Groat--Gates House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Queen Anne-Eastlake 2.5st shiplap, steep hip +3 pinwheel gables, east front, wrap porch SE, 2st slanted bays, fishscale gables, 2 massive chimneys; photos S+E/E
# Footprint rooted: queue area 193m2 height 13.6 floors 3 score 75.9 front edge 2 (normal 0deg) GERS 417e6cd9-0e28-48bb-a8fe-e0fd1b6d7c9e
b=B(REF,wall=(0.85, 0.82, 0.74),roof=(0.25, 0.23, 0.22),trim=(0.4, 0.34, 0.28),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=7.0; TOTAL=11.2; FRONT=2
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,1.82,-1.06,17.49,10.09,EAVE,TOTAL,over=0.38,yaw=-0.005,ridge_frac=0.38)  # hip roof longest-edge axis -0deg
panels(b,0,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=10.5m floor0
panels(b,0,3,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=10.5m floor1
panels(b,1,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=18.2m floor0
panels(b,1,5,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=18.2m floor1
panels(b,2,3,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 2 L=10.5m floor0
panels(b,2,3,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=10.5m floor1
panels(b,3,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=18.2m floor0
panels(b,3,5,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=18.2m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.5,0.65); b.box('trim',_x,_y,3.64,3.86,min(L*0.55,6.0),1.3,yaw=fyaw)  # balcony slab
_x,_y=_fp(0.5,1.25); b.box('accent',_x,_y,3.86,4.69,min(L*0.55,6.0),0.09,yaw=fyaw)  # balcony rail
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,7.00,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,3.15,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,4.06,6.10,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.33,-1.1); dormer(b,_x,_y,7.35,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 1
_x,_y=_fp(0.67,-1.1); dormer(b,_x,_y,7.35,w=1.15,d=1.5,h=1.1,yaw=fyaw+math.pi)  # dormer 2
b.chimney(-3.28-b.cx,-1.03-b.cy,12.05)  # chimney 1 on ridge
b.chimney(6.92-b.cx,-1.08-b.cy,12.05)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): wrap porch and pinwheel gable weak; columned wrap porch + front gablet added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.86,h=3.3,depth=2.4,ncols=6); gablet(b,FRONT,t=0.25,w=2.8,h0=5.4,h=TOTAL-0.4)

finish(b,EAVE,TOTAL,['Queen Anne-Eastlake 2.5st shiplap, steep hip +3 pinwheel gables, east front, wrap porch SE, 2st slanted bays, fishscale gables, 2 massive chimneys; photos S+E/E','Queue footprint 193m2 height 13.6 floors 3 score 75.9 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 13.6')
