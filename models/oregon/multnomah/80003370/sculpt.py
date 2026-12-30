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
 {'gersId':'a0ca969a-6275-4a7c-9ad5-aaad943fb5bc','version':2,
  'outline':[[-122.7120065,45.5756791],[-122.7120062,45.5757482],[-122.7121777,45.57575],[-122.7121849,45.5755862],[-122.7119951,45.575584],[-122.7119952,45.5756789],[-122.7120065,45.5756791]]},
]
footprints.use(FOOTPRINTS, name='Mock, John, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='80003370'; AZ=215
# Mock, John, House, Portland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 2.5st Queen Anne 39.5x54ft clapboard 1st/shingle 2nd cross bellcast gable wood shingles, swept+bellcast front dormers, 2 brick chimneys, full veranda turned posts+balcony; photo S front
b=B(REF,wall=(0.93, 0.91, 0.86),roof=(0.4, 0.34, 0.28),trim=(0.97, 0.95, 0.92),accent=(0.55, 0.45, 0.35))
EAVE=7.6; TOTAL=11.4; FRONT=3  # front edge compass 181deg L=14.8m vs nomination/photo front 180deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=7.6m floor0
panels(b,0,3,4.70,6.35,w=1.05,arch=False,door_at=None)  # edge 0 L=7.6m floor1
panels(b,1,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 1 L=13.4m floor0
panels(b,1,4,4.70,6.35,w=1.05,arch=False,door_at=None)  # edge 1 L=13.4m floor1
panels(b,2,6,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=18.1m floor0
panels(b,2,6,4.70,6.35,w=1.05,arch=False,door_at=None)  # edge 2 L=18.1m floor1
panels(b,3,5,0.90,2.55,w=1.05,arch=False,door_at=2)  # edge 3 L=14.8m floor0
panels(b,3,5,4.70,6.35,w=1.05,arch=False,door_at=None)  # edge 3 L=14.8m floor1
panels(b,4,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=10.5m floor0
panels(b,4,3,4.70,6.35,w=1.05,arch=False,door_at=None)  # edge 4 L=10.5m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.88,h=3.2,depth=2.4)
band(b,3.2,3.55,'trim',0.06)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
b.chimney(x=2.1,y=0,h=11.85)
b.porch(FRONT,width_frac=0.30,h=6.3,depth=1.6)
# Independent review (separate agent, tranche7): full front veranda + 2nd-floor balcony, swept dormer emphasis
porch_cols(b,FRONT,0.95,3.2,2.4,6)
porch_cols(b,FRONT,0.4,6.1,1.6,3,t_off=0.22)
finish(b,EAVE,TOTAL,['2.5st Queen Anne 39.5x54ft clapboard 1st/shingle 2nd cross bellcast gable wood shingles, swept+bellcast front dormers, 2 brick chimneys, full veranda turned posts+balcony; photo S front','Queue footprint 258m2 height 13.2 floors 3 score 117.8 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
