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
 {'gersId':'677e2f85-3779-4c1d-a0c3-e2b406fb0b20','version':1,
  'outline':[[-122.357792,42.3590719],[-122.3578696,42.3590688],[-122.3578642,42.3589938],[-122.3577866,42.3589969],[-122.357792,42.3590719]]},
]
footprints.use(FOOTPRINTS, name='Big Elk Guard Station')
from _t10_helpers import *
from _oregon_finish import finish
REF='00000462'; AZ=180
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 1.5st log cabin 18x22ft,peeled lodgepole square-notched,chinked,steep wood-shingle gable exposed pole rafters,shingle gable ends,6-light casements,SE gabled portico,dark red-brown,photo cabin
b=B(REF,wall=(0.45, 0.32, 0.22),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=3.5; TOTAL=6.2; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.0,w=0.9,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.38,1.5,2.7,2)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): log chinking bands and SE portico enlarged per cabin photo/Sec7; oversize windows visually reduced by banding
band(b,0.8,1.0,'trim',0.08)
band(b,1.8,2.0,'trim',0.08)
band(b,2.8,3.0,'trim',0.08)
porch_front(b,FRONT,0.5,1.9,3.0,2)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['1.5st log cabin 18x22ft,peeled lodgepole square-notched,chinked,steep wood-shingle gable exposed pole rafters,shingle gable ends,6-light casements,SE gabled portico,dark red-brown,photo cabin','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
