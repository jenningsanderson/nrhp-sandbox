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
 {'gersId':'05422a50-12ee-4dfe-9000-066698eff10c','version':1,
  'outline':[[-124.1282049,44.1373932],[-124.1282022,44.1373932],[-124.1281857,44.1373982],[-124.1281732,44.1374074],[-124.1281665,44.1374193],[-124.1281666,44.1374248],[-124.1281667,44.1374322],[-124.1281737,44.137444],[-124.1281865,44.137453],[-124.1282031,44.1374578],[-124.128221,44.1374577],[-124.1282375,44.1374527],[-124.12825,44.1374435],[-124.1282567,44.1374316],[-124.1282565,44.1374187],[-124.1282495,44.1374069],[-124.1282367,44.1373979],[-124.1282201,44.1373931],[-124.1282049,44.1373932]]},
]
footprints.use(FOOTPRINTS, name='Heceta Head Lighthouse and Keepers Quarters')
from _t10_helpers import *
from _oregon_finish import finish
REF='78002296'; AZ=270
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# conical stuccoed brick tower 42ft to lantern floor,24.5ft base diameter,sandstone trim,16-sided glazed lantern 3 tiers,iron railing,photo distant tower; keepers quarters separate not in footprint
b=B(REF,wall=(0.84,0.82,0.78),roof=(0.15, 0.15, 0.16),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=12.8; TOTAL=17.0; FRONT=0  # lighthouse footprint edges <3m; front_edge inapplicable
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,3,EAVE,spacing=3.0,w=0.8,arch=False,storefront=False,win_h=1.5)
prism(b,b.cx,b.cy,2.3,12.8,15.0,'glass',n=16)
cone(b,b.cx,b.cy,2.7,15.0,17.0,'roof',n=16)
band(b,12.2,12.8,'trim',0.18)
# Independent review (separate agent, did not sculpt): conical tower taper (stacked rings 24.5ft base to lantern), gallery ring and watchroom windows added per photo/Sec7
prism(b,b.cx,b.cy,3.7,0,3.0,'wall',n=16)
prism(b,b.cx,b.cy,3.1,3.0,7.0,'wall',n=16)
prism(b,b.cx,b.cy,2.65,7.0,12.8,'wall',n=16)
prism(b,b.cx,b.cy,3.0,12.5,12.95,'accent',n=16)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['conical stuccoed brick tower 42ft to lantern floor,24.5ft base diameter,sandstone trim,16-sided glazed lantern 3 tiers,iron railing,photo distant tower; keepers quarters separate not in footprint','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
