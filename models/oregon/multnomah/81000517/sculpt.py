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
 {'gersId':'1862dfba-1feb-44b2-902d-4c08c2dabfbf','version':1,
  'outline':[[-122.6937792,45.5276653],[-122.6939676,45.5276623],[-122.6939591,45.5273983],[-122.6937707,45.5274013],[-122.6937792,45.5276653]]},
]
footprints.use(FOOTPRINTS, name='Linnea Hall')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='81000517'; AZ=-149
# Linnea Hall, Portland — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 46x98ft lodge concrete scored-ashlar ground, 2.5st shiplap front, 3 double bays belt cornices, Corinthian pilasters recessed entry stained-glass emblem panel, stepped curvilinear front gable Palladian opening, rear hall lowered after 1929 fire; photo east+north front
b=B(REF,wall=(0.72, 0.62, 0.5),roof=(0.4, 0.38, 0.36),trim=(0.9, 0.86, 0.78),accent=(0.25, 0.3, 0.28))
b.colors['stone']=(0.7, 0.68, 0.64)
EAVE=9.6; TOTAL=12.2; FRONT=0
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
gable_prism(b,bcx,bcy,15,29,EAVE,TOTAL,axis='y',over=0.35,yaw=0)
panels(b,0,6,1.2,3.6,w=1.0,arch=False,door_at=3)  # edge 0 L=14.7m floor0
panels(b,0,6,5.2,8.2,w=1.0,arch=False,door_at=None)  # edge 0 L=14.7m floor1
panels(b,1,12,1.2,3.6,w=1.0,arch=False,door_at=None)  # edge 1 L=29.2m floor0
panels(b,1,12,5.2,8.2,w=1.0,arch=False,door_at=None)  # edge 1 L=29.2m floor1
panels(b,2,6,1.2,3.6,w=1.0,arch=False,door_at=None)  # edge 2 L=14.7m floor0
panels(b,2,6,5.2,8.2,w=1.0,arch=False,door_at=None)  # edge 2 L=14.7m floor1
panels(b,3,12,1.2,3.6,w=1.0,arch=False,door_at=None)  # edge 3 L=29.2m floor0
panels(b,3,12,5.2,8.2,w=1.0,arch=False,door_at=None)  # edge 3 L=29.2m floor1
band(b,0,4.2,'stone',0.07); band(b,4.2,4.6,'trim',0.16); band(b,8.7,9.1,'trim',0.2)
b.box('wall',bcx,bcy+14.2,9.2,12.6,7,0.7); b.box('wall',bcx,bcy+14.2,12.4,13.4,3.6,0.7)
b.porch(FRONT,width_frac=0.3,h=4.0,depth=1.4)
finish(b,EAVE,TOTAL,['Nomination: 46x98ft lodge concrete scored-ashlar ground, 2.5st shiplap front, 3 double bays belt cornices, Corinthian pilasters recessed entry stained-glass emblem panel, stepped curvilinear front gable Palladian opening, rear hall lowered after 1929 fire; photo east+north front', 'Queue footprint 432m2 height None floors None score 98.8 front edge 0'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
