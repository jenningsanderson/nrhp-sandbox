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
 {'gersId':'1a5c6b81-b791-4a85-87db-34844a7a19ac','version':1,
  'outline':[[-122.6327323,45.5218575],[-122.6328691,45.5218556],[-122.6328742,45.5220384],[-122.6329852,45.5220369],[-122.6329781,45.5217805],[-122.6326229,45.5217853],[-122.6326299,45.5220362],[-122.6327373,45.5220347],[-122.6327323,45.5218575]]},
]
footprints.use(FOOTPRINTS, name='Laurelhurst Manor Apartments')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='96001069'; AZ=35
# Laurelhurst Manor Apartments, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos U apartments brick wings stucco courtyard hip courtyard north sash
b=B(REF,wall=(0.6, 0.36, 0.26),roof=(0.32, 0.3, 0.27),trim=(0.82, 0.74, 0.6),accent=(0.35, 0.3, 0.25))
EAVE=4.8; TOTAL=7.4; FRONT=2  # front edge chosen by compass 90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,3,1,2.7,w=1.1,arch=False,door_at=None)  # edge 0 L=10.7m floor0
panels(b,0,3,3.6,4.6,w=0.9,arch=False,door_at=None)  # edge 0 L=10.7m floor1
panels(b,1,5,1,2.7,w=1.1,arch=False,door_at=None)  # edge 1 L=20.2m floor0
panels(b,1,5,3.6,4.6,w=0.9,arch=False,door_at=None)  # edge 1 L=20.2m floor1
panels(b,2,2,1,2.7,w=1.1,arch=False,door_at=1)  # edge 2 L=8.7m floor0
panels(b,2,2,3.6,4.6,w=0.9,arch=False,door_at=None)  # edge 2 L=8.7m floor1
panels(b,3,7,1,2.7,w=1.1,arch=False,door_at=None)  # edge 3 L=28.3m floor0
panels(b,3,7,3.6,4.6,w=0.9,arch=False,door_at=None)  # edge 3 L=28.3m floor1
panels(b,4,7,1,2.7,w=1.1,arch=False,door_at=None)  # edge 4 L=27.7m floor0
panels(b,4,7,3.6,4.6,w=0.9,arch=False,door_at=None)  # edge 4 L=27.7m floor1
panels(b,5,7,1,2.7,w=1.1,arch=False,door_at=None)  # edge 5 L=27.7m floor0
panels(b,5,7,3.6,4.6,w=0.9,arch=False,door_at=None)  # edge 5 L=27.7m floor1
panels(b,6,2,1,2.7,w=1.1,arch=False,door_at=None)  # edge 6 L=8.4m floor0
panels(b,6,2,3.6,4.6,w=0.9,arch=False,door_at=None)  # edge 6 L=8.4m floor1
panels(b,7,5,1,2.7,w=1.1,arch=False,door_at=None)  # edge 7 L=19.6m floor0
panels(b,7,5,3.6,4.6,w=0.9,arch=False,door_at=None)  # edge 7 L=19.6m floor1
finish(b,EAVE,TOTAL,['Nomination+photos U apartments brick wings stucco courtyard hip courtyard north sash', 'Queue footprint 568m2 height 7.9 floors 2 score 100.0 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
