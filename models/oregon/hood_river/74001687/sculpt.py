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
 {'gersId':'c5e14e83-6b0c-47d4-af4a-e773b107460f','version':1,
  'outline':[[-121.6545936,45.4041335],[-121.6547281,45.4041002],[-121.6546856,45.4040157],[-121.6545648,45.4040457],[-121.6544224,45.4040019],[-121.6543698,45.4039043],[-121.6542562,45.4039344],[-121.6543174,45.404048],[-121.6543013,45.4040739],[-121.6545777,45.4041589],[-121.6545936,45.4041335]]},
]
footprints.use(FOOTPRINTS, name='Cloud Cap Inn')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='74001687'
# Cloud Cap Inn, Mt. Hood — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 1st Shingle-style C-plan 3 sections 30deg, moderate hip shingle roof, lap log walls, dry-stone foundation, 2 chimneys, small-paned windows; photo low log inn hip roofs chimneys
b=B(REF,wall=(0.52, 0.42, 0.32),roof=(0.48, 0.42, 0.36),trim=(0.92, 0.9, 0.84),accent=(0.62, 0.58, 0.52))
EAVE=3.6; TOTAL=6.2; FLOORS=1
FRONT=front_edge(b,24)  # principal facade azimuth ~24deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.6,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
band(b,0,0.72,'stone',0.12)
chimneys(b,2,TOTAL+0.55)
[band(b,_h,_h+0.07,'accent',0.05) for _h in [0.45*i for i in range(1,int(EAVE/0.45))]]
# Independent review fix (separate reviewer, did not sculpt): C-plan three sections and massive stone foundation/chimneys read as one long low bar; story-high dry-stone foundation band and large stone+brick chimneys added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
band(b,0,1.55,'stone',0.24)
_x,_y=_fp(0.28,-1.6); b.box('stone',_x,_y,TOTAL-1.6,TOTAL+1.15,1.25,1.25,yaw=_yaw)
_x,_y=_fp(0.72,-1.6); b.box('brick',_x,_y,TOTAL-1.6,TOTAL+1.0,1.05,1.05,yaw=_yaw)
AZ=(180-24-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 1st Shingle-style C-plan 3 sections 30deg, moderate hip shingle roof, lap log walls, dry-stone foundation, 2 chimneys, small-paned windows; photo low log inn hip roofs chimneys','Queue footprint 441m2 height None score 55.8 front azimuth ~24'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
