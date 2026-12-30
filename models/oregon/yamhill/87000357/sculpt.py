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
 {'gersId':'3ab563d9-cf8b-4802-bc78-b26239c5c939','version':2,
  'outline':[[-123.080393,45.222191],[-123.080481,45.222147],[-123.080252,45.221921],[-123.080164,45.221965],[-123.080393,45.222191]]},
]
footprints.use(FOOTPRINTS, name='Free Methodist Church')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='87000357'; AZ=135
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1885 1st Free Methodist Church, rectangular 3 bays deep, horizontal siding, steep gable boxed eaves, round-arch 1/1 sash cap moldings, altered front entry, rear parsonage addition in long footprint; photo viewed
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.42, 0.39, 0.36),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.92, 0.9, 0.85)
EAVE=4.5; TOTAL=8.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,1,EAVE,spacing=3.5,w=1.1,arch=True,win_h=2.2)
porch_front(b,FRONT,0.55,2.0,3.4,4); chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): front entry porch widened, round-arch front window added, gable steepened (TOTAL 8->8.6)
from _oregon_review_helpers import arch_front
arch_front(b,FRONT,0.5,2.2,1.2,4.6)
finish(b,EAVE,TOTAL,['1885 1st Free Methodist Church, rectangular 3 bays deep, horizontal siding, steep gable boxed eaves, round-arch 1/1 sash cap moldings, altered front entry, rear parsonage addition in long footprint; photo viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 135'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=10,height_note='Eave/total from nomination stories/form and photos; see evidence')
