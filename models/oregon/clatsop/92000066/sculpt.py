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
 {'gersId':'13b82d5f-7800-4bdd-99c8-d05db1654717','version':3,
  'outline':[[-123.9626684,45.8817472],[-123.9628754,45.8817378],[-123.9628685,45.8816651],[-123.9628615,45.8815901],[-123.9626545,45.8815996],[-123.9626684,45.8817472]]},
]
footprints.use(FOOTPRINTS, name='West, Oswald, Coastal Retreat')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='92000066'; AZ=-56
# West, Oswald, Coastal Retreat, Cannon Beach — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 1st+upper-in-roof Adirondack log house 40x48ft, ocean facade inset broad covered porch, pitched split-cedar shingle roof 6/12, wide shed dormers, exposed logs, stone fireplace/chimney, red windows/doors; photos site + SW log house 1913; arson 1991/reconstruction noted
b=B(REF,wall=(0.45, 0.34, 0.24),roof=(0.4, 0.33, 0.26),trim=(0.62, 0.25, 0.2),accent=(0.25, 0.3, 0.28))
b.colors['stone']=(0.55, 0.53, 0.5)
EAVE=3.5; TOTAL=6.9; FRONT=1
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,4,1,2.7,w=1.1,arch=False,door_at=None)  # edge 0 L=16.1m floor0
panels(b,1,3,1,2.7,w=1.1,arch=False,door_at=1)  # edge 1 L=8.1m floor0
panels(b,2,2,1,2.7,w=1.1,arch=False,door_at=None)  # edge 2 L=8.3m floor0
panels(b,3,4,1,2.7,w=1.1,arch=False,door_at=None)  # edge 3 L=16.1m floor0
panels(b,4,5,1,2.7,w=1.1,arch=False,door_at=None)  # edge 4 L=16.4m floor0
for z in (0.7,1.4,2.1,2.8): band(b,z,z+0.12,'accent',0.05)
b.porch(1,width_frac=0.95,h=3.2,depth=2.6); b.porch(2,width_frac=0.95,h=3.2,depth=2.6)
b.box('stone',bcx+3,bcy,0,7.2,1.2,1.2)
shed(b,bcx,bcy-4.2,7,3,5.6,4.6,0,-1); shed(b,bcx,bcy+4.2,7,3,5.6,4.6,0,1)
# Independent review fix: pitched cedar-shingle roof prism overshot the oversize footprint; rebuilt footprint-following. Still held for rematch.
finish(b,EAVE,TOTAL,['Nomination: 1st+upper-in-roof Adirondack log house 40x48ft, ocean facade inset broad covered porch, pitched split-cedar shingle roof 6/12, wide shed dormers, exposed logs, stone fireplace/chimney, red windows/doors; photos site + SW log house 1913; arson 1991/reconstruction noted', 'Queue footprint 265m2 height 4.525635242462158 floors None score 105.7 front edge 1'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 265m2/17x17m oversize vs 40x48ft log house (178m2); includes porch/spring-house or reconstructed mass, needs rematch',mismatch='footprint-oversize-log-house',az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
