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
 {'gersId':'643b3ef2-3702-4632-a3db-e172854fa332','version':1,
  'outline':[[-122.6351772,45.5148534],[-122.6351778,45.5147533],[-122.6350616,45.514753],[-122.635061,45.514853],[-122.6351772,45.5148534]]},
]
footprints.use(FOOTPRINTS, name='Raymond, Jessie M., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='89000106'; AZ=150  # independent-review render3 azimuth: principal front elevation (front edge outward ~0deg)
# Raymond, Jessie M., House, Portland — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1907 Craftsman Foursquare 2.5st ~35ft square, bellcast hip, hipped dormers N+E, wrap porch Ionic on stone piers, shingle upper/lap lower, brick chimney; photo porch/hip
b=B(REF,wall=(0.55, 0.53, 0.48),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.55, 0.3, 0.22))
EAVE=6.2; TOTAL=9.1; FLOORS=2; FRONT=3  # front edge outward azimuth ~0deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.95,depth=2.5,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
dormers_front(b,FRONT,1,EAVE,TOTAL)  # dormers per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.7)  # bay per Sec7/photo
# Independent review fix: two dormers were placed on front slope; Sec7/photo show one hipped dormer on north front (second on east), corrected to one, wrap porch deepened
finish(b,EAVE,TOTAL,['Sec7: 1907 Craftsman Foursquare 2.5st ~35ft square, bellcast hip, hipped dormers N+E, wrap porch Ionic on stone piers, shingle upper/lap lower, brick chimney; photo porch/hip', 'Queue footprint 101m2 height 9.1 score 70.9 front edge 3 (az 0)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
