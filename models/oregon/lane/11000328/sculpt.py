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
 {'gersId':'40918ee7-1529-48aa-8bbe-25c1c409b3d1','version':2,
  'outline':[[-123.016371,44.0474328],[-123.0166151,44.0474345],[-123.0166157,44.047391],[-123.0166187,44.0471546],[-123.0166152,44.0471484],[-123.0166101,44.0471425],[-123.0166046,44.0471391],[-123.0165973,44.0471367],[-123.0163749,44.0471352],[-123.016371,44.0474328]]},
]
footprints.use(FOOTPRINTS, name='Springfield Motors Buick Dealership')
from _t10_helpers import *
from _oregon_finish import finish
REF='11000328'; AZ=181
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Springfield Motors 1949 Streamline Moderne 1st L-plan,bowed showroom roof flat service roof,curved SW corner glass storefront,stucco/CMU,neon sign above curved glass,embedded photos showroom curved glass
b=B(REF,wall=(0.86, 0.84, 0.78),roof=(0.5, 0.5, 0.48),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=4.4; TOTAL=5.0; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,1,EAVE,spacing=3.0,w=1.05,arch=False,storefront=True,win_h=2.4)
band(b,3.85,4.6,'accent',0.18)
# Independent review (separate agent, did not sculpt): curved-corner glass emphasized: taller storefront glass band + sign band
band(b,0.3,3.4,'glass',0.1)
finish(b,EAVE,TOTAL,['Springfield Motors 1949 Streamline Moderne 1st L-plan,bowed showroom roof flat service roof,curved SW corner glass storefront,stucco/CMU,neon sign above curved glass,embedded photos showroom curved glass','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 181'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
