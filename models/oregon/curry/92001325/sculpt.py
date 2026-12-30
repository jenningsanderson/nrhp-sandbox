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
 {'gersId':'d1a739da-af75-49be-88ae-15d928fa9b6d','version':4,
  'outline':[[-124.4802934,42.817745],[-124.4803348,42.8177453],[-124.4803335,42.8178417],[-124.4804236,42.8178423],[-124.4804257,42.817681],[-124.4802942,42.8176801],[-124.4802934,42.817745]]},
]
footprints.use(FOOTPRINTS, name='Sixes Hotel')
from _t10_helpers import *
from _oregon_finish import finish
REF='92001325'; AZ=180
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 2st balloon-frame tri-gabled ell hotel 26x55ft overall,shiplap under later cladding,S front porch,bunkhouse wing N at right angle in L footprint,photo S+side
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=5.8; TOTAL=8.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.62,2.0,2.9,4)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): S front porch/veranda widened and cross-gable pediment added per S photo/Sec7 (tri-gabled ell)
porch_front(b,FRONT,0.9,2.4,3.1,6)
pediment_front(b,FRONT,EAVE,8.8,0.4,0.8)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['2st balloon-frame tri-gabled ell hotel 26x55ft overall,shiplap under later cladding,S front porch,bunkhouse wing N at right angle in L footprint,photo S+side','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
