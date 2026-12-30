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
from footprint_builder import B,record
import footprints
FOOTPRINTS=[
 {'gersId':'e43d2608-9e1a-409d-9970-6d8519a38d5b','version':2,
  'outline':[[-123.0818345,44.0414349],[-123.0819743,44.041434],[-123.0819739,44.0414019],[-123.0819846,44.0414018],[-123.0819842,44.0413703],[-123.0819515,44.0413705],[-123.0819511,44.0413439],[-123.0819648,44.0413438],[-123.0819638,44.0412721],[-123.0819253,44.0412723],[-123.081925,44.0412554],[-123.0817775,44.0412564],[-123.0817787,44.0413451],[-123.0818055,44.0413449],[-123.0818058,44.041368],[-123.0818336,44.0413678],[-123.0818345,44.0414349]]},
]
footprints.use(FOOTPRINTS, name='Dorris, Benjamin Franklin, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='96000171'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st Italianate L-plan weatherboard 1st/decorative shingles 2nd,hipped roof 7.5/12 flat metal centre,wrap front porch,tall sash,photo S/N-W
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.55, 0.32, 0.24))
EAVE=6.8; TOTAL=10.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.96,2.5,3.4,7);chimneys(b,1,TOTAL);bay_front(b,FRONT,2,EAVE,0.76,2.6)
# Independent review (tranche13, separate agent, did not sculpt): wrap porch widened/deepened, hip roof pitch raised TOTAL 9.8->10.8 (7.5/12 pitch per Section 7)
band(b,EAVE-0.4,EAVE,'trim',0.13)
finish(b,EAVE,TOTAL,['2st Italianate L-plan weatherboard 1st/decorative shingles 2nd,hipped roof 7.5/12 flat metal centre,wrap front porch,tall sash,photo S/N-W','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
