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
 {'gersId':'39f1f25e-a8cc-4a4a-a1d4-54527f86cac9','version':1,
  'outline':[[-122.7031879,45.5086335],[-122.7031415,45.5087646],[-122.7032845,45.5087902],[-122.7033046,45.508734],[-122.7033354,45.5087393],[-122.7033567,45.5086772],[-122.7033217,45.508671],[-122.7033267,45.5086572],[-122.7031879,45.5086335]]},
]
footprints.use(FOOTPRINTS, name='Reed, Samuel G., House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='90001516'
# Reed, Samuel G., House, Portland — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 2st Craftsman wood shingles, side gable bracketed eaves, east front symmetrical door sidelights paired windows, shingle flare between floors; photo shingle house east front
b=B(REF,wall=(0.7, 0.62, 0.52),roof=(0.4, 0.36, 0.32),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=6.0; TOTAL=8.4; FLOORS=2
FRONT=front_edge(b,104)  # principal facade azimuth ~104deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.4,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
[band(b,EAVE*i/FLOORS-0.14,EAVE*i/FLOORS+0.14,'trim',0.10) for i in range(1,FLOORS)]
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): shingle flare between floors and bracketed eaves/entry were missing; flared shingle band, eave brackets and paneled entry with sidelights added per Sec7/photo
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
band(b,2.75,3.35,'accent',0.22); band(b,EAVE-0.35,EAVE,'accent',0.2)
_x,_y=_fp(0.5,0.3); b.box('door',_x,_y,0.1,2.55,1.15,0.16,yaw=_yaw); b.box('glass',_x+_n[0]*0.1,_y+_n[1]*0.1,0.5,2.3,1.85,0.08,yaw=_yaw)
AZ=(180-104-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 2st Craftsman wood shingles, side gable bracketed eaves, east front symmetrical door sidelights paired windows, shingle flare between floors; photo shingle house east front','Queue footprint 191m2 height 6.1 score 64.9 front azimuth ~104'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
