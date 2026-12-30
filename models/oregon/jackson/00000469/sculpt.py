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
 {'gersId':'5380223a-5a6b-4752-984e-d7abd708eaa8','version':1,
  'outline':[[-122.3925355,42.4066161],[-122.3925994,42.4065927],[-122.392557,42.4065297],[-122.3924931,42.4065532],[-122.3925355,42.4066161]]},
]
footprints.use(FOOTPRINTS, name='Willow Prairie Cabin')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='00000469'
# Willow Prairie Cabin, Butte Falls — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 1st peeled-log cabin ~18ft, gable shake roof south slope extends 5ft porch, log gable ends; photo log cabin gable porch overhang
b=B(REF,wall=(0.5, 0.4, 0.3),roof=(0.55, 0.5, 0.44),trim=(0.3, 0.26, 0.22),accent=(0.3, 0.26, 0.22))
EAVE=2.8; TOTAL=4.6; FLOORS=1
FRONT=front_edge(b,154)  # principal facade azimuth ~154deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'perp'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=2.8,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
pass  # floating porch slab removed in independent review
[band(b,_h,_h+0.07,'accent',0.05) for _h in [0.45*i for i in range(1,int(EAVE/0.45))]]
# Independent review fix (separate reviewer, did not sculpt): floating porch slab was wrong: Sec7/photo show south roof slope extending 5ft as porch over log walls; porch slab removed, extended roof slope with log posts and log gable ends added
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.5,1.35); b.box('roof',_x,_y,2.35,2.62,_L*0.86,2.9,yaw=_yaw)
for _t in (0.14,0.86):
 _x,_y=_fp(_t,2.55); b.box('accent',_x,_y,0,2.4,0.28,0.28)
AZ=(180-154-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 1st peeled-log cabin ~18ft, gable shake roof south slope extends 5ft porch, log gable ends; photo log cabin gable porch overhang','Queue footprint 46m2 height None score 55.8 front azimuth ~154'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
