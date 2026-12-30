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
 {'gersId':'4d8e6c37-c35f-4ef8-a2fb-f4985c698ec4','version':3,
  'outline':[[-122.6903938,45.4847055],[-122.6903727,45.4846445],[-122.6903066,45.4846557],[-122.6903015,45.4846408],[-122.6901803,45.4846614],[-122.6901737,45.4846423],[-122.6901097,45.4846532],[-122.6901229,45.4846915],[-122.6899826,45.4847154],[-122.6900041,45.4847776],[-122.6901435,45.4847539],[-122.6901504,45.4847739],[-122.6902901,45.4847502],[-122.6902813,45.4847247],[-122.6903938,45.4847055]]},
]
footprints.use(FOOTPRINTS, name='James, W. Leland, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='16000291'; AZ=35
# James, W. Leland, House, Portland — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+embedded photos English Arts Crafts Tudor stucco steep gable hip cedar paired gables dormer 2 massive chimneys casements
b=B(REF,wall=(0.82, 0.74, 0.6),roof=(0.55, 0.5, 0.42),trim=(0.6, 0.45, 0.32),accent=(0.55, 0.3, 0.22))
EAVE=5.6; TOTAL=8.8; FRONT=11  # front edge chosen by compass 90deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
panels(b,0,2,1,2.7,w=1.0,arch=False,door_at=None)  # edge 0 L=6.9m floor0
panels(b,0,2,3.8,5.2,w=0.9,arch=False,door_at=None)  # edge 0 L=6.9m floor1
panels(b,1,1,1,2.7,w=1.0,arch=False,door_at=None)  # edge 1 L=5.3m floor0
panels(b,1,1,3.8,5.2,w=0.9,arch=False,door_at=None)  # edge 1 L=5.3m floor1
panels(b,3,3,1,2.7,w=1.0,arch=False,door_at=None)  # edge 3 L=9.7m floor0
panels(b,3,3,3.8,5.2,w=0.9,arch=False,door_at=None)  # edge 3 L=9.7m floor1
panels(b,5,1,1,2.7,w=1.0,arch=False,door_at=None)  # edge 5 L=5.1m floor0
panels(b,5,1,3.8,5.2,w=0.9,arch=False,door_at=None)  # edge 5 L=5.1m floor1
panels(b,6,1,1,2.7,w=1.0,arch=False,door_at=None)  # edge 6 L=4.4m floor0
panels(b,6,1,3.8,5.2,w=0.9,arch=False,door_at=None)  # edge 6 L=4.4m floor1
panels(b,7,3,1,2.7,w=1.0,arch=False,door_at=None)  # edge 7 L=11.3m floor0
panels(b,7,3,3.8,5.2,w=0.9,arch=False,door_at=None)  # edge 7 L=11.3m floor1
panels(b,8,2,1,2.7,w=1.0,arch=False,door_at=None)  # edge 8 L=7.1m floor0
panels(b,8,2,3.8,5.2,w=0.9,arch=False,door_at=None)  # edge 8 L=7.1m floor1
panels(b,9,3,1,2.7,w=1.0,arch=False,door_at=None)  # edge 9 L=11.2m floor0
panels(b,9,3,3.8,5.2,w=0.9,arch=False,door_at=None)  # edge 9 L=11.2m floor1
panels(b,11,3,1,2.7,w=1.0,arch=False,door_at=1)  # edge 11 L=11.2m floor0
panels(b,11,3,3.8,5.2,w=0.9,arch=False,door_at=None)  # edge 11 L=11.2m floor1
panels(b,13,2,1,2.7,w=1.0,arch=False,door_at=None)  # edge 13 L=9.0m floor0
panels(b,13,2,3.8,5.2,w=0.9,arch=False,door_at=None)  # edge 13 L=9.0m floor1
for _dx,_dy in [(-3, 0), (3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
finish(b,EAVE,TOTAL,['Nomination+embedded photos English Arts Crafts Tudor stucco steep gable hip cedar paired gables dormer 2 massive chimneys casements', 'Queue footprint 291m2 height 6.14850378036499 floors None score 100.0 front edge 11'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
