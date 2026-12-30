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
 {'gersId':'42f2379c-cb4a-4541-b7f1-5de3d5963c6a','version':2,
  'outline':[[-123.9305859,45.9895131],[-123.9307755,45.9895386],[-123.9308042,45.9894355],[-123.9306146,45.98941],[-123.9305859,45.9895131]]},
]
footprints.use(FOOTPRINTS, name='Fullam, William and Nellie, House')
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='91001570'
# Fullam, William and Nellie, House, Seaside — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: 1.5st Craftsman/Bungalow rectangular, truncated hip deep eaves, 4 hip dormers, wood shingle siding, wrap porch SW enclosed, interior chimney, fronts Prom west; photo hip roof dormers enclosed porch shingle base
b=B(REF,wall=(0.68, 0.6, 0.5),roof=(0.32, 0.3, 0.28),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=3.8; TOTAL=6.2; FLOORS=2
FRONT=front_edge(b,281)  # principal facade azimuth ~281deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.2,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.72,2.0,min(3.0,EAVE*0.62),4)
dormers_front(b,FRONT,2,EAVE,TOTAL)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): only two small dormers and open porch: Sec7/photo show four hip dormers and enclosed wrap porch with shingle base; two more hip dormers, glazed enclosed-porch front and shingle base band added
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
for _t in (0.16,0.84):
 _x,_y=_fp(_t,-1.2); dormer(b,_x,_y,EAVE+0.1,w=1.7,d=1.5,h=1.35,yaw=math.atan2(-_n[0],-_n[1]))
_x,_y=_fp(0.5,2.02); b.box('glass',_x,_y,1.05,2.3,_L*0.62,0.1,yaw=_yaw); band(b,0,1.0,'accent',0.16)
AZ=(180-281-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: 1.5st Craftsman/Bungalow rectangular, truncated hip deep eaves, 4 hip dormers, wood shingle siding, wrap porch SW enclosed, interior chimney, fronts Prom west; photo hip roof dormers enclosed porch shingle base','Queue footprint 175m2 height 6.042476177215576 score 65.4 front azimuth ~281'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W'],materials=None,held=False,held_reason=None,mismatch=None,az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
