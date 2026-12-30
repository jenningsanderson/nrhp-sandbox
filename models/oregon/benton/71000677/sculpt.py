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
 {'gersId':'8530d380-9b6d-4f18-ab12-23d41fe223e4','version':2,
  'outline':[[-123.2659277,44.5643598],[-123.2660315,44.5643851],[-123.2660828,44.5642782],[-123.2661172,44.5642865],[-123.2661369,44.5642454],[-123.2661971,44.56426],[-123.2662141,44.5642245],[-123.2662089,44.5642232],[-123.2662377,44.5641632],[-123.2660545,44.5641185],[-123.2660201,44.5641902],[-123.2659833,44.5641813],[-123.2659471,44.5642567],[-123.265974,44.5642633],[-123.2659277,44.5643598]]},
]
footprints.use(FOOTPRINTS, name='Episcopal Church of the Good Samaritan')
from _t10_helpers import *
from _oregon_finish import finish
REF='71000677'; AZ=270
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# frame Gothic cruciform church ~90ft,shiplap,pointed-arch windows,buttresses,rose window over W entry,belfry over crossing with spire,photo NW
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=5.2; TOTAL=12.8; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,9.0,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.0,arch=True,storefront=False,win_h=1.5)
prism(b,b.cx,b.cy,1.7,EAVE,9.6,'wall',n=8)
cone(b,b.cx,b.cy,2.0,9.6,12.8,'roof',n=8)
# Independent review (separate agent, did not sculpt): crossing belfry spire made taller/narrower (TOTAL 9.0->12.8) with rose window per NW photo/Sec7 (belfry over crossing, Greek cross)
cone(b,b.cx,b.cy,1.15,9.6,12.8,'roof',n=8)
prism(b,b.cx,b.cy,0.55,5.6,6.7,'glass',n=12)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['frame Gothic cruciform church ~90ft,shiplap,pointed-arch windows,buttresses,rose window over W entry,belfry over crossing with spire,photo NW','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
