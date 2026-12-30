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
 {'gersId':'cef5ddd4-d134-4bb9-8b20-3d0ac780463d','version':3,
  'outline':[[-122.7173361,42.1955932],[-122.7173442,42.195571],[-122.7175467,42.1956116],[-122.7175913,42.1954894],[-122.7174388,42.1954588],[-122.7174152,42.1955236],[-122.7173002,42.1955006],[-122.7172989,42.1955043],[-122.7172064,42.1954857],[-122.7171854,42.1955431],[-122.7172829,42.1955627],[-122.7172761,42.1955812],[-122.7173361,42.1955932]]},
]
footprints.use(FOOTPRINTS, name='Perozzi, Domingo, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
from _oregon_review_helpers import *
REF='80003320'; AZ=50
# Perozzi, Domingo, House, Ashland — bespoke manual sculpt, tranche7
# Iteration2 vs render1/photo: window scale reduced, dormers seated on slope, chimney to ridge, flat-roof cap slab where footprint filled, turret enlarged, portico columns pulled in.
# Evidence read/viewed: 2st 30x45ft central hall, hip main roof small central front gable patterned shingles, inset 2-level front porches turned posts arcade, frieze; historic view. HELD footprint 314m2 vs 125m2 plan
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.38, 0.35, 0.32),trim=(0.96, 0.94, 0.9),accent=(0.55, 0.42, 0.3))
EAVE=7.8; TOTAL=10.4; FRONT=1  # front edge compass 15deg L=17.3m vs nomination/photo front 15deg
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,1,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 0 L=2.5m floor0
panels(b,0,1,4.80,6.45,w=1.05,arch=False,door_at=None)  # edge 0 L=2.5m floor1
panels(b,1,6,0.90,2.55,w=1.05,arch=False,door_at=3)  # edge 1 L=17.3m floor0
panels(b,1,6,4.80,6.45,w=1.05,arch=False,door_at=None)  # edge 1 L=17.3m floor1
panels(b,2,5,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 2 L=14.0m floor0
panels(b,2,5,4.80,6.45,w=1.05,arch=False,door_at=None)  # edge 2 L=14.0m floor1
panels(b,3,4,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 3 L=13.0m floor0
panels(b,3,4,4.80,6.45,w=1.05,arch=False,door_at=None)  # edge 3 L=13.0m floor1
panels(b,4,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 4 L=7.4m floor0
panels(b,4,2,4.80,6.45,w=1.05,arch=False,door_at=None)  # edge 4 L=7.4m floor1
panels(b,5,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 5 L=9.8m floor0
panels(b,5,3,4.80,6.45,w=1.05,arch=False,door_at=None)  # edge 5 L=9.8m floor1
panels(b,7,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 7 L=7.9m floor0
panels(b,7,3,4.80,6.45,w=1.05,arch=False,door_at=None)  # edge 7 L=7.9m floor1
panels(b,8,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 8 L=6.6m floor0
panels(b,8,2,4.80,6.45,w=1.05,arch=False,door_at=None)  # edge 8 L=6.6m floor1
panels(b,9,3,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 9 L=8.3m floor0
panels(b,9,3,4.80,6.45,w=1.05,arch=False,door_at=None)  # edge 9 L=8.3m floor1
panels(b,11,2,0.90,2.55,w=1.05,arch=False,door_at=None)  # edge 11 L=5.1m floor0
panels(b,11,2,4.80,6.45,w=1.05,arch=False,door_at=None)  # edge 11 L=5.1m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.porch(FRONT,width_frac=0.55,h=3.1,depth=2.0)
b.porch(FRONT,width_frac=0.30,h=6.3,depth=1.6)
for s in (-0.25,0.25):
 x=mid[0]+(c[0]-a[0])*s-n[0]*0.4; y=mid[1]+(c[1]-a[1])*s-n[1]*0.4; dormer(b,x,y,EAVE-0.45,w=1.15,d=1.4,h=1.15,yaw=yaw)
# Independent review (separate agent, tranche7): held confirmed: inset 2-level front porch arcade + central front gable
porch_cols(b,FRONT,0.5,3.2,2.0,2)
porch_cols(b,FRONT,0.5,6.0,1.7,2)
gablet(b,FRONT,0.5,3.2,EAVE-0.6,TOTAL+0.2)
finish(b,EAVE,TOTAL,['2st 30x45ft central hall, hip main roof small central front gable patterned shingles, inset 2-level front porches turned posts arcade, frieze; historic view. HELD footprint 314m2 vs 125m2 plan','Queue footprint 314m2 height 6.929490089416504 floors None score 100.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain','Render iteration in REVIEW'],materials=None,held=True,held_reason='HELD footprint 314m2 oversize vs 30x45ft (125m2) nomination plan',mismatch='HELD footprint 314m2 oversize vs 30x45ft (125m2) nomination plan',az=AZ,height_note='Nomination stories/dimensions checked vs Overture height; eave/total in script')
