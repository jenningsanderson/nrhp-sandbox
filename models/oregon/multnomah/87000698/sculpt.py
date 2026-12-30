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
 {'gersId':'b2246c17-c762-473b-8c58-dc56393cb4fe','version':1,
  'outline':[[-122.6817221,45.5257104],[-122.6817121,45.5254711],[-122.6813272,45.525479],[-122.6813325,45.5256061],[-122.6813386,45.5257514],[-122.68158,45.5257464],[-122.6817235,45.5257434],[-122.6817221,45.5257104]]},
]
footprints.use(FOOTPRINTS, name='Ballou & Wright Company Building')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='87000698'; AZ=90
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1921 5st reinforced-concrete warehouse 100x100ft, sand-gray brick E/N, strip pilasters, cast-stone string courses/parapet escutcheons, flat roof, elevator tower at NW; 1st S annex excluded from footprint; photos viewed
b=B(REF,wall=(0.72, 0.66, 0.58),roof=(0.45, 0.43, 0.4),trim=(0.88, 0.84, 0.76),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.72, 0.66, 0.58)
EAVE=20; TOTAL=27; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,3.8,4.4,'trim',0.12); band(b,19.0,20.0,'trim',0.14)
openings(b,FRONT,5,EAVE,spacing=4.0,w=2.3,storefront=True,win_h=2.2)
b.box('wall',b.cx-10,b.cy+10,EAVE,27,6,6)
# Independent review (separate agent, did not sculpt): industrial sash enlarged (spacing/w/win_h up), NW elevator tower raised to TOTAL 27
finish(b,EAVE,TOTAL,['1921 5st reinforced-concrete warehouse 100x100ft, sand-gray brick E/N, strip pilasters, cast-stone string courses/parapet escutcheons, flat roof, elevator tower at NW; 1st S annex excluded from footprint; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form and photos; see evidence')
