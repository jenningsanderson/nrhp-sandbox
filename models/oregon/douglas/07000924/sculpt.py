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
 {'gersId':'ddbb93ae-ece6-4f87-b59f-63036da987bf','version':2,
  'outline':[[-123.2239938,43.472152],[-123.2241329,43.4721726],[-123.2241524,43.4721034],[-123.2240133,43.4720828],[-123.2239938,43.472152]]},
]
footprints.use(FOOTPRINTS, name='English Settlement School')
from _t10_helpers import *
from _oregon_finish import finish
REF='07000924'; AZ=90
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 1st balloon-frame rectangular school,front-gabled E entrance,shiplap,3 tall 4/4 windows N+S,fieldstone step,metal/shingle gable roof,photo N/W+S
b=B(REF,wall=(0.72, 0.66, 0.55),roof=(0.62, 0.62, 0.6),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=3.8; TOTAL=7.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.0,arch=False,storefront=False,win_h=1.5)
chimneys(b,1,TOTAL)
# Independent review (separate agent, did not sculpt): front gable steepened (TOTAL 6.4->7.6) and tall 4/4 window band added per N/W photo/Sec7
panels(b,FRONT,8,0.7,3.1,w=1.4,arch=True)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['1st balloon-frame rectangular school,front-gabled E entrance,shiplap,3 tall 4/4 windows N+S,fieldstone step,metal/shingle gable roof,photo N/W+S','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
