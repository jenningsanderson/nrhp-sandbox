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
 {'gersId':'0961acc1-17f0-4025-af8d-13e712b21b03','version':1,
  'outline':[[-122.7070649,45.5753472],[-122.7070642,45.5754814],[-122.7072141,45.5754817],[-122.7072144,45.5754124],[-122.7071881,45.5754124],[-122.7071885,45.5753475],[-122.7070649,45.5753472]]},
]
footprints.use(FOOTPRINTS, name='West Coast Woods Model Home')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='02000969'; AZ=120
# West Coast Woods Model Home, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2st English Cottage/Arts&Crafts wood+stone, steep cedar-shake roof central entrance gable to upper roofline, stone half-wall SE, stone+brick chimney, stone porch; photos aerial 1928 + front elevation original
b=B(REF,wall=(0.62, 0.55, 0.42),roof=(0.42, 0.34, 0.26),trim=(0.85, 0.8, 0.7),accent=(0.25, 0.3, 0.28))
b.colors['stone']=(0.55, 0.52, 0.48)
EAVE=5.4; TOTAL=8.5; FRONT=0
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
gable_prism(b,bcx,bcy,11,14,EAVE,TOTAL,axis='y',over=0.35,yaw=0)
panels(b,0,4,1,2.8,w=1.0,arch=False,door_at=2)  # edge 0 L=14.8m floor0
panels(b,0,4,3.8,5.2,w=0.95,arch=False,door_at=None)  # edge 0 L=14.8m floor1
panels(b,1,3,1,2.8,w=1.0,arch=False,door_at=None)  # edge 1 L=11.7m floor0
panels(b,1,3,3.8,5.2,w=0.95,arch=False,door_at=None)  # edge 1 L=11.7m floor1
panels(b,2,2,1,2.8,w=1.0,arch=False,door_at=None)  # edge 2 L=7.7m floor0
panels(b,2,2,3.8,5.2,w=0.95,arch=False,door_at=None)  # edge 2 L=7.7m floor1
panels(b,4,2,1,2.8,w=1.0,arch=False,door_at=None)  # edge 4 L=7.2m floor0
panels(b,4,2,3.8,5.2,w=0.95,arch=False,door_at=None)  # edge 4 L=7.2m floor1
panels(b,5,3,1,2.8,w=1.0,arch=False,door_at=None)  # edge 5 L=9.6m floor0
panels(b,5,3,3.8,5.2,w=0.95,arch=False,door_at=None)  # edge 5 L=9.6m floor1
band(b,0,1.15,'stone',0.1)
gable_prism(b,bcx+4.6,bcy,4.5,4.2,3.4,7.6,axis='x',over=0.3)
b.box('stone',bcx-3,bcy+3,0,8.7,1.1,1.1)
b.porch(FRONT,width_frac=0.3,h=3.0,depth=1.5)
finish(b,EAVE,TOTAL,['Nomination: 2st English Cottage/Arts&Crafts wood+stone, steep cedar-shake roof central entrance gable to upper roofline, stone half-wall SE, stone+brick chimney, stone porch; photos aerial 1928 + front elevation original', 'Queue footprint 160m2 height 8.5 floors 2 score 100.0 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
