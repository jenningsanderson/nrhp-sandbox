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
 {'gersId':'5b160e5c-13bc-48ab-a988-5f402ddaf23d','version':2,
  'outline':[[-123.265496,44.5679777],[-123.2653526,44.5679391],[-123.2653294,44.5679827],[-123.2653171,44.5679793],[-123.2652981,44.5680151],[-123.2653306,44.5680239],[-123.2653107,44.5680615],[-123.2654302,44.5680937],[-123.2654464,44.5680631],[-123.2655058,44.5680791],[-123.2655091,44.568073],[-123.265535,44.56808],[-123.2655707,44.5680127],[-123.2655409,44.5680047],[-123.2655453,44.5679965],[-123.2654934,44.5679825],[-123.265496,44.5679777]]},
]
footprints.use(FOOTPRINTS, name='Kline, Lewis G., House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='81000475'; AZ=45
# Kline, Lewis G., House, Corvallis - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Italianate 2st shiplap 3118sqft, hip roof boxed cornice, east front, enclosed porch+balcony, tripartite bays, end chimneys; photos E+S/N
# Footprint rooted: queue area 228m2 height 5.485808372497559 floors None score 76.0 front edge 1 (normal 0deg) GERS 5b160e5c-13bc-48ab-a988-5f402ddaf23d
# HELD: Footprint 228m2/21.6x17.1m vs ~145m2 floorplate from 3118sqft/2st +porch; oversize merges rear mass, needs rematch
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.7; TOTAL=8.4; FRONT=1
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,1.08,0.67,17.41,11.96,EAVE,TOTAL,over=0.38,yaw=-0.359,ridge_frac=0.5)  # hip roof longest-edge axis -21deg
panels(b,0,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=12.1m floor0
panels(b,0,3,4.20,5.90,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=12.1m floor1
panels(b,1,1,0.85,2.55,w=1.05,arch=False,door_at=0,doors=None)  # edge 1 L=5.2m floor0
panels(b,1,1,4.20,5.90,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=5.2m floor1
panels(b,3,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=4.2m floor0
panels(b,3,1,4.20,5.90,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=4.2m floor1
panels(b,4,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=2.8m floor0
panels(b,4,1,4.20,5.90,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=2.8m floor1
panels(b,5,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=4.4m floor0
panels(b,5,1,4.20,5.90,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=4.4m floor1
panels(b,6,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=10.1m floor0
panels(b,6,3,4.20,5.90,w=1.05,arch=False,door_at=None,doors=None)  # edge 6 L=10.1m floor1
panels(b,7,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=3.6m floor0
panels(b,7,1,4.20,5.90,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=3.6m floor1
panels(b,8,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=5.0m floor0
panels(b,8,1,4.20,5.90,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=5.0m floor1
panels(b,11,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 11 L=8.0m floor0
panels(b,11,2,4.20,5.90,w=1.05,arch=False,door_at=None,doors=None)  # edge 11 L=8.0m floor1
panels(b,14,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 14 L=4.4m floor0
panels(b,14,1,4.20,5.90,w=1.05,arch=False,door_at=None,doors=None)  # edge 14 L=4.4m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.40,depth=1.9)  # front porch/portico
_x,_y=_fp(0.5,0.65); b.box('trim',_x,_y,3.48,3.70,min(L*0.55,6.0),1.3,yaw=fyaw)  # balcony slab
_x,_y=_fp(0.5,1.25); b.box('accent',_x,_y,3.70,4.53,min(L*0.55,6.0),0.09,yaw=fyaw)  # balcony rail
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,6.70,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,3.02,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,3.89,5.80,1.0,0.18,yaw=fyaw)
b.chimney(-3.67-b.cx,2.46-b.cy,9.25)  # chimney 1 on ridge
b.chimney(5.84-b.cx,-1.11-b.cy,9.25)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): held: enclosed porch/balcony token-sized; full columned porch + balcony band added, hold retained
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=1.5,h=3.2,depth=2.3,ncols=5); band2(b,3.2,3.5,'trim',0.16)

finish(b,EAVE,TOTAL,['Italianate 2st shiplap 3118sqft, hip roof boxed cornice, east front, enclosed porch+balcony, tripartite bays, end chimneys; photos E+S/N','Queue footprint 228m2 height 5.485808372497559 floors None score 76.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=True,held_reason='Footprint 228m2/21.6x17.1m vs ~145m2 floorplate from 3118sqft/2st +porch; oversize merges rear mass, needs rematch',mismatch='footprint-oversize-merged',az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 5.485808372497559')
