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
 {'gersId':'423d5405-6006-4fbc-aa65-fc626ec41ff2','version':4,
  'outline':[[-123.3961231,42.694977],[-123.3959815,42.6950068],[-123.3960084,42.6950756],[-123.3959057,42.6950972],[-123.3959353,42.6951732],[-123.3959568,42.6952285],[-123.3964316,42.6951287],[-123.3963947,42.695034],[-123.3961642,42.6950825],[-123.3961231,42.694977]]},
]
footprints.use(FOOTPRINTS, name='Wolf Creek Tavern')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='72001081'
# Wolf Creek Tavern, Wolf Creek — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st tavern main end-gable 20x43ft full-length double veranda 8ft under gable slope, ell + 1925 guest wing, shiplap, chimneys; photo white 2st inn veranda
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.4, 0.37, 0.34),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=6.0; TOTAL=8.8; FLOORS=2
FRONT=front_edge(b,74)  # principal facade azimuth ~74deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.6,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.82,2.1,min(3.1,EAVE*0.45),5); balconies_front(b,FRONT,2,EAVE,3)
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): DEMOTED publishable->held: footprint 626m2 vs Sec7 main 20x43ft + 8ft double veranda + 25x40ft ell (~205m2 before dormitory wing); merges later wing/secondary mass, needs rematch/splitting. Full-length double veranda posts/rails under gable slope added per Sec7/photo; held flag set
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.1,0.26,0.42,0.58,0.74,0.9):
 _x,_y=_fp(_t,2.05); b.box('trim',_x,_y,0,5.7,0.24,0.24)
for _h in (2.75,5.45):
 _x,_y=_fp(0.5,2.08); b.box('trim',_x,_y,_h,_h+0.32,_L*0.82,0.09,yaw=_yaw)
AZ=(180-74-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st tavern main end-gable 20x43ft full-length double veranda 8ft under gable slope, ell + 1925 guest wing, shiplap, chimneys; photo white 2st inn veranda','Queue footprint 626m2 height 6.471240043640137 score 62.8 front azimuth ~74'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=True,held_reason='Footprint 626m2 bbox 43x27.8m vs nomination main 20x43ft + full-length 8ft double veranda + 25x40ft ell (~205m2 before 1925 dormitory wing); oversize/merges later wing and secondary mass, needs rematch/splitting (independent review demotion)',mismatch='footprint-oversize',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
