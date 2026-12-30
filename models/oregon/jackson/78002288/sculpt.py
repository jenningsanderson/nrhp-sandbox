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
 {'gersId':'3599f036-7d49-47fc-9366-5c75b0c85c54','version':1,
  'outline':[[-122.71572,42.1976435],[-122.7157307,42.1978193],[-122.7159615,42.1978117],[-122.7159581,42.1977548],[-122.7159998,42.1977534],[-122.7159926,42.1976345],[-122.71572,42.1976435]]},
]
footprints.use(FOOTPRINTS, name='IOOF Building')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='78002288'; AZ=180
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 2st eclectic brick IOOF commercial bldg, S front, upper 4/4 sash, cornice/brick coping/parapet metal finials, awning over remodeled storefronts, rear additions in footprint; photos viewed
b=B(REF,wall=(0.72, 0.58, 0.48),roof=(0.48, 0.45, 0.42),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.72, 0.58, 0.48)
EAVE=9; TOTAL=10.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,8.1,9.0,'trim',0.15)
openings(b,FRONT,2,EAVE,spacing=2.8,w=1.1,arch=True,storefront=True,win_h=1.8)
awning_front(b,FRONT,4.2,0.92,1.6); crests(b,FRONT,EAVE,7)
# Independent review (separate agent, did not sculpt): parapet finials increased, cornice band strengthened per photo
band(b,8.4,9.2,'trim',0.2)
finish(b,EAVE,TOTAL,['2st eclectic brick IOOF commercial bldg, S front, upper 4/4 sash, cornice/brick coping/parapet metal finials, awning over remodeled storefronts, rear additions in footprint; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-35,height_note='Eave/total from nomination stories/form and photos; see evidence')
