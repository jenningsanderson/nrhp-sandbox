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
 {'gersId':'c0d570af-c41e-4fd6-9425-a06087f6b370','version':1,
  'outline':[[-122.7342668,45.5044948],[-122.7342615,45.504536],[-122.734302,45.5045392],[-122.7343808,45.5045973],[-122.7344391,45.5045571],[-122.7343989,45.5045255],[-122.7344111,45.5045175],[-122.7344132,45.5044988],[-122.7344045,45.5044912],[-122.734392,45.5044904],[-122.7344019,45.5044256],[-122.7344229,45.5044272],[-122.7344368,45.5043221],[-122.7343182,45.5043137],[-122.7343136,45.5043402],[-122.7342885,45.5043387],[-122.7342797,45.5043986],[-122.7343161,45.5044018],[-122.7343031,45.504497],[-122.7342668,45.5044948]]},
]
footprints.use(FOOTPRINTS, name="O'Donnell, E. J., House")
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='93001564'; AZ=235  # independent-review render3 azimuth: principal front elevation (front edge outward ~275deg)
# O'Donnell, E. J., House, Portland — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1940 English Cottage/French Country 1 level + basement garage, brick veneer front painted, board-batten rear, steep roof concrete tile, recessed porch heavy timber posts, casements; photo steep gable garage below
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=4.2; TOTAL=8.2; FLOORS=1; FRONT=11  # front edge outward azimuth ~275deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)  # footprint-following steep gable
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.65,depth=2.4,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: render2 long rear brick mass; brick-veneer front, recessed timber porch and steep tile roof were far side, azimuth corrected to front, porch widened
finish(b,EAVE,TOTAL,['Sec7: 1940 English Cottage/French Country 1 level + basement garage, brick veneer front painted, board-batten rear, steep roof concrete tile, recessed porch heavy timber posts, casements; photo steep gable garage below', 'Queue footprint 270m2 height 5.5 score 68.4 front edge 11 (az 275)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
