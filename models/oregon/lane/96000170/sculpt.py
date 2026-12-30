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
 {'gersId':'4c5bc90c-f183-41dc-9dd0-39c9af17021e','version':3,
  'outline':[[-123.0185135,44.046454],[-123.018614,44.046454],[-123.0186137,44.0464436],[-123.0186129,44.0463344],[-123.0185697,44.0463347],[-123.0185696,44.0462832],[-123.0185705,44.0462685],[-123.0184331,44.0462685],[-123.0184318,44.0465168],[-123.018452,44.046517],[-123.0184711,44.0465171],[-123.018512,44.0465174],[-123.0185135,44.046454]]},
]
footprints.use(FOOTPRINTS, name="Oregon Power Company's Springfield Substation")
from _t10_helpers import *
from _oregon_tranche1_helpers import gable_prism,hip_prism
from _oregon_finish import finish
REF='96000170'; AZ=225
# Bespoke manual sculpt tranche11 — evidence read/viewed below; form/features chosen for this building only.
# 1911 Oregon Power substation 2st brick Chicago/Commercial, corner Main/6th, tall upper sash, stone trim/belt, parapet cornice, ground storefronts awnings, lower S annex in footprint; photos viewed
b=B(REF,wall=(0.55, 0.32, 0.24),roof=(0.45, 0.43, 0.4),trim=(0.88, 0.84, 0.76),accent=(0.25, 0.28, 0.3))
b.colors['brick']=(0.55, 0.32, 0.24)
EAVE=9; TOTAL=10.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE); flat_roof2(b,EAVE); band(b,4.4,4.9,'trim',0.12); band(b,8.1,9.0,'trim',0.15)
openings(b,FRONT,2,EAVE,spacing=2.8,w=1.15,storefront=True,win_h=1.8)
awning_front(b,FRONT,3.6,0.9,2.2)
# Independent review (separate agent, did not sculpt): stepped parapet crests, awnings deepened, belt course added (1st front vs 2st rear read)
crests(b,FRONT,EAVE,6)
band(b,4.9,5.4,'trim',0.16)
finish(b,EAVE,TOTAL,['1911 Oregon Power substation 2st brick Chicago/Commercial, corner Main/6th, tall upper sash, stone trim/belt, parapet cornice, ground storefronts awnings, lower S annex in footprint; photos viewed','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 225'],['Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=-80,height_note='Eave/total from nomination stories/form and photos; see evidence')
