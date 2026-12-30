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
 {'gersId':'bce5ef12-c5c7-4421-9c6d-c2794e697314','version':2,
  'outline':[[-123.3463105,43.2064941],[-123.3460932,43.2064195],[-123.3459975,43.2065676],[-123.3461687,43.2066264],[-123.3462199,43.2065471],[-123.346266,43.2065629],[-123.3463105,43.2064941]]},
]
footprints.use(FOOTPRINTS, name='Howell--Kohlhagen House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='88001145'
# Howell--Kohlhagen House, Roseburg — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st Gothic/Italianate drop siding, steep gable cross gable, east facade elongated wall dormers + 2st projection parlor bay, Tuscan porch/veranda, finials; photo steep gable bay porch
b=B(REF,wall=(0.82, 0.78, 0.68),roof=(0.36, 0.33, 0.3),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=6.4; TOTAL=9.8; FLOORS=2
FRONT=front_edge(b,115)  # principal facade azimuth ~115deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.6,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.72,2.0,min(3.0,EAVE*0.62),4)
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.8)
dormers_front(b,FRONT,2,EAVE,TOTAL)
pass  # cresting removed in independent review (finials are at gable peaks, not front eave)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): floating front cresting and elongated wall dormers/parlor bay misread; cresting removed, elongated wall dormers and Tuscan veranda columns added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
gablet(b,FRONT,0.24,2.2,EAVE*0.35,TOTAL-0.4); gablet(b,FRONT,0.44,2.2,EAVE*0.35,TOTAL-0.4)
for _t in (0.58,0.74,0.9):
 _x,_y=_fp(_t,1.9); prism(b,_x,_y,0.2,0,2.9,'trim',n=10)
AZ=(180-115-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st Gothic/Italianate drop siding, steep gable cross gable, east facade elongated wall dormers + 2st projection parlor bay, Tuscan porch/veranda, finials; photo steep gable bay porch','Queue footprint 314m2 height 6.971515655517578 score 63.0 front azimuth ~115'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
