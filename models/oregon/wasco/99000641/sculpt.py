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
 {'gersId':'88371463-f34a-4644-95ed-f66c72014d31','version':2,
  'outline':[[-121.178206,45.59737],[-121.178137,45.597498],[-121.178274,45.597534],[-121.178342,45.597405],[-121.178206,45.59737]]},
]
footprints.use(FOOTPRINTS, name='Kelly, Joseph D. and Margaret, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='99000641'; AZ=130  # independent-review render3 azimuth: principal front elevation (front edge outward ~20deg)
# Kelly, Joseph D. and Margaret, House, The Dalles — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1908 Queen Anne/Colonial 2st ~30x40ft truncated hip intersecting gables fishscale gable ends, weatherboard, north porch upper deck columns, kitchen extension south; photo hip/gables porch
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=6.4; TOTAL=9.4; FLOORS=2; FRONT=1  # front edge outward azimuth ~20deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.8,depth=2.0,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
balconies_front(b,FRONT,max(FLOORS,2),EAVE,count=1)  # balcony per Sec7/photo
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.7)  # bay per Sec7/photo
gablet(b,FRONT,t=0.5,w=1.9,h0=EAVE-0.2,h=TOTAL-0.6)  # gablet per Sec7/photo
# Independent review fix: floating balcony slabs on side elevation hid north porch/upper deck and intersecting gables; balconies reduced to single upper deck, azimuth to north front, gablet shrunk
finish(b,EAVE,TOTAL,['Sec7: 1908 Queen Anne/Colonial 2st ~30x40ft truncated hip intersecting gables fishscale gable ends, weatherboard, north porch upper deck columns, kitchen extension south; photo hip/gables porch', 'Queue footprint 173m2 height 5.728039741516113 score 67.7 front edge 1 (az 20)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
