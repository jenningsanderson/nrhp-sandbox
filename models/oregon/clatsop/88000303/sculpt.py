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
 {'gersId':'9ee02aa3-bc59-4be3-b519-f1cb1d632e56','version':4,
  'outline':[[-123.8251003,46.1858915],[-123.8249811,46.1859013],[-123.8250076,46.1860559],[-123.8251269,46.186046],[-123.8251003,46.1858915]]},
]
footprints.use(FOOTPRINTS, name='Noonan--Norblad House')
from _t10_helpers import *
from _oregon_finish import finish
REF='88000303'; AZ=0
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st+basement/attic Dutch Colonial 28x53ft gambrel cross boxed eaves,bevel siding,N formal facade Tuscan portico/porch enclosed glazing,photo N/E
b=B(REF,wall=(0.55, 0.58, 0.55),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.55, 0.32, 0.24))
EAVE=6.4; TOTAL=10.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.8,2.3,3.5,5);dormers_front(b,FRONT,2,EAVE,TOTAL);chimneys(b,1,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): gambrel front gable pediment added (was plain hip), porch widened/deepened
pediment_front(b,FRONT,EAVE,TOTAL,0.68,0.7)
finish(b,EAVE,TOTAL,['2st+basement/attic Dutch Colonial 28x53ft gambrel cross boxed eaves,bevel siding,N formal facade Tuscan portico/porch enclosed glazing,photo N/E','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
