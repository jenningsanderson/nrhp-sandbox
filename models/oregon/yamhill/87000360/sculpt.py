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
 {'gersId':'347331cb-93b2-4f81-8d1d-90a16004990e','version':4,
  'outline':[[-123.0734637,45.2194559],[-123.0735067,45.2194946],[-123.0736697,45.2194047],[-123.0735864,45.2193297],[-123.0734516,45.219404],[-123.073492,45.2194403],[-123.0734637,45.2194559]]},
]
footprints.use(FOOTPRINTS, name='Harrington House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='87000360'; AZ=188  # independent-review render3 azimuth: principal front elevation (front edge outward ~322deg)
# Harrington House, Dayton — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1st+attic rectangular 34x28ft shiplap steep gable boxed eaves, wrap porch 7 boxed posts, 4/4 sash, rear garage attached; photo steep gable porch
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=3.6; TOTAL=6.6; FLOORS=1; FRONT=1  # front edge outward azimuth ~322deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.98,depth=2.5,h=min(3.0,EAVE-0.4),cols=7)  # porch per Sec7/photo
# Independent review fix: 2 full window rows and blank steep roof hid 1-storey+attic house and wrap porch; opening rows corrected to 1, azimuth to front porch elevation
finish(b,EAVE,TOTAL,['Sec7: 1st+attic rectangular 34x28ft shiplap steep gable boxed eaves, wrap porch 7 boxed posts, 4/4 sash, rear garage attached; photo steep gable porch', 'Queue footprint 158m2 height 4.2116193771362305 score 68.6 front edge 1 (az 322)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
