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
 {'gersId':'60ac54c1-4f07-43fa-90b6-671cb2b1a07f','version':1,
  'outline':[[-123.2974745,44.3151618],[-123.2974647,44.3150891],[-123.2973015,44.3151005],[-123.2973113,44.3151731],[-123.2973183,44.3151726],[-123.2974592,44.3151628],[-123.2974745,44.3151618]]},
]
footprints.use(FOOTPRINTS, name='Monroe State Bank Building')
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='92000065'; AZ=180
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1911 2st reinforced-concrete Monroe State Bank, incised stucco, decorative stepped parapet with name panel, Commercial Style, large ground display windows, three upper sash on S front; photos viewed
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.52, 0.5, 0.47),trim=(0.94, 0.92, 0.88),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.92, 0.9, 0.85)
EAVE=7.5; TOTAL=9; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,3.9,4.3,'trim',0.1)
openings(b,FRONT,2,EAVE,spacing=3.8,w=1.5,storefront=True,win_h=1.7)
crests(b,FRONT,EAVE,3); crenellate(b,FRONT,EAVE,10)
# Independent review (separate agent, did not sculpt): stepped parapet + name panel pediment added, storefront bays widened
crests(b,FRONT,EAVE,5)
pediment_front(b,FRONT,EAVE,EAVE+1.4,0.5,0.5)
finish(b,EAVE,TOTAL,['1911 2st reinforced-concrete Monroe State Bank, incised stucco, decorative stepped parapet with name panel, Commercial Style, large ground display windows, three upper sash on S front; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-35,height_note='Eave/total from nomination stories/form and photos; see evidence')
