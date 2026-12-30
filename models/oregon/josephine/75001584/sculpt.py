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
 {'gersId':'ee279eb2-de34-4a68-94b3-e4dd53909eb1','version':1,
  'outline':[[-123.6345774,42.6606009],[-123.6347219,42.6605678],[-123.6346855,42.6604816],[-123.6345894,42.6605036],[-123.6345747,42.6604689],[-123.6345262,42.6604799],[-123.6345774,42.6606009]]},
]
footprints.use(FOOTPRINTS, name='Whisky Creek Cabin')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='75001584'
# Whisky Creek Cabin, Wolf Creek — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: main cabin 17.5x31ft, full-length 8ft porches both sides, untreated vertical logs, roll-roof gable, stone fireplace; photo low log cabin with porch
b=B(REF,wall=(0.42, 0.33, 0.24),roof=(0.55, 0.52, 0.48),trim=(0.3, 0.26, 0.22),accent=(0.3, 0.26, 0.22))
EAVE=2.7; TOTAL=4.4; FLOORS=1
FRONT=front_edge(b,73)  # principal facade azimuth ~73deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=False,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.0,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.94,2.2,min(3.1,EAVE*0.7),5)
chimneys(b,1,TOTAL+0.55)
[band(b,_h,_h+0.07,'accent',0.05) for _h in [0.45*i for i in range(1,int(EAVE/0.45))]]
# Independent review fix (separate reviewer, did not sculpt): held confirmed (oversize footprint merges fruit-room/outbuilding); full-length porches on BOTH long sides per Sec7/photo (render2 had one floating porch slab) and stone fireplace chimney added; held flag retained
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
porch_front(b,front_edge(b,253),0.94,2.2,1.9,5)
_x,_y=_fp(0.08,-0.6); b.box('stone',_x,_y,0,TOTAL+0.7,1.1,1.1,yaw=_yaw)
AZ=(180-73-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: main cabin 17.5x31ft, full-length 8ft porches both sides, untreated vertical logs, roll-roof gable, stone fireplace; photo low log cabin with porch','Queue footprint 141m2 height None score 66.0 front azimuth ~73'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W', 'HELD: Footprint 141m2 vs cabin+porches ~96m2 (17.5+16 x 31ft); oversize/merges outbuilding mass, needs rematch'],materials=None,held=True,held_reason='Footprint 141m2 vs cabin+porches ~96m2 (17.5+16 x 31ft); oversize/merges outbuilding mass, needs rematch',mismatch='footprint-oversize',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
