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
from _oregon_builder import B,record,ROOT
from _oregon_tranche1_helpers import *
from _t10_helpers import openings,porch_front,columns_front,pediment_front,tower_corner,chimneys,dormers_front,crests,crenellate,balconies_front,awning_front,bay_front,flat_roof2,front_edge,barrel
from _oregon_review_helpers import gablet,arch_front
from _oregon_finish import finish
REF='91001558'
# Cochran--Rice Farm Complex, Cottage Grove — bespoke manual sculpt, tranche22
# Evidence read/viewed: Sec7: house c.1910 1.5st Bungalow 30x46ft, wood shingle siding, pavilion hip/gable roof E-W, projecting front/rear porches, raised concrete foundation; complex also barn/shed; photo Dr Pierce barn distant
b=B(REF,wall=(0.72, 0.64, 0.52),roof=(0.4, 0.36, 0.32),trim=(0.92, 0.9, 0.84),accent=(0.3, 0.26, 0.22))
EAVE=3.9; TOTAL=6.2; FLOORS=2
FRONT=front_edge(b,28)  # principal facade azimuth ~28deg per nomination/photo
_a,_c=b.edges()[FRONT]; _d=[_c[0]-_a[0],_c[1]-_a[1]]; _l=math.hypot(*_d) or 1; _d=[_d[0]/_l,_d[1]/_l]
AXIS=_d if 'par'=='par' else [-_d[1],_d[0]]
b.colors['brick']=(0.55,0.32,0.24)
b.walls(EAVE,mat='wall')
b.gable_roof(EAVE,TOTAL,hip=True,axis=AXIS)
openings(b,FRONT,FLOORS,EAVE,spacing=3.4,w=1.0,arch=False,storefront=False,win_h=min(1.55,EAVE/FLOORS*0.55))
porch_front(b,FRONT,0.72,2.0,min(3.0,EAVE*0.62),4)
chimneys(b,1,TOTAL+0.55)
# Independent review fix (separate reviewer, did not sculpt): held confirmed (oversize footprint merges farm-complex mass); raised concrete foundation and projecting front porch posts per Sec7 added, barn not modelled as house; held flag retained
_a,_c=b.edges()[FRONT]; _n,_L=b.outward(_a,_c); _yaw=math.atan2(_c[1]-_a[1],_c[0]-_a[0])
def _fp(_t,_off=0): return (_a[0]+(_c[0]-_a[0])*_t+_n[0]*_off,_a[1]+(_c[1]-_a[1])*_t+_n[1]*_off)
band(b,0,0.85,'stone',0.14)
for _t in (0.2,0.5,0.8):
 _x,_y=_fp(_t,1.85); b.box('trim',_x,_y,0,2.35,0.24,0.24)
AZ=(180-28-35)%360  # oblique principal-front render azimuth
finish(b,EAVE,TOTAL,['Sec7: house c.1910 1.5st Bungalow 30x46ft, wood shingle siding, pavilion hip/gable roof E-W, projecting front/rear porches, raised concrete foundation; complex also barn/shed; photo Dr Pierce barn distant','Queue footprint 183m2 height 5.0191144943237305 score 65.5 front azimuth ~28'],['Unseen elevations use documented bay rhythm, undocumented inference; fine ornament represented by bands/blocks; palette from nomination material/photo tone where B/W', 'HELD: Footprint 183m2 vs house 30x46ft=128m2 + porches; oversize/merges complex mass, needs rematch'],materials=None,held=True,held_reason='Footprint 183m2 vs house 30x46ft=128m2 + porches; oversize/merges complex mass, needs rematch',mismatch='footprint-oversize',az=AZ,height_note='Eave/total from nomination stories/form + Overture height check; see evidence')
