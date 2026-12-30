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
 {'gersId':'cb088c48-49ba-490e-9dac-ead683aeb762','version':2,
  'outline':[[-122.9815022,44.3924433],[-122.9815012,44.3923743],[-122.9812384,44.3923763],[-122.9812394,44.3924453],[-122.9815022,44.3924433]]},
]
footprints.use(FOOTPRINTS, name='Moore, John and Mary, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='01001066'; AZ=180
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 1st long low vernacular/Queen Anne wood house front-facing gable with prominent 1st cutaway bay,porch,snow photo front/side elevations
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.45, 0.48, 0.45),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.28, 0.26))
EAVE=3.8; TOTAL=7.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,1,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.72,2.0,3.0,5);bay_front(b,FRONT,1,EAVE,0.78,2.2);chimneys(b,1,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): front-facing main gable added and TOTAL 6.2->7.6 so 1.5st main block reads over long rear wing (was uniform low slab)
pediment_front(b,FRONT,EAVE,TOTAL,0.48,0.9)
finish(b,EAVE,TOTAL,['1st long low vernacular/Queen Anne wood house front-facing gable with prominent 1st cutaway bay,porch,snow photo front/side elevations','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 180'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
