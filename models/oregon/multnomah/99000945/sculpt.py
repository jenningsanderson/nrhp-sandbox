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
 {'gersId':'5821ce33-eb38-4bcd-8fb4-35ea9708a526','version':1,
  'outline':[[-122.6600526,45.5369175],[-122.660068,45.5369176],[-122.6600695,45.5368202],[-122.6600028,45.5368197],[-122.6600025,45.5368451],[-122.6599784,45.536845],[-122.6599768,45.5369512],[-122.6600521,45.5369518],[-122.6600526,45.5369175]]},
]
footprints.use(FOOTPRINTS, name='Abraham, Simon, Duplex')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='99000945'; AZ=149  # independent-review render3 azimuth: principal front elevation (front edge outward ~1deg)
# Abraham, Simon, Duplex, Portland — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1890 duplex 1st steep hip main twin front gables entrances, polygonal cutaway bays under gables, recessed porches ends, shingle/weatherboard fishscale gables, rear shed addition; photo twin gables bays
b=B(REF,wall=(0.76, 0.68, 0.54),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=3.8; TOTAL=7.2; FLOORS=1; FRONT=6  # render2 fix: principal front is short edge, features were on long side  # front edge outward azimuth ~1deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
twin_gables(b,FRONT,EAVE,TOTAL)  # twingables per Sec7/photo
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.7)  # bay per Sec7/photo
porch_front(b,FRONT,width_frac=0.98,depth=2.2,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
# Independent review fix: render2 narrow end elevation merged twin front gables/bays/porches; azimuth corrected to north front so twin gables read, porch widened
finish(b,EAVE,TOTAL,['Sec7: 1890 duplex 1st steep hip main twin front gables entrances, polygonal cutaway bays under gables, recessed porches ends, shingle/weatherboard fishscale gables, rear shed addition; photo twin gables bays', 'Queue footprint 94m2 height None score 66.6 front edge 6 (az 1)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
