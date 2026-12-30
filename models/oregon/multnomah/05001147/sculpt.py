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
 {'gersId':'7c8610eb-8681-4846-8037-b2331fe1c38b','version':1,
  'outline':[[-122.6479796,45.5370762],[-122.6482486,45.537077],[-122.6482486,45.5370663],[-122.6482769,45.5370664],[-122.6482775,45.5369729],[-122.6482513,45.5369728],[-122.6482513,45.5369637],[-122.6479803,45.5369629],[-122.6479796,45.5370762]]},
]
footprints.use(FOOTPRINTS, name='McAvinney Fourplex')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='05001147'; AZ=35
# McAvinney Fourplex, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photo Neoclassical fourplex weatherboard 4 Ionic columns full porches both stories
b=B(REF,wall=(0.9, 0.88, 0.82),roof=(0.33, 0.31, 0.28),trim=(0.96, 0.94, 0.9),accent=(0.35, 0.4, 0.35))
EAVE=7.2; TOTAL=9.6; FRONT=3  # front edge chosen by compass 180deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,6,1,2.9,w=1.1,arch=False,door_at=None)  # edge 0 L=21.0m floor0
panels(b,0,6,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 0 L=21.0m floor1
panels(b,3,3,1,2.9,w=1.1,arch=False,door_at=1)  # edge 3 L=10.3m floor0
panels(b,3,3,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 3 L=10.3m floor1
panels(b,6,6,1,2.9,w=1.1,arch=False,door_at=None)  # edge 6 L=21.1m floor0
panels(b,6,6,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 6 L=21.1m floor1
panels(b,7,4,1,2.9,w=1.1,arch=False,door_at=None)  # edge 7 L=12.5m floor0
panels(b,7,4,4.4,6.6,w=1.1,arch=False,door_at=None)  # edge 7 L=12.5m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.55,h=3.0,depth=2.0)
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.5,h=3.2,depth=2.0)
b.porch(FRONT,width_frac=0.5,h=6.4,depth=2.0)  # balcony/second porch
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
for k in range(4):
 t=0.18+0.64*k/3; x=a[0]+(c[0]-a[0])*t+n[0]*1.9; y=a[1]+(c[1]-a[1])*t+n[1]*1.9; b.box('trim',x,y,0,EAVE-0.4,0.38,0.38)
finish(b,EAVE,TOTAL,['Nomination+photo Neoclassical fourplex weatherboard 4 Ionic columns full porches both stories', 'Queue footprint 287m2 height 10.2 floors 2 score 100.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
