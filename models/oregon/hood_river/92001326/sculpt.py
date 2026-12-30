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
 {'gersId':'939bb4b9-051e-4242-a348-31de5d5867e2','version':2,
  'outline':[[-121.558603,45.692185],[-121.558385,45.692184],[-121.558383,45.69229],[-121.558602,45.692292],[-121.558603,45.692185]]},
]
footprints.use(FOOTPRINTS, name='Potter, Miles B. and Eleanor, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='92001326'; AZ=149  # independent-review render3 azimuth: principal front elevation (front edge outward ~1deg)
# Potter, Miles B. and Eleanor, House, Hood River — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: c1885 Stick Style 2.5st L-plan ~36.5x57ft steep cross-gable, sunburst/stickwork, balcony, bay windows, shiplap, Eastlake porch spindlework; photo cross gable balcony
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=6.4; TOTAL=9.8; FLOORS=2; FRONT=2  # front edge outward azimuth ~1deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.6,depth=2.0,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
balconies_front(b,FRONT,max(FLOORS,2),EAVE,count=1)  # balcony per Sec7/photo
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.7)  # bay per Sec7/photo
gablet(b,FRONT,t=0.5,w=1.8,h0=EAVE-0.2,h=TOTAL-0.7)  # gablet per Sec7/photo
# Independent review fix: floating balcony slabs and blank gablet hid Stick cross-gable front; balconies reduced to single front balcony, gablet shrunk
finish(b,EAVE,TOTAL,['Sec7: c1885 Stick Style 2.5st L-plan ~36.5x57ft steep cross-gable, sunburst/stickwork, balcony, bay windows, shiplap, Eastlake porch spindlework; photo cross gable balcony', 'Queue footprint 201m2 height 2.9268293380737305 score 67.9 front edge 2 (az 1)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
