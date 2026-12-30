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
 {'gersId':'44b1bd8d-d188-47a7-b209-db4145beaa90','version':1,
  'outline':[[-122.6538652,45.5095958],[-122.6538651,45.5096975],[-122.6541265,45.5096965],[-122.6541246,45.5095949],[-122.6538652,45.5095958]]},
]
footprints.use(FOOTPRINTS, name='Stephens, James B., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='97000134'; AZ=90
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Stephens House c1864 Italianate 2st vertical form hip roof overhanging bracketed eaves tall windows lap siding cornerboards brick foundation,cupola/porch removed pre-1923 (photo 1865 cupola;1996 front porch cols),E front
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.36, 0.34, 0.32),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=7.0; TOTAL=8.8; FRONT=front_edge(b,AZ)
# Independent review: FRONT = longest edge facing principal azimuth (segmented facade fix)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.9)
porch_front(b,FRONT,0.95,2.2,3.4,5)
band(b,6.6,7.05,'trim',0.18)
# Independent review (separate agent, did not sculpt): full-width front porch kept, belvedere/cupola box added (1865 + 1996 photos), bracketed eave band
b.box('wall',b.cx,b.cy,8.4,9.7,3.2,3.2)
b.box('roof',b.cx,b.cy,9.7,10.15,3.7,3.7)
finish(b,EAVE,TOTAL,['Stephens House c1864 Italianate 2st vertical form hip roof overhanging bracketed eaves tall windows lap siding cornerboards brick foundation,cupola/porch removed pre-1923 (photo 1865 cupola;1996 front porch cols),E front','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
