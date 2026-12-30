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
 {'gersId':'7c205005-c671-4fee-bb26-601b19ef3af2','version':4,
  'outline':[[-123.3449444,43.2015706],[-123.3449834,43.2015778],[-123.3449561,43.2016556],[-123.3450568,43.2016744],[-123.3451768,43.2013323],[-123.3450371,43.2013063],[-123.3449444,43.2015706]]},
]
footprints.use(FOOTPRINTS, name='Mooers, Dr. Robert R. and Mary Helen, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='100002632'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 1st Contemporary Ranch side-gable vertical board (blue-grey embedded photo) sandstone chimney/screen wall,deep full-width S patio 5 posts broad gable,W recessed entry screens,embedded nomination photos
b=B(REF,wall=(0.35, 0.48, 0.52),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.78, 0.72, 0.6))
EAVE=4.0; TOTAL=6.4; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,1,EAVE,spacing=4.2,w=1.35,arch=False,storefront=False,win_h=1.95)
porch_front(b,FRONT,0.88,3.2,3.3,5);chimneys(b,1,TOTAL+1.7);band(b,0,1.0,'stone',0.08)
# Independent review (tranche13, separate agent, did not sculpt): full-width patio expressed: stone screen-wall base band, taller sandstone chimney, larger patio glazing (render solid slab)
band(b,0,1.55,'stone',0.17)
finish(b,EAVE,TOTAL,['1st Contemporary Ranch side-gable vertical board (blue-grey embedded photo) sandstone chimney/screen wall,deep full-width S patio 5 posts broad gable,W recessed entry screens,embedded nomination photos','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
