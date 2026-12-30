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
 {'gersId':'57f28943-a166-42ab-ba36-d3107cd9ee32','version':2,
  'outline':[[-124.0629796,44.6242578],[-124.0631164,44.6241438],[-124.0629926,44.6240686],[-124.0629149,44.6241334],[-124.0629826,44.6241745],[-124.0629235,44.6242238],[-124.0629796,44.6242578]]},
]
footprints.use(FOOTPRINTS, name='Old Yaquina Bay Lighthouse')
from _t10_helpers import *
from _oregon_finish import finish
REF='74001692'; AZ=270
# Bespoke manual sculpt tranche12 — nomination Section 7 read + photos viewed (substitute labelled where not digitized); form/features chosen for this building only.
# 2st frame lighthouse-house on high brick basement,main 34x24.5ft,shingled medium gable,square light tower 1st above roof at E centre bay within plan,1st ell/gallery in L footprint,photo E rear
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.32, 0.28, 0.24),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.4; TOTAL=12.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.0,arch=False,storefront=False,win_h=1.5)
b.box('wall',b.cx+2.5,b.cy,0,9.4,3.2,3.2)
prism(b,b.cx+2.5,b.cy,1.5,9.4,11.2,'glass',n=8)
cone(b,b.cx+2.5,b.cy,1.8,11.2,12.6,'roof',n=8)
porch_front(b,FRONT,0.7,1.8,2.9,4)
chimneys(b,2,TOTAL)
# Independent review (separate agent, did not sculpt): square light tower heightened (TOTAL 10.2->12.6) with gallery and ell porch added per E photo/Sec7
b.box('wall',b.cx+2.5,b.cy,6.4,10.0,3.0,3.0)
prism(b,b.cx+2.5,b.cy,1.9,9.8,10.15,'accent',n=8)
porch_front(b,FRONT,0.8,2.0,3.0,4)
# Iteration2 fixes vs render1/photo: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, landmark feature raised/enlarged
finish(b,EAVE,TOTAL,['2st frame lighthouse-house on high brick basement,main 34x24.5ft,shingled medium gable,square light tower 1st above roof at E centre bay within plan,1st ell/gallery in L footprint,photo E rear','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-100)%360,height_note='Eave/total from nomination stories/dimensions/form checked vs Overture height; see evidence')
