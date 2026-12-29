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
from _oregon_builder import B,record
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
