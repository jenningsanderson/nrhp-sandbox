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
 {'gersId':'cc6cbbdd-c042-44fb-b280-32cce452df7a','version':1,
  'outline':[[-122.6880377,45.5263415],[-122.6882373,45.5263371],[-122.6882225,45.5260618],[-122.6881649,45.5260637],[-122.6881631,45.526072],[-122.6881175,45.5260731],[-122.688117,45.5260645],[-122.6880436,45.5260662],[-122.6880464,45.5261212],[-122.6880269,45.5261217],[-122.6880377,45.5263415]]},
]
footprints.use(FOOTPRINTS, name='Swedish Evangelical Mission Covenant Church')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='82001514'; AZ=0
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1912 Swedish Tabernacle 2st brick c50x100ft N-S, symmetrical 3-bay N facade paired doors quadripartite window, battlemented pediment/stepped parapet gable, corner piers, W 5 bays segmental-arch auditorium windows, flat roof; photos viewed
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.45, 0.43, 0.4),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.55, 0.32, 0.24)
EAVE=12; TOTAL=13.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,0,1.4,'stone',0.12)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.4,arch=True,win_h=3.2)
pediment_front(b,FRONT,EAVE,14.6,0.5,0.6); crenellate(b,FRONT,EAVE,12)
# Independent review (separate agent, did not sculpt): battlemented pediment/crenellation + cross added, auditorium windows made tall 2-level not 3 small floors
from _oregon_review_helpers import arch_front
crenellate(b,FRONT,EAVE,9)
pediment_front(b,FRONT,EAVE,EAVE+1.8,0.42,0.6)
arch_front(b,FRONT,0.5,3.4,0.2,6.5)
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _mx,_my=(_a[0]+_c[0])/2,(_a[1]+_c[1])/2
b.box('trim',_mx,_my,EAVE+1.6,EAVE+3.0,0.18,0.18)
finish(b,EAVE,TOTAL,['1912 Swedish Tabernacle 2st brick c50x100ft N-S, symmetrical 3-bay N facade paired doors quadripartite window, battlemented pediment/stepped parapet gable, corner piers, W 5 bays segmental-arch auditorium windows, flat roof; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=145,height_note='Eave/total from nomination stories/form and photos; see evidence')
