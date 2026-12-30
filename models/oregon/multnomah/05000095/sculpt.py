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
 {'gersId':'401d16be-0d7e-45b1-b058-b359a2b17be8','version':1,
  'outline':[[-122.7220653,45.5395513],[-122.7220443,45.5396565],[-122.7222318,45.5396754],[-122.7222459,45.5396085],[-122.7221969,45.5396026],[-122.7222028,45.5395751],[-122.7221678,45.5395719],[-122.7221688,45.5395621],[-122.7220653,45.5395513]]},
]
footprints.use(FOOTPRINTS, name='McDougall--Campbell House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='05000095'; AZ=45
# McDougall--Campbell House, Portland - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Arts&Crafts 2st square shingle 3046sqft, hip+3 jerkinhead gables E/W/S, east facade French doors+iron balcony, eyebrow dormer, 2 chimneys; photos street/front
# Footprint rooted: queue area 155m2 height 6.3 floors 2 score 75.7 front edge 0 (normal 0deg) GERS 401d16be-0d7e-45b1-b058-b359a2b17be8
b=B(REF,wall=(0.62, 0.55, 0.44),roof=(0.25, 0.23, 0.22),trim=(0.4, 0.32, 0.24),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=6.3; TOTAL=9.0; FRONT=0
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,0.43,2.04,14.24,11.27,EAVE,TOTAL,over=0.38,yaw=-0.142,ridge_frac=0.5)  # hip roof longest-edge axis -8deg
gable_prism(b,0.43,2.04,9.39,8.90,EAVE-0.1,TOTAL-0.4,axis='x',over=0.35,yaw=1.429)  # jerkinhead cross gable (approx)
panels(b,0,3,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 0 L=11.7m floor0
panels(b,0,3,4.00,5.70,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=11.7m floor1
panels(b,1,4,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=14.8m floor0
panels(b,1,4,4.00,5.70,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=14.8m floor1
panels(b,2,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=7.5m floor0
panels(b,2,2,4.00,5.70,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=7.5m floor1
panels(b,3,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=3.9m floor0
panels(b,3,1,4.00,5.70,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=3.9m floor1
panels(b,4,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=3.1m floor0
panels(b,4,1,4.00,5.70,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=3.1m floor1
panels(b,5,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=2.8m floor0
panels(b,5,1,4.00,5.70,w=1.05,arch=False,door_at=None,doors=None)  # edge 5 L=2.8m floor1
panels(b,7,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=8.2m floor0
panels(b,7,2,4.00,5.70,w=1.05,arch=False,door_at=None,doors=None)  # edge 7 L=8.2m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
_x,_y=_fp(0.5,0.65); b.box('trim',_x,_y,3.28,3.50,min(L*0.55,6.0),1.3,yaw=fyaw)  # balcony slab
_x,_y=_fp(0.5,1.25); b.box('accent',_x,_y,3.50,4.33,min(L*0.55,6.0),0.09,yaw=fyaw)  # balcony rail
b.chimney(-3.68-b.cx,2.62-b.cy,9.85)  # chimney 1 on ridge
b.chimney(4.54-b.cx,1.45-b.cy,9.85)  # chimney 2 on ridge
# Independent review (tranche18, separate agent, did not sculpt): iron balcony and eyebrow/gable dormer absent; balcony porch + front gablet added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.5,h=3.4,depth=1.3,ncols=4); gablet(b,FRONT,t=0.5,w=2.8,h0=5.2,h=TOTAL-0.3)

finish(b,EAVE,TOTAL,['Arts&Crafts 2st square shingle 3046sqft, hip+3 jerkinhead gables E/W/S, east facade French doors+iron balcony, eyebrow dormer, 2 chimneys; photos street/front','Queue footprint 155m2 height 6.3 floors 2 score 75.7 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 6.3')
