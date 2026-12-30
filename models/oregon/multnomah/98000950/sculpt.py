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
 {'gersId':'8a00e25f-eec0-4d0f-9330-65098eb8a672','version':1,
  'outline':[[-122.6754106,45.5409278],[-122.6755041,45.5409281],[-122.6755059,45.5406512],[-122.6754124,45.5406509],[-122.6754106,45.5409278]]},
]
footprints.use(FOOTPRINTS, name='Hryszko Brothers Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='98000950'; AZ=35
# Hryszko Brothers Building, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination Commercial brick galvanized cornice photo 2st narrow Russell storefront upper sash parapet
b=B(REF,wall=(0.5, 0.26, 0.2),roof=(0.3, 0.28, 0.26),trim=(0.8, 0.75, 0.68),accent=(0.2, 0.35, 0.3))
EAVE=7.4; TOTAL=8.9; FRONT=3  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,2,0.3,3.2,w=1.6,arch=False,door_at=None)  # edge 0 L=7.3m floor0
panels(b,0,2,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 0 L=7.3m floor1
panels(b,1,7,0.3,3.2,w=1.6,arch=False,door_at=None)  # edge 1 L=30.6m floor0
panels(b,1,7,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 1 L=30.6m floor1
panels(b,2,2,0.3,3.2,w=1.6,arch=False,door_at=None)  # edge 2 L=7.3m floor0
panels(b,2,2,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 2 L=7.3m floor1
panels(b,3,7,0.3,3.2,w=1.6,arch=False,door_at=None)  # edge 3 L=30.6m floor0
panels(b,3,7,4.6,6.6,w=1.0,arch=False,door_at=None)  # edge 3 L=30.6m floor1
for _h in [EAVE*0.34,EAVE*0.62,EAVE*0.88]: band(b,_h,_h+0.32,'trim',0.12)
finish(b,EAVE,TOTAL,['Nomination Commercial brick galvanized cornice photo 2st narrow Russell storefront upper sash parapet', 'Queue footprint 225m2 height 8.9 floors None score 140.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
