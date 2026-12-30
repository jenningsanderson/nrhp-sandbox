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
 {'gersId':'d0919f44-db8d-4323-be6b-aac80cfa300c','version':2,
  'outline':[[-123.0892988,44.0420269],[-123.0893615,44.0420281],[-123.0893586,44.0421071],[-123.0895102,44.0421101],[-123.0895149,44.0419868],[-123.0893004,44.0419826],[-123.0892988,44.0420269]]},
]
footprints.use(FOOTPRINTS, name='Patterson--Stratton House')
from _t10_helpers import *
from _oregon_finish import finish
REF='92001262'; AZ=270
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 1.5st Craftsman L-plan 38x50ft beveled siding hipped roof,NW corner porch hexagonal hip boxed posts,multi-pane+1/1 sash,sleeping porch E,photo elevations
b=B(REF,wall=(0.72, 0.66, 0.55),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.55, 0.32, 0.24))
EAVE=5.6; TOTAL=8.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=2.2)
porch_front(b,FRONT,0.74,2.6,3.2,6);dormers_front(b,FRONT,2,EAVE,TOTAL);chimneys(b,1,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): 1.5st volume raised (EAVE 4.6->5.6, TOTAL 7.8->8.8), hexagonal corner porch widened/deepened, second dormer
band(b,EAVE-0.35,EAVE,'trim',0.12)
finish(b,EAVE,TOTAL,['1.5st Craftsman L-plan 38x50ft beveled siding hipped roof,NW corner porch hexagonal hip boxed posts,multi-pane+1/1 sash,sleeping porch E,photo elevations','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
