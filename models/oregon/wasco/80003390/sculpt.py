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
 {'gersId':'b25be67d-4480-46e2-bb43-eb16ef26c707','version':2,
  'outline':[[-121.1861774,45.6027411],[-121.1862801,45.6027897],[-121.1864117,45.6026536],[-121.1863424,45.6026208],[-121.186343,45.6026105],[-121.1862949,45.6026071],[-121.1862926,45.602622],[-121.1861774,45.6027411]]},
]
footprints.use(FOOTPRINTS, name='Thompson, John L., House')
from _t10_helpers import *
from _oregon_finish import finish
REF='80003390'; AZ=214
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Thompson House 1889 1st L +1897 2.5st Queen Anne front wing 32x60ft,drop siding,cross-gable parlor pavilion,square corner tower pyramidal finial angled,1st porch pedimented gablet turned posts spindle frieze,imbricated shingles,basalt foundation,S front photo
b=B(REF,wall=(0.74, 0.72, 0.66),roof=(0.34, 0.32, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.6; TOTAL=9.8; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.2,w=1.05,arch=False,storefront=False,win_h=1.5)
tower_corner(b,FRONT,1,3.9,9.2,3.6)
porch_front(b,FRONT,0.62,2.2,3.2,5)
chimneys(b,2,TOTAL-0.8)
# Independent review (separate agent, did not sculpt): tower cap steeper, porch widened toward S front photo
finish(b,EAVE,TOTAL,['Thompson House 1889 1st L +1897 2.5st Queen Anne front wing 32x60ft,drop siding,cross-gable parlor pavilion,square corner tower pyramidal finial angled,1st porch pedimented gablet turned posts spindle frieze,imbricated shingles,basalt foundation,S front photo','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 214'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
