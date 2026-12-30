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
 {'gersId':'42c4f2fb-ecd7-4ba2-aef2-a5a99ee00687','version':4,
  'outline':[[-123.5844036,42.5979421],[-123.5842941,42.597947],[-123.5843036,42.5980631],[-123.5844132,42.5980582],[-123.5844036,42.5979421]]},
]
footprints.use(FOOTPRINTS, name='Rand Ranger Station')
from _t10_helpers import *
from _oregon_finish import finish
REF='99000703'; AZ=180
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 1.5st wood-frame ranger residence,channel siding,medium wood-shingle gable,large shed dormers front/rear,open eaves,gabled entry porch arched opening tapering columns,2 brick chimneys,photo residence
b=B(REF,wall=(0.55, 0.48, 0.38),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=4.4; TOTAL=7.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.5)
dormers_front(b,FRONT,1,EAVE,TOTAL)
porch_front(b,FRONT,0.34,1.7,3.0,2)
chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): large shed dormer and gabled entry porch enlarged per residence photo/Sec7
dormers_front(b,FRONT,2,EAVE,TOTAL)
porch_front(b,FRONT,0.46,2.0,3.3,2)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['1.5st wood-frame ranger residence,channel siding,medium wood-shingle gable,large shed dormers front/rear,open eaves,gabled entry porch arched opening tapering columns,2 brick chimneys,photo residence','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
