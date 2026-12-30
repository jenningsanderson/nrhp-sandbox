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
 {'gersId':'e0e85c78-0a95-4950-8c8a-24c2f824427a','version':1,
  'outline':[[-124.3752163,43.3412991],[-124.3753433,43.341294],[-124.3753373,43.3412081],[-124.3752093,43.3412133],[-124.3752163,43.3412991]]},
]
footprints.use(FOOTPRINTS, name='Cape Arago Lighthouse')
from _t10_helpers import *
from _oregon_finish import finish
REF='73002338'; AZ=90
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# octagonal tower integrated into 1st workroom,hip roof W dormer,beltcourse,4 tower windows S,gallery+lantern,photo distant island/station
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.15, 0.15, 0.16),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=4.2; TOTAL=14.5; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,6.4,mat='roof',hip=True)
openings(b,FRONT,1,EAVE,spacing=3.2,w=1.1,arch=False,storefront=False,win_h=1.5)
prism(b,b.cx,b.cy,2.5,0,11.0,'wall',n=8)
prism(b,b.cx,b.cy,1.6,11.0,13.0,'glass',n=8)
cone(b,b.cx,b.cy,1.9,13.0,14.5,'roof',n=8)
dormers_front(b,FRONT,1,EAVE,6.2)
# Independent review (separate agent, did not sculpt): gallery/beltcourse ring and tower window band added per station photo/Sec7 (octagonal tower in workroom)
prism(b,b.cx,b.cy,2.85,10.7,11.15,'accent',n=8)
band(b,5.2,5.6,'trim',0.28)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['octagonal tower integrated into 1st workroom,hip roof W dormer,beltcourse,4 tower windows S,gallery+lantern,photo distant island/station','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
