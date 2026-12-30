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
 {'gersId':'fa4da886-00e7-40d4-835f-b2f7fbca89fe','version':1,
  'outline':[[-122.8006676,45.526702],[-122.8006656,45.5266969],[-122.8005266,45.5267332],[-122.8005686,45.5268117],[-122.8006226,45.5267974],[-122.8006306,45.5268125],[-122.8006616,45.5268044],[-122.8006536,45.5267894],[-122.8007076,45.5267752],[-122.8006926,45.5267448],[-122.8007116,45.5267396],[-122.8006886,45.5266966],[-122.8006676,45.526702]]},
]
footprints.use(FOOTPRINTS, name='Young, John Quincy Adams and Elizabeth, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='08001264'; AZ=-130
# Young, John Quincy Adams and Elizabeth, House, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: c.1863 1.5st vernacular plank/clapboard, north front symmetrical central door flanked sash +3 attic windows, gable-end E/W openings, narrow gabled stoop porch, west kitchen porch; photos front + gable end
b=B(REF,wall=(0.86, 0.84, 0.78),roof=(0.38, 0.36, 0.34),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.3, 0.28))
EAVE=4.3; TOTAL=7.9; FRONT=5
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,1,3,1,2.9,w=1.0,arch=False,door_at=None)  # edge 1 L=11.6m floor0
panels(b,2,3,1,2.9,w=1.0,arch=False,door_at=None)  # edge 2 L=9.3m floor0
panels(b,3,1,1,2.9,w=1.0,arch=False,door_at=None)  # edge 3 L=4.5m floor0
panels(b,5,2,1,2.9,w=1.0,arch=False,door_at=1)  # edge 5 L=2.6m floor0
panels(b,7,1,1,2.9,w=1.0,arch=False,door_at=None)  # edge 7 L=4.5m floor0
panels(b,8,1,1,2.9,w=1.0,arch=False,door_at=None)  # edge 8 L=3.6m floor0
panels(b,10,1,1,2.9,w=1.0,arch=False,door_at=None)  # edge 10 L=5.1m floor0
b.porch(1,width_frac=0.22,h=3.1,depth=1.5)
band(b,0,0.7,'stone',0.1)
dormer(b,bcx,bcy+3.6,5.0,w=1.1,d=1.1,h=1.2,yaw=3.14)
# Independent review fix: gable prism was mis-yawed against the plank house footprint; rebuilt footprint-following.
finish(b,EAVE,TOTAL,['Nomination: c.1863 1.5st vernacular plank/clapboard, north front symmetrical central door flanked sash +3 attic windows, gable-end E/W openings, narrow gabled stoop porch, west kitchen porch; photos front + gable end', 'Queue footprint 121m2 height 7.9 floors None score 104.3 front edge 5'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
