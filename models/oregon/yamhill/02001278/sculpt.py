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
 {'gersId':'db1ecc45-39f6-4550-a357-d9e752aada72','version':2,
  'outline':[[-123.112428,45.246226],[-123.112475,45.246085],[-123.112334,45.246061],[-123.112287,45.246203],[-123.112428,45.246226]]},
]
footprints.use(FOOTPRINTS, name='Evangelical Church of Lafayette')
from _t10_helpers import *
from _oregon_finish import finish
REF='02001278'; AZ=90
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# Queen Anne gable-roofed church,rectangular volume,SE spire/bell tower,horizontal siding+decorative shingling,arched stained-glass windows,E double doors fan transom,fish-scale gable,photo front
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=5.4; TOTAL=14.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,9.5,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.1,arch=True,storefront=False,win_h=1.5)
tower_corner(b,FRONT,side=1,size=3.2,h=9.5,roof_h=4.5)
crests(b,FRONT,EAVE,3)
# Independent review (separate agent, did not sculpt): slender SE bell tower/spire narrowed and heightened (TOTAL 13.5->14.8) with fish-scale gable band per front photo/Sec7
cone(b,b.cx+5,b.cy,1.35,10.5,14.8,'roof',n=8)
band(b,4.6,5.4,'accent',0.10)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['Queen Anne gable-roofed church,rectangular volume,SE spire/bell tower,horizontal siding+decorative shingling,arched stained-glass windows,E double doors fan transom,fish-scale gable,photo front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
