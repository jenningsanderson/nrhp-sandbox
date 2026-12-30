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
 {'gersId':'65733c03-bd53-498e-8302-545f00cb7e78','version':1,
  'outline':[[-122.7916651,44.9964812],[-122.7918197,44.99648],[-122.7918178,44.9963563],[-122.7918693,44.9963559],[-122.7918683,44.9962954],[-122.7917334,44.9962965],[-122.7917319,44.9962012],[-122.79165,44.9962018],[-122.7916516,44.996298],[-122.7916282,44.9962982],[-122.7916292,44.9963583],[-122.7916632,44.9963581],[-122.7916651,44.9964812]]},
]
footprints.use(FOOTPRINTS, name='Gordon House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='04001066'
# Gordon House, Siverton — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: Wright Usonian T-plan 2st top/1st leg, flat roofs two levels copper, western redcedar siding + concrete block, perforated boards, cantilever balconies, carport; photo flat-roof Usonian
b=B(REF,wall=(0.62, 0.5, 0.4),roof=(0.5, 0.48, 0.44),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=6.0; TOTAL=6.7; FLOORS=2
FRONT=front_edge(b,359)  # principal facade azimuth ~359deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
flat_roof2(b,EAVE)
openings(b,FRONT,FLOORS,EAVE,spacing=3.8,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
balconies_front(b,FRONT,max(2,FLOORS),EAVE,3)
[band(b,EAVE*i/FLOORS-0.14,EAVE*i/FLOORS+0.14,'trim',0.10) for i in range(1,FLOORS)]
bay_front(b,FRONT,1,EAVE,side=0.5,size=4.2)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): Usonian flat roofs read as uniform 2-story block; cantilever balcony, perforated-board screen, carport canopy and concrete-block base added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
_x,_y=_fp(0.3,1.55); b.box('roof',_x,_y,3.15,3.42,6.4,3.1,yaw=_yaw)
for _t in (0.12,0.48):
 _x,_y=_fp(_t,2.85); b.box('trim',_x,_y,0,3.15,0.24,0.24)
_x,_y=_fp(0.72,0.42); b.box('accent',_x,_y,3.5,5.65,3.6,0.14,yaw=_yaw)
band(b,0,1.15,'stone',0.16)
AZ=(180-359-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: Wright Usonian T-plan 2st top/1st leg, flat roofs two levels copper, western redcedar siding + concrete block, perforated boards, cantilever balconies, carport; photo flat-roof Usonian','Queue footprint 363m2 height None score 56.8 front azimuth ~359'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
