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
 {'gersId':'ddb2d6ca-073c-4590-b2ef-d3a46c2bd17c','version':2,
  'outline':[[-123.079817,45.218003],[-123.079681,45.217897],[-123.079657,45.217913],[-123.079599,45.217868],[-123.079502,45.21793],[-123.07966,45.218053],[-123.07969,45.218033],[-123.079725,45.218061],[-123.079817,45.218003]]},
]
footprints.use(FOOTPRINTS, name='Palmer House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='87000403'; AZ=-18
# Palmer House, Dayton — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination/inventory: T-plan 2st Classic Revival shiplap 5 asymmetrical front bays, brick foundation, wood-shingle gable boxed eaves, 2 brick chimneys, 2st centered portico 6 turned columns gable roof, diamond center window, shutters; photos south front + portico
b=B(REF,wall=(0.88, 0.86, 0.8),roof=(0.44, 0.42, 0.4),trim=(0.95, 0.93, 0.9),accent=(0.25, 0.3, 0.28))
EAVE=6.6; TOTAL=9.2; FRONT=0
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,5,1,3.0,w=1.0,arch=False,door_at=2)  # edge 0 L=15.8m floor0
panels(b,0,5,4.2,6.1,w=1.0,arch=False,door_at=None)  # edge 0 L=15.8m floor1
panels(b,1,1,1,3.0,w=1.0,arch=False,door_at=None)  # edge 1 L=2.6m floor0
panels(b,1,1,4.2,6.1,w=1.0,arch=False,door_at=None)  # edge 1 L=2.6m floor1
panels(b,2,2,1,3.0,w=1.0,arch=False,door_at=None)  # edge 2 L=6.7m floor0
panels(b,2,2,4.2,6.1,w=1.0,arch=False,door_at=None)  # edge 2 L=6.7m floor1
panels(b,3,3,1,3.0,w=1.0,arch=False,door_at=None)  # edge 3 L=10.2m floor0
panels(b,3,3,4.2,6.1,w=1.0,arch=False,door_at=None)  # edge 3 L=10.2m floor1
panels(b,4,5,1,3.0,w=1.0,arch=False,door_at=None)  # edge 4 L=18.4m floor0
panels(b,4,5,4.2,6.1,w=1.0,arch=False,door_at=None)  # edge 4 L=18.4m floor1
panels(b,5,1,1,3.0,w=1.0,arch=False,door_at=None)  # edge 5 L=3.2m floor0
panels(b,5,1,4.2,6.1,w=1.0,arch=False,door_at=None)  # edge 5 L=3.2m floor1
panels(b,6,1,1,3.0,w=1.0,arch=False,door_at=None)  # edge 6 L=4.1m floor0
panels(b,6,1,4.2,6.1,w=1.0,arch=False,door_at=None)  # edge 6 L=4.1m floor1
panels(b,7,3,1,3.0,w=1.0,arch=False,door_at=None)  # edge 7 L=9.7m floor0
panels(b,7,3,4.2,6.1,w=1.0,arch=False,door_at=None)  # edge 7 L=9.7m floor1
gable_prism(b,bcx-4,bcy-6.5,7,5,6.4,9.0,axis='y',over=0.3,yaw=-0.74)
b.porch(FRONT,width_frac=0.42,h=6.2,depth=2.4)
b.box('brick',bcx+3,bcy+1,7.0,9.8,0.8,0.8); b.box('brick',bcx-5,bcy+2,7.0,9.8,0.8,0.8)
# Independent review fix: main gable prism overshot the T-plan; rebuilt footprint-following, 2-story portico retained.
finish(b,EAVE,TOTAL,['Nomination/inventory: T-plan 2st Classic Revival shiplap 5 asymmetrical front bays, brick foundation, wood-shingle gable boxed eaves, 2 brick chimneys, 2st centered portico 6 turned columns gable roof, diamond center window, shutters; photos south front + portico', 'Queue footprint 260m2 height 5.160855770111084 floors None score 99.2 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
