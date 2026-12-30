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
 {'gersId':'ce4dac11-b0d8-4aef-9080-8ef1db9d9867','version':5,
  'outline':[[-118.7893993,45.6748037],[-118.7893993,45.6749762],[-118.7895441,45.6749762],[-118.7895441,45.6748037],[-118.7893993,45.6748037]]},
]
footprints.use(FOOTPRINTS, name='Clarke, William J. and Lodema, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='97000576'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st Craftsman bungalow irregular plan side gable+front gable dormer,narrow cedar siding,brick porch piers/chimney lattice,projecting beam ends,55 windows leaded,photo S front
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.55, 0.32, 0.24))
EAVE=6.4; TOTAL=9.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.87,2.5,3.4,6);dormers_front(b,FRONT,1,EAVE,TOTAL);chimneys(b,1,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): front porch widened/deepened on brick piers, front gable dormer pediment added (render plain box)
pediment_front(b,FRONT,EAVE,TOTAL,0.42,0.7);band(b,0,0.9,'accent',0.11)
finish(b,EAVE,TOTAL,['2st Craftsman bungalow irregular plan side gable+front gable dormer,narrow cedar siding,brick porch piers/chimney lattice,projecting beam ends,55 windows leaded,photo S front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
