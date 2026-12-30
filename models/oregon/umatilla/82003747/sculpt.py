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
 {'gersId':'8b5ab717-48a2-46db-b2fa-b83c56506ab6','version':2,
  'outline':[[-119.1952501,45.7422471],[-119.1953825,45.7422473],[-119.1953832,45.7420626],[-119.1952509,45.7420624],[-119.1952501,45.7422471]]},
]
footprints.use(FOOTPRINTS, name='Bank of Echo Building')
from _t10_helpers import *
from _oregon_finish import finish
REF='82003747'; AZ=0
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Bank of Echo 1920-21 Roman Classical 2st 30x65ft buff brick terra cotta,prostyle-in-antis N facade colossal engaged columns palmate capitals,3+5 bay street facades pilasters 23ft,round-arch ground lights keystones,entablature dentil cornice parapet,blind rear/W,photo N+E/W elevations
b=B(REF,wall=(0.82, 0.74, 0.6),roof=(0.44, 0.42, 0.4),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=9.2; TOTAL=10.0; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
flat_roof2(b,EAVE)
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=True,storefront=False,win_h=2.0)
columns_front(b,FRONT,4,8.8,0.95,0.76)
band(b,8.5,9.25,'trim',0.18)
# Independent review (separate agent, did not sculpt): engaged columns deepened, entablature band strengthened; side openings remain inferred
band(b,9.2,9.85,'trim',0.22)
finish(b,EAVE,TOTAL,['Bank of Echo 1920-21 Roman Classical 2st 30x65ft buff brick terra cotta,prostyle-in-antis N facade colossal engaged columns palmate capitals,3+5 bay street facades pilasters 23ft,round-arch ground lights keystones,entablature dentil cornice parapet,blind rear/W,photo N+E/W elevations','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 0'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
