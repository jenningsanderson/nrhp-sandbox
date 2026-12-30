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
 {'gersId':'6a674bb7-b1a3-4d1e-8e7b-297792cae22f','version':1,
  'outline':[[-122.7940257,45.0674816],[-122.7943289,45.0674779],[-122.7943275,45.0674192],[-122.7943544,45.0674189],[-122.7943524,45.0673355],[-122.7943254,45.0673358],[-122.794322,45.0671975],[-122.7943897,45.0671967],[-122.7943871,45.0670948],[-122.794349,45.0670953],[-122.7943472,45.0670212],[-122.7938476,45.0670274],[-122.7938495,45.0671066],[-122.7938706,45.0671063],[-122.7938731,45.0672052],[-122.7940389,45.0672031],[-122.7940402,45.0672531],[-122.7938644,45.0672553],[-122.7938649,45.0672733],[-122.7938166,45.0672738],[-122.7938174,45.0673029],[-122.7937603,45.0673036],[-122.7937137,45.0673358],[-122.7937156,45.0674154],[-122.7937521,45.0674439],[-122.7938184,45.0674431],[-122.7938194,45.0674842],[-122.7938703,45.0674836],[-122.7938711,45.067518],[-122.7940266,45.0675161],[-122.7940257,45.0674816]]},
]
footprints.use(FOOTPRINTS, name="St. Mary's Roman Catholic Church")
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='76001583'; AZ=270
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1912 Late High Victorian Gothic St Mary's, cruciform brick church, polygonal apse, transepts, stained glass, tall W spire and smaller crossing spire, steep roofs; photos viewed. HELD footprint
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.4, 0.38, 0.36),trim=(0.85, 0.82, 0.75),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.55, 0.32, 0.24)
EAVE=10; TOTAL=30; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,15)
openings(b,FRONT,1,EAVE,spacing=4.0,w=1.4,arch=True,win_h=3.6)
prism(b,b.cx-17,b.cy+6,4.2,0,18,'wall',n=8); cone(b,b.cx-17,b.cy+6,4.6,18,30,'roof',n=8)
prism(b,b.cx+4,b.cy+6,1.4,12,17,'wall',n=8); cone(b,b.cx+4,b.cy+6,1.7,17,22,'roof',n=8)
# Independent review (separate agent, did not sculpt): held confirmed (2093m2 parish/school merged); TOTAL corrected 26->30 to W spire, rose/arch added on held model
from _oregon_review_helpers import arch_front
arch_front(b,FRONT,0.5,3.6,0.2,7.5)
finish(b,EAVE,TOTAL,["1912 Late High Victorian Gothic St Mary's, cruciform brick church, polygonal apse, transepts, stained glass, tall W spire and smaller crossing spire, steep roofs; photos viewed. HELD footprint",'Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=True,held_reason='Footprint 2093 m2 includes large south parish/school block merged with cruciform church; nomination church alone is far smaller, rooted extrusion would misstate church mass',mismatch='Footprint 2093 m2 includes large south parish/school block merged with cruciform church; nomination church alone is far smaller, rooted extrusion would misstate church mass',az=-125,height_note='Eave/total from nomination stories/form and photos; see evidence')
