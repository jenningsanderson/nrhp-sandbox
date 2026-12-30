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
 {'gersId':'b9388e12-85a3-45cf-b2e8-24a05d744010','version':3,
  'outline':[[-123.0630263,44.0819205],[-123.0631646,44.08192],[-123.0631634,44.0817413],[-123.0630635,44.0817417],[-123.0630251,44.0817418],[-123.0630253,44.0817645],[-123.0630253,44.0817718],[-123.0630263,44.0819205]]},
]
footprints.use(FOOTPRINTS, name='Willakenzie Grange Hall')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='08001368'; AZ=30
# Willakenzie Grange Hall, Eugene — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 2st white shiplap Craftsman grange hall 64x32ft +kitchen/bath additions, front-gable asphalt roof bracketed eaves, south recessed porch, shingle sign band, east 8 windows, brick chimney north gable; photos embedded in Text (interior/fireplace viewed; Photos PDF not digitized)
b=B(REF,wall=(0.9, 0.89, 0.85),roof=(0.36, 0.35, 0.33),trim=(0.95, 0.94, 0.9),accent=(0.25, 0.3, 0.28))
EAVE=6.2; TOTAL=9.4; FRONT=2
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
gable_prism(b,bcx,bcy,10.5,19.5,EAVE,TOTAL,axis='y',over=0.35,yaw=0)
panels(b,0,3,1,2.8,w=1.0,arch=False,door_at=None)  # edge 0 L=11.1m floor0
panels(b,0,3,4.0,5.8,w=1.0,arch=False,door_at=None)  # edge 0 L=11.1m floor1
panels(b,1,6,1,2.8,w=1.0,arch=False,door_at=None)  # edge 1 L=19.8m floor0
panels(b,1,6,4.0,5.8,w=1.0,arch=False,door_at=None)  # edge 1 L=19.8m floor1
panels(b,2,3,1,2.8,w=1.0,arch=False,door_at=1)  # edge 2 L=8.0m floor0
panels(b,2,3,4.0,5.8,w=1.0,arch=False,door_at=None)  # edge 2 L=8.0m floor1
panels(b,3,1,1,2.8,w=1.0,arch=False,door_at=None)  # edge 3 L=3.1m floor0
panels(b,3,1,4.0,5.8,w=1.0,arch=False,door_at=None)  # edge 3 L=3.1m floor1
panels(b,4,1,1,2.8,w=1.0,arch=False,door_at=None)  # edge 4 L=2.5m floor0
panels(b,4,1,4.0,5.8,w=1.0,arch=False,door_at=None)  # edge 4 L=2.5m floor1
panels(b,6,5,1,2.8,w=1.0,arch=False,door_at=None)  # edge 6 L=16.4m floor0
panels(b,6,5,4.0,5.8,w=1.0,arch=False,door_at=None)  # edge 6 L=16.4m floor1
b.porch(2,width_frac=0.45,h=3.2,depth=1.6)
band(b,5.9,6.35,'trim',0.24)
b.chimney(0,7.5,10.0)
for dx in (-4,-2,0,2,4): b.box('trim',bcx+dx,bcy-9.9,5.4,6.3,0.22,0.7)
finish(b,EAVE,TOTAL,['Nomination: 2st white shiplap Craftsman grange hall 64x32ft +kitchen/bath additions, front-gable asphalt roof bracketed eaves, south recessed porch, shingle sign band, east 8 windows, brick chimney north gable; photos embedded in Text (interior/fireplace viewed; Photos PDF not digitized)', 'Queue footprint 220m2 height 6.244885444641113 floors 2 score 118.7 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
