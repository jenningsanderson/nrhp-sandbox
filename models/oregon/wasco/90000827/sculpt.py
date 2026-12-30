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
 {'gersId':'fd2e8de4-f6e2-4576-be78-bddd0abce34a','version':1,
  'outline':[[-121.186223,45.596683],[-121.185983,45.59662],[-121.185913,45.596752],[-121.186154,45.596814],[-121.186223,45.596683]]},
]
footprints.use(FOOTPRINTS, name='Heimrich--Seufert House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='90000827'; AZ=310  # independent-review render3 azimuth: principal front elevation (front edge outward ~200deg)
# Heimrich--Seufert House, The Dalles — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: Tudor brick 2st 58x44ft steep cross gables end gables + dormer, red brick cast stone false half-timber stucco, tall narrow grouped windows, chimney pots; photo brick Tudor gables arches
b=B(REF,wall=(0.55, 0.3, 0.22),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.68, 0.62, 0.52))
EAVE=6.6; TOTAL=10.8; FLOORS=2; FRONT=0  # front edge outward azimuth ~200deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
dormers_front(b,FRONT,1,EAVE,TOTAL)  # dormers per Sec7/photo
chimneys(b,2,TOTAL+0.55)  # chim per Sec7/photo
arch_front(b,FRONT,t=0.5,w=4.2,h0=0.2,h1=3.6)  # arch per Sec7/photo
# Independent review fix: render2 side/rear brick mass, twin end gables, dormer and 5-arch loggia invisible and half-timber band floated across brick; azimuth to south principal facade, half-timber band removed (gable tops only), arch loggia enlarged
finish(b,EAVE,TOTAL,['Sec7: Tudor brick 2st 58x44ft steep cross gables end gables + dormer, red brick cast stone false half-timber stucco, tall narrow grouped windows, chimney pots; photo brick Tudor gables arches', 'Queue footprint 312m2 height None score 66.0 front edge 0 (az 200)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
