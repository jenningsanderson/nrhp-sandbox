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
 {'gersId':'ac9c9f36-c45d-42bd-87f6-e94668ea4e55','version':2,
  'outline':[[-122.660547,45.5411755],[-122.6607186,45.5411755],[-122.6607186,45.5410312],[-122.660547,45.5410312],[-122.660547,45.5411755]]},
]
footprints.use(FOOTPRINTS, name='Johnson, Charles E., Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='99000949'; AZ=35
# Johnson, Charles E., Building, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos 1912 2st shiplap flat projecting cornice recessed porch box columns storefront west tripartite upper
b=B(REF,wall=(0.88, 0.86, 0.8),roof=(0.35, 0.33, 0.3),trim=(0.95, 0.93, 0.88),accent=(0.3, 0.3, 0.28))
EAVE=6.8; TOTAL=7.7; FRONT=0  # front edge chosen by compass 90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,4,0.4,3.0,w=1.6,arch=False,door_at=None)  # edge 0 L=13.4m floor0
panels(b,0,4,4.4,6.2,w=1.0,arch=False,door_at=None)  # edge 0 L=13.4m floor1
panels(b,1,5,0.4,3.0,w=1.6,arch=False,door_at=None)  # edge 1 L=16.0m floor0
panels(b,1,5,4.4,6.2,w=1.0,arch=False,door_at=None)  # edge 1 L=16.0m floor1
panels(b,2,4,0.4,3.0,w=1.6,arch=False,door_at=None)  # edge 2 L=13.4m floor0
panels(b,2,4,4.4,6.2,w=1.0,arch=False,door_at=None)  # edge 2 L=13.4m floor1
panels(b,3,5,0.4,3.0,w=1.6,arch=False,door_at=None)  # edge 3 L=16.0m floor0
panels(b,3,5,4.4,6.2,w=1.0,arch=False,door_at=None)  # edge 3 L=16.0m floor1
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.55,h=3.0,depth=2.0)
for _h in [EAVE*0.34,EAVE*0.62,EAVE*0.88]: band(b,_h,_h+0.32,'trim',0.12)
finish(b,EAVE,TOTAL,['Nomination+photos 1912 2st shiplap flat projecting cornice recessed porch box columns storefront west tripartite upper', 'Queue footprint 215m2 height 7.7 floors None score 111.6 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
