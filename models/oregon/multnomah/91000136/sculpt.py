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
 {'gersId':'88fc78d5-3871-4ad3-9cbd-fbb356b5ee5a','version':1,
  'outline':[[-122.6998822,45.5320938],[-122.6998842,45.5321842],[-122.7000133,45.5321828],[-122.7000142,45.5322232],[-122.7001094,45.5322222],[-122.7001065,45.5320913],[-122.6998822,45.5320938]]},
]
footprints.use(FOOTPRINTS, name='Holman, Capt. Herbert, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='91000136'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 3st Queen Anne/Colonial Revival clapboard ground shingle upper corner pilasters,symmetrical S facade porch,rounded bay,hip/gable roof dormers,photo S/rear
b=B(REF,wall=(0.62, 0.58, 0.5),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.55, 0.32, 0.24))
EAVE=8.8; TOTAL=13.0; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,3,EAVE,spacing=3.0,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.87,2.5,3.6,6);bay_front(b,FRONT,3,EAVE,0.24,3.7);dormers_front(b,FRONT,2,EAVE,TOTAL);chimneys(b,1,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): rounded bay enlarged, porch widened/deepened, roof raised TOTAL 12.2->13.0 for 3st Queen Anne massing
band(b,5.8,6.05,'trim',0.11)
finish(b,EAVE,TOTAL,['3st Queen Anne/Colonial Revival clapboard ground shingle upper corner pilasters,symmetrical S facade porch,rounded bay,hip/gable roof dormers,photo S/rear','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
