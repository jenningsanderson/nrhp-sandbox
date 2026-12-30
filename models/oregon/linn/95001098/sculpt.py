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
 {'gersId':'dd3c7328-3e66-480c-a61c-067ddceb71b3','version':4,
  'outline':[[-122.8038551,44.66033],[-122.8040851,44.6603288],[-122.8040826,44.6600835],[-122.803915,44.6600843],[-122.8039158,44.6601577],[-122.8038533,44.6601581],[-122.8038551,44.66033]]},
]
footprints.use(FOOTPRINTS, name='Z.C.B.J. Tolstoj Lodge No. 224')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='95001098'; AZ=-150
# Z.C.B.J. Tolstoj Lodge No. 224, Scio — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2st Colonial Revival vernacular lodge 84x38ft shiplap, bellcast hip metal roof ridge N-S, centered cross gable north front Palladian windows, modillions belt course watertable, paired front windows, east carport; photos SE front + east carport side
b=B(REF,wall=(0.86, 0.84, 0.78),roof=(0.62, 0.64, 0.66),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.3, 0.28))
EAVE=7.3; TOTAL=10.4; FRONT=0
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
hip_prism(b,bcx,bcy,17,25.5,EAVE,TOTAL,over=0.35,yaw=0)
panels(b,0,4,1,2.9,w=1.05,arch=False,door_at=2)  # edge 0 L=18.2m floor0
panels(b,0,4,4.3,6.5,w=1.05,arch=False,door_at=None)  # edge 0 L=18.2m floor1
panels(b,1,6,1,2.9,w=1.05,arch=False,door_at=None)  # edge 1 L=27.1m floor0
panels(b,1,6,4.3,6.5,w=1.05,arch=False,door_at=None)  # edge 1 L=27.1m floor1
panels(b,2,3,1,2.9,w=1.05,arch=False,door_at=None)  # edge 2 L=13.3m floor0
panels(b,2,3,4.3,6.5,w=1.05,arch=False,door_at=None)  # edge 2 L=13.3m floor1
panels(b,3,2,1,2.9,w=1.05,arch=False,door_at=None)  # edge 3 L=8.1m floor0
panels(b,3,2,4.3,6.5,w=1.05,arch=False,door_at=None)  # edge 3 L=8.1m floor1
panels(b,4,1,1,2.9,w=1.05,arch=False,door_at=None)  # edge 4 L=4.9m floor0
panels(b,4,1,4.3,6.5,w=1.05,arch=False,door_at=None)  # edge 4 L=4.9m floor1
panels(b,5,5,1,2.9,w=1.05,arch=False,door_at=None)  # edge 5 L=19.0m floor0
panels(b,5,5,4.3,6.5,w=1.05,arch=False,door_at=None)  # edge 5 L=19.0m floor1
gable_prism(b,bcx,bcy+10.8,6,5,6.4,9.8,axis='y',over=0.35)
band(b,3.55,3.9,'trim',0.16); band(b,6.95,7.35,'trim',0.22)
shed(b,bcx+10.5,bcy,6,18,3.6,3.0,1,0)
b.box('brick',bcx-5,bcy+8,8.5,10.9,0.8,0.8); b.box('brick',bcx+4,bcy-9,8.5,10.9,0.8,0.8)
# Independent review fix: DEMOTED to held — footprint area matches lodge+carport exactly (84x58ft); model extrudes the carport strip as full-height lodge wall.
finish(b,EAVE,TOTAL,['Nomination: 2st Colonial Revival vernacular lodge 84x38ft shiplap, bellcast hip metal roof ridge N-S, centered cross gable north front Palladian windows, modillions belt course watertable, paired front windows, east carport; photos SE front + east carport side', 'Queue footprint 457m2 height 8.195204734802246 floors None score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 454m2 = 84x38ft lodge (297m2) + 20ft east carport merged into one polygon; walls extrude carport strip to full 2st eave, needs rematch/split',mismatch='footprint merges lodge with east carport addition',az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
