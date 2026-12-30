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
 {'gersId':'c4b17be0-fea6-45aa-9eb2-2271d67584cf','version':2,
  'outline':[[-123.2668636,44.5578715],[-123.2670639,44.5579231],[-123.2670828,44.5578857],[-123.2670235,44.5578705],[-123.2670566,44.5578054],[-123.2669156,44.5577691],[-123.2668636,44.5578715]]},
]
footprints.use(FOOTPRINTS, name='Taylor, Jack, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='81000470'; AZ=45
# Taylor, Jack, House, Corvallis - bespoke manual sculpt, tranche18
# Evidence read/viewed (nomination Text Section 7 + Photos): Concrete-block bungalow 1st ~35ft sq rock-faced block, hip overhang exposed rafters, wrap veranda E+N tapered Tuscan columns on block pedestals, beveled NE door; photos E+N
# Footprint rooted: queue area 166m2 height 4.252103328704834 floors None score 75.7 front edge 5 (normal 0deg) GERS c4b17be0-fea6-45aa-9eb2-2271d67584cf
b=B(REF,wall=(0.82, 0.78, 0.7),roof=(0.25, 0.23, 0.22),trim=(0.92, 0.9, 0.84),accent=(0.28,0.30,0.30))
b.colors['brick']=(0.50,0.30,0.22)
EAVE=3.5; TOTAL=5.6; FRONT=5
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.07)  # foundation course
hip_prism(b,-0.64,-1.18,16.22,11.57,EAVE,TOTAL,over=0.38,yaw=-0.345,ridge_frac=0.5)  # hip roof longest-edge axis -20deg
panels(b,0,5,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 0 L=16.9m floor0
panels(b,1,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 1 L=4.4m floor0
panels(b,2,1,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 2 L=5.0m floor0
panels(b,3,2,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 3 L=7.7m floor0
panels(b,4,3,0.85,2.55,w=1.05,arch=False,door_at=None,doors=None)  # edge 4 L=11.9m floor0
panels(b,5,3,0.85,2.55,w=1.05,arch=False,door_at=1,doors=None)  # edge 5 L=12.0m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); fyaw=math.atan2(c[1]-a[1],c[0]-a[0])
def _fp(t,off): return (a[0]+(c[0]-a[0])*t+n[0]*off, a[1]+(c[1]-a[1])*t+n[1]*off)
b.porch(FRONT,width_frac=0.72,h=3.10,depth=1.9)  # front porch/portico
b.chimney(-5.10-b.cx,0.42-b.cy,6.45)  # chimney 1 on ridge
# Independent review (tranche18, separate agent, did not sculpt): wrap veranda on block pedestals token-sized; full columned veranda added
from _oregon_review_helpers import *
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _fyaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(t,off): return (_a[0]+(_c[0]-_a[0])*t+_n[0]*off, _a[1]+(_c[1]-_a[1])*t+_n[1]*off)
porch_cols(b,FRONT,width_frac=0.96,h=3.1,depth=2.45,ncols=7); band2(b,0,0.7,'stone',0.16)

finish(b,EAVE,TOTAL,['Concrete-block bungalow 1st ~35ft sq rock-faced block, hip overhang exposed rafters, wrap veranda E+N tapered Tuscan columns on block pedestals, beveled NE door; photos E+N','Queue footprint 166m2 height 4.252103328704834 floors None score 75.7 front edge 5'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW; fine ornament represented by bands/blocks'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form checked vs Overture height 4.252103328704834')
