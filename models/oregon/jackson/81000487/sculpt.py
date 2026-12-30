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
 {'gersId':'f66a0126-80bd-402b-b215-e8c053d209a1','version':3,
  'outline':[[-122.7081507,42.1931865],[-122.7080037,42.1931203],[-122.7079057,42.19324],[-122.7080526,42.1933061],[-122.7081507,42.1931865]]},
]
footprints.use(FOOTPRINTS, name='Carter-Fortmiller House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='81000487'; AZ=29  # independent-review render3 azimuth: principal front elevation (front edge outward ~121deg)
# Carter-Fortmiller House, Ashland — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1909 Bungalow ~40x42ft, transverse gable wood shingles, broad shed dormer front, recessed full-width east porch 4 square posts, stone/brick south chimney, shiplap; photo confirms
b=B(REF,wall=(0.36, 0.26, 0.19),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.68, 0.62, 0.52))
EAVE=3.9; TOTAL=6.6; FLOORS=1; FRONT=1  # front edge outward azimuth ~121deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.98,depth=2.6,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
dormers_front(b,FRONT,1,EAVE,TOTAL)  # broad shed dormer (schematic)  # dormerShed per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
# Independent review fix: render2 showed rear/side of transverse-gable bungalow, recessed east porch and broad shed dormer invisible; azimuth corrected to east front, invented front bay removed (bays are south/west), porch deepened
finish(b,EAVE,TOTAL,['Sec7: 1909 Bungalow ~40x42ft, transverse gable wood shingles, broad shed dormer front, recessed full-width east porch 4 square posts, stone/brick south chimney, shiplap; photo confirms', 'Queue footprint 221m2 height 6.076760768890381 score 70.9 front edge 1 (az 121)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
