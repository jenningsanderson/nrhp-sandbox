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
 {'gersId':'92c300a5-684d-45c1-bc8d-bdc0394d787a','version':2,
  'outline':[[-121.522911,45.708326],[-121.523136,45.708325],[-121.523137,45.708362],[-121.523217,45.708361],[-121.523216,45.708236],[-121.523141,45.708236],[-121.523141,45.708253],[-121.523002,45.708254],[-121.523001,45.70819],[-121.52291,45.708191],[-121.522911,45.708326]]},
]
footprints.use(FOOTPRINTS, name='Loomis, Robert and Mabel, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='90001599'; AZ=315
# Loomis, Robert and Mabel, House, Hood River - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Mediterranean 2st stucco, low hip roof, south front, casements in flat arches, 2st bay, iron balcony, garage east in footprint; photos S/W
# Footprint rooted: queue area 277m2 height 4.119353771209717 floors None score 76.2 front edge 6 (normal -90deg) GERS 92c300a5-684d-45c1-bc8d-bdc0394d787a
b=B(REF,wall=(0.88, 0.84, 0.74),roof=(0.55, 0.38, 0.28),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.3; TOTAL=8.1; FRONT=6
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,0.18,-0.24,22.82,18.32,EAVE,TOTAL,over=0.38,yaw=0.006,ridge_frac=0.5)  # hip roof longest-edge axis 0deg
panels(b,0,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=17.5m floor0
panels(b,0,5,4.00,5.70,w=1.05,arch=True,door_at=None,doors=None)  # edge 0 L=17.5m floor1
panels(b,1,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=4.1m floor0
panels(b,1,1,4.00,5.70,w=1.05,arch=True,door_at=None,doors=None)  # edge 1 L=4.1m floor1
panels(b,2,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=6.2m floor0
panels(b,2,2,4.00,5.70,w=1.05,arch=True,door_at=None,doors=None)  # edge 2 L=6.2m floor1
panels(b,3,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=13.8m floor0
panels(b,3,4,4.00,5.70,w=1.05,arch=True,door_at=None,doors=None)  # edge 3 L=13.8m floor1
panels(b,4,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=5.8m floor0
panels(b,4,2,4.00,5.70,w=1.05,arch=True,door_at=None,doors=None)  # edge 4 L=5.8m floor1
panels(b,6,3,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 6 L=10.8m floor0
panels(b,6,3,4.00,5.70,w=1.05,arch=True,door_at=None,doors=None)  # edge 6 L=10.8m floor1
panels(b,7,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=7.1m floor0
panels(b,7,2,4.00,5.70,w=1.05,arch=True,door_at=None,doors=None)  # edge 7 L=7.1m floor1
panels(b,8,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 8 L=7.1m floor0
panels(b,8,2,4.00,5.70,w=1.05,arch=True,door_at=None,doors=None)  # edge 8 L=7.1m floor1
panels(b,9,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 9 L=14.9m floor0
panels(b,9,4,4.00,5.70,w=1.05,arch=True,door_at=None,doors=None)  # edge 9 L=14.9m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
_x,_y=_fp(0.5,0.65); b.box('trim',_x,_y,3.28,3.50,min(L*0.55,6.0),1.3,yaw=fyaw)  # balcony slab
_x,_y=_fp(0.5,1.25); b.box('accent',_x,_y,3.50,4.33,min(L*0.55,6.0),0.09,yaw=fyaw)  # balcony rail
_x,_y=_fp(0.74,0.55); prism(b,_x,_y,1.45,0,6.30,mat='wall',n=6,phase=fyaw)  # polygonal bay
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,1.05,2.83,1.0,0.18,yaw=fyaw)
_x,_y=_fp(0.74,1.85); b.box('glass',_x,_y,3.65,5.40,1.0,0.18,yaw=fyaw)
b.chimney(-6.48-b.cx,-0.28-b.cy,8.95)  # chimney 1 on ridge
# Independent review (tranche18, separate agent, did not sculpt): two-storey bay and iron balcony absent; projecting bay + balcony porch added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
bay(b,FRONT,t=0.72,w=3.0,depth=1.0,h0=0.3,h1=EAVE); porch_cols(b,FRONT,width_frac=0.42,h=3.25,depth=1.25,ncols=4,t_off=-0.18)

finish(b,EAVE,TOTAL,['Mediterranean 2st stucco, low hip roof, south front, casements in flat arches, 2st bay, iron balcony, garage east in footprint; photos S/W','Queue footprint 277m2 height 4.119353771209717 floors None score 76.2 front edge 6'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 4.119353771209717')
