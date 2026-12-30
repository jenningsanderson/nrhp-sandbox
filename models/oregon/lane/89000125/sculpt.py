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
 {'gersId':'ea0ae1f7-8504-496f-8cd2-54112d689036','version':2,
  'outline':[[-123.0926261,44.0512517],[-123.0926252,44.0511029],[-123.0921865,44.0511044],[-123.0921875,44.0512531],[-123.0926261,44.0512517]]},
]
footprints.use(FOOTPRINTS, name='McMorran and Washburne Department Store Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000125'; AZ=35
# McMorran and Washburne Department Store Building, Eugene — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Commercial 4st stucco brick south 7 bays sides 3 belt courses sash parapet storefront
b=B(REF,wall=(0.82, 0.76, 0.66),roof=(0.36, 0.34, 0.31),trim=(0.9, 0.86, 0.78),accent=(0.35, 0.32, 0.3))
EAVE=13.6; TOTAL=14.6; FRONT=1  # front edge chosen by compass -90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,4,0.3,3.8,w=2.2,arch=False,door_at=None)  # edge 0 L=16.4m floor0
panels(b,0,4,5,7.6,w=1.4,arch=False,door_at=None)  # edge 0 L=16.4m floor1
panels(b,0,4,8.6,11,w=1.3,arch=False,door_at=None)  # edge 0 L=16.4m floor2
panels(b,0,4,11.6,13.2,w=1.3,arch=False,door_at=None)  # edge 0 L=16.4m floor3
panels(b,1,8,0.3,3.8,w=2.2,arch=False,door_at=None)  # edge 1 L=35.1m floor0
panels(b,1,8,5,7.6,w=1.4,arch=False,door_at=None)  # edge 1 L=35.1m floor1
panels(b,1,8,8.6,11,w=1.3,arch=False,door_at=None)  # edge 1 L=35.1m floor2
panels(b,1,8,11.6,13.2,w=1.3,arch=False,door_at=None)  # edge 1 L=35.1m floor3
panels(b,2,4,0.3,3.8,w=2.2,arch=False,door_at=None)  # edge 2 L=16.4m floor0
panels(b,2,4,5,7.6,w=1.4,arch=False,door_at=None)  # edge 2 L=16.4m floor1
panels(b,2,4,8.6,11,w=1.3,arch=False,door_at=None)  # edge 2 L=16.4m floor2
panels(b,2,4,11.6,13.2,w=1.3,arch=False,door_at=None)  # edge 2 L=16.4m floor3
panels(b,3,8,0.3,3.8,w=2.2,arch=False,door_at=None)  # edge 3 L=35.1m floor0
panels(b,3,8,5,7.6,w=1.4,arch=False,door_at=None)  # edge 3 L=35.1m floor1
panels(b,3,8,8.6,11,w=1.3,arch=False,door_at=None)  # edge 3 L=35.1m floor2
panels(b,3,8,11.6,13.2,w=1.3,arch=False,door_at=None)  # edge 3 L=35.1m floor3
for _h in [EAVE*0.34,EAVE*0.62,EAVE*0.88]: band(b,_h,_h+0.32,'trim',0.12)
finish(b,EAVE,TOTAL,['Nomination+photos Commercial 4st stucco brick south 7 bays sides 3 belt courses sash parapet storefront', 'Queue footprint 581m2 height None floors 4 score 100.0 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
