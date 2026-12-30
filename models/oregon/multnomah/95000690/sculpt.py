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
 {'gersId':'f79a181d-03f6-4c9e-8828-6f2b341bf4f4','version':1,
  'outline':[[-122.6974808,45.5237606],[-122.6976941,45.5237559],[-122.6976914,45.5236808],[-122.6976646,45.5236817],[-122.6976646,45.5235812],[-122.6976901,45.5235793],[-122.697686,45.5234628],[-122.6974661,45.5234534],[-122.6974808,45.5237606]]},
]
footprints.use(FOOTPRINTS, name='Hill Hotel')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='95000690'; AZ=180
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1904 Hill Hotel 5st+basement Georgian/American Renaissance, stucco/brick trapezoidal footprint, S Burnside entrance porch three brick piers arches, regular sash bays, parapet (cornice lost S/E 1959); photos viewed
b=B(REF,wall=(0.62, 0.52, 0.44),roof=(0.48, 0.46, 0.43),trim=(0.85, 0.8, 0.72),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.62, 0.52, 0.44)
EAVE=17; TOTAL=18.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,15.8,17,'trim',0.13)
openings(b,FRONT,5,EAVE,spacing=2.9,w=1.05,storefront=True,win_h=1.5)
porch_front(b,FRONT,0.6,3.0,4.2,3)
# Independent review (separate agent, did not sculpt): S entrance porch brick piers + arch added (was thin porch slab), 10ft porch depth
columns_front(b,FRONT,3,4.2,3.0,0.7,0.55)
from _oregon_review_helpers import arch_front
arch_front(b,FRONT,0.5,4.0,0.2,4.4)
finish(b,EAVE,TOTAL,['1904 Hill Hotel 5st+basement Georgian/American Renaissance, stucco/brick trapezoidal footprint, S Burnside entrance porch three brick piers arches, regular sash bays, parapet (cornice lost S/E 1959); photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-35,height_note='Eave/total from nomination stories/form and photos; see evidence')
