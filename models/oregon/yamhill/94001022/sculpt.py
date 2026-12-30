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
 {'gersId':'b2a90fa6-d5ed-4e12-bde8-23bd93b17234','version':2,
  'outline':[[-122.97192,45.302296],[-122.972089,45.3023],[-122.972097,45.302132],[-122.971929,45.302128],[-122.97192,45.302296]]},
]
footprints.use(FOOTPRINTS, name='Spaulding, Charles K., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='94001022'; AZ=328  # independent-review render3 azimuth: principal front elevation (front edge outward ~182deg)
# Spaulding, Charles K., House, Newberg — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: Queen Anne 2.5st, seven gables, six bay windows, fishscale/hexagon shingles, weatherboard, front porch turret end removed 1936, brick foundation; photo tall gabled bay/porch
b=B(REF,wall=(0.82, 0.76, 0.64),roof=(0.25, 0.23, 0.21),trim=(0.92, 0.9, 0.85),accent=(0.36, 0.26, 0.19))
EAVE=6.8; TOTAL=10.6; FLOORS=3; FRONT=2  # front edge outward azimuth ~182deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=False)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.7,depth=2.6,h=min(3.0,EAVE-0.4),cols=4)  # porch per Sec7/photo
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.7)  # bay per Sec7/photo
chimneys(b,2,TOTAL+0.55)  # chim per Sec7/photo
gablet(b,FRONT,t=0.5,w=1.8,h0=EAVE-0.2,h=TOTAL-0.7)  # gablet per Sec7/photo
# Independent review fix: blank gablet slab and thin porch hid tall Queen Anne front/bays; gablet shrunk, porch deepened with columns, bay enlarged
finish(b,EAVE,TOTAL,['Sec7: Queen Anne 2.5st, seven gables, six bay windows, fishscale/hexagon shingles, weatherboard, front porch turret end removed 1936, brick foundation; photo tall gabled bay/porch', 'Queue footprint 247m2 height 7.015468120574951 score 70.1 front edge 2 (az 182)'],['Secondary elevations/additions simplified to footprint walls + principal roof mass; fine ornament (brackets, patterned shingles, signage) as bands/blocks, not literal','Render iteration in REVIEW'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
