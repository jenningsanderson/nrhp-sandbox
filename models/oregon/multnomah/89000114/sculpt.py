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
 {'gersId':'61a95a63-3dae-472f-9154-9c7b06051b22','version':2,
  'outline':[[-122.664336,45.5130491],[-122.6643347,45.5133229],[-122.6644283,45.5133231],[-122.6646432,45.5133236],[-122.6646445,45.5130499],[-122.664336,45.5130491]]},
]
footprints.use(FOOTPRINTS, name='Oregon Portland Cement Building')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='89000114'; AZ=30
# Oregon Portland Cement Building, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2st concrete flat parapet, rusticated scored 1st/board-formed 2nd, south symmetrical entry frontispiece dentil cornice curvilinear jambs flanked loading docks, steel multi-pane casements, relief pilasters medallions lion heads; photos south + west
b=B(REF,wall=(0.8, 0.78, 0.72),roof=(0.4, 0.38, 0.36),trim=(0.9, 0.88, 0.82),accent=(0.25, 0.3, 0.28))
EAVE=9.2; TOTAL=10.0; FRONT=4
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.walls(TOTAL,EAVE,mat='wall'); b.flat_roof(TOTAL-0.25,mat='roof')  # indep review: parapet to TOTAL, roof seated below parapet (was hollow inset slab at EAVE)
panels(b,0,8,0.8,3.8,w=1.7,arch=False,door_at=None)  # edge 0 L=30.3m floor0
panels(b,0,8,5.4,8.2,w=1.25,arch=False,door_at=None)  # edge 0 L=30.3m floor1
panels(b,1,2,0.8,3.8,w=1.7,arch=False,door_at=None)  # edge 1 L=7.3m floor0
panels(b,1,2,5.4,8.2,w=1.25,arch=False,door_at=None)  # edge 1 L=7.3m floor1
panels(b,2,4,0.8,3.8,w=1.7,arch=False,door_at=None)  # edge 2 L=16.8m floor0
panels(b,2,4,5.4,8.2,w=1.25,arch=False,door_at=None)  # edge 2 L=16.8m floor1
panels(b,3,8,0.8,3.8,w=1.7,arch=False,door_at=None)  # edge 3 L=30.3m floor0
panels(b,3,8,5.4,8.2,w=1.25,arch=False,door_at=None)  # edge 3 L=30.3m floor1
panels(b,4,6,0.8,3.8,w=1.7,arch=False,door_at=3)  # edge 4 L=24.1m floor0
panels(b,4,6,5.4,8.2,w=1.25,arch=False,door_at=None)  # edge 4 L=24.1m floor1
band(b,4.3,4.75,'trim',0.2); band(b,8.8,9.5,'trim',0.26)
b.porch(FRONT,width_frac=0.16,h=4.4,depth=1.2)
# Independent review fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).
finish(b,EAVE,TOTAL,['Nomination: 2st concrete flat parapet, rusticated scored 1st/board-formed 2nd, south symmetrical entry frontispiece dentil cornice curvilinear jambs flanked loading docks, steel multi-pane casements, relief pilasters medallions lion heads; photos south + west', 'Queue footprint 733m2 height None floors 2 score 99.5 front edge 4'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
