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
 {'gersId':'7b071e48-1bf1-46bd-a609-622b55c2b7f9','version':2,
  'outline':[[-121.125633,44.63491],[-121.125853,44.63491],[-121.125853,44.634822],[-121.125633,44.634822],[-121.125633,44.63491]]},
]
footprints.use(FOOTPRINTS, name='Lueddemann, Max and Ollie, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='96000620'; AZ=35
# Lueddemann, Max and Ollie, House, Madras — bespoke manual sculpt, tranche6
# Evidence read/viewed: Nomination+photos Craftsman bungalow stucco gable hip porch east 3 bay south gable chimneys brackets
b=B(REF,wall=(0.84, 0.8, 0.72),roof=(0.34, 0.32, 0.29),trim=(0.93, 0.9, 0.84),accent=(0.55, 0.3, 0.22))
EAVE=3.4; TOTAL=5.8; FRONT=3  # front edge chosen by compass 0deg + length, checked vs photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation/watertable
b.gable_roof(EAVE,TOTAL,mat='roof',hip=False)
panels(b,0,5,1,2.6,w=1.1,arch=False,door_at=None)  # edge 0 L=17.4m floor0
panels(b,1,3,1,2.6,w=1.1,arch=False,door_at=None)  # edge 1 L=9.7m floor0
panels(b,2,5,1,2.6,w=1.1,arch=False,door_at=None)  # edge 2 L=17.4m floor0
panels(b,3,3,1,2.6,w=1.1,arch=False,door_at=1)  # edge 3 L=9.7m floor0
a,c=b.edges()[FRONT]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.porch(FRONT,width_frac=0.92,h=3.1,depth=2.4)
for _dx,_dy in [(-3, 0), (3, 0)]: b.box('accent',b.cx+_dx,b.cy+_dy,TOTAL-1.8,TOTAL+0.7,0.85,0.85)
finish(b,EAVE,TOTAL,['Nomination+photos Craftsman bungalow stucco gable hip porch east 3 bay south gable chimneys brackets', 'Queue footprint 171m2 height 4.552097797393799 floors None score 100.0 front edge 3'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
