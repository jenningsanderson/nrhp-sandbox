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
 {'gersId':'f53e6dfd-3350-4cd5-859c-a6affcf3c6a9','version':2,
  'outline':[[-123.8345335,46.1866107],[-123.8346902,46.1866076],[-123.8346837,46.1864529],[-123.834527,46.1864561],[-123.8345335,46.1866107]]},
]
footprints.use(FOOTPRINTS, name='Flavel, George C. and Winona, House')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='91000054'; AZ=180
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1879 1.5st vernacular Gothic frame house, N-S plan, main gable, wraparound porch two sides turned posts/jigsaw braces, rear 1st kitchen addition flat roof in footprint, corbelled brick chimney; photos viewed
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.42, 0.39, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.92, 0.9, 0.85)
EAVE=5.5; TOTAL=9.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL,axis=[0,1])
openings(b,FRONT,2,EAVE,spacing=2.7,w=0.95,win_h=1.4)
porch_front(b,FRONT,0.95,2.4,3.2,6); chimneys(b,1,TOTAL+0.8)
# Independent review (separate agent, did not sculpt): wraparound porch deepened/widened, gable steepened (TOTAL 9->9.8)
finish(b,EAVE,TOTAL,['1879 1.5st vernacular Gothic frame house, N-S plan, main gable, wraparound porch two sides turned posts/jigsaw braces, rear 1st kitchen addition flat roof in footprint, corbelled brick chimney; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-35,height_note='Eave/total from nomination stories/form and photos; see evidence')
