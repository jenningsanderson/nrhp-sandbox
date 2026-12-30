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
 {'gersId':'ff40bf61-e4b0-4f43-8df3-e30964a22554','version':1,
  'outline':[[-122.6642454,45.5398841],[-122.6644567,45.5398847],[-122.6644575,45.5397482],[-122.6642463,45.5397476],[-122.6642454,45.5398841]]},
]
footprints.use(FOOTPRINTS, name='Leutgert, Henry C., Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='99000642'; AZ=315
# Leutgert, Henry C., Building, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Craftsman Foursquare apartments 2st clapboard, hip roof large dormer 4 windows, front porch+balcony boxed columns cross balustrade, 4 doors abreast, paired windows; photos front/side/rear
# Footprint rooted: queue area 250m2 height 11.1 floors 3 score 75.2 front edge 2 (normal -90deg) GERS ff40bf61-e4b0-4f43-8df3-e30964a22554
b=B(REF,wall=(0.85, 0.82, 0.74),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=7.0; TOTAL=9.6; FRONT=2
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,-1.65,-1.50,15.82,14.49,EAVE,TOTAL,over=0.38,yaw=-0.004,ridge_frac=0.5)  # hip roof longest-edge axis -0deg
panels(b,0,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=16.5m floor0
panels(b,0,5,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=16.5m floor1
panels(b,1,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=15.1m floor0
panels(b,1,4,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=15.1m floor1
panels(b,2,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=[0, 1, 2, 3])  # edge 2 L=16.5m floor0
panels(b,2,5,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=16.5m floor1
panels(b,3,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=15.1m floor0
panels(b,3,4,4.35,6.05,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=15.1m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.8,h=3.20,depth=2.0)  # lower porch tier
_x,_y=_fp(0.5,1.0); b.box('roof',_x,_y,3.64,3.89,L*0.8,2.0,yaw=fyaw)  # upper balcony deck
for _t in (0.14,0.5,0.86):
 _x,_y=_fp(_t,1.85); b.box('trim',_x,_y,3.64,6.70,0.18,0.18)  # balcony posts
_x,_y=_fp(0.5,-1.6); b.box('wall',_x,_y,7.15,8.35,min(L*0.62,8.0),1.7,yaw=fyaw)  # long shed/hip dormer
_x,_y=_fp(0.5,-0.68); b.box('glass',_x,_y,7.45,8.10,min(L*0.54,7.0),0.16,yaw=fyaw)
_x,_y=_fp(0.5,-1.6); b.box('roof',_x,_y,8.35,8.58,min(L*0.68,8.6),2.1,yaw=fyaw)
b.chimney(-6.27-b.cx,-1.48-b.cy,10.45)  # chimney 1 on ridge
# Independent review (tranche18, separate agent, did not sculpt): front porch/balcony and large dormer weak; two-tier porch/balcony + front gablet dormer added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.9,h=3.3,depth=2.4,ncols=6); porch_cols(b,FRONT,width_frac=0.9,h=6.45,depth=1.8,ncols=6); gablet(b,FRONT,t=0.5,w=4.2,h0=6.3,h=TOTAL-0.2)

finish(b,EAVE,TOTAL,['Craftsman Foursquare apartments 2st clapboard, hip roof large dormer 4 windows, front porch+balcony boxed columns cross balustrade, 4 doors abreast, paired windows; photos front/side/rear','Queue footprint 250m2 height 11.1 floors 3 score 75.2 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 11.1')
