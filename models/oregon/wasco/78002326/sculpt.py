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
 {'gersId':'18291b6e-06aa-4ccb-8353-ea7f4446eb7c','version':2,
  'outline':[[-121.1817479,45.5998056],[-121.1822724,45.6000529],[-121.1824968,45.5998199],[-121.1825105,45.5998057],[-121.181986,45.5995584],[-121.1817479,45.5998056]]},
]
footprints.use(FOOTPRINTS, name='The Dalles Civic Auditorium')
from _t10_helpers import *
from _oregon_finish import finish
REF='78002326'; AZ=214
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Dalles Civic Auditorium 1921 Neo-Classical buff-yellow pressed brick limestone,150ft S facade central columnated section 8 strip pilasters entablature triangular pediment circular 9-panel window,mansard roof,paired attic windows,photo S elevation
b=B(REF,wall=(0.8, 0.7, 0.52),roof=(0.45, 0.43, 0.4),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=10.2; TOTAL=13.6; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof',hip=True)
openings(b,FRONT,2,EAVE,spacing=4.2,w=1.05,arch=False,storefront=False,win_h=2.2)
columns_front(b,FRONT,8,9.8,1.0,0.5)
pediment_front(b,FRONT,10.2,13.4,0.5,0.8)
band(b,9.7,10.25,'trim',0.16)
# Independent review (separate agent, did not sculpt): central pediment/columns enlarged toward 150ft S facade photo; mansard-like steepened hip
finish(b,EAVE,TOTAL,['Dalles Civic Auditorium 1921 Neo-Classical buff-yellow pressed brick limestone,150ft S facade central columnated section 8 strip pilasters entablature triangular pediment circular 9-panel window,mansard roof,paired attic windows,photo S elevation','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 214'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
