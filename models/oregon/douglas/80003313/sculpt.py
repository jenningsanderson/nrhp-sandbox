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
 {'gersId':'f7f05ef8-2ce6-4dd1-b22e-71784da0d573','version':2,
  'outline':[[-123.3518658,43.198777],[-123.3518628,43.1987912],[-123.3520123,43.1988077],[-123.3520337,43.1987044],[-123.3515748,43.198654],[-123.3515563,43.198743],[-123.3518658,43.198777]]},
]
footprints.use(FOOTPRINTS, name='Parrott, Moses, House')
from _t10_helpers import *
from _oregon_finish import finish
REF='80003313'; AZ=279
# Bespoke manual sculpt tranche10 — evidence read/viewed below; form/features chosen for this building only.
# Parrott House 1891 Eastlake 2st frame 34x50ft,NW bowed double piazza octagonal tower bracketed conical roof,L gable + hip kitchen wing,drop/diagonal siding imbricated gables,paired windows,photo W/NW tower piazza
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.36, 0.33, 0.3),trim=(0.93, 0.9, 0.84),accent=(0.25, 0.28, 0.3))
EAVE=6.8; TOTAL=10.6; FRONT=front_edge(b,AZ)
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)
b.gable_roof(EAVE,TOTAL,mat='roof')
openings(b,FRONT,2,EAVE,spacing=3.4,w=1.05,arch=False,storefront=False,win_h=1.5)
tower_corner(b,FRONT,-1,3.8,8.8,3.4,octagon=True)
porch_front(b,FRONT,0.6,2.0,3.2,5)
# Independent review (separate agent, did not sculpt): held confirmed: footprint 39x17m/397m2 vs 34x50ft house, point 42m away; octagonal tower kept on held model
finish(b,EAVE,TOTAL,['Parrott House 1891 Eastlake 2st frame 34x50ft,NW bowed double piazza octagonal tower bracketed conical roof,L gable + hip kitchen wing,drop/diagonal siding imbricated gables,paired windows,photo W/NW tower piazza','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 279'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred', 'Colours from nomination materials; B&W photos do not document paint colour', 'Footprint mismatch: footprint 2.5x text plan'],materials=None,held=True,held_reason='HELD footprint 397m2 bbox39x17m vs text 34x50ft (158m2);polygon appears merged/elongated beyond house',mismatch='footprint 2.5x text plan',az=(205-AZ)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
