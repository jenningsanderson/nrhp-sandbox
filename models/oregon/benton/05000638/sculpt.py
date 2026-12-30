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
 {'gersId':'8083e061-9ae9-4fc9-8b8c-495b78f1690b','version':2,
  'outline':[[-123.4475308,44.6726413],[-123.4475697,44.6726418],[-123.4475708,44.6725932],[-123.4473871,44.6725911],[-123.4473845,44.6727084],[-123.4475293,44.67271],[-123.4475308,44.6726413]]},
]
footprints.use(FOOTPRINTS, name='Watson--Price Farmstead')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='05000638'; AZ=209
# Watson--Price Farmstead, Philomath — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 1.5st Greek Revival farmhouse 40x34ft near-square, weatherboard, low side-gable comp shingles, symmetrical front recessed center porch 2 square columns, 6/6 sash, ridge chimneys (one removed); barn/outbuildings separate not in footprint; photos HABS front/gable
b=B(REF,wall=(0.86, 0.84, 0.78),roof=(0.4, 0.38, 0.35),trim=(0.95, 0.93, 0.88),accent=(0.25, 0.3, 0.28))
EAVE=3.7; TOTAL=6.4; FRONT=4
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,1,1.0,2.9,w=1.0,arch=False,door_at=None)  # edge 0 L=3.1m floor0
panels(b,1,2,1.0,2.9,w=1.0,arch=False,door_at=None)  # edge 1 L=5.4m floor0
panels(b,2,4,1.0,2.9,w=1.0,arch=False,door_at=None)  # edge 2 L=14.5m floor0
panels(b,3,4,1.0,2.9,w=1.0,arch=False,door_at=None)  # edge 3 L=13.0m floor0
panels(b,4,4,1.0,2.9,w=1.0,arch=False,door_at=2)  # edge 4 L=11.5m floor0
panels(b,5,2,1.0,2.9,w=1.0,arch=False,door_at=None)  # edge 5 L=7.6m floor0
b.porch(FRONT,width_frac=0.34,h=3.4,depth=1.6)
band(b,0,0.45,'stone',0.1)
b.chimney(4.5,0,7.0)
dormer(b,b.cx,b.cy+2.6,4.3,w=1.0,d=1.0,h=1.0,yaw=0)
# Independent review fix: low side-gable prism covered only part of the 40x34 ft farmhouse footprint; rebuilt footprint-following side gable.
finish(b,EAVE,TOTAL,['Nomination: 1.5st Greek Revival farmhouse 40x34ft near-square, weatherboard, low side-gable comp shingles, symmetrical front recessed center porch 2 square columns, 6/6 sash, ridge chimneys (one removed); barn/outbuildings separate not in footprint; photos HABS front/gable', 'Queue footprint 166m2 height 3.9880597591400146 floors None score 100.0 front edge 4'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
