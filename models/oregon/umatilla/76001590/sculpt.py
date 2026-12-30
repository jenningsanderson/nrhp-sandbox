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
 {'gersId':'7167f577-0996-46f8-bcec-9a35a70d2e57','version':2,
  'outline':[[-118.424821,45.8165663],[-118.4250305,45.8165652],[-118.4250294,45.8164631],[-118.4250024,45.8164633],[-118.4250022,45.8164401],[-118.424763,45.8164413],[-118.4247637,45.8165045],[-118.4248203,45.8165042],[-118.424821,45.8165663]]},
]
footprints.use(FOOTPRINTS, name='Saling, Isham, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='76001590'; AZ=150  # independent-review render3 azimuth: principal front elevation (front edge outward ~360deg)
# Saling, Isham, House, Weston — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1880 Italian Villa 2st red brick truncated hip (belvedere removed c1947), full front porch, brick kitchen wing, segmental-arch 1st round-head upper openings, 12ft ceilings; photo brick porch arches
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=7.4; TOTAL=9.6; FLOORS=2; FRONT=0  # front edge outward azimuth ~360deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=True,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.98,depth=2.7,h=min(3.0,EAVE-0.4),cols=6)  # porch per Sec7/photo
chimneys(b,2,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: full front porch was a thin strip under truncated hip; porch deepened/widened, azimuth to west front elevation with arched openings
finish(b,EAVE,TOTAL,['Sec7: 1880 Italian Villa 2st red brick truncated hip (belvedere removed c1947), full front porch, brick kitchen wing, segmental-arch 1st round-head upper openings, 12ft ceilings; photo brick porch arches', 'Queue footprint 253m2 height 5.786455154418945 score 68.3 front edge 0 (az 360)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
