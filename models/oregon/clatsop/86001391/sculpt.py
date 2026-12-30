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
 {'gersId':'66aa2a8a-3698-4287-85c7-4980aa901f91','version':2,
  'outline':[[-123.8007469,46.1927505],[-123.8009186,46.1927673],[-123.8009352,46.1926862],[-123.8007635,46.1926693],[-123.8007469,46.1927505]]},
]
footprints.use(FOOTPRINTS, name='Young, Andrew, House')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF='86001391'; AZ=22
# Young, Andrew, House, Astoria — bespoke manual sculpt, tranche9
# Evidence read/viewed: Nomination: 1.5st vernacular Gothic weatherboard rectangle E-W gable comp shingles, south front dominant veranda square posts jigsaw brackets balustrade, falsefront east kitchen wing pent roof, 4/4 sash; photos west+south, south front
b=B(REF,wall=(0.84, 0.82, 0.76),roof=(0.4, 0.38, 0.35),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.3, 0.28))
EAVE=3.9; TOTAL=6.6; FRONT=2
b.walls(EAVE,mat='wall')
bcx=(min(p[0] for p in b.pts)+max(p[0] for p in b.pts))/2; bcy=(min(p[1] for p in b.pts)+max(p[1] for p in b.pts))/2
b.gable_roof(EAVE,TOTAL,hip=False)
panels(b,0,4,1,2.9,w=1.0,arch=False,door_at=None)  # edge 0 L=13.4m floor0
panels(b,1,3,1,2.9,w=1.0,arch=False,door_at=None)  # edge 1 L=9.1m floor0
panels(b,2,4,1,2.9,w=1.0,arch=False,door_at=2)  # edge 2 L=13.4m floor0
panels(b,3,3,1,2.9,w=1.0,arch=False,door_at=None)  # edge 3 L=9.1m floor0
b.porch(FRONT,width_frac=0.62,h=3.3,depth=2.1)
b.box('wall',bcx+6.2,bcy,0,4.6,2.4,8.6,yaw=0.14)
b.chimney(-3,0,7.2)
# Independent review fix: E-W gable prism overshot the veranda front; rebuilt footprint-following gable, falsefront kitchen wing retained.
finish(b,EAVE,TOTAL,['Nomination: 1.5st vernacular Gothic weatherboard rectangle E-W gable comp shingles, south front dominant veranda square posts jigsaw brackets balustrade, falsefront east kitchen wing pent roof, 4/4 sash; photos west+south, south front', 'Queue footprint 122m2 height 4.885641098022461 floors None score 114.8 front edge 2'],['Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain', 'Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Overture height adopted/checked vs nomination stories; see evidence')
