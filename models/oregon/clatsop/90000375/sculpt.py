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
 {'gersId':'e21011ad-887b-4478-9276-c648b563d9a8','version':2,
  'outline':[[-123.8259037,46.1867704],[-123.8258902,46.1866433],[-123.8258121,46.1866473],[-123.8258187,46.1867088],[-123.8257354,46.1867131],[-123.8257424,46.1867787],[-123.8259037,46.1867704]]},
]
footprints.use(FOOTPRINTS, name='Grace Episcopal Church Rectory, Old')
from _t10_helpers import *
from _oregon_finish import finish
REF='90000375'; AZ=90
# Render1 fix: render azimuth derived from principal facade (AZ-55) so porch/portico/tower face camera; specific fixes below.
# Bespoke manual sculpt tranche13 — evidence read/viewed below; form/features chosen for this building only.
# 2st+daylight basement Italianate frame shiplap hipped roof bracketed cornice,E front offset entry+projecting bay,hip porch single Tuscan column,S veranda,2/2 elongated sash,photo NW/SE
b=B(REF,wall=(0.45, 0.48, 0.45),roof=(0.3, 0.28, 0.26),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.28, 0.26))
EAVE=7.0; TOTAL=9.6; FRONT=front_edge(b,AZ)
_cands=[]
for _i,(_a,_c) in enumerate(b.edges()):
 _n,_L=b.outward(_a,_c); _az=math.degrees(math.atan2(_n[0],_n[1]))%360; _d=min(abs(_az-AZ),360-abs(_az-AZ))
 if _d<60: _cands.append((_L,_i))
if _cands: FRONT=max(_cands)[1]
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
porch_front(b,FRONT,0.78,2.3,3.4,4);bay_front(b,FRONT,2,EAVE,0.72,3.2);chimneys(b,2,TOTAL)
# Independent review (tranche13, separate agent, did not sculpt): hip porch widened/deepened and projecting bay enlarged (were token corner features vs E front photo); bracketed cornice band
band(b,EAVE-0.45,EAVE,'trim',0.15)
finish(b,EAVE,TOTAL,['2st+daylight basement Italianate frame shiplap hipped roof bracketed cornice,E front offset entry+projecting bay,hip porch single Tuscan column,S veranda,2/2 elongated sash,photo NW/SE','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
