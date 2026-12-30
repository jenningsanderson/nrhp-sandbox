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
 {'gersId':'ff294427-9176-4d3e-9384-3b6f29a590c4','version':1,
  'outline':[[-122.6269839,45.5085627],[-122.626983,45.5086922],[-122.6274663,45.5086938],[-122.6274672,45.5085643],[-122.6269839,45.5085627]]},
]
footprints.use(FOOTPRINTS, name='Oriental Apartments')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='92001377'; AZ=0
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1926 Tudor Revival 2st brick Oriental Apartments, long N facade to Harrison, steep front gable(s) half-timbered, arched main entrance, grouped casements, arched ground windows; S garages excluded; photos viewed
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.4, 0.36, 0.32),trim=(0.9, 0.87, 0.8),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.55, 0.32, 0.24)
EAVE=7; TOTAL=9.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=3.0,w=1.2,arch=True,win_h=1.5)
pediment_front(b,FRONT,EAVE,10.2,0.24,0.6); porch_front(b,FRONT,0.18,1.4,3.4,2)
dormers_front(b,FRONT,3,EAVE,TOTAL)
# Independent review (separate agent, did not sculpt): three prominent gabled wall dormers + central arched entrance added, spurious bay removed
from _oregon_review_helpers import arch_front
arch_front(b,FRONT,0.5,2.6,0.2,4.2)
finish(b,EAVE,TOTAL,['1926 Tudor Revival 2st brick Oriental Apartments, long N facade to Harrison, steep front gable(s) half-timbered, arched main entrance, grouped casements, arched ground windows; S garages excluded; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form and photos; see evidence')
