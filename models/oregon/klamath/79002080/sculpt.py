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
 {'gersId':'ada6190a-0185-4d3b-90b2-d80e25547917','version':4,
  'outline':[[-122.0900429,42.4717483],[-122.0899802,42.4717375],[-122.089926,42.471909],[-122.0900981,42.4719386],[-122.0901351,42.4718215],[-122.0901843,42.47183],[-122.0902039,42.4717681],[-122.0901699,42.4717622],[-122.0901883,42.471704],[-122.0900942,42.4716878],[-122.0900927,42.4716923],[-122.0900622,42.4716871],[-122.0900429,42.4717483]]},
]
footprints.use(FOOTPRINTS, name='Point Comfort Lodge')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='79002080'; AZ=227  # independent-review render3 azimuth: principal front elevation (front edge outward ~283deg)
# Point Comfort Lodge, Klamath Falls — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1911 lodge 2st cedar shingle rectangular 90ft facade, H-shaped shingled roof lateral+transverse gables, ribbon casements, central masonry chimney, garden room east; photo low shingle lodge gables
b=B(REF,wall=(0.42, 0.36, 0.3),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.68, 0.62, 0.52))
EAVE=5.6; TOTAL=8.4; FLOORS=2; FRONT=3  # front edge outward azimuth ~283deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=2.4,w=1.0,arch=False,storefront=False,win_h=1.55)
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: invented front porch contradicts Sec7 (terrace removed, only entry canopy; garden room on lakeside); porch removed, azimuth to west principal facade, ribbon-window spacing tightened
finish(b,EAVE,TOTAL,['Sec7: 1911 lodge 2st cedar shingle rectangular 90ft facade, H-shaped shingled roof lateral+transverse gables, ribbon casements, central masonry chimney, garden room east; photo low shingle lodge gables', 'Queue footprint 390m2 height 4.543074607849121 score 67.8 front edge 3 (az 283)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
