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
 {'gersId':'e03e2390-6227-409b-9073-31663cce84e6','version':2,
  'outline':[[-123.2804195,42.9270931],[-123.2803943,42.927058],[-123.2803402,42.9270788],[-123.2803048,42.9270293],[-123.2801228,42.9270991],[-123.2801453,42.9271161],[-123.2801179,42.9271266],[-123.2801413,42.9271594],[-123.2801718,42.9271478],[-123.2801841,42.927165],[-123.2802621,42.9271351],[-123.2803151,42.9272092],[-123.2804086,42.9271734],[-123.2803659,42.9271137],[-123.2804195,42.9270931]]},
]
footprints.use(FOOTPRINTS, name='Canyonville Methodist Church')
from _t10_helpers import *
from _oregon_finish import finish
REF='84002983'; AZ=90
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 1st Classic Revival frame church 25x50ft,gable roof clapboard,E front,bell tower/steeple in photo,added wings in footprint,photo front
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=4.4; TOTAL=9.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,7.4,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.0,arch=True,storefront=False,win_h=1.5)
prism(b,b.cx,b.cy,1.4,EAVE,7.0,'wall',n=4)
cone(b,b.cx,b.cy,1.7,7.0,8.6,'roof',n=4)
pediment_front(b,FRONT,EAVE,6.4,0.5,0.4)
# Independent review (separate agent, did not sculpt): square louvered belfry tower with low hip cap enlarged behind front gable and porch gable strengthened per front photo/Sec7; TOTAL 7.8->9.4
b.box('wall',b.cx,b.cy,4.4,8.2,3.0,3.0)
cone(b,b.cx,b.cy,2.3,8.2,9.4,'roof',n=4)
pediment_front(b,FRONT,3.2,5.2,0.55,1.6)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['1st Classic Revival frame church 25x50ft,gable roof clapboard,E front,bell tower/steeple in photo,added wings in footprint,photo front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
