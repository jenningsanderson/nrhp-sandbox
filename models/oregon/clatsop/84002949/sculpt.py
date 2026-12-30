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
from footprint_builder import B,record,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'fb7cfbdf-d82d-4335-b9e8-d908f6771d58','version':2,
  'outline':[[-123.8388981,46.1915816],[-123.8391097,46.1915849],[-123.8391191,46.1912985],[-123.8389075,46.1912952],[-123.8388981,46.1915816]]},
]
footprints.use(FOOTPRINTS, name='Astoria Wharf and Warehouse Company')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='84002949'; AZ=329  # independent-review render3 azimuth: principal front elevation (front edge outward ~181deg)
# Astoria Wharf and Warehouse Company, Astoria — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1892 warehouse 50x105ft 2 floors+basement masonry brick cemented, stone foundation, arched brick windows granite sills, tin cornice parapet flat roof; photo brick arched warehouse
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.68, 0.62, 0.52))
EAVE=9.4; TOTAL=10.2; FLOORS=2; FRONT=2  # front edge outward azimuth ~181deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=4.2,w=1.0,arch=True,storefront=False,win_h=1.55)
band(b,EAVE-0.45,EAVE-0.1,'trim',0.16)  # belt per Sec7/photo
# Independent review fix: warehouse ground floor read as shopfront doors; storefront openings corrected to arched warehouse windows, cornice band moved to parapet, azimuth to principal facade
finish(b,EAVE,TOTAL,['Sec7: 1892 warehouse 50x105ft 2 floors+basement masonry brick cemented, stone foundation, arched brick windows granite sills, tin cornice parapet flat roof; photo brick arched warehouse', 'Queue footprint 520m2 height 10.012167930603027 score 67.5 front edge 2 (az 181)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
