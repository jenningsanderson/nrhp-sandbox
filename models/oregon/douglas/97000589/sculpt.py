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
 {'gersId':'9cc16d1f-b7e5-4d82-883a-9d56570e7b66','version':1,
  'outline':[[-123.3448804,43.208543],[-123.3445554,43.2084182],[-123.3444591,43.2085514],[-123.3447841,43.2086762],[-123.3448804,43.208543]]},
]
footprints.use(FOOTPRINTS, name='Kohlhagen Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='97000589'; AZ=35
# Kohlhagen Building, Roseburg — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos 2st brick Commercial Italianate 3 storefronts tin frieze cornice 80x90ft
# HELD footprint 499m2 truncated vs 80x90ft 669m2
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.32, 0.3, 0.28),trim=(0.82, 0.76, 0.66),accent=(0.35, 0.3, 0.28))
EAVE=7.6; TOTAL=8.6; FRONT=1  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,9,0.3,3.4,w=2.0,arch=False,door_at=None)  # edge 0 L=29.8m floor0
panels(b,0,9,4.8,7.0,w=1.1,arch=False,door_at=None)  # edge 0 L=29.8m floor1
panels(b,1,5,0.3,3.4,w=2.0,arch=False,door_at=None)  # edge 1 L=16.7m floor0
panels(b,1,5,4.8,7.0,w=1.1,arch=False,door_at=None)  # edge 1 L=16.7m floor1
panels(b,2,9,0.3,3.4,w=2.0,arch=False,door_at=None)  # edge 2 L=29.8m floor0
panels(b,2,9,4.8,7.0,w=1.1,arch=False,door_at=None)  # edge 2 L=29.8m floor1
panels(b,3,5,0.3,3.4,w=2.0,arch=False,door_at=None)  # edge 3 L=16.7m floor0
panels(b,3,5,4.8,7.0,w=1.1,arch=False,door_at=None)  # edge 3 L=16.7m floor1
for _h in [EAVE*0.34,EAVE*0.62,EAVE*0.88]: band(b,_h,_h+0.32,'trim',0.12)
finish(b,EAVE,TOTAL,['Nomination+photos 2st brick Commercial Italianate 3 storefronts tin frieze cornice 80x90ft', 'Queue footprint 499m2 height None floors None score 100.0 front edge 1'],['HELD footprint 499m2 truncated vs 80x90ft 669m2', 'Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='HELD footprint 499m2 truncated vs 80x90ft 669m2',mismatch='HELD footprint 499m2 truncated vs 80x90ft 669m2',az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
