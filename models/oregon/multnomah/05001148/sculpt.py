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
 {'gersId':'96e1baeb-a833-4f92-9b53-e8d83801a362','version':1,
  'outline':[[-122.6643106,45.5171634],[-122.6647026,45.5171646],[-122.6647058,45.5166147],[-122.6643138,45.5166136],[-122.6643106,45.5171634]]},
]
footprints.use(FOOTPRINTS, name='Jones Cash Store')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='05001148'; AZ=35
# Jones Cash Store, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos 1920 Commercial 3st concrete industrial sash grid entry Morrison loading Belmont flat
b=B(REF,wall=(0.78, 0.74, 0.68),roof=(0.38, 0.36, 0.33),trim=(0.65, 0.6, 0.55),accent=(0.25, 0.3, 0.32))
EAVE=11.6; TOTAL=12.4; FRONT=0  # front edge chosen by compass 90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,6,0.4,3.6,w=2.2,arch=False,door_at=3)  # edge 0 L=30.6m floor0
panels(b,0,6,5,8,w=2.0,arch=False,door_at=None)  # edge 0 L=30.6m floor1
panels(b,0,6,9,11.2,w=2.0,arch=False,door_at=None)  # edge 0 L=30.6m floor2
panels(b,1,11,0.4,3.6,w=2.2,arch=False,door_at=None)  # edge 1 L=60.8m floor0
panels(b,1,11,5,8,w=2.0,arch=False,door_at=None)  # edge 1 L=60.8m floor1
panels(b,1,11,9,11.2,w=2.0,arch=False,door_at=None)  # edge 1 L=60.8m floor2
panels(b,2,6,0.4,3.6,w=2.2,arch=False,door_at=None)  # edge 2 L=30.6m floor0
panels(b,2,6,5,8,w=2.0,arch=False,door_at=None)  # edge 2 L=30.6m floor1
panels(b,2,6,9,11.2,w=2.0,arch=False,door_at=None)  # edge 2 L=30.6m floor2
panels(b,3,11,0.4,3.6,w=2.2,arch=False,door_at=None)  # edge 3 L=60.8m floor0
panels(b,3,11,5,8,w=2.0,arch=False,door_at=None)  # edge 3 L=60.8m floor1
panels(b,3,11,9,11.2,w=2.0,arch=False,door_at=None)  # edge 3 L=60.8m floor2
for _h in [EAVE*0.34,EAVE*0.62,EAVE*0.88]: band(b,_h,_h+0.32,'trim',0.12)
finish(b,EAVE,TOTAL,['Nomination+photos 1920 Commercial 3st concrete industrial sash grid entry Morrison loading Belmont flat', 'Queue footprint 1870m2 height None floors 3 score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
