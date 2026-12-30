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
 {'gersId':'8da34bd5-04bf-4528-94b0-e7b05680a085','version':1,
  'outline':[[-122.6779989,45.5241103],[-122.6780105,45.5243896],[-122.6784049,45.5243815],[-122.6783933,45.5241023],[-122.6779989,45.5241103]]},
]
footprints.use(FOOTPRINTS, name='Lombard Automobile Buildings')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='05001553'; AZ=35
# Lombard Automobile Buildings, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos auto showrooms 3st red brick east 6 bays storefronts beltcourse grouped windows
# HELD footprint one parcel vs two interconnected buildings
b=B(REF,wall=(0.54, 0.3, 0.22),roof=(0.34, 0.32, 0.3),trim=(0.82, 0.76, 0.66),accent=(0.3, 0.32, 0.3))
EAVE=13.0; TOTAL=14.2; FRONT=0  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
# Iteration3 independent review: single reverse-wound flat fan (render2 double fan z-fought) + parapet
for _i in range(len(b.pts)):
 _a,_c=b.pts[_i],b.pts[(_i+1)%len(b.pts)]; b.tri('roof',[b.cx,EAVE,-b.cy],b.P(_a,EAVE),b.P(_c,EAVE))
b.walls(EAVE+0.35,EAVE,'roof',b._offset(0.18))
band(b,EAVE-0.45,EAVE,'trim',0.14)
panels(b,0,6,0.3,4.6,w=2.4,arch=False,door_at=None)  # edge 0 L=30.9m floor0
panels(b,0,6,6,9,w=1.8,arch=False,door_at=None)  # edge 0 L=30.9m floor1
panels(b,0,6,10,12.6,w=1.8,arch=False,door_at=None)  # edge 0 L=30.9m floor2
panels(b,1,6,0.3,4.6,w=2.4,arch=False,door_at=None)  # edge 1 L=30.8m floor0
panels(b,1,6,6,9,w=1.8,arch=False,door_at=None)  # edge 1 L=30.8m floor1
panels(b,1,6,10,12.6,w=1.8,arch=False,door_at=None)  # edge 1 L=30.8m floor2
panels(b,2,6,0.3,4.6,w=2.4,arch=False,door_at=None)  # edge 2 L=30.9m floor0
panels(b,2,6,6,9,w=1.8,arch=False,door_at=None)  # edge 2 L=30.9m floor1
panels(b,2,6,10,12.6,w=1.8,arch=False,door_at=None)  # edge 2 L=30.9m floor2
panels(b,3,6,0.3,4.6,w=2.4,arch=False,door_at=None)  # edge 3 L=30.8m floor0
panels(b,3,6,6,9,w=1.8,arch=False,door_at=None)  # edge 3 L=30.8m floor1
panels(b,3,6,10,12.6,w=1.8,arch=False,door_at=None)  # edge 3 L=30.8m floor2
finish(b,EAVE,TOTAL,['Nomination+photos auto showrooms 3st red brick east 6 bays storefronts beltcourse grouped windows', 'Queue footprint 956m2 height 16.0 floors 3 score 100.0 front edge 0'],['HELD footprint one parcel vs two interconnected buildings', 'Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='HELD footprint one parcel vs two interconnected buildings',mismatch='HELD footprint one parcel vs two interconnected buildings',az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
