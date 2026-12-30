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
 {'gersId':'6c41f1b7-35a3-46f5-a2d6-d0b85c079457','version':1,
  'outline':[[-122.846769,42.287287],[-122.8467349,42.2872874],[-122.8467355,42.2873201],[-122.846864,42.2873189],[-122.8468643,42.28734],[-122.8469155,42.2873395],[-122.8469151,42.2873184],[-122.8469484,42.2873181],[-122.8469479,42.2872854],[-122.8468327,42.2872865],[-122.8468324,42.2872657],[-122.8468883,42.2872651],[-122.8468882,42.2872596],[-122.8469246,42.2872593],[-122.846924,42.2872264],[-122.8468841,42.2872268],[-122.8468842,42.2872317],[-122.8467566,42.2872329],[-122.8467572,42.2872678],[-122.8467686,42.2872677],[-122.846769,42.287287]]},
]
footprints.use(FOOTPRINTS, name='Eden Valley Orchard')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='00000802'; AZ=90
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# Stewart-Voorhies House (principal bldg of Eden Valley Orchard ensemble), 2.5st Colonial Revival weatherboard, two-story columned portico, tall white chimneys, gable roof, sunroom wing; photos viewed
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.42, 0.4, 0.38),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.92, 0.9, 0.85)
EAVE=7; TOTAL=10.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); b.gable_roof(EAVE,TOTAL)
openings(b,FRONT,2,EAVE,spacing=2.9,w=1.0,win_h=1.5)
columns_front(b,FRONT,6,6.8,2.2,0.62); pediment_front(b,FRONT,EAVE,9.2,0.62,2.2)
chimneys(b,2,TOTAL); dormers_front(b,FRONT,2,EAVE,TOTAL)
# Independent review (separate agent, did not sculpt): two-story columned portico + pediment added (was absent)
columns_front(b,FRONT,4,6.8,2.4,0.55,0.34)
pediment_front(b,FRONT,6.8,8.6,0.6,2.2)
finish(b,EAVE,TOTAL,['Stewart-Voorhies House (principal bldg of Eden Valley Orchard ensemble), 2.5st Colonial Revival weatherboard, two-story columned portico, tall white chimneys, gable roof, sunroom wing; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=55,height_note='Eave/total from nomination stories/form and photos; see evidence')
