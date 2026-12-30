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
 {'gersId':'059a5718-cb7d-4c4e-9a6e-129b9b7b406a','version':3,
  'outline':[[-122.9610679,42.3415274],[-122.9610901,42.3415307],[-122.9611034,42.3415278],[-122.9611045,42.3415236],[-122.9611632,42.3415323],[-122.9611758,42.3414858],[-122.9611878,42.3414876],[-122.9611963,42.3414561],[-122.9611301,42.3414462],[-122.9611322,42.3414383],[-122.9611238,42.3414307],[-122.9610867,42.3414252],[-122.9611094,42.341341],[-122.9611595,42.3413484],[-122.9611704,42.3413083],[-122.9611257,42.3413017],[-122.9611266,42.3412985],[-122.9611126,42.3412964],[-122.9610814,42.3412832],[-122.9610417,42.3412859],[-122.9610336,42.3413158],[-122.9610032,42.3413112],[-122.96097,42.341434],[-122.960941,42.3414297],[-122.9609269,42.3414817],[-122.9609585,42.3414864],[-122.960951,42.3415138],[-122.961022,42.3415244],[-122.9610307,42.3414922],[-122.9610458,42.3414944],[-122.9610491,42.3414822],[-122.9610688,42.3414852],[-122.961059,42.3415214],[-122.9610679,42.3415274]]},
]
footprints.use(FOOTPRINTS, name='Carpenter, A.S.V., and Helen Bundy House')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='05001456'; AZ=180
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 'Topsides' English Cottage/Tudor main house 2.5st masonry, stone-tile walls, steep intersecting roofs, two front gables, gable dormers with brown cut shingles, steel sash; estate outbuildings excluded; photos viewed
b=B(REF,wall=(0.8, 0.76, 0.68),roof=(0.45, 0.38, 0.3),trim=(0.6, 0.48, 0.36),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.8, 0.76, 0.68)
EAVE=7; TOTAL=11.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=2.8,w=1.0,win_h=1.4)
dormers_front(b,FRONT,3,EAVE,TOTAL); bay_front(b,FRONT,2,EAVE,0.28,2.8); chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): gable dormers (4) and two masonry chimneys added per Sec7/photo (were absent)
dormers_front(b,FRONT,4,EAVE,TOTAL)
chimneys(b,2,TOTAL+0.6)
finish(b,EAVE,TOTAL,["'Topsides' English Cottage/Tudor main house 2.5st masonry, stone-tile walls, steep intersecting roofs, two front gables, gable dormers with brown cut shingles, steel sash; estate outbuildings excluded; photos viewed",'Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-35,height_note='Eave/total from nomination stories/form and photos; see evidence')
