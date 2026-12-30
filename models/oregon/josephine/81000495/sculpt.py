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
 {'gersId':'87216176-3673-45e1-bc20-9718713e8f0a','version':2,
  'outline':[[-123.3261518,42.4438981],[-123.3262878,42.4439361],[-123.3263203,42.4438729],[-123.3260107,42.4437863],[-123.325956,42.4438928],[-123.3261296,42.4439414],[-123.3261518,42.4438981]]},
]
footprints.use(FOOTPRINTS, name='Calhoun, George, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,balconies_front,awning_front,bay_front,flat_roof2,front_edge
from _oregon_review_helpers import gablet,arch_front
from _t21_helpers import gambrel_roof,saltbox_roof,halftimber_front,mission_parapet,false_front,cupola_lookout,corner_turrets,water_tower,piazza,arched_porch,twin_gables,tile_fringe,solarium
from _oregon_finish import finish
REF='81000495'; AZ=39  # independent-review render3 azimuth: principal front elevation (front edge outward ~111deg)
# Calhoun, George, House, Grants Pass — bespoke manual sculpt, tranche21
# Evidence read/viewed: Sec7: 1910 Craftsman box 2st main 32x34ft hip roof dormer, corner pavilions hip roofs, east porch shingled arcade balcony, lap lower/dark shingle upper, 12x14 garage SW; photo porch arcade/pavilions
b=B(REF,wall=(0.36, 0.26, 0.19),roof=(0.42, 0.36, 0.3),trim=(0.92, 0.9, 0.85),accent=(0.55, 0.3, 0.22))
EAVE=6.4; TOTAL=9.0; FLOORS=2; FRONT=3  # front edge outward azimuth ~111deg per nomination/photo
b.walls(EAVE,mat='wall')
band(b,0,0.55,'stone',0.10)  # foundation plinth
b.gable_roof(EAVE,TOTAL,hip=True)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=1.55)
porch_front(b,FRONT,width_frac=0.9,depth=2.0,h=min(3.0,EAVE-0.4),cols=6)  # porch per Sec7/photo
dormers_front(b,FRONT,1,EAVE,TOTAL)  # dormers per Sec7/photo
chimneys(b,1,TOTAL+0.55)  # chim per Sec7/photo
balconies_front(b,FRONT,max(FLOORS,2),EAVE,count=2)  # balcony per Sec7/photo
# Independent review fix: held confirmed: oversize long footprint vs 32x34ft Craftsman box; azimuth corrected to east front porch arcade
finish(b,EAVE,TOTAL,['Sec7: 1910 Craftsman box 2st main 32x34ft hip roof dormer, corner pavilions hip roofs, east porch shingled arcade balcony, lap lower/dark shingle upper, 12x14 garage SW; photo porch arcade/pavilions', 'Queue footprint 283m2 height 5.258121013641357 score 68.7 front edge 3 (az 111)'],['Footprint 283m2/27m long vs nomination main 32x34ft (101m2)+porch+12x14ft garage; oversize/merges adjacent mass, needs rematch; modelled on footprint as held packet, excluded from publishable','Render iteration in REVIEW'],materials=None,held=True,held_reason='Footprint 283m2/27m long vs nomination main 32x34ft (101m2)+porch+12x14ft garage; oversize/merges adjacent mass, needs rematch',mismatch='footprint-oversize',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
