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
 {'gersId':'fbdef41b-4a11-451f-bdfc-94e1990fbb74','version':3,
  'outline':[[-122.8412122,42.2637835],[-122.8412441,42.263784],[-122.8412466,42.2636965],[-122.8412097,42.2636962],[-122.8411382,42.2636957],[-122.8411384,42.2636774],[-122.8410923,42.2636771],[-122.8410877,42.263677],[-122.8410874,42.2636884],[-122.8409623,42.2636864],[-122.8409608,42.263739],[-122.8409805,42.2637394],[-122.8409794,42.2637804],[-122.8410199,42.2637811],[-122.8410356,42.2637933],[-122.841064,42.2637937],[-122.8410845,42.2637837],[-122.8411592,42.2637848],[-122.841158,42.2638252],[-122.8412109,42.263826],[-122.8412122,42.2637835]]},
]
footprints.use(FOOTPRINTS, name='Hover, George A., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='80003325'
# Hover, George A., House, Medford — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2.5st Queen Anne shiplap white dark trim, T-plan, east front polygonal wing + 2st porch/veranda north half, frontal gablets, cresting, 2 brick chimneys; photo gabled house polygonal bay porch
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.36, 0.33, 0.3),trim=(0.25, 0.22, 0.2),accent=(0.3, 0.26, 0.22))
EAVE=6.8; TOTAL=9.8; FLOORS=3
FRONT=front_edge(b,91)  # principal facade azimuth ~91deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'perp'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True,axis=AXIS)  # render1 gable fan torn on complex footprint; hip mass closer to photo
openings(b,FRONT,FLOORS,EAVE,spacing=3.4,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.82,2.1,min(3.1,EAVE*0.45),5); balconies_front(b,FRONT,2,EAVE,3)
bay_front(b,FRONT,FLOORS,EAVE,side=0.72,size=2.8)
gablet(b,FRONT,0.28,2.4,EAVE*0.55,TOTAL)
gablet(b,FRONT,0.72,2.4,EAVE*0.55,TOTAL)
pass  # cresting removed in independent review (was floating at front eave)
chimneys(b,2,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): floating front-eave cresting and torn hip roof misread the steep cross-gabled Queen Anne; cresting removed, twin frontal gablets enlarged and two-story veranda posts/rail added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
gablet(b,FRONT,0.3,3.4,EAVE*0.5,TOTAL+0.3); gablet(b,FRONT,0.72,3.4,EAVE*0.5,TOTAL+0.3)
for _t in (0.12,0.3,0.48):
 _x,_y=_fp(_t,1.95); b.box('trim',_x,_y,0,5.9,0.24,0.24)
AZ=(180-91-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2.5st Queen Anne shiplap white dark trim, T-plan, east front polygonal wing + 2st porch/veranda north half, frontal gablets, cresting, 2 brick chimneys; photo gabled house polygonal bay porch','Queue footprint 263m2 height 4.707727432250977 score 65.0 front azimuth ~91'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
