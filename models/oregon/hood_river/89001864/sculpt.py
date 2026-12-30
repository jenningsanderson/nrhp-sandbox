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
 {'gersId':'90ee866e-2171-47c0-b22c-a35f31475802','version':2,
  'outline':[[-121.51855,45.708631],[-121.518547,45.708521],[-121.518406,45.708523],[-121.518409,45.708632],[-121.51855,45.708631]]},
]
footprints.use(FOOTPRINTS, name='Davidson--Childs House')
from _t10_helpers import *
from _oregon_finish import finish
REF='89001864'; AZ=0
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 1.5st Stick L-plan cross gable clipped dormers,central upper porch over hip front porch chamfered posts brackets circular/clover panels,leaded upper panes,sunburst gables,E sun porch,photo E/N
b=B(REF,wall=(0.78, 0.7, 0.58),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.28, 0.26))
EAVE=5.8; TOTAL=9.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=2.2)
porch_front(b,FRONT,0.92,2.5,3.3,6);dormers_front(b,FRONT,2,EAVE,TOTAL);bay_front(b,FRONT,1,EAVE,0.84,2.4)
# Independent review (tranche13, separate agent, did not sculpt): 1.5st volume raised (EAVE 5.0->5.8, TOTAL 8.8->9.6), front gable pediment and upper central porch balcony added
pediment_front(b,FRONT,EAVE,TOTAL,0.52,0.8);balconies_front(b,FRONT,2,7.8,2)
finish(b,EAVE,TOTAL,['1.5st Stick L-plan cross gable clipped dormers,central upper porch over hip front porch chamfered posts brackets circular/clover panels,leaded upper panes,sunburst gables,E sun porch,photo E/N','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
