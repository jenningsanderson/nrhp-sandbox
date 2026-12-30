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
 {'gersId':'f55f9379-f322-43ca-a238-1fe433685af0','version':1,
  'outline':[[-122.711797,45.5207058],[-122.7119092,45.5207594],[-122.7119145,45.5207544],[-122.7119216,45.5207582],[-122.7119337,45.5207462],[-122.7119266,45.5207434],[-122.7119762,45.5206925],[-122.711989,45.5206991],[-122.7120211,45.5206652],[-122.712014,45.5206624],[-122.7120742,45.5205996],[-122.7119437,45.5205365],[-122.7119343,45.5205475],[-122.7119187,45.5205399],[-122.7118812,45.5205788],[-122.7118954,45.5205854],[-122.7118418,45.5206393],[-122.711856,45.5206459],[-122.711797,45.5207058]]},
]
footprints.use(FOOTPRINTS, name='Digman--Zidell House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='93000453'; AZ=25  # independent-review render3 azimuth: principal front elevation (front edge outward ~125deg)
# Digman--Zidell House, Portland — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1930 Spanish Colonial Revival white cement plaster, flat roof behind red Spanish tile fringe, round-headed living window + iron balcony, principal rooms upper/lower level; photo white stucco arches tile eave
b=B(REF,wall=(0.92, 0.9, 0.85),roof=(0.35,0.33,0.30),trim=(0.92, 0.9, 0.85),accent=(0.48, 0.22, 0.16))
EAVE=6.4; TOTAL=7.3; FLOORS=2; FRONT=17  # front edge outward azimuth ~125deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
tile_fringe(b,EAVE)  # tile per Sec7/photo
balconies_front(b,FRONT,max(FLOORS,2),EAVE,count=1)  # balcony per Sec7/photo
arch_front(b,FRONT,t=0.5,w=2.2,h0=2.6,h1=EAVE-0.3)  # arch per Sec7/photo
# Independent review fix: render2 showed plain rear slab; round-headed living window/iron balcony and tile fringe were on far side, azimuth corrected to principal front and arch window enlarged, balconies reduced to the single ornamental balcony
finish(b,EAVE,TOTAL,['Sec7: 1930 Spanish Colonial Revival white cement plaster, flat roof behind red Spanish tile fringe, round-headed living window + iron balcony, principal rooms upper/lower level; photo white stucco arches tile eave', 'Queue footprint 270m2 height 6.1 score 70.5 front edge 17 (az 125)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
